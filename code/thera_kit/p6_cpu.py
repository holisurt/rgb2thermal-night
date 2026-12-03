#!/usr/bin/env python
"""P6 §8 CPU-only jobs (no GPU; re-evaluates EXISTING outputs, generates nothing):
  1. night152 diag_eval_v2 at 256 and 480 px (PSNR/SSIM/LPIPS/DISTS/KID + v2 columns) for ThermalGen, TherA NIGHT,
     NIGHT + dark init, VLM4b night + dark init, baselines constant (BL_GTmean) / RGB gray (BL_RGBgray) / GT blur sigma 4
     (GT of the C1 crop at native 480 px, gaussian sigma 4 px) -> P6/cpu/night152_{256,480}
  2. per-object metrics with MSRS test Segmentation_labels (car=1, person=2, bike=3), C1 crop box of the manifest, label
     resized nearest to the eval size (256): per object instance (connected component >= 15 px): object contrast
     z = (mean in obj - mean in 15x15 ring) / (std ring + std obj) for pred and GT, hit = z_pred > 0.25 (as hot_frac),
     MAE inside the object, |z_pred - z_gt| -> P6/cpu/objects/{per_object.csv, summary.md}
  3. near-duplicate check night152 RGB vs MSRS-train C1 RGB (train_night + train_day + val30): pHash (64-bit DCT)
     Hamming min, SSIM (gray 256) for the 5 nearest by Hamming -> P6/cpu/neardup/{neardup.csv, summary.md}
Threads limited (--threads, default 4) so the GPU training process is not starved."""
import argparse, os, subprocess, sys
ap = argparse.ArgumentParser(); ap.add_argument("--threads", type=int, default=4); ap.add_argument("--only", default="1,2,3")
A = ap.parse_args()
for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ[k] = str(A.threads)
import csv, json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import cv2
from skimage.metrics import structural_similarity

P4 = Path(r"W:\RGB2Thermal\P4"); P5 = P4 / "P5"; P6 = P4 / "P6"; MS = P4 / "C1" / "msrs"; KIT = P4 / "thera_pid_kit"
OUT = P6 / "cpu"; OUT.mkdir(parents=True, exist_ok=True)
SEG = Path(r"W:\RGB2Thermal\ThermalGen\datasets_raw\MSRS\test\Segmentation_labels")
MODELS = {"ThermalGen": P4 / "runs" / "thermalgen_L2e20_msrsN_s42", "TherA_NIGHT": P4 / "runs" / "thera_matched_msrs_s42",
          "TherA_NIGHT_darkinit": P5 / "runs" / "thera_NIGHT_darkinit_night152_s42",
          "TherA_VLM4b_night_darkinit": P5 / "runs" / "thera_vlm4b_night_darkinit_night152_s42"}
MAN = json.loads((MS / "manifest_night152.json").read_text(encoding="utf-8"))
ITEMS = {Path(it["name"]).stem: it for it in MAN["items"]}
STEMS = sorted(ITEMS)
K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))

def log(m): print(m, flush=True)

def gt_blur():
    d = OUT / "bl_gtblur_s4"; d.mkdir(exist_ok=True)
    for s in STEMS:
        if not (d / f"{s}.png").exists():
            g = np.asarray(Image.open(MS / "ir_all" / f"{s}.png").convert("L"), dtype=np.float32)
            Image.fromarray(np.clip(cv2.GaussianBlur(g, (0, 0), 4.0), 0, 255).round().astype(np.uint8)).save(d / f"{s}.png")
    return d

def job1():
    bl = gt_blur()
    for size, tol in ((256, 2), (480, 4)):
        out = OUT / f"night152_{size}"
        if (out / "summary.json").exists(): log(f"skip {out}"); continue
        a = [sys.executable, str(KIT / "diag_eval_v2.py"), "--gt", str(MS / "ir_all"), "--rgb", str(MS / "rgb_all"),
             "--manifest", str(MS / "manifest_night152.json"), "--size", str(size), "--tol", str(tol), "--device", "cpu", "--out", str(out)]
        for k, v in MODELS.items(): a += ["--pred", f"{k}={v}"]
        a += ["--pred", f"BL_GTblur_s4={bl}"]
        log(f"[1] diag_eval_v2 night152 {size}px"); subprocess.run(a, check=True, cwd=str(P4))

def load_eval(p, size):
    return np.asarray(Image.open(p).convert("L").resize((size, size), Image.BICUBIC), dtype=np.float64)

def objz(p, m):
    ring = (cv2.dilate(m.astype(np.uint8), K) > 0) & ~m
    if ring.sum() < 5: return np.nan
    return (p[m].mean() - p[ring].mean()) / (p[ring].std() + p[m].std() + 1e-6)

def job2(size=256):
    d = OUT / "objects"; d.mkdir(exist_ok=True); rows = []
    names = {1: "car", 2: "person", 3: "bike"}
    for s in STEMS:
        it = ITEMS[s]; lab = Image.open(SEG / f"{s}.png")
        lab = np.asarray(lab.crop(tuple(it["crop_box"])).resize((size, size), Image.NEAREST))
        if lab.ndim == 3: lab = lab[..., 0]
        g = load_eval(MS / "ir_all" / f"{s}.png", size)
        preds = {k: load_eval(v / f"{s}.png", size) for k, v in MODELS.items()}
        for c, cn in names.items():
            cc, n = ndi.label(lab == c)
            for i in range(1, n + 1):
                m = cc == i
                if m.sum() < 15: continue
                zg = objz(g, m)
                for k, p in preds.items():
                    zp = objz(p, m)
                    rows.append({"stem": s, "cls": cn, "obj": i, "area": int(m.sum()), "model": k, "z_gt": zg, "z_pred": zp,
                                 "hit": float(zp > 0.25) if np.isfinite(zp) else np.nan, "mae": float(np.abs(p[m] - g[m]).mean()),
                                 "abs_dz": abs(zp - zg) if np.isfinite(zp) and np.isfinite(zg) else np.nan})
    with open(d / "per_object.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    rng = np.random.default_rng(0)
    def ci(x):
        x = np.asarray([v for v in x if np.isfinite(v)])
        if len(x) == 0: return "-"
        b = [rng.choice(x, len(x)).mean() for _ in range(1000)]
        return f"{x.mean():.3f} [{np.percentile(b, 2.5):.3f}, {np.percentile(b, 97.5):.3f}]"
    L = [f"# Per-object metrics night152 ({size} px, MSRS Segmentation_labels, C1 crop) — objects >= 15 px", "",
         "hit = object locally hotter than its 15x15 ring in the prediction (z > 0.25, hot_frac rule); GT hit rate shown as reference.",
         "CI = bootstrap over objects (objects of one image are not independent -> CI optimistic).", "",
         "| class | n obj | GT hit | model | hit rate | MAE in obj | abs dz |", "|---|---|---|---|---|---|---|"]
    for cn in names.values():
        sub = [r for r in rows if r["cls"] == cn]
        if not sub: continue
        gh = [float(r["z_gt"] > 0.25) for r in sub if r["model"] == "ThermalGen" and np.isfinite(r["z_gt"])]
        for k in MODELS:
            ss = [r for r in sub if r["model"] == k]
            L.append(f"| {cn} | {len(ss)} | {np.mean(gh):.3f} | {k} | {ci([r['hit'] for r in ss])} | {ci([r['mae'] for r in ss])} | {ci([r['abs_dz'] for r in ss])} |")
    (d / "summary.md").write_text("\n".join(L), encoding="utf-8"); log("\n".join(L))

def phash(p):
    g = np.asarray(Image.open(p).convert("L").resize((32, 32), Image.BICUBIC), dtype=np.float32)
    dct = cv2.dct(g)[:8, :8]; return (dct > np.median(dct)).ravel()

def job3():
    d = OUT / "neardup"; d.mkdir(exist_ok=True)
    tr = []
    for sub in ("train_night", "train_day", "val30_night"):
        tr += sorted((P5 / "C1" / sub / "rgb_all").glob("*.png"))
    TH = np.stack([phash(p) for p in tr]); rows = []
    small = lambda p: np.asarray(Image.open(p).convert("L").resize((256, 256), Image.BICUBIC))
    for s in STEMS:
        q = MS / "rgb_all" / f"{s}.png"; h = phash(q); ham = (TH != h).sum(1); order = np.argsort(ham)[:5]
        qs = small(q); best = max(((structural_similarity(qs, small(tr[j]), data_range=255), j) for j in order))
        rows.append({"test": s, "min_hamming": int(ham.min()), "nearest_hamming": tr[order[0]].stem,
                     "best_ssim": float(best[0]), "best_ssim_train": f"{tr[best[1]].parent.parent.name}/{tr[best[1]].stem}"})
    with open(d / "neardup.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    hm = np.array([r["min_hamming"] for r in rows]); ss = np.array([r["best_ssim"] for r in rows])
    top = sorted(rows, key=lambda r: -r["best_ssim"])[:10]
    L = [f"# Near-duplicate check: night152 RGB vs MSRS-train C1 RGB ({len(tr)} images: train_night + train_day + val30)", "",
         f"- pHash min Hamming: median {np.median(hm):.0f}, min {hm.min()}, #<=4: {(hm <= 4).sum()}, #<=8: {(hm <= 8).sum()}",
         f"- best SSIM (gray 256, among 5 nearest by pHash): median {np.median(ss):.3f}, max {ss.max():.3f}, "
         f"#>0.9: {(ss > 0.9).sum()}, #>0.8: {(ss > 0.8).sum()}, #>0.7: {(ss > 0.7).sum()}", "",
         "| test | min Hamming | best SSIM | train match |", "|---|---|---|---|"]
    L += [f"| {r['test']} | {r['min_hamming']} | {r['best_ssim']:.3f} | {r['best_ssim_train']} |" for r in top]
    (d / "summary.md").write_text("\n".join(L), encoding="utf-8"); log("\n".join(L))

if __name__ == "__main__":
    for j in A.only.split(","):
        {"1": job1, "2": job2, "3": job3}[j.strip()]()
    log("p6_cpu done")
