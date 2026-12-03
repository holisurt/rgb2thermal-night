#!/usr/bin/env python
"""CP-A gate A (steps 1, 2, 3, 5) for thera_train_core. Writes <out>/sanity_<dtype>.json (+ eps tensors for dtype diff).
  1 scheduler used by infer_custom (DDIM) vs core (DDPM from same config): fields + alphas_cumprod max diff
  2 VAE round trip of GT TIR through the core path (encode in --dtype, decode fp32): PSNR / mean_int, mode vs sample,
    normalization ([-1,1], 3 ch), scaling factor, latent stats; adapter tokens fp16/bf16/fp32
  3 x0-hat of the ORIGINAL model (palette NIGHT, + learned 2b palettes) at t in {50,200,500}, decoded vs GT
  5 per-t val eps-MSE (same fixed noise / order as core.val_eps_mse) for NIGHT and 2b checkpoints
  python core_sanity.py --dtype fp16 --out P5/core_sanity ; python core_sanity.py --dtype fp32 --out P5/core_sanity
"""
import argparse, json
from contextlib import nullcontext
from pathlib import Path
import numpy as np
import torch
from diffusers import AutoencoderKL, DDIMScheduler

import thera_train_core as core

P5 = Path(r"W:\RGB2Thermal\P4\P5")
PAL = {"NIGHT": core.THERA / "weights/palettes/NIGHT.pt", "2b_s0500": P5 / "palette_learn/step_0500.pt",
       "2b_s2000": P5 / "palette_learn/step_2000.pt"}
TS = (100, 300, 500, 700, 900)

def gray255(x):  # x [1,3,H,W] in [-1,1] -> HxW float 0..255 (PIL "L" weights)
    x = ((x.float().clamp(-1, 1) + 1) * 127.5)[0].cpu().numpy()
    return 0.299 * x[0] + 0.587 * x[1] + 0.114 * x[2]

def psnr(a, b):
    m = float(((a - b) ** 2).mean()); return 100.0 if m == 0 else float(10 * np.log10(255 ** 2 / m))

def pear(a, b):
    a = a.ravel() - a.mean(); b = b.ravel() - b.mean(); return float(a @ b / (np.sqrt((a @ a) * (b @ b)) + 1e-9))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dtype", choices=["fp16", "fp32"], default="fp16")
    ap.add_argument("--out", required=True)
    ap.add_argument("--x0-ts", default="50,200,500", help="timesteps for step 3")
    ap.add_argument("--tag", default="", help="suffix for the output json (extra runs, e.g. high-t x0)")
    a = ap.parse_args()
    x0_ts = [int(t) for t in a.x0_ts.split(",")]
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    dt = torch.float16 if a.dtype == "fp16" else torch.float32
    M = core.load_thera("cuda", train_dtype=dt); dev = M["device"]
    R = {"dtype": a.dtype}

    # ---- 1. scheduler
    ddim = DDIMScheduler.from_pretrained(str(core.THERA / "weights/stable-diffusion"), subfolder="scheduler")
    keys = ["prediction_type", "beta_schedule", "beta_start", "beta_end", "num_train_timesteps", "steps_offset",
            "clip_sample", "set_alpha_to_one", "timestep_spacing", "thresholding", "rescale_betas_zero_snr"]
    ddim.set_timesteps(100)
    R["1_scheduler"] = {"inference_DDIM": {k: ddim.config.get(k) for k in keys}, "core_DDPM": {k: M["ddpm"].config.get(k) for k in keys},
                        "alphas_cumprod_max_abs_diff": float((ddim.alphas_cumprod - M["ddpm"].alphas_cumprod).abs().max()),
                        "ddim_timesteps_100_first_last": [int(ddim.timesteps[0]), int(ddim.timesteps[-1])],
                        "core_train_t_range": [0, M["ddpm"].config.num_train_timesteps - 1],
                        "note": "weights/scheduler.pt is an LR-scheduler state (LambdaLR), not a noise scheduler"}

    # ---- 2. VAE round trip (encode in dtype via core.encode, decode with an fp32 VAE)
    vae32 = AutoencoderKL.from_pretrained(str(core.THERA / "weights/stable-diffusion"), subfolder="vae").to(dev).eval()
    tr = core.C1Pairs(P5 / "C1/train_night")
    idx = [0, 172, 344, 516]
    rt = []
    for i in idx:
        rgb, tir = tr.full(i)
        g = core.torch_gen(dev, 7, i, 0)
        z_rgb, z_tir = core.encode(M, rgb, tir, g)
        with torch.no_grad():
            z_mode = M["vae"].encode(tir.to(dev, dt)).latent_dist.mode() * M["sf"]
            rec_s = vae32.decode(z_tir.float() / M["sf"]).sample
            rec_m = vae32.decode(z_mode.float() / M["sf"]).sample
        gt = gray255(tir)
        rt.append({"name": tr.stems[i], "input_range": [float(tir.min()), float(tir.max())],
                   "tir_3ch_identical": bool((tir[:, 0] == tir[:, 1]).all() and (tir[:, 1] == tir[:, 2]).all()),
                   "gt_mean_int": float(gt.mean()),
                   "rec_sample_mean_int": float(gray255(rec_s).mean()), "rec_sample_psnr": psnr(gray255(rec_s), gt),
                   "rec_mode_mean_int": float(gray255(rec_m).mean()), "rec_mode_psnr": psnr(gray255(rec_m), gt),
                   "z_tir_std": float(z_tir.float().std()), "z_tir_mean": float(z_tir.float().mean()),
                   "z_rgb_std": float(z_rgb.float().std()), "latent_hw": list(z_tir.shape[-2:])})
    R["2_roundtrip"] = {"scaling_factor": M["sf"], "images": rt}
    with torch.no_grad():
        c = core.load_palette(PAL["NIGHT"]).to(dev)
        ad = M["adapter"]
        with torch.autocast("cuda", dtype=torch.float16):
            t16 = ad(c.float()[None]).float()
        with torch.autocast("cuda", dtype=torch.bfloat16):
            tbf = ad(c.to(torch.bfloat16)[None]).float()
    R["2_tokens"] = {"autocast_fp16_vs_bf16_rel_diff": float((t16 - tbf).norm() / tbf.norm()),
                     "token_norm_mean": float(t16.norm(dim=-1).mean())}

    # ---- 3. x0-hat with the original model (+ learned palettes for comparison)
    # fp16 = core training path (autocast fp16); fp32 = exact inference precision (adapter under bf16 autocast like
    # infer_custom, UNet fp32 without autocast)
    x0 = []
    tok = {}
    fwd_ctx = (lambda: torch.autocast("cuda", dtype=torch.float16)) if a.dtype == "fp16" else nullcontext
    with torch.no_grad(), torch.autocast("cuda", dtype=torch.float16 if a.dtype == "fp16" else torch.bfloat16):
        for k, p in PAL.items():
            c = core.load_palette(p).to(dev)
            tok[k] = core.tokens_from_palette(M, c.float() if a.dtype == "fp16" else c.to(torch.bfloat16))
    if a.dtype == "fp32":
        tok = {k: v.float() for k, v in tok.items()}
    ac = M["ddpm"].alphas_cumprod.to(dev)
    eps_dump = {}
    for i in idx:
        rgb, tir = tr.full(i)
        g = core.torch_gen(dev, 11, i, 0)
        z_rgb, z_tir = core.encode(M, rgb, tir, g)
        gt = gray255(tir)
        for t in x0_ts:
            noise = torch.randn(z_tir.shape, generator=g, device=dev, dtype=z_tir.dtype)
            tt = torch.full((1,), t, device=dev, dtype=torch.long)
            z_t = M["ddpm"].add_noise(z_tir, noise, tt)
            for k in PAL:
                with torch.no_grad(), fwd_ctx():
                    eps = M["unet"](torch.cat([z_t, z_rgb], 1), tt, encoder_hidden_states=tok[k].to(z_t.dtype)).sample
                eps_dump[f"{tr.stems[i]}_{t}_{k}"] = eps.float().cpu()
                a_t = ac[t].float()
                xh = (z_t.float() - (1 - a_t).sqrt() * eps.float()) / a_t.sqrt()
                with torch.no_grad():
                    img = gray255(vae32.decode(xh / M["sf"]).sample)
                x0.append({"name": tr.stems[i], "t": t, "palette": k, "gt_mean_int": float(gt.mean()),
                           "x0hat_mean_int": float(img.mean()), "x0hat_psnr": psnr(img, gt), "x0hat_pearson": pear(img, gt),
                           "eps_mse": float(((eps.float() - noise.float()) ** 2).mean())})
    R["3_x0hat"] = x0
    if a.tag:   # extra x0-hat run only
        (out / f"sanity_{a.dtype}{a.tag}.json").write_text(json.dumps(R, indent=1), encoding="utf-8"); return
    torch.save(eps_dump, out / f"eps_{a.dtype}.pt")
    if a.dtype == "fp32" and (out / "eps_fp16.pt").exists():
        e16 = torch.load(out / "eps_fp16.pt")
        R["3_eps_fp16_vs_fp32_rel_diff"] = {k: float((e16[k] - v).norm() / v.norm()) for k, v in eps_dump.items() if k in e16}
    if a.dtype == "fp32":   # step 5 is the training path -> fp16 run only
        (out / f"sanity_{a.dtype}.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
        print(json.dumps({k: v for k, v in R.items() if k not in ("3_x0hat", "3_eps_fp16_vs_fp32_rel_diff")}, indent=1))
        return

    # ---- 5. per-t val eps-MSE (replicates core.val_eps_mse: per image g=torch_gen(dev,12345,i,0); encode; t loop)
    val = core.C1Pairs(P5 / "C1/val30_night")
    per = {k: {t: [] for t in TS} for k in PAL}
    for i in range(len(val)):
        rgb, tir = val.full(i)
        for k in PAL:
            g = core.torch_gen(dev, 12345, i, 0)
            z_rgb, z_tir = core.encode(M, rgb, tir, g)
            with torch.no_grad(), torch.autocast("cuda", dtype=torch.float16):
                for t in TS:
                    tt = torch.full((1,), t, device=dev, dtype=torch.long)
                    per[k][t].append(float(core.eps_loss(M, z_rgb, z_tir, tok[k], g, t=tt)))
    R["5_val_eps_by_t"] = {k: {str(t): float(np.mean(v)) for t, v in d.items()} | {"mean": float(np.mean(sum(d.values(), [])))}
                           for k, d in per.items()}
    R["5_paired_by_t"] = {}
    for k in ("2b_s0500", "2b_s2000"):
        R["5_paired_by_t"][f"{k}-NIGHT"] = {str(t): core_boot([x - y for x, y in zip(per[k][t], per["NIGHT"][t])]) for t in TS}
    (out / f"sanity_{a.dtype}.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in R.items() if k != "3_x0hat"}, indent=1))

def core_boot(v, n=2000):
    v = np.asarray(v); m = np.random.default_rng(0).choice(v, (n, len(v))).mean(1)
    return [float(v.mean()), float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))]

if __name__ == "__main__":
    main()
