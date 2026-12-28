"""CP6 statistics (new file; cp5_stats / cp1_stats imported, NOT modified). Same rules: mean over seeds, paired differences,
percentile bootstrap 2000 (seed 0) over images (MSRS, FMB) or clusters (M3FD-N, KAIST-N, LLVIP-N).
  python cp6_stats.py   -> P4/P10/stats/{levels, deltas_avg, sweep, score, score_checks, criterion_alpha}.csv"""
import csv, sys
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
import cp5_stats as S5
S, ROOT = S5.S, S5.ROOT
P10 = ROOT / "P4" / "P10"; OUT = P10 / "stats"
TAGS = ["msrs", "fmb7", "fmb", "m3fdN", "kaistN", "llvipN"]
MET = {"PR": "recall_person", "r": "pearson", "DISTS": "dists", "FHR": "false_hot_per_img", "PSNR": "psnr"}
SIGN = {"PR": 1, "r": 1, "DISTS": -1, "FHR": -1}
A = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
TAB = {0.0: "TG", 0.5: "R2-sym", 1.0: "B", **{a: f"TAB_a{a}" for a in A if a not in (0.0, 0.5, 1.0)}}
FEQ = {0.0: "TG", 0.5: "R2", 1.0: "Bp", **{a: f"E1_a{a}" for a in A if a not in (0.0, 0.5, 1.0)}}
for t in TAGS:
    S5.S3.ROOTS[t] = S5.S3.ROOTS[t] + [P10 / "eval" / t]


def val(D, cfg, seed, m):
    if seed not in D.I.get(cfg, {}):
        return None
    return D.seed_recall(cfg, seed, "person") if m == "PR" else D.seed_agg(cfg, seed, MET[m])


def save(name, rows):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("wrote", name, len(rows))


def curve(fam, mets, tags):
    """J(alpha) = mean over tags and metrics of the min-max normalized value, 1 = best."""
    X = []
    for t in tags:
        for m in mets:
            v = SIGN[m] * np.array([np.mean([val(DD[t], fam[a], s, m) for s in ("42", "43")]) for a in A])
            X.append((v - v.min()) / (v.max() - v.min()))
    return np.mean(X, 0)


if __name__ == "__main__":
    DD = {t: S5.data(t) for t in TAGS}
    lev, dl = [], []
    for t in TAGS:
        D = DD[t]; ss = [s for s in D.seeds("AVG") if s in D.I["R2-sym"]]
        print(t, "AVG seeds", ss)
        for c in ("TG", "B", "R2-sym", "AVG", "R2"):
            for m in MET:
                v = [val(D, c, s, m) for s in ss]
                lev.append({"tag": t, "config": c, "metric": m, "mean": np.mean(v), "sd": np.std(v, ddof=1) if len(v) > 1 else "", "seeds": " ".join(ss)})
        for ref in ("R2-sym", "TG", "B", "R2"):
            for m in MET:
                est, lo, hi, p, nu, s = S.pair_delta(D, "AVG", ref, MET[m])
                dl.append({"tag": t, "a": "AVG", "b": ref, "metric": m, "delta": est, "lo": lo, "hi": hi, "n_units": nu, "seeds": " ".join(s)})
    save("levels.csv", lev); save("deltas_avg.csv", dl)
    if not all(all({"42", "43"} <= set(DD[t].I.get(c, {})) for c in TAB.values()) for t in TAGS):
        print("SWEEP INCOMPLETE: J not computed"); sys.exit(0)
    save("sweep.csv", [{"tag": t, "alpha": a, "metric": m, "TAB": np.mean([val(DD[t], TAB[a], s, m) for s in ("42", "43")]),
                        "FEQ": np.mean([val(DD[t], FEQ[a], s, m) for s in ("42", "43")])} for t in TAGS for m in MET for a in A])
    M4, M3 = ("PR", "r", "DISTS", "FHR"), ("PR", "r", "FHR")
    sc = {(f, k): curve(fam, ms, TAGS) for f, fam in (("TAB", TAB), ("FEQ", FEQ)) for k, ms in (("J", M4), ("J_noDISTS", M3))}
    save("score.csv", [{"alpha": a, **{f"{f}_{k}": v[i] for (f, k), v in sc.items()}, **{f"TAB_{m}": curve(TAB, (m,), TAGS)[i] for m in M4}} for i, a in enumerate(A)])
    ck = []
    for k, ms in (("J", M4), ("J_noDISTS", M3)):
        ck.append({"check": f"argmax {k}", "value": A[int(np.argmax(sc[("TAB", k)]))]})
        ck += [{"check": f"argmax {k} without {t}", "value": A[int(np.argmax(curve(TAB, ms, [u for u in TAGS if u != t])))]} for t in TAGS]
        per = np.array([curve(TAB, ms, [t]) for t in TAGS]); rng = np.random.default_rng(0)
        best = [A[int(np.argmax(per[rng.integers(0, 6, 6)].mean(0)))] for _ in range(2000)]
        ck.append({"check": f"bootstrap over settings: share of argmax {k} in [0.4, 0.6]", "value": float(np.mean([0.35 < b < 0.65 for b in best]))})
    save("score_checks.csv", ck)
    cr = []
    for t in TAGS:
        for a in A:
            if a == 0.5:
                continue
            d = {m: S.pair_delta(DD[t], TAB[a], "R2-sym", MET[m]) for m in M4}
            gain = (d["PR"][0] >= 0.02 and d["PR"][1] > 0) or (d["FHR"][0] <= -0.3 and d["FHR"][2] < 0)
            ok = gain and d["r"][1] >= -0.01 and d["PR"][1] >= -0.03 and d["DISTS"][0] <= 0.005
            cr.append({"tag": t, "alpha": a, "meets_criterion_vs_TAB": bool(ok), "seeds": " ".join(d["r"][5]), **{f"{m}_{k}": d[m][i] for m in M4 for i, k in enumerate(("delta", "lo", "hi"))}})
    save("criterion_alpha.csv", cr)
    print("J TAB", dict(zip(A, np.round(sc[("TAB", "J")], 3)))); print("J FEQ", dict(zip(A, np.round(sc[("FEQ", "J")], 3))))
