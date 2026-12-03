#!/usr/bin/env python
"""CP-A gate A, extra: terminal-SNR "signal leakage" check (Lin et al. 2024). At the first DDIM step (t=991) compare
x0-hat when z_t is built from the GT latent (training situation) vs pure noise (inference situation), fp32 like inference.
Also reports sqrt(alpha_bar) at 991/999 and the per-channel spatial mean of GT vs noise latents.
  python core_leak_check.py --out P5/core_sanity
"""
import argparse, json
from pathlib import Path
import numpy as np
import torch
from diffusers import AutoencoderKL

import thera_train_core as core
from core_sanity import gray255, psnr, pear, P5, PAL

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--t", type=int, default=991)
    a = ap.parse_args(); out = Path(a.out)
    M = core.load_thera("cuda", train_dtype=torch.float32); dev = M["device"]
    vae32 = M["vae"]; ac = M["ddpm"].alphas_cumprod
    with torch.no_grad(), torch.autocast("cuda", dtype=torch.bfloat16):
        tok = {k: core.tokens_from_palette(M, core.load_palette(p).to(dev).to(torch.bfloat16)).float() for k, p in PAL.items()}
    tr = core.C1Pairs(P5 / "C1/train_night"); idx = [0, 172, 344, 516]
    t = a.t; tt = torch.full((1,), t, device=dev, dtype=torch.long); at = ac[t].float().to(dev)
    rows = []
    for i in idx:
        rgb, tir = tr.full(i); g = core.torch_gen(dev, 21, i, 0)
        z_rgb, z_tir = core.encode(M, rgb, tir, g)
        noise = torch.randn(z_tir.shape, generator=g, device=dev)
        gt = gray255(tir)
        for src, z_t in (("GT_noised", M["ddpm"].add_noise(z_tir, noise, tt)), ("pure_noise", noise)):
            for k in PAL:
                with torch.no_grad():
                    eps = M["unet"](torch.cat([z_t, z_rgb], 1), tt, encoder_hidden_states=tok[k]).sample
                    xh = (z_t - (1 - at).sqrt() * eps) / at.sqrt()
                    img = gray255(vae32.decode(xh / M["sf"]).sample)
                rows.append({"name": tr.stems[i], "z_t": src, "palette": k, "gt_mean_int": float(gt.mean()),
                             "x0hat_mean_int": float(img.mean()), "x0hat_psnr": psnr(img, gt), "x0hat_pearson": pear(img, gt)})
        rows.append({"name": tr.stems[i], "gt_latent_channel_means": [float(v) for v in z_tir.mean((0, 2, 3))],
                     "signal_in_z_t_channel_means": [float(v) for v in (at.sqrt() * z_tir).mean((0, 2, 3))]})
    R = {"t": t, "sqrt_alpha_bar": {str(k): float(ac[k].sqrt()) for k in (900, 991, 999)}, "rows": rows}
    agg = {}
    for r in rows:
        if "z_t" in r:
            agg.setdefault(f"{r['z_t']}|{r['palette']}", []).append(r)
    R["summary"] = {k: {m: float(np.mean([r[m] for r in v])) for m in ("gt_mean_int", "x0hat_mean_int", "x0hat_psnr", "x0hat_pearson")}
                    for k, v in agg.items()}
    (out / f"leak_check_t{t}.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
    print(json.dumps({"sqrt_alpha_bar": R["sqrt_alpha_bar"], "summary": R["summary"]}, indent=1))

if __name__ == "__main__":
    main()
