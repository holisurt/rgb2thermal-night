#!/usr/bin/env python
"""CP-A gate A step 4: overfit ONE train_night image with a rank-16 LoRA through thera_train_core (palette NIGHT, lr 1e-4,
300 steps, batch 1, no accumulation, random 256 crops of that image, CFG dropout 5/5/5). Saves <out>/lora.pt + lora.json
(for thera_infer_lora.py), loss.csv, summary.json. With --latent-mean also writes the per-channel latent mean of all
train_night GT (VAE mode, x scaling factor) to <out>/train_night_latent_mean.pt (used only by the dark-init diagnostic).
  python core_overfit.py --stem 00626N --out P5/core_sanity/overfit --latent-mean
"""
import argparse, csv, json, time
from pathlib import Path
import numpy as np
import torch

import thera_train_core as core

P5 = Path(r"W:\RGB2Thermal\P4\P5")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stem", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--steps", type=int, default=300); ap.add_argument("--lr", type=float, default=1e-4)
    ap.add_argument("--rank", type=int, default=16); ap.add_argument("--crop", type=int, default=256)
    ap.add_argument("--seed", type=int, default=0); ap.add_argument("--latent-mean", action="store_true")
    a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    M = core.load_thera("cuda"); dev = M["device"]
    ds = core.C1Pairs(P5 / "C1/train_night", a.crop)
    if a.latent_mean:
        acc = torch.zeros(4, device=dev)
        for i in range(len(ds)):
            _, tir = ds.full(i)
            with torch.no_grad():
                z = M["vae"].encode(tir.to(dev, torch.float16)).latent_dist.mode() * M["sf"]
            acc += z.float().mean((0, 2, 3))
        zbar = (acc / len(ds)).cpu()
        torch.save({"channel_mean": zbar, "n": len(ds), "source": "P5/C1/train_night ir_all, 480 px, VAE mode * sf"},
                   out / "train_night_latent_mean.pt")
        print("[overfit] train_night latent channel mean", zbar.tolist())
    assert a.stem in ds.stems, a.stem
    ds.stems, ds._cache = [a.stem], {}          # restrict the dataset to the single image (cache is index-keyed)
    targets = ("to_q", "to_k", "to_v", "to_out.0")
    params = core.add_lora(M["unet"], a.rank, a.rank, targets)
    M["unet"].enable_gradient_checkpointing()
    opt = torch.optim.AdamW(params, lr=a.lr, weight_decay=0.0)
    scaler = torch.amp.GradScaler("cuda")
    c = core.load_palette(core.THERA / "weights/palettes/NIGHT.pt").float().to(dev)
    torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()
    rows, t0 = [], time.perf_counter()
    for step in range(a.steps):
        rng = core.micro_rng(a.seed, step, 0); gen = core.torch_gen(dev, a.seed, step, 0)
        rgb, tir = ds.sample(rng)
        z_rgb, z_tir = core.encode(M, rgb, tir, gen)
        dt, di = core.choose_drop(rng, 0.05, 0.05, 0.05)
        opt.zero_grad(set_to_none=True)
        with torch.autocast("cuda", dtype=torch.float16):
            with torch.no_grad():
                tok = core.tokens_from_palette(M, c)
            loss = core.eps_loss(M, z_rgb, z_tir, tok, gen, dt, di)
        scaler.scale(loss).backward(); scaler.unscale_(opt)
        torch.nn.utils.clip_grad_norm_(params, 1.0); scaler.step(opt); scaler.update()
        rows.append([step + 1, float(loss)])
        if (step + 1) % 50 == 0:
            print(f"[overfit] step {step + 1} loss(mean last 50) {np.mean([r[1] for r in rows[-50:]]):.4f}", flush=True)
    torch.save(core.lora_state(M["unet"]), out / "lora.pt")
    (out / "lora.json").write_text(json.dumps({"rank": a.rank, "alpha": a.rank, "targets": list(targets)}), encoding="utf-8")
    with open(out / "loss.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([["step", "loss"]] + rows)
    s = {**vars(a), "n_lora_params": sum(p.numel() for p in params), "s_per_step": (time.perf_counter() - t0) / a.steps,
         "loss_first50": float(np.mean([r[1] for r in rows[:50]])), "loss_last50": float(np.mean([r[1] for r in rows[-50:]])),
         **core.vram()}
    (out / "summary.json").write_text(json.dumps(s, indent=1), encoding="utf-8"); print(json.dumps(s, indent=1))

if __name__ == "__main__":
    main()
