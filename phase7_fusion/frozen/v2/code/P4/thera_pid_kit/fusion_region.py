#!/usr/bin/env python
"""Region fusion ThermalGen + TherA (no fine-tune), pre-registered as D20 (P6/DECISIONS.md), TEST_LOG #28.
Only pre-generated images; every parameter fixed in D20; nothing tuned on night152.

  gen      : R1-S (hot-blob region of TherA S pasted on TG) and R2-S (0.5 TG + 0.5 S') for S in {A, B}
  analyze  : paired per-image deltas (struct_eval.boot_ci, 2000x, seed 0) from per_image.csv files, union recall /
             ceiling share from per_object_v2.csv, 4-criterion table; night152 and night152-clean
  montage  : RGB | GT | TG | B | mask m(B) | R1-B | R2-B, thermal tiles stretched with the row's GT p1-p99
All images loaded with struct_eval.load_gray(path, 256) (PIL BICUBIC -> uint8), the function diag_eval_v2.py uses.
"""
import argparse, csv, json, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image
from scipy.ndimage import gaussian_filter

KIT = Path(__file__).resolve().parent
sys.path.insert(0, str(KIT))
from struct_eval import load_gray, index_dir, boot_ci
from diag_eval_v2 import hot_blobs   # evaluator's blob rule, not re-implemented

P4 = Path(r"W:\RGB2Thermal\P4"); P5 = P4 / "P5"; P6 = P4 / "P6"; MS = P4 / "C1" / "msrs"
OUT = P5 / "fusion_region"; IMG = OUT / "img"
SRC = {"TG": P4 / "runs" / "thermalgen_L2e20_msrsN_s42",
       "A": P5 / "runs" / "thera_NIGHT_darkinit_night152_s42",
       "B": P5 / "runs" / "thera_vlm4b_night_darkinit_night152_s42"}
EVNAME = {"TG": "ThermalGen", "A": "TherA_NIGHT_darkinit", "B": "TherA_VLM4b_night_darkinit"}
SIZE = 256; DIL_R = 3; SIGMA = 2.0
STEMS = sorted(Path(it["name"]).stem for it in json.loads((MS / "manifest_night152.json").read_text(encoding="utf-8"))["items"])
CLEAN = set(json.loads((P6 / "night152_clean" / "night152_clean.json").read_text(encoding="utf-8"))["keep"])
KD = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * DIL_R + 1, 2 * DIL_R + 1))

def tone_match(s, tg):
    sd = s.std()
    return (s - s.mean()) / sd * tg.std() + tg.mean() if sd > 1e-9 else np.full_like(s, tg.mean())

def soft_mask(s):
    hard = np.zeros(s.shape, bool)
    for b in hot_blobs(s):
        hard |= b
    m = cv2.dilate(hard.astype(np.uint8), KD) > 0
    return np.clip(gaussian_filter(m.astype(np.float64), SIGMA), 0, 1), hard

def to_u8(x): return np.clip(np.round(x), 0, 255).astype(np.uint8)

def gen(_):
    idx = {k: index_dir(v) for k, v in SRC.items()}
    stats = []
    for d in ("R1-A", "R1-B", "R2-A", "R2-B", "mask-A", "mask-B"):
        (IMG / d).mkdir(parents=True, exist_ok=True)
    for st in STEMS:
        tg = load_gray(idx["TG"][st], SIZE).astype(np.float64)
        for S in ("A", "B"):
            s = load_gray(idx[S][st], SIZE).astype(np.float64)
            sp = tone_match(s, tg); m, hard = soft_mask(s)
            r1 = to_u8(m * sp + (1 - m) * tg); r2 = to_u8(0.5 * tg + 0.5 * sp)
            Image.fromarray(r1).save(IMG / f"R1-{S}" / f"{st}.png")
            Image.fromarray(r2).save(IMG / f"R2-{S}" / f"{st}.png")
            Image.fromarray(to_u8(m * 255)).save(IMG / f"mask-{S}" / f"{st}.png")
            stats.append({"stem": st, "src": S, "n_blobs": len(hot_blobs(s)), "hard_px": int(hard.sum()),
                          "mask_mean": float(m.mean()), "mask_area_gt05": float((m > 0.5).mean())})
    with open(OUT / "mask_stats.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(stats[0])); w.writeheader(); w.writerows(stats)
    for S in ("A", "B"):
        sub = [r for r in stats if r["src"] == S]
        print(f"[gen] {S}: blobs/img {np.mean([r['n_blobs'] for r in sub]):.2f}  mask mean {np.mean([r['mask_mean'] for r in sub]):.4f}  "
              f"area(m>0.5) {np.mean([r['mask_area_gt05'] for r in sub]):.4f}")

# ---------------- analyze ----------------
PM = ["pearson", "hot_frac", "hot_z_med", "hot_precision", "false_hot_per_img", "dists", "lpips", "psnr", "ssim",
      "mef1_stretch", "c_kept", "c_leak", "c_hall", "c_lost", "mean_int"]
CFG = ["R1-A", "R2-A", "R1-B", "R2-B"]

def load_per(paths):
    per = {}
    for p in paths:
        for r in csv.DictReader(open(p, encoding="utf-8")):
            per.setdefault(r["model"], {})[r["name"]] = {m: float(r[m]) if r[m] not in ("", "nan") else float("nan") for m in PM}
    return per

def objects(path):
    by = {}
    for r in csv.DictReader(open(path, encoding="utf-8")):
        k = (r["stem"], r["cls"], r["obj"]); by.setdefault(k, {"_gt": r["gt_hot"] == "True"})[r["model"]] = r["pred_hot"] == "True"
    return by

def recall(by, cls, model, keep, union=None):
    pos = [d for (s, c, _), d in by.items() if c == cls and d["_gt"] and (keep is None or s in keep) and model in d]
    if union: return sum(d[model] or d[union] for d in pos) / len(pos), len(pos)
    return sum(d[model] for d in pos) / len(pos), len(pos)

def analyze(a):
    per = load_per([OUT / "step0_check" / "per_image.csv", OUT / "eval" / "per_image.csv"])
    by = objects(OUT / "objects_v2" / "per_object_v2.csv")
    pairs_obj = list(csv.DictReader(open(OUT / "objects_paired" / "paired.csv", encoding="utf-8")))
    res = {}
    for setname, keep in (("night152", None), ("night152-clean", CLEAN)):
        stems = [s for s in STEMS if keep is None or s in keep]
        absr = {n: {m: boot_ci([per[n][s][m] for s in stems]) for m in PM} for n in per}
        pr = {}
        for c in CFG:
            S = c[-1]
            for ref in ("TG", S) + (("R2-" + S,) if c.startswith("R1") else ()):
                rn = EVNAME.get(ref, ref)
                pr[f"{c} − {ref}"] = {m: boot_ci([per[c][s][m] - per[rn][s][m] for s in stems]) for m in PM}
        obj = {}
        for n in list(EVNAME.values()) + CFG:
            obj[n] = {cls: recall(by, cls, n, keep) for cls in ("person", "car")}
        unions = {S: {cls: recall(by, cls, "ThermalGen", keep, union=EVNAME[S]) for cls in ("person", "car")} for S in ("A", "B")}
        ceil = {}
        for c in CFG:
            S = c[-1]; rt = obj["ThermalGen"]["person"][0]; ru = unions[S]["person"][0]; rc = obj[c]["person"][0]
            ceil[c] = (rc - rt) / (ru - rt) if ru > rt else float("nan")
        crit = {}
        for c in CFG:
            po = [r for r in pairs_obj if r["set"] == setname and r["cls"] == "person" and r["metric"] == "recall"
                  and r["A"] == c and r["B"] == "ThermalGen"][0]
            d_rec, lo_rec = float(po["delta"]), float(po["lo"])
            p = pr[f"{c} − TG"]
            crit[c] = {"c1": (d_rec >= 0.05 and lo_rec > 0, f"{d_rec:+.3f} [{float(po['lo']):+.3f}, {float(po['hi']):+.3f}]"),
                       "c2": (p["pearson"][1] >= -0.01, f"{p['pearson'][0]:+.3f} [{p['pearson'][1]:+.3f}, {p['pearson'][2]:+.3f}]"),
                       "c3": (p["dists"][0] <= 0.01, f"{p['dists'][0]:+.3f} [{p['dists'][1]:+.3f}, {p['dists'][2]:+.3f}]"),
                       "c4": (p["false_hot_per_img"][0] <= 1.5, f"{p['false_hot_per_img'][0]:+.2f} [{p['false_hot_per_img'][1]:+.2f}, {p['false_hot_per_img'][2]:+.2f}]")}
        res[setname] = {"n": len(stems), "abs": absr, "pairs": pr, "objects": obj, "union": unions, "ceiling": ceil, "criteria": crit}
    (OUT / "analysis.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print("[analyze] ->", OUT / "analysis.json")

# ---------------- montage ----------------
def montage(_):
    stems = ["00024N", "00838N", "01004N", "01114N"]; T = 256; hdr = 20
    cols = ["RGB", "GT", "TG", "B (VLM night+dk)", "mask m(B)", "R1-B", "R2-B"]
    W = np.full((hdr + T * len(stems), T * len(cols), 3), 255, np.uint8)
    for j, n in enumerate(cols):
        cv2.putText(W, n, (j * T + 4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 0), 1, cv2.LINE_AA)
    idx = {k: index_dir(v) for k, v in SRC.items()}
    for i, st in enumerate(stems):
        rgb = np.asarray(Image.open(MS / "rgb_all" / f"{st}.png").convert("RGB").resize((T, T), Image.BICUBIC))
        g = load_gray(MS / "ir_all" / f"{st}.png", T).astype(np.float64)
        lo, hi = np.percentile(g, 1), np.percentile(g, 99)
        sc = lambda x: np.clip((x.astype(np.float64) - lo) / max(hi - lo, 1) * 255, 0, 255).astype(np.uint8)
        tiles = [rgb[..., ::-1]]
        for x in (g, load_gray(idx["TG"][st], T), load_gray(idx["B"][st], T)):
            tiles.append(cv2.cvtColor(sc(x), cv2.COLOR_GRAY2BGR))
        tiles.append(cv2.cvtColor(load_gray(IMG / "mask-B" / f"{st}.png", T), cv2.COLOR_GRAY2BGR))
        for c in ("R1-B", "R2-B"):
            tiles.append(cv2.cvtColor(sc(load_gray(IMG / c / f"{st}.png", T)), cv2.COLOR_GRAY2BGR))
        for j, t in enumerate(tiles):
            t = np.ascontiguousarray(t)
            if j == 0: cv2.putText(t, st, (4, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
            W[hdr + i * T: hdr + (i + 1) * T, j * T:(j + 1) * T] = t
    out = OUT / "montage_R_B.png"; cv2.imwrite(str(out), W); print("[montage] ->", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["gen", "analyze", "montage"])
    a = ap.parse_args(); {"gen": gen, "analyze": analyze, "montage": montage}[a.cmd](a)
