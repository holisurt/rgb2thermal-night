#!/usr/bin/env python
"""P2 2b: learn the TherA palette tensor c [L,4096] (init palettes/NIGHT.pt); ALL TherA weights frozen, only c trains.

Loss = TherA eps-MSE (thera_train_core) + lam * mean_over_tokens ||c - c0||^2  (sum over the 4096 dims, mean over L tokens).
Data = random 256 crop of 480 px C1 pairs (default P5/C1/train_night), batch 1, grad accumulation --accum.
One "step" = one optimizer update (= --accum images). AdamW(weight_decay=0: decay would pull c to 0, not to c0),
fp16 autocast + GradScaler, UNet gradient checkpointing, grad-norm clip 1.0.
CFG dropout: only the "drop RGB" branch is used by default (5%) -> trains c also for the eps(no-image, c) branch used by
inference CFG; dropping the tokens would give c no gradient.
Saves every --save-every steps: <out>/step_XXXX.pt (fp16 [L,4096], same format as NIGHT.pt -> --reference-cache) and
<out>/state.pt (resume). Resumes automatically; --stop-at ends this invocation at that step (orchestrator segments).
Logs: <out>/loss.csv (per step), <out>/val.csv (fixed-noise eps-MSE on --val, full 480 px), <out>/run_summary.json.

  python learn_palette.py --out P5/palette_learn --steps 2000 --stop-at 500
"""
import argparse, csv, json, time
from pathlib import Path
import numpy as np
import torch

import thera_train_core as core

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--train", default=r"W:\RGB2Thermal\P4\P5\C1\train_night")
    ap.add_argument("--val", default=r"W:\RGB2Thermal\P4\P5\C1\val30_night")
    ap.add_argument("--init", default=str(core.THERA / "weights" / "palettes" / "NIGHT.pt"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--steps", type=int, default=2000); ap.add_argument("--stop-at", type=int, default=None)
    ap.add_argument("--save-every", type=int, default=250); ap.add_argument("--val-every", type=int, default=250)
    ap.add_argument("--accum", type=int, default=4); ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--lam", type=float, default=1e-4); ap.add_argument("--crop", type=int, default=256)
    ap.add_argument("--flip", action="store_true")
    ap.add_argument("--p-drop-txt", type=float, default=0.0); ap.add_argument("--p-drop-img", type=float, default=0.05)
    ap.add_argument("--p-drop-both", type=float, default=0.0)
    ap.add_argument("--seed", type=int, default=0); ap.add_argument("--no-ckpt", action="store_true")
    ap.add_argument("--no-val", action="store_true")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    stop = min(a.stop_at or a.steps, a.steps)

    M = core.load_thera("cuda")
    if not a.no_ckpt:
        M["unet"].enable_gradient_checkpointing()
    torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()   # load_models puts fp32 weights on GPU before the fp16 cast
    dev = M["device"]
    c0 = core.load_palette(a.init).float().to(dev)
    c = torch.nn.Parameter(c0.clone())
    opt = torch.optim.AdamW([c], lr=a.lr, weight_decay=0.0)
    scaler = torch.amp.GradScaler("cuda")
    step = 0
    st_path = out / "state.pt"
    if st_path.exists():
        st = torch.load(st_path, map_location="cpu", weights_only=False)
        c.data.copy_(st["c"].to(dev)); opt.load_state_dict(st["opt"]); scaler.load_state_dict(st["scaler"]); step = st["step"]
        print(f"[2b] resumed at step {step}")
    else:
        (out / "run_config.json").write_text(json.dumps({**vars(a), "palette_shape": list(c0.shape),
                                                         "step_def": "1 step = 1 optimizer update = accum images",
                                                         "reg": "lam * mean_L(sum_4096 (c-c0)^2)"}, indent=1), encoding="utf-8")
    train = core.C1Pairs(a.train, a.crop, a.flip)
    val = core.C1Pairs(a.val) if not a.no_val else None
    print(f"[2b] train {len(train)} pairs ({a.train}), val {len(val) if val else 0}, steps {step}->{stop}/{a.steps}")

    def do_val(s):
        if val is None: return
        v = core.val_eps_mse(M, val, lambda: core.tokens_from_palette(M, c.detach()))
        with open(out / "val.csv", "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([s, f"{v:.6f}", f"{float(((c.detach() - c0) ** 2).sum(-1).mean()):.6f}"])
        print(f"[2b] step {s} val_eps_mse {v:.5f}")

    def save(s):
        core.save_palette(c, out / f"step_{s:04d}.pt")
        torch.save({"c": c.detach().cpu(), "opt": opt.state_dict(), "scaler": scaler.state_dict(), "step": s}, out / "state.pt.tmp")
        (out / "state.pt.tmp").replace(st_path)

    if step == 0 and not (out / "val.csv").exists():
        do_val(0)
    lf = open(out / "loss.csv", "a", newline="", encoding="utf-8"); lw = csv.writer(lf)
    if lf.tell() == 0:
        lw.writerow(["step", "loss_mse", "loss_reg", "drift", "s_per_step", "alloc_peak_MiB", "reserved_peak_MiB", "scale"])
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
                tok = core.tokens_from_palette(M, c)
                mse = core.eps_loss(M, z_rgb, z_tir, tok, gen, dt, di)
            reg = a.lam * ((c - c0) ** 2).sum(-1).mean()
            scaler.scale((mse + reg) / a.accum).backward()
            mse_sum += float(mse)
        scaler.unscale_(opt)
        torch.nn.utils.clip_grad_norm_([c], 1.0)
        scaler.step(opt); scaler.update()
        step += 1; n_done += 1
        sps = time.perf_counter() - t0
        v = core.vram()
        lw.writerow([step, f"{mse_sum / a.accum:.6f}", f"{float(reg):.6f}", f"{float(((c.detach() - c0) ** 2).sum(-1).mean()):.6f}",
                     f"{sps:.3f}", f"{v['alloc_peak_MiB']:.0f}", f"{v['reserved_peak_MiB']:.0f}", f"{scaler.get_scale():.0f}"])
        if step % 10 == 0 or step == stop:
            lf.flush(); print(f"[2b] step {step}/{a.steps} mse {mse_sum / a.accum:.4f} {sps:.2f}s/step "
                              f"alloc {v['alloc_peak_MiB']:.0f} reserved {v['reserved_peak_MiB']:.0f} MiB", flush=True)
        if step % a.save_every == 0 or step == stop:
            save(step)
        if step % a.val_every == 0 or step == stop:
            do_val(step)
    lf.close()
    rows = list(csv.DictReader(open(out / "loss.csv", encoding="utf-8")))
    vals = list(csv.reader(open(out / "val.csv", encoding="utf-8"))) if (out / "val.csv").exists() else []
    first, last = rows[:10], rows[-10:]
    summ = {"step": step, "steps_total": a.steps, "this_run_steps": n_done,
            "s_per_step_mean_this_run": (time.perf_counter() - t_first) / max(n_done, 1),
            "s_per_step_mean_excl_first": float(np.mean([float(r["s_per_step"]) for r in rows[1:]])) if len(rows) > 1 else None,
            **core.vram(),
            "loss_mse_first10": float(np.mean([float(r["loss_mse"]) for r in first])) if rows else None,
            "loss_mse_last10": float(np.mean([float(r["loss_mse"]) for r in last])) if rows else None,
            "val_eps_mse": [[int(s), float(v)] for s, v, *_ in vals],
            "drift_last": float(rows[-1]["drift"]) if rows else None}
    (out / "run_summary.json").write_text(json.dumps(summ, indent=1), encoding="utf-8")
    print(json.dumps(summ, indent=1))

if __name__ == "__main__":
    main()
