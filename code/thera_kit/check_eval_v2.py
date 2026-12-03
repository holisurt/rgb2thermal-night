#!/usr/bin/env python
"""Verify diag_eval_v2 against (a) CP3 diag_eval per_image.csv on shared columns and (b) hotfrac per-image CSVs on
the new columns. Prints max |diff| per column and PASS/FAIL at --atol; writes check.json next to --v2."""
import argparse, csv, json, math
from pathlib import Path

def read(p):
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))

def num(x):
    try: return float(x)
    except (TypeError, ValueError): return float("nan")

def cmp(a, b):
    if math.isnan(a) and math.isnan(b): return 0.0
    if math.isnan(a) or math.isnan(b): return float("inf")
    return abs(a - b)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--v2", required=True); ap.add_argument("--cp3", required=True); ap.add_argument("--hotfrac", required=True)
    ap.add_argument("--atol", type=float, default=1e-6)
    a = ap.parse_args()
    v2 = {(r["model"], r["name"]): r for r in read(Path(a.v2) / "per_image.csv")}
    cp3_rows = read(Path(a.cp3) / "per_image.csv")
    shared = [c for c in cp3_rows[0] if c not in ("model", "kind", "name", "cond")]
    res = {"atol": a.atol, "cp3_shared": {}, "hotfrac_new": {}}
    for c in shared:
        d = [cmp(num(r[c]), num(v2[(r["model"], r["name"])][c])) for r in cp3_rows]
        res["cp3_shared"][c] = {"n": len(d), "max_abs_diff": max(d)}
    cp3_sum = json.loads((Path(a.cp3) / "summary.json").read_text(encoding="utf-8"))["models"]
    v2_sum = json.loads((Path(a.v2) / "summary.json").read_text(encoding="utf-8"))["models"]
    res["kid"] = {m: {"cp3": cp3_sum[m]["kid"][0], "v2": v2_sum[m]["kid"][0]} for m in cp3_sum if m in v2_sum}
    new = ["pearson", "spearman", "mef1_stretch", "hot_frac", "hot_z_med", "rgb_likeness", "ssim_s", "mean_int"]
    for f in sorted(Path(a.hotfrac).glob("diag_*_per_image.csv")):
        model = f.name[len("diag_"):-len("_per_image.csv")]
        if model.startswith("BASE_"): continue
        for r in read(f):
            for c in new:
                d = cmp(num(r[c]), num(v2[(model, r["name"])][c]))
                e = res["hotfrac_new"].setdefault(c, {"n": 0, "max_abs_diff": 0.0})
                e["n"] += 1; e["max_abs_diff"] = max(e["max_abs_diff"], d)
    for grp in ("cp3_shared", "hotfrac_new"):
        for c, e in res[grp].items():
            e["pass"] = e["max_abs_diff"] <= a.atol
            print(f"{grp:<11} {c:<14} n={e['n']:<4} max|diff|={e['max_abs_diff']:.3g}  {'PASS' if e['pass'] else 'FAIL'}")
    for m, k in res["kid"].items():
        print(f"kid         {m:<14} cp3={k['cp3']:.6f} v2={k['v2']:.6f} diff={abs(k['cp3'] - k['v2']):.3g}")
    (Path(a.v2) / "check.json").write_text(json.dumps(res, indent=1), encoding="utf-8")

if __name__ == "__main__":
    main()
