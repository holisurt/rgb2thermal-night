#!/usr/bin/env python
"""P6 S3 (D9): PAIRED per-object comparison on night152 / night152-clean (CPU, no model, no new images).
Input: P6/cpu/objects_v2_b0/per_object_v2.csv (p6_objects_v2.py --with-b0: same objects, 256 px, objects >= 15 px,
hot = z > 0.25 vs the 15x15 ring). For A - B on the SAME objects (stem, class, instance):
  recall  = P(pred hot | GT hot)      (TP / (TP + FN))
  FP rate = P(pred hot | GT not hot)  (FP / (FP + TN))
  delta = A - B; 95% CI = cluster bootstrap over IMAGES (2000x, seed 0; all objects of an image resampled together);
  'better/worse' only if the CI excludes 0. Discordant counts (A hot & B not / B hot & A not) are shown per stratum.
Classes: person, car (bike: 5 GT-hot objects -> not reported, D9). person has only 8 (night152) / 6 (clean) GT-not-hot
objects -> its FP rate is essentially undefined; shown with n so it is not over-read.
  python p6_objects_paired.py [--threads 1]   -> P6/cpu/objects_paired/{summary.md, paired.csv}"""
import argparse, os
ap = argparse.ArgumentParser(); ap.add_argument("--threads", type=int, default=1); ap.add_argument("--B", type=int, default=2000)
ap.add_argument("--src-name", default="objects_v2_b0", help="S4: P6/cpu/<src-name>/per_object_v2.csv")
ap.add_argument("--pairs", default=None, help="S4: 'A:B,A:B' (default: B0_s6000 vs ThermalGen / VLM night + dk)")
ap.add_argument("--out-name", default="objects_paired")
A_ = ap.parse_args()
for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ[k] = str(A_.threads)
import csv, json, sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_paths as KP   # RUNS_ROOT / DATA_ROOT; defaults = the original Windows paths below
P6 = Path(r"W:\RGB2Thermal\P4\P6"); CPU = KP.runs("cpu", P6 / "cpu")
SRC = CPU / A_.src_name / "per_object_v2.csv"; OUT = CPU / A_.out_name
CLEAN = set(json.loads(KP.data("night152_clean/night152_clean.json", P6 / "night152_clean" / "night152_clean.json")
                       .read_text(encoding="utf-8"))["keep"])
PAIRS = [tuple(p.split(":", 1)) for p in A_.pairs.split(",")] if A_.pairs else \
        [("B0_s6000", "ThermalGen"), ("B0_s6000", "TherA_VLM4b_night_darkinit")]
CLASSES = ("person", "car")

def load():
    rows = list(csv.DictReader(open(SRC, encoding="utf-8")))
    by = {}
    for r in rows:
        by.setdefault((r["stem"], r["cls"], r["obj"]), {})[r["model"]] = r["pred_hot"] == "True"
        by[(r["stem"], r["cls"], r["obj"])]["_gt"] = r["gt_hot"] == "True"
    return by

def rates(objs, a, b):
    """objs: list of dicts; returns recall/FP-rate of a and b and their deltas (nan if denominator 0)."""
    pos = [o for o in objs if o["_gt"]]; neg = [o for o in objs if not o["_gt"]]
    f = lambda L, m: (sum(o[m] for o in L) / len(L)) if L else np.nan
    return {"rec_a": f(pos, a), "rec_b": f(pos, b), "fpr_a": f(neg, a), "fpr_b": f(neg, b), "n_pos": len(pos), "n_neg": len(neg)}

def main():
    by = load(); OUT.mkdir(parents=True, exist_ok=True); res = []
    L = ["# D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)", "",
         "recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster",
         f"bootstrap over images ({A_.B}x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).",
         f"disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/{A_.src_name}/per_object_v2.csv`.", ""]
    for setname, keep in (("night152", None), ("night152-clean", CLEAN)):
        L += [f"## {setname} (n img = {152 if keep is None else len(keep)})", "",
              "| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |", "|---|---|---|---|---|---|---|---|---|---|"]
        for cls in CLASSES:
            for a, b in PAIRS:
                objs = {}
                for (stem, c, i), d in by.items():
                    if c != cls or a not in d or b not in d or (keep is not None and stem not in keep): continue
                    objs.setdefault(stem, []).append(d)
                stems = sorted(objs); flat = [o for s in stems for o in objs[s]]
                r0 = rates(flat, a, b); rng = np.random.default_rng(0); bs = {"rec": [], "fpr": []}
                for _ in range(A_.B):
                    pick = rng.choice(len(stems), len(stems)); s = [o for j in pick for o in objs[stems[j]]]
                    r = rates(s, a, b)
                    for m in ("rec", "fpr"):
                        d = r[f"{m}_a"] - r[f"{m}_b"]
                        if np.isfinite(d): bs[m].append(d)
                for m, sgn, nk, gt in (("rec", +1, "n_pos", True), ("fpr", -1, "n_neg", False)):
                    d = r0[f"{m}_a"] - r0[f"{m}_b"]; lo, hi = (np.percentile(bs[m], [2.5, 97.5]) if bs[m] else (np.nan, np.nan))
                    st = [o for o in flat if o["_gt"] == gt]; da = sum(o[a] and not o[b] for o in st); db = sum(o[b] and not o[a] for o in st)
                    v = "" if not np.isfinite(lo) else ("better" if (lo > 0 and sgn > 0) or (hi < 0 and sgn < 0) else
                                                        "worse" if (lo > 0 and sgn < 0) or (hi < 0 and sgn > 0) else "CI contains 0")
                    if m == "fpr" and r0[nk] < 15: v += f" (n = {r0[nk]}: không ổn định)"
                    name = "recall" if m == "rec" else "FP rate"
                    res.append({"set": setname, "cls": cls, "A": a, "B": b, "metric": name, "n_obj": r0[nk], "A_val": r0[f"{m}_a"],
                                "B_val": r0[f"{m}_b"], "delta": d, "lo": lo, "hi": hi, "disc_A_only": da, "disc_B_only": db, "verdict": v})
                    f = lambda x: "-" if not np.isfinite(x) else f"{x:.3f}"
                    L.append(f"| {cls} | {a} − {b} | {name} | {r0[nk]} | {f(r0[f'{m}_a'])} | {f(r0[f'{m}_b'])} | {d:+.3f} | "
                             f"[{lo:+.3f}, {hi:+.3f}] | {da}/{db} | {v} |")
        L.append("")
    with open(OUT / "paired.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
    (OUT / "summary.md").write_text("\n".join(L), encoding="utf-8"); print("\n".join(L), flush=True)

if __name__ == "__main__":
    main()
