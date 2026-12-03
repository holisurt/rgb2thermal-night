#!/usr/bin/env python
"""Collect results/common + results/struct summaries into one markdown table (results/CP2_summary.md)."""
import json, sys
from pathlib import Path

RES = Path(sys.argv[1] if len(sys.argv) > 1 else r"W:\RGB2Thermal\P4\results")
MODELS = ["TherA_NIGHT_MSRSnight", "ThermalGen_L2e20_MSRSnight", "PID_flirCM_MSRSnight"]
SM = ["ssim", "ms_ssim", "gmsd", "dists", "mef1", "c_kept", "c_leak", "c_hall", "c_lost",
      "dark_leak", "dim_leak", "lit_leak"]
L = ["# CP2 summary — MSRS night (n=182), C1 protocol, 256x256", ""]

L += ["## Common metrics (eval_common.py, KID seeded)", "",
      "| model | PSNR | SSIM | LPIPS | FID | KID mean | KID std |", "|---|---|---|---|---|---|---|"]
for m in MODELS:
    p = RES / "common" / f"{m}_summary.json"
    if p.exists():
        d = json.loads(p.read_text(encoding="utf-8"))["night"]
        L.append(f"| {m} | {d['psnr']:.3f} | {d['ssim']:.4f} | {d['lpips']:.4f} | {d['fid']:.2f} | "
                 f"{d['kid_mean']:.4f} | {d['kid_std']:.4f} |")

L += ["", "## Structure metrics (struct_eval.py), mean [95% CI]",
      "`_affine` / `_hist` = ORACLE diagnostic: pred tone-normalized per image using GT "
      "(tách lỗi tông/AGC khỏi lỗi cấu trúc); KHÔNG thay thế metric gốc.", ""]
L += ["| model | norm | " + " | ".join(SM) + " |", "|---|---|" + "---|" * len(SM)]
for m in MODELS:
    for n in ("none", "affine", "hist"):
        tag = m if n == "none" else f"{m}_{n}"
        p = RES / "struct" / f"{tag}_summary.json"
        if not p.exists(): continue
        d = json.loads(p.read_text(encoding="utf-8"))["fidelity_and_edges"]["night"]
        L.append(f"| {m} | {n} | " + " | ".join(f"{d[k][0]:.3f} [{d[k][1]:.3f},{d[k][2]:.3f}]" for k in SM) + " |")

L += ["", "## Seed stability on night30 (struct_eval --seed-dirs)", "",
      "| tag | n_images | n_seeds | pixel_std ↓ | pairwise_ssim ↑ | pairwise_mef1 ↑ |", "|---|---|---|---|---|---|"]
for t in ("Seeds_TherA", "Seeds_ThermalGen", "Seeds_PID"):
    p = RES / "struct" / f"{t}_summary.json"
    if not p.exists():
        L.append(f"| {t} | missing | | | | |"); continue
    s = json.loads(p.read_text(encoding="utf-8"))["seed_stability"]
    L.append(f"| {t} | {s['n_images']} | {s['n_seeds']} | " + " | ".join(
        f"{s[k][0]:.4f} [{s[k][1]:.4f},{s[k][2]:.4f}]" for k in ("pixel_std", "pairwise_ssim", "pairwise_mef1")) + " |")

(RES / "CP2_summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
