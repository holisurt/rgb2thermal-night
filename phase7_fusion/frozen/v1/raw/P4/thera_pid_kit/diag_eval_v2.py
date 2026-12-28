#!/usr/bin/env python
"""Phase 5 diagnostic evaluator v2 = diag_eval.py (CP3, unchanged columns) + columns from
from_claude/diag_eval_claude_v1_hotfrac.py (functions copied verbatim, definitions unchanged):

  pearson, spearman       vs GT (tone-scale invariant; spearman = ordinal ranks, ties broken by order)
  rgb_likeness            r(pred, RGB) - r(GT, RGB)
  ssim_s                  SSIM structure term on textured GT pixels (gaussian sigma 1.5)
  mef1_stretch            mEF1 after p1-p99 stretch of pred and GT (uses --tol; hotfrac hard-codes 2 = default here)
  hot_frac, hot_z_med     GT hot blobs (>= max(p98.5, mean+3sd), area >= 15 px); share of blobs where pred is locally
                          hotter than a 15x15-ellipse ring (z > 0.25), median z
Extra (P5 palette table, NOT in hotfrac): mean_int = mean(pred) [0..255];
  road_ratio = mean(pred over bottom 28% of rows) / p99(pred)   (GT reference values are stored in summary.set).
Pixel-size constants (blob area, ring, SSIM sigma) are those of the 256-px definition and are NOT rescaled at --size 480.
P2c (2026-10-29), added columns only (all earlier columns unchanged):
  hot_precision           hot blobs of the PRED (same rule as GT blobs, on the pred itself); a blob is real if GT is
                          locally hotter there than the same 15x15 ring (z > 0.25, mirror of hot_frac); share of real
                          blobs per image (NaN on images without pred blobs); hot_precision_pooled = sum real / sum blobs
  false_hot_per_img       number of pred blobs that are not real (0 on images without pred blobs; flat pred = 0)

  python diag_eval_v2.py --gt P5/C1/val30_night/ir_all --rgb P5/C1/val30_night/rgb_all \
      --pred ThermalGen=P5/runs/tg --pred TherA=P5/runs/thera --out P5/results/val30
"""
import argparse, csv, json, sys
from pathlib import Path
import numpy as np
import cv2
import torch
from PIL import Image
from scipy import ndimage as ndi
from scipy.ndimage import gaussian_filter
from skimage.metrics import peak_signal_noise_ratio, structural_similarity

sys.path.insert(0, str(Path(__file__).resolve().parent))
from struct_eval import load_gray, index_dir, mef1, three_way, normalize_pred, boot_ci, TorchMetrics, CANNY_HIGH

BASE_METRICS = ["psnr", "ssim", "lpips", "ms_ssim", "gmsd", "dists", "mef1",
                "c_kept", "c_leak", "c_hall", "c_lost", "pcc", "mean_gap"]
V2_METRICS = ["pearson", "spearman", "mef1_stretch", "hot_frac", "hot_z_med", "rgb_likeness", "ssim_s",
              "mean_int", "road_ratio"]
ORACLE_METRICS = ["ssim_hist", "dists_hist", "mef1_hist"]
PREC_METRICS = ["hot_precision", "false_hot_per_img"]
PAIR_METRICS = ["psnr", "ssim", "lpips", "dists", "mef1", "c_leak", "c_lost", "ssim_hist", "dists_hist", "mef1_hist",
                "pearson", "spearman", "mef1_stretch", "hot_frac", "hot_z_med", "ssim_s"] + PREC_METRICS
LOWER_BETTER = {"lpips", "gmsd", "dists", "c_leak", "c_hall", "c_lost", "dists_hist", "false_hot_per_img"}
ROAD_FRAC = 0.28

def kv(s):
    k, v = s.split("=", 1); return k, v

def pcc(x, y):
    x, y = x.astype(float).ravel(), y.astype(float).ravel()
    sx, sy = x.std(), y.std()
    return float("nan") if sx == 0 or sy == 0 else float(((x - x.mean()) * (y - y.mean())).mean() / (sx * sy))

# ---- copied verbatim from diag_eval_claude_v1_hotfrac.py ----
def pear(a, b):
    a = a.ravel() - a.mean(); b = b.ravel() - b.mean(); return float((a @ b) / (np.sqrt((a @ a) * (b @ b)) + 1e-9))
def spear(a, b): return pear(a.ravel().argsort().argsort().astype(float), b.ravel().argsort().argsort().astype(float))
def ssim_parts(x, y, s=1.5):
    C1, C2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2; C3 = C2 / 2
    mx, my = gaussian_filter(x, s), gaussian_filter(y, s)
    vx = np.maximum(gaussian_filter(x * x, s) - mx * mx, 0); vy = np.maximum(gaussian_filter(y * y, s) - my * my, 0)
    cxy = gaussian_filter(x * y, s) - mx * my; sx, sy = np.sqrt(vx), np.sqrt(vy)
    l = (2 * mx * my + C1) / (mx * mx + my * my + C1); c = (2 * sx * sy + C2) / (vx + vy + C2); st = (cxy + C3) / (sx * sy + C3)
    m = sy > np.percentile(sy, 50)
    if x.std() < 1e-6:  # flat prediction: structure term is undefined (would read as 1.0)
        return float(l.mean()), float(c.mean()), float("nan")
    return float(l.mean()), float(c.mean()), float(st[m].mean())
def stretch(x):
    lo, hi = np.percentile(x, 1), np.percentile(x, 99); return np.clip((x - lo) / max(hi - lo, 1) * 255, 0, 255)
K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
def hot_blobs(g):
    thr = max(np.percentile(g, 98.5), g.mean() + 3 * g.std()); lab, n = ndi.label(g >= thr)
    return [lab == k for k in range(1, n + 1) if (lab == k).sum() >= 15]
def hot_z(p, blobs):
    zs = []
    for m in blobs:
        ring = (cv2.dilate(m.astype(np.uint8), K) > 0) & ~m
        zs.append((p[m].mean() - p[ring].mean()) / (p[ring].std() + p[m].std() + 1e-6))
    return zs
# ---- end copy ----

def road_ratio(x):
    h = x.shape[0]; p99 = float(np.percentile(x, 99))
    return float(x[h - int(round(ROAD_FRAC * h)):].mean() / p99) if p99 > 0 else float("nan")

def v2_cols(p_u8, g_u8, r_u8, blobs, tol):
    """hotfrac columns on float64 copies of the same uint8 images (hotfrac loads float64 from the same PIL resize)."""
    p, g, r = p_u8.astype(np.float64), g_u8.astype(np.float64), r_u8.astype(np.float64)
    flat = p.std() < 1e-6
    _, _, st = ssim_parts(p, g); z = hot_z(p, blobs)
    return {"pearson": float("nan") if flat else pear(p, g), "spearman": float("nan") if flat else spear(p, g),
            "mef1_stretch": mef1(stretch(p).astype(np.uint8), stretch(g).astype(np.uint8), tol),
            "hot_frac": float(np.mean([v > 0.25 for v in z])) if z else float("nan"),
            "hot_z_med": float(np.median(z)) if z else float("nan"), "n_hot": len(z),
            "rgb_likeness": float("nan") if flat else pear(p, r) - pear(g, r), "ssim_s": st,
            "mean_int": float(p.mean()), "road_ratio": road_ratio(p)}

def prec_cols(p_u8, g_u8):
    """P2c: pred hot blobs (hot_blobs on the pred) scored against GT with hot_z (z > 0.25 = real)."""
    p, g = p_u8.astype(np.float64), g_u8.astype(np.float64)
    if p.std() < 1e-6:  # flat prediction: the threshold selects the whole image -> no blobs
        return {"hot_precision": float("nan"), "false_hot_per_img": 0.0, "n_hot_pred": 0, "n_hot_pred_real": 0}
    real = [v > 0.25 for v in hot_z(g, hot_blobs(p))]   # NaN z (empty ring) counts as not real
    return {"hot_precision": float(np.mean(real)) if real else float("nan"),
            "false_hot_per_img": float(len(real) - sum(real)), "n_hot_pred": len(real), "n_hot_pred_real": int(sum(real))}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True); ap.add_argument("--rgb", required=True)
    ap.add_argument("--pred", action="append", default=[], type=kv, help="NAME=DIR (repeatable)")
    ap.add_argument("--baseline-rgb", action="append", default=[], type=kv, help="NAME=DIR extra gray-input baseline")
    ap.add_argument("--no-baselines", action="store_true")
    ap.add_argument("--skip-incomplete", action="store_true",
                    help="drop (and record) a --pred whose dir does not cover the whole set instead of failing")
    ap.add_argument("--manifest", default=None); ap.add_argument("--cond", default=None)
    ap.add_argument("--names-dir", default=None)
    ap.add_argument("--pair", action="append", default=[], help="A:B -> paired delta A-B")
    ap.add_argument("--out", required=True); ap.add_argument("--size", type=int, default=256)
    ap.add_argument("--tol", type=int, default=2)
    ap.add_argument("--no-kid", action="store_true", help="skip KID (fast parameter sweeps)")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)

    G, R = index_dir(a.gt), index_dir(a.rgb)
    stems = set(G) & set(R)
    cond = {}
    if a.manifest:
        items = json.loads(Path(a.manifest).read_text(encoding="utf-8"))["items"]
        cond = {Path(it["name"]).stem: it["cond"] for it in items}
        stems &= {s for s, c in cond.items() if a.cond is None or c == a.cond}
    elif a.cond:
        raise SystemExit("--cond needs --manifest")
    if a.names_dir:
        stems &= set(index_dir(a.names_dir))
    stems = sorted(stems)
    if not stems:
        raise SystemExit("empty image set")
    print(f"[diag2] image set n={len(stems)}  ({stems[0]} .. {stems[-1]})")

    gts = {s: load_gray(G[s], a.size) for s in stems}
    rgbs = {s: load_gray(R[s], a.size) for s in stems}
    gt_mean = int(round(np.mean([g.mean() for g in gts.values()])))
    blobs = {s: hot_blobs(gts[s].astype(np.float64)) for s in stems}

    entries, skipped = {}, {}
    for name, d in a.pred:
        P = index_dir(d) if Path(d).is_dir() else {}
        miss = [s for s in stems if s not in P]
        if miss:
            msg = f"{name}: {len(miss)}/{len(stems)} images missing in {d} (e.g. {miss[:3]})"
            if not a.skip_incomplete:
                raise SystemExit(msg)
            print(f"[diag2] SKIP {msg}"); skipped[name] = msg; continue
        entries[name] = ("model", d, {s: load_gray(P[s], a.size) for s in stems})
    if not a.no_baselines:
        entries["BL_RGBgray"] = ("baseline", a.rgb, rgbs)
        entries["BL_RGBgray_inv"] = ("baseline", a.rgb + " (inverted)", {s: 255 - v for s, v in rgbs.items()})
        entries["BL_GTmean"] = ("baseline_oracle", f"constant {gt_mean}",
                                {s: np.full((a.size, a.size), gt_mean, np.uint8) for s in stems})
    for name, d in a.baseline_rgb:
        P = index_dir(d)
        entries[name] = ("baseline", d, {s: load_gray(P[s], a.size) for s in stems})

    import lpips
    from torchmetrics.image.kid import KernelInceptionDistance
    lp = lpips.LPIPS(net="alex", verbose=False).to(a.device).eval()
    tm = TorchMetrics(a.device)
    to_t = lambda x: torch.from_numpy(x).float().div(127.5).sub(1)[None, None].repeat(1, 3, 1, 1).to(a.device)
    to_u8 = lambda xs: torch.from_numpy(np.stack(xs))[:, None].repeat(1, 3, 1, 1).to(a.device)

    gt_ref = {"mean_int": float(np.mean([g.mean() for g in gts.values()])),
              "road_ratio": float(np.nanmean([road_ratio(g.astype(np.float64)) for g in gts.values()])),
              "n_hot_blobs": int(sum(len(b) for b in blobs.values())),
              "n_images_with_hot_blobs": int(sum(1 for b in blobs.values() if b))}
    rows, summary = [], {"set": {"n": len(stems), "gt": a.gt, "rgb": a.rgb, "manifest": a.manifest,
                                 "cond": a.cond, "names_dir": a.names_dir, "names": stems, "size": a.size,
                                 "tol": a.tol, "canny_high": CANNY_HIGH, "gt_mean": gt_mean, "gt_ref": gt_ref},
                         "notes": ["*_hist = ORACLE diagnostic (pred histogram-matched to GT per image), "
                                   "does NOT replace raw metrics",
                                   "BL_GTmean uses GT statistics (oracle floor)",
                                   "KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0",
                                   "FID not reported (n<=30)",
                                   "v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN "
                                   "(dropped from mean) on images without GT hot blobs",
                                   f"road_ratio = mean(bottom {ROAD_FRAC:.0%} rows)/p99, mean_int = mean(pred) (P5 extra)"],
                         "skipped": skipped, "models": {}}
    per = {}
    for name, (kind, src, imgs) in entries.items():
        per[name] = {}
        for s in stems:
            g, p = gts[s], imgs[s]
            ph = normalize_pred(p, g, "hist")
            with torch.no_grad():
                l = float(lp(to_t(p), to_t(g)))
            r = {"model": name, "kind": kind, "name": s, "cond": cond.get(s, "unknown"),
                 "psnr": peak_signal_noise_ratio(g, p, data_range=255) if not np.array_equal(g, p) else 100.0,
                 "ssim": structural_similarity(p, g, data_range=255), "lpips": l}
            r.update(tm(p, g))
            r["mef1"] = mef1(p, g, a.tol)
            r.update({f"c_{k}": v for k, v in three_way(rgbs[s], g, p, a.tol).items()})
            r["pcc"], r["mean_gap"] = pcc(p, g), float(p.mean()) - float(g.mean())
            r["ssim_hist"] = structural_similarity(ph, g, data_range=255)
            r["dists_hist"] = tm(ph, g)["dists"]
            r["mef1_hist"] = mef1(ph, g, a.tol)
            r.update(v2_cols(p, g, rgbs[s], blobs[s], a.tol))
            r.update(prec_cols(p, g))
            rows.append(r); per[name][s] = r
        km = ks = float("nan")
        if not a.no_kid:
            torch.manual_seed(0)
            kid = KernelInceptionDistance(subset_size=min(50, len(stems)), subsets=50).to(a.device)
            for i in range(0, len(stems), 32):
                ch = stems[i:i + 32]
                kid.update(to_u8([gts[s] for s in ch]), real=True); kid.update(to_u8([imgs[s] for s in ch]), real=False)
            torch.manual_seed(0)
            km, ks = kid.compute()
        summary["models"][name] = {"kind": kind, "source": src, "kid": [float(km), float(ks)],
                                   **{m: boot_ci([per[name][s][m] for s in stems])
                                      for m in BASE_METRICS + V2_METRICS + ORACLE_METRICS + PREC_METRICS}}
        d = summary["models"][name]
        nb = sum(per[name][s]["n_hot_pred"] for s in stems)
        d["hot_precision_pooled"] = sum(per[name][s]["n_hot_pred_real"] for s in stems) / nb if nb else float("nan")
        d["n_hot_pred"] = nb
        print(f"  {name:<18} PSNR {d['psnr'][0]:6.2f} SSIM {d['ssim'][0]:.3f} LPIPS {d['lpips'][0]:.3f} "
              f"DISTS {d['dists'][0]:.3f} mEF1 {d['mef1'][0]:.3f} lost {d['c_lost'][0]:.3f} KID {float(km):.4f} | "
              f"r {d['pearson'][0]:.3f} mEF1s {d['mef1_stretch'][0]:.3f} hot {d['hot_frac'][0]:.3f} "
              f"leak {d['c_leak'][0]:.3f}")

    summary["pairs"] = {}
    for pr in a.pair:
        A, B = pr.split(":")
        if A not in per or B not in per:
            print(f"[diag2] SKIP pair {pr} (model skipped)"); continue
        summary["pairs"][f"{A}-{B}"] = {m: boot_ci([per[A][s][m] - per[B][s][m] for s in stems]) for m in PAIR_METRICS}

    keys = list(rows[0].keys())
    with open(out / "per_image.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    (out / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")

    show = ["psnr", "ssim", "lpips", "ms_ssim", "gmsd", "dists", "mef1", "c_kept", "c_leak", "c_hall", "c_lost",
            "pcc", "mean_gap"]
    fmt = lambda v: f"{v[0]:.3f} [{v[1]:.3f},{v[2]:.3f}]"
    L = [f"# {out.name}  (n={len(stems)}, {a.size}px, tol {a.tol}, mean [95% CI])", "",
         f"GT `{a.gt}` · RGB `{a.rgb}` · manifest `{a.manifest}` cond `{a.cond}` · names-dir `{a.names_dir}`", "",
         f"GT reference: mean_int {gt_ref['mean_int']:.2f} · road_ratio {gt_ref['road_ratio']:.3f} · "
         f"hot blobs {gt_ref['n_hot_blobs']} in {gt_ref['n_images_with_hot_blobs']}/{len(stems)} images", "",
         "| model | kind | KID | " + " | ".join(show) + " |", "|---|---|---|" + "---|" * len(show)]
    for name, d in summary["models"].items():
        L.append(f"| {name} | {d['kind']} | {d['kid'][0]:.4f} | " + " | ".join(fmt(d[m]) for m in show) + " |")
    L += ["", "v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):", "",
          "| model | " + " | ".join(V2_METRICS) + " |", "|---|" + "---|" * len(V2_METRICS)]
    for name, d in summary["models"].items():
        L.append(f"| {name} | " + " | ".join(fmt(d[m]) for m in V2_METRICS) + " |")
    L += ["", "ORACLE hist-normalized (diagnostic only):", "",
          "| model | " + " | ".join(ORACLE_METRICS) + " |", "|---|" + "---|" * len(ORACLE_METRICS)]
    for name, d in summary["models"].items():
        L.append(f"| {name} | " + " | ".join(fmt(d[m]) for m in ORACLE_METRICS) + " |")
    L += ["", "P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):", "",
          "| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |", "|---|---|---|---|---|"]
    for name, d in summary["models"].items():
        L.append(f"| {name} | {fmt(d['hot_precision'])} | {fmt(d['false_hot_per_img'])} | "
                 f"{d['hot_precision_pooled']:.3f} | {d['n_hot_pred']} |")
    if summary["pairs"]:
        L += ["", "Paired delta A-B (per image, bootstrap 95% CI; lower-better metrics: "
              + ", ".join(sorted(LOWER_BETTER & set(PAIR_METRICS))) + "):", "",
              "| pair | " + " | ".join(PAIR_METRICS) + " |", "|---|" + "---|" * len(PAIR_METRICS)]
        for pn, d in summary["pairs"].items():
            L.append(f"| {pn} | " + " | ".join(f"{d[m][0]:+.3f} [{d[m][1]:+.3f},{d[m][2]:+.3f}]" for m in PAIR_METRICS) + " |")
    if skipped:
        L += ["", "SKIPPED (incomplete output): " + " · ".join(skipped.values())]
    L += ["", "Notes: " + " · ".join(summary["notes"])]
    (out / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"[diag2] -> {out}")

if __name__ == "__main__":
    main()
