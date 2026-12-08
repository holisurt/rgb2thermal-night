#!/usr/bin/env python
"""P6 S2 C2: per-object metric v2 on night152 (CPU). Same objects / z definition as p6_cpu.py job 2 (MSRS Segmentation_labels,
C1 crop, 256 px, objects >= 15 px, z = (mean_obj - mean_ring15) / (std_ring + std_obj)); new: the GT hot state
(z_GT > 0.25) vs the predicted hot state (z_pred > 0.25) -> TP / FP / FN / TN per instance; accuracy, precision, recall, F1
per class, on night152 and night152-clean (D5, n = 98). CI = cluster bootstrap over IMAGES (1000x; objects of one image
resampled together). The old table (hit rate, p6_cpu job 2) is kept in P6/cpu/objects for comparison.
  python p6_objects_v2.py [--threads 1] [--with-b0]   -> P6/cpu/objects_v2[_b0]
S4: --model NAME=DIR (repeatable, extra prediction dirs, e.g. I1_s6000 / E7_s4000 on night152) and --out-name SUB
    (-> P6/cpu/SUB); object definition unchanged."""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument("--threads", type=int, default=1); ap.add_argument("--with-b0", action="store_true")
ap.add_argument("--size", type=int, default=256); ap.add_argument("--thr", type=float, default=0.25)
ap.add_argument("--model", action="append", default=[]); ap.add_argument("--out-name", default=None)
ap.add_argument("--no-default-models", action="store_true",
                help="only the --model dirs (skip the 4 P4/P5 reference outputs; for machines without them, e.g. Docker)")
A = ap.parse_args()
for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ[k] = str(A.threads)
import csv, json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import cv2
cv2.setNumThreads(A.threads)

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_paths as KP   # DATA_ROOT / RUNS_ROOT; defaults = the original Windows paths below
P4 = Path(r"W:\RGB2Thermal\P4"); P5 = P4 / "P5"; P6 = P4 / "P6"; MS = KP.data("C1/msrs", P4 / "C1" / "msrs")
SEG = KP.data("MSRS/test/Segmentation_labels", r"W:\RGB2Thermal\ThermalGen\datasets_raw\MSRS\test\Segmentation_labels")
MODELS = {} if A.no_default_models else {
          "ThermalGen": P4 / "runs" / "thermalgen_L2e20_msrsN_s42", "TherA_NIGHT": P4 / "runs" / "thera_matched_msrs_s42",
          "TherA_NIGHT_darkinit": P5 / "runs" / "thera_NIGHT_darkinit_night152_s42",
          "TherA_VLM4b_night_darkinit": P5 / "runs" / "thera_vlm4b_night_darkinit_night152_s42"}
if A.with_b0: MODELS["B0_s6000"] = P6 / "n152" / "B0_s6000" / "pred"
for kv in A.model:
    k, v = kv.split("=", 1); MODELS[k] = Path(v)
OUT = KP.runs("cpu", P6 / "cpu") / (A.out_name or ("objects_v2_b0" if A.with_b0 else "objects_v2")); OUT.mkdir(parents=True, exist_ok=True)
MAN = json.loads((MS / "manifest_night152.json").read_text(encoding="utf-8"))
ITEMS = {Path(it["name"]).stem: it for it in MAN["items"]}; STEMS = sorted(ITEMS)
CLEAN = set(json.loads(KP.data("night152_clean/night152_clean.json", P6 / "night152_clean" / "night152_clean.json")
                       .read_text(encoding="utf-8"))["keep"])
K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)); NAMES = {1: "car", 2: "person", 3: "bike"}

def load_eval(p, size):
    return np.asarray(Image.open(p).convert("L").resize((size, size), Image.BICUBIC), dtype=np.float64)

def objz(p, m):
    ring = (cv2.dilate(m.astype(np.uint8), K) > 0) & ~m
    if ring.sum() < 5: return np.nan
    return (p[m].mean() - p[ring].mean()) / (p[ring].std() + p[m].std() + 1e-6)

def stats(sub):
    g = np.array([r["gt_hot"] for r in sub], bool); p = np.array([r["pred_hot"] for r in sub], bool)
    tp, fp, fn, tn = int((g & p).sum()), int((~g & p).sum()), int((g & ~p).sum()), int((~g & ~p).sum())
    n = tp + fp + fn + tn
    acc = (tp + tn) / n if n else np.nan; prec = tp / (tp + fp) if tp + fp else np.nan; rec = tp / (tp + fn) if tp + fn else np.nan
    f1 = 2 * tp / (2 * tp + fp + fn) if (2 * tp + fp + fn) else np.nan
    return dict(tp=tp, fp=fp, fn=fn, tn=tn, n=n, acc=acc, prec=prec, rec=rec, f1=f1)

def boot(sub, key, rng, B=1000):
    by = {}
    for r in sub: by.setdefault(r["stem"], []).append(r)
    st = list(by); vals = []
    for _ in range(B):
        pick = rng.choice(len(st), len(st)); s = [r for i in pick for r in by[st[i]]]
        v = stats(s)[key]
        if np.isfinite(v): vals.append(v)
    return (np.percentile(vals, 2.5), np.percentile(vals, 97.5)) if vals else (np.nan, np.nan)

def main():
    rows = []
    for s in STEMS:
        it = ITEMS[s]; lab = Image.open(SEG / f"{s}.png")
        lab = np.asarray(lab.crop(tuple(it["crop_box"])).resize((A.size, A.size), Image.NEAREST))
        if lab.ndim == 3: lab = lab[..., 0]
        g = load_eval(MS / "ir_all" / f"{s}.png", A.size)
        preds = {k: load_eval(v / f"{s}.png", A.size) for k, v in MODELS.items()}
        for c, cn in NAMES.items():
            cc, n = ndi.label(lab == c)
            for i in range(1, n + 1):
                m = cc == i
                if m.sum() < 15: continue
                zg = objz(g, m)
                if not np.isfinite(zg): continue
                for k, p in preds.items():
                    zp = objz(p, m)
                    if not np.isfinite(zp): continue
                    rows.append({"stem": s, "clean": s in CLEAN, "cls": cn, "obj": i, "area": int(m.sum()), "model": k,
                                 "z_gt": zg, "z_pred": zp, "gt_hot": bool(zg > A.thr), "pred_hot": bool(zp > A.thr)})
    with open(OUT / "per_object_v2.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    rng = np.random.default_rng(0); res = []
    L = [f"# Per-object v2 (TP/FP/FN/TN of the hot state) night152 ({A.size} px, objects >= 15 px, hot = z > {A.thr})", "",
         "GT hot = object hotter than its 15x15 ring in GT (z_GT > 0.25); pred hot likewise in the prediction. Positive = GT hot.",
         "acc = (TP+TN)/n; precision = TP/(TP+FP); recall = TP/(TP+FN) (= old hit rate restricted to GT-hot objects); F1.",
         "95% CI = cluster bootstrap over images (1000x). bike has very few GT-hot objects -> precision/recall/F1 unstable.", ""]
    for setname, keep in (("night152", None), ("night152-clean", CLEAN)):
        nimg = len(STEMS) if keep is None else len(keep)
        L += [f"## {setname} (n img = {nimg})", "", "| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for cn in NAMES.values():
            for k in MODELS:
                sub = [r for r in rows if r["cls"] == cn and r["model"] == k and (keep is None or r["stem"] in keep)]
                if not sub: continue
                st = stats(sub); lo, hi = boot(sub, "f1", rng)
                res.append({"set": setname, "cls": cn, "model": k, **st, "f1_lo": lo, "f1_hi": hi})
                f = lambda x: "-" if not np.isfinite(x) else f"{x:.3f}"
                L.append(f"| {cn} | {k} | {st['n']} | {st['tp'] + st['fn']} | {st['tp']} | {st['fp']} | {st['fn']} | {st['tn']} | "
                         f"{f(st['acc'])} | {f(st['prec'])} | {f(st['rec'])} | {f(st['f1'])} [{f(lo)}, {f(hi)}] |")
        L.append("")
    with open(OUT / "summary_v2.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
    (OUT / "summary.md").write_text("\n".join(L), encoding="utf-8"); print("\n".join(L), flush=True)

if __name__ == "__main__":
    main()
