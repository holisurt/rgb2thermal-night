"""CP1 α*_LODO (D24 E1), new file. For each held-out domain d: α* = argmax over α ∈ {0.1,…,1.0} of the mean (over the OTHER
domains) Δrecall person vs TG, subject to: on every other domain CI lower bound of Δpearson ≥ −0.01 and ΔDISTS ≤ 0.01
(point estimate). Then report α*'s Δ on d (from P4/P7/stats/<d>/deltas.csv). FMB uses the full set (fmb), not ZS.
-> P4/P7/stats/alpha_lodo.csv"""
import csv, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT
ST = ROOT / "P4" / "P7" / "stats"
DOMS = [d for d in ("msrs", "m3fdN", "fmb") if (ST / d / "deltas.csv").exists()]
AL = {f"E1_a{a / 10:.1f}": a / 10 for a in range(1, 10)}; AL["R2"] = 0.5; AL["Bp"] = 1.0
D = {}
for d in DOMS:
    for r in csv.DictReader(open(ST / d / "deltas.csv", encoding="utf-8")):
        if r["ref"] == "TG" and r["config"] in AL:
            D[(d, r["config"], r["metric"])] = (float(r["delta"]), float(r["ci_lo"]), float(r["ci_hi"]))
rows = []
for held in DOMS:
    others = [d for d in DOMS if d != held]
    if not others:
        continue
    best = None
    for c, a in sorted(AL.items(), key=lambda x: x[1]):
        ok = all((o, c, "pearson") in D and D[(o, c, "pearson")][1] >= -0.01 and (o, c, "dists") in D and D[(o, c, "dists")][0] <= 0.01 for o in others)
        if not ok or not all((o, c, "recall_person") in D for o in others):
            continue
        sc = sum(D[(o, c, "recall_person")][0] for o in others) / len(others)
        if best is None or sc > best[2] + 1e-12:
            best = (c, a, sc)
    r = {"held_out": held, "others": "+".join(others), "alpha_star": best[1] if best else "", "config": best[0] if best else "none feasible",
         "mean_d_rec_person_others": round(best[2], 4) if best else ""}
    if best:
        for m in ("recall_person", "pearson", "dists", "false_hot_per_img"):
            v = D.get((held, best[0], m))
            r[f"held_{m}"] = f"{v[0]:+.4f} [{v[1]:+.4f}, {v[2]:+.4f}]" if v else ""
    rows.append(r); print(r)
if rows:
    with open(ST / "alpha_lodo.csv", "w", newline="", encoding="utf-8") as f:
        keys = list(dict.fromkeys(k for r in rows for k in r)); w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
