#!/usr/bin/env python
"""P3: LoRA fine-tune of the TherA UNet through the gated thera_train_core (CORE_SANITY.md). Palette (default NIGHT) fixed.

LoRA r/alpha on to_q, to_k, to_v, to_out.0 of all attention blocks (self + cross), LoRA params fp32, frozen base fp16.
Loss = TherA eps-MSE (+ optional --noise-offset: noise = eps + offset * N(0,1)[B,C,1,1]).
Data = random --crop crop of 480 px C1 pairs (+ h-flip unless --no-flip), batch 1, grad accumulation --accum.
One "step" = one optimizer update (= --accum images). AdamW (weight_decay 0, as the gate overfit), lr --lr with linear
warmup --warmup steps then cosine to 0 at --steps, fp16 autocast + GradScaler, gradient checkpointing, grad-norm clip 1.0.
CFG dropout 5/5/5 (tokens->0 / RGB latent->0 / both = inference nulls), as the gate overfit.
Saves every --save-every steps: <out>/step_XXXX.pt (+ .json: rank/alpha/targets -> thera_infer_lora.py --lora) and
<out>/state.pt (resume: LoRA, optimizer, scaler, step). --stop-at ends this invocation (orchestrator segments with val30
image eval in between). Logs: loss.csv, val.csv (fixed-noise eps-MSE on --val, 480 px), run_config.json, run_summary.json.
  python train_thera_lora.py --train P5/C1/train_night --out P5/lora_S1 --steps 4000 --stop-at 2000 [--noise-offset 0.1]
"""
import argparse, csv, json, math, time
from pathlib import Path
import numpy as np
import torch

import thera_train_core as core

TARGETS = ("to_q", "to_k", "to_v", "to_out.0")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--train", default=r"W:\RGB2Thermal\P4\P5\C1\train_night")
    ap.add_argument("--val", default=r"W:\RGB2Thermal\P4\P5\C1\val30_night")
    ap.add_argument("--palette", default=str(core.THERA / "weights" / "palettes" / "NIGHT.pt"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--steps", type=int, default=4000); ap.add_argument("--stop-at", type=int, default=None)
    ap.add_argument("--save-every", type=int, default=500); ap.add_argument("--val-every", type=int, default=500)
    ap.add_argument("--accum", type=int, default=4); ap.add_argument("--lr", type=float, default=1e-4)
    ap.add_argument("--warmup", type=int, default=100); ap.add_argument("--rank", type=int, default=16)
    ap.add_argument("--alpha", type=int, default=None); ap.add_argument("--crop", type=int, default=256)
    ap.add_argument("--no-flip", action="store_true"); ap.add_argument("--noise-offset", type=float, default=0.0)
    ap.add_argument("--p-drop-txt", type=float, default=0.05); ap.add_argument("--p-drop-img", type=float, default=0.05)
    ap.add_argument("--p-drop-both", type=float, default=0.05)
    ap.add_argument("--seed", type=int, default=0); ap.add_argument("--no-val", action="store_true")
    ap.add_argument("--limit-train", type=int, default=0, help="dry-run: use only the first N training pairs")
    a = ap.parse_args()
    alpha = a.alpha or a.rank
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    stop = min(a.stop_at or a.steps, a.steps)

    M = core.load_thera("cuda"); dev = M["device"]
    params = core.add_lora(M["unet"], a.rank, alpha, TARGETS)
    M["unet"].enable_gradient_checkpointing()
    torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()   # load_models puts fp32 weights on GPU before the fp16 cast
    opt = torch.optim.AdamW(params, lr=a.lr, weight_decay=0.0)
    warm, total = a.warmup, a.steps
    lam = lambda s: (s + 1) / warm if s < warm else 0.5 * (1 + math.cos(math.pi * min(1.0, (s - warm) / max(1, total - warm))))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lam)
    scaler = torch.amp.GradScaler("cuda")
    step = 0
    st_path = out / "state.pt"
    if st_path.exists():
        from peft import set_peft_model_state_dict
        st = torch.load(st_path, map_location="cpu", weights_only=False)
        res = set_peft_model_state_dict(M["unet"], st["lora"])
        assert not getattr(res, "unexpected_keys", []), res
        opt.load_state_dict(st["opt"]); scaler.load_state_dict(st["scaler"]); sched.load_state_dict(st["sched"]); step = st["step"]
        assert all(p.dtype == torch.float32 for p in params)
        print(f"[lora] resumed at step {step}")
    else:
        (out / "run_config.json").write_text(json.dumps({**vars(a), "alpha": alpha, "targets": list(TARGETS),
            "n_lora_params": sum(p.numel() for p in params), "step_def": "1 step = 1 optimizer update = accum images",
            "lr_schedule": f"linear warmup {warm} steps, cosine to 0 at {total}"}, indent=1), encoding="utf-8")
    train = core.C1Pairs(a.train, a.crop, not a.no_flip)
    if a.limit_train:
        train.stems = train.stems[:a.limit_train]
    val = None if a.no_val else core.C1Pairs(a.val)
    c = core.load_palette(a.palette).float().to(dev)
    with torch.no_grad(), torch.autocast("cuda", dtype=torch.float16):
        tok = core.tokens_from_palette(M, c)     # palette fixed, adapter frozen/eval -> constant tokens
    print(f"[lora] train {len(train)} pairs ({a.train}), val {len(val) if val else 0}, steps {step}->{stop}/{a.steps}, "
          f"r{a.rank}/a{alpha}, offset {a.noise_offset}")

    def do_val(s):
        if val is None: return
        M["unet"].eval()
        v = core.val_eps_mse(M, val, lambda: tok)
        with open(out / "val.csv", "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([s, f"{v:.6f}"])
        print(f"[lora] step {s} val_eps_mse {v:.5f}", flush=True)

    def save(s):
        torch.save(core.lora_state(M["unet"]), out / f"step_{s:04d}.pt")
        (out / f"step_{s:04d}.json").write_text(json.dumps({"rank": a.rank, "alpha": alpha, "targets": list(TARGETS)}), encoding="utf-8")
        torch.save({"lora": core.lora_state(M["unet"]), "opt": opt.state_dict(), "scaler": scaler.state_dict(),
                    "sched": sched.state_dict(), "step": s}, out / "state.pt.tmp")
        (out / "state.pt.tmp").replace(st_path)

    if step == 0 and not (out / "val.csv").exists():
        do_val(0)
    lf = open(out / "loss.csv", "a", newline="", encoding="utf-8"); lw = csv.writer(lf)
    if lf.tell() == 0:
        lw.writerow(["step", "loss_mse", "lr", "s_per_step", "alloc_peak_MiB", "reserved_peak_MiB", "scale"])
    t_first = time.perf_counter(); n_done = 0
    while step < stop:
        t0 = time.perf_counter()
        opt.zero_grad(set_to_none=True)
        mse_sum = 0.0
        for k in range(a.accum):
            rng = core.micro_rng(a.seed, step, k); gen = core.torch_gen(dev, a.seed, step, k)
            rgb, tir = train.sample(rng)
            z_rgb, z_tir = core.encode(M, rgb, tir, gen)
            dt, di = core.choose_drop(rng, a.p_drop_txt, a.p_drop_img, a.p_drop_both)
            with torch.autocast("cuda", dtype=torch.float16):
                mse = core.eps_loss(M, z_rgb, z_tir, tok, gen, dt, di, noise_offset=a.noise_offset)
            scaler.scale(mse / a.accum).backward()
            mse_sum += float(mse)
        scaler.unscale_(opt)
        torch.nn.utils.clip_grad_norm_(params, 1.0)
        scaler.step(opt); scaler.update()
        lr_now = sched.get_last_lr()[0]; sched.step()
        step += 1; n_done += 1
        sps = time.perf_counter() - t0
        v = core.vram()
        lw.writerow([step, f"{mse_sum / a.accum:.6f}", f"{lr_now:.3e}", f"{sps:.3f}", f"{v['alloc_peak_MiB']:.0f}",
                     f"{v['reserved_peak_MiB']:.0f}", f"{scaler.get_scale():.0f}"])
        if step % 10 == 0 or step == stop:
            lf.flush(); print(f"[lora] step {step}/{a.steps} mse {mse_sum / a.accum:.4f} lr {lr_now:.2e} {sps:.2f}s/step "
                              f"alloc {v['alloc_peak_MiB']:.0f} reserved {v['reserved_peak_MiB']:.0f} MiB", flush=True)
        if step % a.save_every == 0 or step == stop:
            save(step)
        if step % a.val_every == 0 or step == stop:
            do_val(step)
    lf.close()
    rows = list(csv.DictReader(open(out / "loss.csv", encoding="utf-8")))
    vals = list(csv.reader(open(out / "val.csv", encoding="utf-8"))) if (out / "val.csv").exists() else []
    first, last = rows[:50], rows[-50:]
    summ = {"step": step, "steps_total": a.steps, "this_run_steps": n_done,
            "s_per_step_mean_this_run": (time.perf_counter() - t_first) / max(n_done, 1),
            "s_per_step_mean_excl_first": float(np.mean([float(r["s_per_step"]) for r in rows[1:]])) if len(rows) > 1 else None,
            **core.vram(),
            "loss_mse_first50": float(np.mean([float(r["loss_mse"]) for r in first])) if rows else None,
            "loss_mse_last50": float(np.mean([float(r["loss_mse"]) for r in last])) if rows else None,
            "val_eps_mse": [[int(s), float(v)] for s, v, *_ in vals]}
    (out / "run_summary.json").write_text(json.dumps(summ, indent=1), encoding="utf-8")
    print(json.dumps(summ, indent=1))

if __name__ == "__main__":
    main()
