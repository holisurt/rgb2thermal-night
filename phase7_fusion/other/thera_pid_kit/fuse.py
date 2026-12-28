#!/usr/bin/env python
"""Phase 5 fusion: keep ThermalGen tone / heat distribution, borrow 480-px edges + detail from a guide (TherA or RGB).

ThermalGen (256) is always upsampled PIL-bicubic to --size (480) first. All maths in float [0,1]; output PNG L, same stem.
Methods:
  F0 tg_bicubic       TG upsampled, no fusion (baseline 1)
  F1 tg_guided_rgb    guided filter (He et al. 2010), input p = TG, guide I = gray(RGB)   (baseline 2; pass --guide RGB dir)
  F2 tg_guided_thera  guided filter, p = TG, I = gray(TherA). Local linear q = a*I + b; a = cov(I,p)/(var(I)+eps) may be
                      < 0, so regions where TherA has the opposite polarity still map onto TG tone.
  F1/F2: TG and guide are each normalized by their own per-image p1-p99 before filtering, q is mapped back to TG scale.
  F3 laplacian        Laplacian pyramid with --levels Gaussian levels (default 4: 480/240/120/60 -> 3 detail bands +
                      residual). Residual (low freq) from TG; each detail band = (1-w)*band_TG + w*band_TherA', where
                      TherA' = TherA normalized to TG's per-image mean/std.
  F4 gated            as F3, but the TherA band is used only where |grad(GaussBlur(TG, --gate-sigma))| > tau, tau = --tau-pct
                      percentile of that magnitude in the image (edges TG also sees); mask is area-downsampled per band.
Parameter grid (PF step 3): --r {2,4,8} --eps {1e-4,1e-3,1e-2} (F1/F2); --w {0.5,1.0} (F3/F4); --tau-pct {70,80,90} (F4).

  python fuse.py --tg runs/thermalgen_L2e20_msrsN_s42 --guide runs/thera_matched_msrs_s42 --method F2 --r 4 --eps 1e-3 --out P5/fusion/F2
"""
import argparse, json, time
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

EXTS = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")
METHODS = {"F0": "tg_bicubic", "F1": "tg_guided_rgb", "F2": "tg_guided_thera", "F3": "laplacian", "F4": "gated"}
ALIASES = {**{v: k for k, v in METHODS.items()}, **{k: k for k in METHODS}}

def index_dir(d):
    return {p.stem: p for p in Path(d).iterdir() if p.suffix.lower() in EXTS}

def load_gray(p, size):
    im = Image.open(p).convert("L")
    if im.size != (size, size):
        im = im.resize((size, size), Image.BICUBIC)
    return np.asarray(im, dtype=np.float64) / 255.0

def box(x, r):
    return cv2.boxFilter(x, cv2.CV_64F, (2 * r + 1, 2 * r + 1), normalize=True, borderType=cv2.BORDER_REFLECT)

def guided_filter(I, p, r, eps):
    """He et al. guided filter (gray guide). Returns q = mean(a)*I + mean(b)."""
    mI, mp = box(I, r), box(p, r)
    cov = box(I * p, r) - mI * mp
    var = box(I * I, r) - mI * mI
    a = cov / (var + eps)
    b = mp - a * mI
    return box(a, r) * I + box(b, r)

def p1p99(x):
    lo, hi = np.percentile(x, 1), np.percentile(x, 99)
    return lo, max(hi - lo, 1e-6)

def guided_filter_norm(I, p, r, eps):
    """Decision 2026-10-28: p (TG) and I (guide) each scaled by their own per-image p1-p99 (no clipping), filtered,
    then q mapped back to TG's scale -> r/eps mean the same thing on dark and bright images."""
    lp, sp = p1p99(p); li, si = p1p99(I)
    return guided_filter((I - li) / si, (p - lp) / sp, r, eps) * sp + lp

def gauss_pyr(x, n):
    g = [x]
    for _ in range(n - 1):
        g.append(cv2.pyrDown(g[-1]))
    return g

def lap_pyr(x, n):
    g = gauss_pyr(x, n)
    bands = [g[k] - cv2.pyrUp(g[k + 1], dstsize=g[k].shape[::-1]) for k in range(n - 1)]
    return bands, g[-1]

def collapse(bands, resid):
    x = resid
    for b in reversed(bands):
        x = cv2.pyrUp(x, dstsize=b.shape[::-1]) + b
    return x

def match_stats(src, ref):
    s = src.std()
    return (src - src.mean()) / s * ref.std() + ref.mean() if s > 1e-8 else np.full_like(src, ref.mean())

def grad_mag(x, sigma):
    xb = cv2.GaussianBlur(x, (0, 0), sigma, borderType=cv2.BORDER_REFLECT)
    gx = cv2.Sobel(xb, cv2.CV_64F, 1, 0, ksize=3, borderType=cv2.BORDER_REFLECT)
    gy = cv2.Sobel(xb, cv2.CV_64F, 0, 1, ksize=3, borderType=cv2.BORDER_REFLECT)
    return np.sqrt(gx * gx + gy * gy)

def fuse(tg, guide, m, a):
    if m == "F0":
        return tg, {}
    if m in ("F1", "F2"):
        return guided_filter_norm(guide, tg, a.r, a.eps), {}
    th = match_stats(guide, tg)
    bt, rt = lap_pyr(tg, a.levels)
    bh, _ = lap_pyr(th, a.levels)
    if m == "F3":
        return collapse([(1 - a.w) * x + a.w * y for x, y in zip(bt, bh)], rt), {}
    gm = grad_mag(tg, a.gate_sigma)
    tau = float(np.percentile(gm, a.tau_pct))
    mask = (gm > tau).astype(np.float64)
    out = []
    for x, y in zip(bt, bh):
        mk = mask if mask.shape == x.shape else cv2.resize(mask, x.shape[::-1], interpolation=cv2.INTER_AREA)
        out.append(x + mk * a.w * (y - x))
    return collapse(out, rt), {"tau": tau, "gate_frac": float(mask.mean())}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tg", required=True, help="ThermalGen output dir (256 px)")
    ap.add_argument("--guide", default=None, help="TherA (F2-F4) or RGB (F1) dir, 480 px; not needed for F0")
    ap.add_argument("--method", required=True, help="F0..F4 or tg_bicubic|tg_guided_rgb|tg_guided_thera|laplacian|gated")
    ap.add_argument("--out", required=True)
    ap.add_argument("--size", type=int, default=480)
    ap.add_argument("--r", type=int, default=4); ap.add_argument("--eps", type=float, default=1e-3)
    ap.add_argument("--w", type=float, default=1.0); ap.add_argument("--levels", type=int, default=4)
    ap.add_argument("--tau-pct", type=float, default=80.0); ap.add_argument("--gate-sigma", type=float, default=2.0)
    ap.add_argument("--names-dir", default=None, help="only stems present in this dir")
    ap.add_argument("--skip-existing", action="store_true")
    a = ap.parse_args()
    m = ALIASES.get(a.method)
    if m is None:
        raise SystemExit(f"unknown method {a.method}")
    if m != "F0" and not a.guide:
        raise SystemExit(f"{m} needs --guide")
    T = index_dir(a.tg); Gd = index_dir(a.guide) if a.guide else {}
    stems = sorted(set(T) & set(Gd)) if m != "F0" else sorted(T)
    if a.names_dir:
        stems = [s for s in stems if s in index_dir(a.names_dir)]
    if not stems:
        raise SystemExit("no matching stems")
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    params = {"method": m, "method_name": METHODS[m], "tg": a.tg, "guide": a.guide, "size": a.size,
              "tg_upsample": "PIL bicubic 256->size"}
    if m in ("F1", "F2"): params.update(r=a.r, eps=a.eps, gf_norm="TG and guide each p1-p99 per image; q mapped back to TG scale")
    if m in ("F3", "F4"): params.update(w=a.w, levels=a.levels, guide_norm="per-image mean/std to TG")
    if m == "F4": params.update(tau_pct=a.tau_pct, gate_sigma=a.gate_sigma)
    (out / "_params.json").write_text(json.dumps(params, indent=1), encoding="utf-8")
    t0, n, info = time.perf_counter(), 0, []
    for s in stems:
        dst = out / f"{s}.png"
        if a.skip_existing and dst.exists():
            continue
        tg = load_gray(T[s], a.size)
        guide = load_gray(Gd[s], a.size) if m != "F0" else None
        q, extra = fuse(tg, guide, m, a)
        clip_frac = float(((q < 0) | (q > 1)).mean())
        Image.fromarray(np.clip(np.rint(q * 255), 0, 255).astype(np.uint8), "L").save(dst)
        info.append({"name": s, "clip_frac": clip_frac, **extra}); n += 1
    if info:
        with open(out / "_fuse_log.jsonl", "a", encoding="utf-8") as f:
            for r in info:
                f.write(json.dumps(r) + "\n")
    print(f"[fuse] {m} ({METHODS[m]}) wrote {n}/{len(stems)} -> {out}  ({time.perf_counter() - t0:.1f}s)")

if __name__ == "__main__":
    main()
