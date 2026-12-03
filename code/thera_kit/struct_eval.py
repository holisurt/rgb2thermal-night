#!/usr/bin/env python
"""Structure-stability evaluator (tầng A + C + D) for RGB->TIR translation.

A  Structural fidelity vs real thermal GT : SSIM, MS-SSIM*, GMSD*, DISTS* (*needs torch+piq),
   multi-threshold edge F1 with tolerance (mEF1, APCE-style; NOT the exact APCE formula).
C  Three-way edge decomposition (RGB edges, GT edges, generated edges):
     kept  = gen edges near GT edges                 (share of gen edges)
     leak  = gen edges near RGB edges but not GT     (visible-light texture leakage)
     hall  = gen edges near neither                  (hallucination)
     lost  = GT edges not reproduced by gen          (share of GT edges)
   kept+leak+hall = 1. Also reported per RGB-luminance stratum (dark/dim/lit) for night analysis.
D  Seed stability (optional, --seed-dirs A B C): per-pixel std across seeds, pairwise SSIM, pairwise edge F1.

All images: grayscale, resized to --size (default 256) with one shared PIL bicubic call.
Matching by filename stem. Outputs per-image CSV + summary JSON/markdown with bootstrap 95% CI.

Example:
  python struct_eval.py --rgb C1/msrs/rgb_all --gt C1/msrs/ir_all --pred runs/thera_msrs_night \
      --manifest C1/msrs/manifest_c1.json --tag TherA_NIGHT --out results/struct
  python struct_eval.py --rgb C1/msrs/rgb_all --gt C1/msrs/ir_all --seed-dirs s42 s123 s456 \
      --tag TherA_seeds --out results/struct
"""
import argparse, csv, json, itertools
from pathlib import Path
import numpy as np
import cv2
from PIL import Image
from skimage.metrics import structural_similarity

EXTS = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")
CANNY_HIGH = list(range(40, 241, 25))   # 9 thresholds, low = high/2

def load_gray(p, size):
    return np.asarray(Image.open(p).convert("L").resize((size, size), Image.BICUBIC), dtype=np.uint8)

def index_dir(d):
    return {p.stem: p for p in Path(d).iterdir() if p.suffix.lower() in EXTS} if d else {}

def canny(img, hi):
    return cv2.Canny(cv2.GaussianBlur(img, (3, 3), 0), hi // 2, hi) > 0

def auto_canny(img, sigma=0.33):
    v = float(np.median(cv2.GaussianBlur(img, (3, 3), 0)))
    lo, hi = int(max(0, (1 - sigma) * v)), int(min(255, (1 + sigma) * v))
    hi = max(hi, lo + 10)
    return cv2.Canny(cv2.GaussianBlur(img, (3, 3), 0), lo, hi) > 0

def dil(e, r):
    if r <= 0: return e
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    return cv2.dilate(e.astype(np.uint8), k) > 0

def edge_f1(e_pred, e_ref, r):
    npd, nrf = e_pred.sum(), e_ref.sum()
    if npd == 0 and nrf == 0: return 1.0
    if npd == 0 or nrf == 0: return 0.0
    p = (e_pred & dil(e_ref, r)).sum() / npd
    rc = (e_ref & dil(e_pred, r)).sum() / nrf
    return 0.0 if p + rc == 0 else float(2 * p * rc / (p + rc))

def mef1(pred, ref, r):
    return float(np.mean([edge_f1(canny(pred, h), canny(ref, h), r) for h in CANNY_HIGH]))

def three_way(rgb, gt, gen, r, mask=None):
    e_rgb, e_gt, e_gen = auto_canny(rgb), auto_canny(gt), auto_canny(gen)
    if mask is not None:
        e_gt, e_gen = e_gt & mask, e_gen & mask
    D_gt, D_rgb, D_gen = dil(e_gt, r), dil(e_rgb, r), dil(e_gen, r)
    n_gen, n_gt = int(e_gen.sum()), int(e_gt.sum())
    kept = e_gen & D_gt
    leak = e_gen & D_rgb & ~D_gt
    hall = e_gen & ~D_gt & ~D_rgb
    lost = e_gt & ~D_gen
    nan = float("nan")
    return {"kept": kept.sum() / n_gen if n_gen else nan, "leak": leak.sum() / n_gen if n_gen else nan,
            "hall": hall.sum() / n_gen if n_gen else nan, "lost": lost.sum() / n_gt if n_gt else nan,
            "n_gen_edges": n_gen, "n_gt_edges": n_gt}

class TorchMetrics:
    def __init__(self, device):
        import torch, piq
        self.torch, self.piq, self.dev = torch, piq, device
        self.dists = piq.DISTS().to(device).eval()
    def __call__(self, pred, gt):
        t = self.torch
        a = t.from_numpy(pred).float().div(255)[None, None].repeat(1, 3, 1, 1).to(self.dev)
        b = t.from_numpy(gt).float().div(255)[None, None].repeat(1, 3, 1, 1).to(self.dev)
        with t.no_grad():
            return {"ms_ssim": float(self.piq.multi_scale_ssim(a, b, data_range=1.0)),
                    "gmsd": float(self.piq.gmsd(a, b, data_range=1.0)),
                    "dists": float(self.dists(a, b))}

def boot_ci(x, n=2000, seed=0):
    x = np.asarray([v for v in x if v == v], dtype=float)
    if len(x) == 0: return (float("nan"),) * 3
    rng = np.random.default_rng(seed)
    m = rng.choice(x, (n, len(x)), replace=True).mean(1)
    return float(x.mean()), float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))

def normalize_pred(pred, gt, mode):
    """ORACLE diagnostic (uses GT): remove per-image tone/AGC mismatch before scoring structure.
    affine = least-squares a*pred+b fitted to gt; hist = skimage match_histograms(pred, gt)."""
    if mode == "none": return pred
    if mode == "affine":
        x = pred.astype(np.float64).ravel()
        A = np.stack([x, np.ones_like(x)], 1)
        (a, b), *_ = np.linalg.lstsq(A, gt.astype(np.float64).ravel(), rcond=None)
        out = a * pred.astype(np.float64) + b
    elif mode == "hist":
        from skimage.exposure import match_histograms
        out = match_histograms(pred, gt)
    else:
        raise ValueError(mode)
    return np.clip(np.rint(out), 0, 255).astype(np.uint8)

def strata_masks(rgb_gray, t_dark, t_lit):
    return {"dark": rgb_gray < t_dark, "dim": (rgb_gray >= t_dark) & (rgb_gray < t_lit), "lit": rgb_gray >= t_lit}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rgb", required=True); ap.add_argument("--gt", default=None)
    ap.add_argument("--pred", default=None); ap.add_argument("--seed-dirs", nargs="*", default=None)
    ap.add_argument("--manifest", default=None); ap.add_argument("--tag", required=True)
    ap.add_argument("--out", default="results/struct"); ap.add_argument("--size", type=int, default=256)
    ap.add_argument("--tol", type=int, default=2, help="edge tolerance radius in px at --size")
    ap.add_argument("--t-dark", type=int, default=25); ap.add_argument("--t-lit", type=int, default=80)
    ap.add_argument("--no-torch", action="store_true"); ap.add_argument("--device", default="cuda")
    ap.add_argument("--norm", choices=["none", "affine", "hist"], default="none",
                    help="per-image ORACLE tone normalization of pred vs GT before metrics (diagnostic only); "
                         "appends _affine/_hist to --tag")
    a = ap.parse_args()
    if a.norm != "none" and not a.tag.endswith(f"_{a.norm}"):
        a.tag = f"{a.tag}_{a.norm}"
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    cond = {}
    if a.manifest:
        for it in json.loads(Path(a.manifest).read_text(encoding="utf-8"))["items"]:
            cond[Path(it["name"]).stem] = it["cond"]
    R, G = index_dir(a.rgb), index_dir(a.gt)
    summary = {"tag": a.tag, "size": a.size, "tol": a.tol, "canny_high": CANNY_HIGH,
               "strata_thresholds": [a.t_dark, a.t_lit], "norm": a.norm}
    if a.norm != "none":
        summary["norm_note"] = ("ORACLE diagnostic: pred tone-normalized per image using GT; "
                                "separates tone/AGC error from structural error, does NOT replace raw metrics")

    if a.pred:
        P = index_dir(a.pred)
        stems = sorted(set(P) & set(R) & set(G))
        print(f"[{a.tag}] matched {len(stems)} images (pred={len(P)}, rgb={len(R)}, gt={len(G)})")
        tm = None
        if not a.no_torch:
            try:
                import torch
                dev = a.device if (a.device != "cuda" or torch.cuda.is_available()) else "cpu"
                tm = TorchMetrics(dev)
            except Exception as e:
                print(f"[warn] torch/piq metrics disabled: {e}")
        rows = []
        for s in stems:
            rgb, gt, gen = (load_gray(R[s], a.size), load_gray(G[s], a.size), load_gray(P[s], a.size))
            gen = normalize_pred(gen, gt, a.norm)
            row = {"name": s, "cond": cond.get(s, "unknown"),
                   "ssim": structural_similarity(gen, gt, data_range=255),
                   "mef1": mef1(gen, gt, a.tol)}
            if tm: row.update(tm(gen, gt))
            row.update({f"c_{k}": v for k, v in three_way(rgb, gt, gen, a.tol).items()})
            for zname, m in strata_masks(rgb, a.t_dark, a.t_lit).items():
                tw = three_way(rgb, gt, gen, a.tol, mask=m)
                row[f"{zname}_leak"], row[f"{zname}_lost"] = tw["leak"], tw["lost"]
                row[f"{zname}_frac"] = float(m.mean())
            rows.append(row)
        keys = list(rows[0].keys()) if rows else []
        with open(out / f"{a.tag}_per_image.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
        metrics = [k for k in keys if k not in ("name", "cond") and not k.startswith("c_n_")]
        groups = {"all": rows}
        for c in ("night", "day"):
            g = [r for r in rows if r["cond"] == c]
            if g: groups[c] = g
        summary["fidelity_and_edges"] = {
            g: {"n": len(rs), **{m: boot_ci([r[m] for r in rs]) for m in metrics}} for g, rs in groups.items()}

    if a.seed_dirs and len(a.seed_dirs) >= 2:
        Ds = [index_dir(d) for d in a.seed_dirs]
        stems = sorted(set.intersection(*[set(d) for d in Ds]))
        print(f"[{a.tag}] seed stability on {len(stems)} images x {len(Ds)} seeds")
        stds, pss, pef = [], [], []
        for s in stems:
            imgs = [load_gray(d[s], a.size) for d in Ds]
            stds.append(float(np.std(np.stack(imgs).astype(float) / 255, axis=0).mean()))
            pairs = list(itertools.combinations(imgs, 2))
            pss.append(float(np.mean([structural_similarity(x, y, data_range=255) for x, y in pairs])))
            pef.append(float(np.mean([mef1(x, y, a.tol) for x, y in pairs])))
        summary["seed_stability"] = {"n_images": len(stems), "n_seeds": len(Ds),
                                     "pixel_std": boot_ci(stds), "pairwise_ssim": boot_ci(pss),
                                     "pairwise_mef1": boot_ci(pef)}
    (out / f"{a.tag}_summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    lines = [f"## {a.tag}  (mean [95% CI])"]
    for g, d in summary.get("fidelity_and_edges", {}).items():
        lines.append(f"\n**{g}** (n={d['n']})\n\n| metric | mean | CI95 |\n|---|---|---|")
        for m, v in d.items():
            if m == "n": continue
            lines.append(f"| {m} | {v[0]:.4f} | [{v[1]:.4f}, {v[2]:.4f}] |")
    if "seed_stability" in summary:
        ss = summary["seed_stability"]
        lines.append(f"\n**seed stability** ({ss['n_images']} imgs x {ss['n_seeds']} seeds)\n\n| metric | mean | CI95 |\n|---|---|---|")
        for m in ("pixel_std", "pairwise_ssim", "pairwise_mef1"):
            v = ss[m]; lines.append(f"| {m} | {v[0]:.4f} | [{v[1]:.4f}, {v[2]:.4f}] |")
    (out / f"{a.tag}_summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
