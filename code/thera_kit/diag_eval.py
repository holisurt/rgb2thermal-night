#!/usr/bin/env python
"""CP3 diagnostic evaluator: several models + trivial baselines on ONE fixed image set, one table.

Same C1 conventions as eval_common.py / struct_eval.py (grayscale, PIL bicubic resize to --size, match by stem);
metric functions are imported from struct_eval.py so numbers are comparable.
Image set = GT stems  [& manifest items (& --cond)]  [& stems of --names-dir]; every --pred must cover the whole
set (else error), so all rows are scored on identical images.

Per image : PSNR, SSIM, LPIPS(alex), MS-SSIM, GMSD, DISTS, mEF1, three-way edges (kept/leak/hall/lost vs --rgb),
            PCC (pixel Pearson), mean_gap = mean(pred)-mean(GT) [0..255],
            ORACLE hist-normalized SSIM / DISTS / mEF1 (pred matched to GT histogram; diagnostic only).
Per set   : KID (subset_size = min(50, n)); FID is NOT reported (n <= 30 -> meaningless).
Baselines : BL_RGBgray (gray of --rgb input), BL_RGBgray_inv (255 - gray), BL_GTmean (constant = mean of all GT
            pixels in the set; uses GT -> oracle floor), plus optional --baseline-rgb NAME=DIR (gray of DIR).
Pairs     : --pair A:B -> per-image paired delta A-B with bootstrap 95% CI.

  python diag_eval.py --gt C1/msrs/ir_all --rgb C1/msrs/rgb_all --manifest C1/msrs/manifest_day30.json --cond day \
      --pred ThermalGen=runs/tg --pred TherA_SUNNY=runs/thera --out results/diag_day30
"""
import argparse, csv, json, sys
from pathlib import Path
import numpy as np
import torch
from PIL import Image
from skimage.metrics import peak_signal_noise_ratio, structural_similarity

sys.path.insert(0, str(Path(__file__).resolve().parent))
from struct_eval import load_gray, index_dir, mef1, three_way, normalize_pred, boot_ci, TorchMetrics, CANNY_HIGH

BASE_METRICS = ["psnr", "ssim", "lpips", "ms_ssim", "gmsd", "dists", "mef1",
                "c_kept", "c_leak", "c_hall", "c_lost", "pcc", "mean_gap"]
ORACLE_METRICS = ["ssim_hist", "dists_hist", "mef1_hist"]
PAIR_METRICS = ["psnr", "ssim", "lpips", "dists", "mef1", "c_leak", "c_lost", "ssim_hist", "dists_hist", "mef1_hist"]
LOWER_BETTER = {"lpips", "gmsd", "dists", "c_leak", "c_hall", "c_lost", "dists_hist"}

def kv(s):
    k, v = s.split("=", 1); return k, v

def pcc(x, y):
    x, y = x.astype(float).ravel(), y.astype(float).ravel()
    sx, sy = x.std(), y.std()
    return float("nan") if sx == 0 or sy == 0 else float(((x - x.mean()) * (y - y.mean())).mean() / (sx * sy))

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
    print(f"[diag] image set n={len(stems)}  ({stems[0]} .. {stems[-1]})")

    gts = {s: load_gray(G[s], a.size) for s in stems}
    rgbs = {s: load_gray(R[s], a.size) for s in stems}
    gt_mean = int(round(np.mean([g.mean() for g in gts.values()])))

    # model name -> (kind, source, {stem: uint8 gray})
    entries, skipped = {}, {}
    for name, d in a.pred:
        P = index_dir(d) if Path(d).is_dir() else {}
        miss = [s for s in stems if s not in P]
        if miss:
            msg = f"{name}: {len(miss)}/{len(stems)} images missing in {d} (e.g. {miss[:3]})"
            if not a.skip_incomplete:
                raise SystemExit(msg)
            print(f"[diag] SKIP {msg}"); skipped[name] = msg; continue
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

    rows, summary = [], {"set": {"n": len(stems), "gt": a.gt, "rgb": a.rgb, "manifest": a.manifest,
                                 "cond": a.cond, "names_dir": a.names_dir, "names": stems, "size": a.size,
                                 "tol": a.tol, "canny_high": CANNY_HIGH, "gt_mean": gt_mean},
                         "notes": ["*_hist = ORACLE diagnostic (pred histogram-matched to GT per image), "
                                   "does NOT replace raw metrics",
                                   "BL_GTmean uses GT statistics (oracle floor)",
                                   "KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0",
                                   "FID not reported (n<=30)"],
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
            rows.append(r); per[name][s] = r
        torch.manual_seed(0)
        kid = KernelInceptionDistance(subset_size=min(50, len(stems)), subsets=50).to(a.device)
        for i in range(0, len(stems), 32):
            ch = stems[i:i + 32]
            kid.update(to_u8([gts[s] for s in ch]), real=True); kid.update(to_u8([imgs[s] for s in ch]), real=False)
        torch.manual_seed(0)
        km, ks = kid.compute()
        summary["models"][name] = {"kind": kind, "source": src, "kid": [float(km), float(ks)],
                                   **{m: boot_ci([per[name][s][m] for s in stems]) for m in BASE_METRICS + ORACLE_METRICS}}
        d = summary["models"][name]
        print(f"  {name:<18} PSNR {d['psnr'][0]:6.2f} SSIM {d['ssim'][0]:.3f} LPIPS {d['lpips'][0]:.3f} "
              f"DISTS {d['dists'][0]:.3f} mEF1 {d['mef1'][0]:.3f} lost {d['c_lost'][0]:.3f} KID {km:.4f} | "
              f"hist SSIM {d['ssim_hist'][0]:.3f} DISTS {d['dists_hist'][0]:.3f}")

    summary["pairs"] = {}
    for pr in a.pair:
        A, B = pr.split(":")
        if A not in per or B not in per:
            print(f"[diag] SKIP pair {pr} (model skipped)"); continue
        summary["pairs"][f"{A}-{B}"] = {m: boot_ci([per[A][s][m] - per[B][s][m] for s in stems]) for m in PAIR_METRICS}

    keys = list(rows[0].keys())
    with open(out / "per_image.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    (out / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")

    show = ["psnr", "ssim", "lpips", "ms_ssim", "gmsd", "dists", "mef1", "c_kept", "c_leak", "c_hall", "c_lost",
            "pcc", "mean_gap"]
    L = [f"# {out.name}  (n={len(stems)}, {a.size}px, mean [95% CI])", "",
         f"GT `{a.gt}` · RGB `{a.rgb}` · manifest `{a.manifest}` cond `{a.cond}` · names-dir `{a.names_dir}`", "",
         "| model | kind | KID | " + " | ".join(show) + " |", "|---|---|---|" + "---|" * len(show)]
    for name, d in summary["models"].items():
        L.append(f"| {name} | {d['kind']} | {d['kid'][0]:.4f} | " +
                 " | ".join(f"{d[m][0]:.3f} [{d[m][1]:.3f},{d[m][2]:.3f}]" for m in show) + " |")
    L += ["", "ORACLE hist-normalized (diagnostic only):", "",
          "| model | " + " | ".join(ORACLE_METRICS) + " |", "|---|" + "---|" * len(ORACLE_METRICS)]
    for name, d in summary["models"].items():
        L.append(f"| {name} | " + " | ".join(f"{d[m][0]:.3f} [{d[m][1]:.3f},{d[m][2]:.3f}]" for m in ORACLE_METRICS) + " |")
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
    print(f"[diag] -> {out}")

if __name__ == "__main__":
    main()
