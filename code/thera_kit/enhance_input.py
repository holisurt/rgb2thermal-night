#!/usr/bin/env python
"""Diagnostic input enhancement for night RGB (CP3 step 3).

Per image: CLAHE (clipLimit 2.0, tileGridSize 8x8) on the L channel of LAB (OpenCV 8-bit LAB),
then auto-gamma on that L channel so mean(L)/255 = --target (default 0.40).
Gamma is found by bisection on the quantized result (uint8 LUT), so the target is hit on the saved image
up to 8-bit rounding. a/b channels are untouched. Output: PNG with the input stem.

  python enhance_input.py --in C1/msrs/rgb_night30 --out C1/msrs/rgb_night30_enh --log results/diag_night30_enh/enhance_input_log.csv
"""
import argparse, csv
from pathlib import Path
import cv2
import numpy as np

EXTS = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")

def gamma_lut(g):
    return np.clip(np.rint(255.0 * (np.arange(256) / 255.0) ** g), 0, 255).astype(np.uint8)

def auto_gamma(L, target, iters=60):
    """mean(lut_g[L]) is non-increasing in g -> bisection on log(g) in [1/20, 20]."""
    lo, hi = np.log(0.05), np.log(20.0)
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        if gamma_lut(np.exp(mid))[L].mean() / 255.0 > target: lo = mid
        else: hi = mid
    g = float(np.exp(0.5 * (lo + hi)))
    return g, gamma_lut(g)[L]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--clip", type=float, default=2.0); ap.add_argument("--tile", type=int, default=8)
    ap.add_argument("--target", type=float, default=0.40); ap.add_argument("--log", default=None)
    a = ap.parse_args()
    inp, out = Path(a.inp), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    clahe = cv2.createCLAHE(clipLimit=a.clip, tileGridSize=(a.tile, a.tile))
    rows = []
    for p in sorted(q for q in inp.iterdir() if q.suffix.lower() in EXTS):
        bgr = cv2.imread(str(p), cv2.IMREAD_COLOR)
        L, A, B = cv2.split(cv2.cvtColor(bgr, cv2.COLOR_BGR2LAB))
        Lc = clahe.apply(L)
        g, Lg = auto_gamma(Lc, a.target)
        res = cv2.cvtColor(cv2.merge([Lg, A, B]), cv2.COLOR_LAB2BGR)
        cv2.imwrite(str(out / f"{p.stem}.png"), res)
        rows.append({"name": f"{p.stem}.png", "mean_L_in": L.mean() / 255, "mean_L_clahe": Lc.mean() / 255,
                     "gamma": g, "mean_L_out": Lg.mean() / 255,
                     "mean_gray_in": cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY).mean() / 255,
                     "mean_gray_out": cv2.cvtColor(res, cv2.COLOR_BGR2GRAY).mean() / 255})
    if a.log:
        Path(a.log).parent.mkdir(parents=True, exist_ok=True)
        with open(a.log, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    m = {k: float(np.mean([r[k] for r in rows])) for k in rows[0] if k != "name"}
    print(f"enhanced {len(rows)} -> {out} | " + " ".join(f"{k}={v:.3f}" for k, v in m.items()))

if __name__ == "__main__":
    main()
