"""CP3 statistics (new file; copy of cp2_stats.py with CP3 roots; cp1_stats.py imported, NOT modified). Adds tag kaistN (D28; bootstrap unit = 10-s cluster) and the exploratory E8_k3 (D29, own Holm family); e8grid dirs (light metrics, kappa tuning) are NOT loaded. Original CP2 doc: D25 statistics unchanged (bootstrap 2000 seed 0, unit
image (MSRS, FMB) / scene cluster (M3FD), Holm vs R2 on recall person and false_hot, criteria 1-4 vs TG, criterion 5 vs R2).
Reads CP1 rows (P4/P7/eval/<dom>/*) and CP2 rows (P4/P7/eval_cp2/<tag>/*); a later (CP2) row with the same
(config, seed, image) replaces the CP1 row (identical by construction; only new seeds / configs are added).
  python cp2_stats.py TAG [ZS]   TAG in msrs, m3fdN, fmb, fmb7 (FMB with TG style 7, D26)  -> P4/P7/stats_cp2/<tag>[_ZS]/
Holm families: (1) registered D24 rules vs R2 (same family as CP1); (2) exploratory D27 variants {R2-sym, E1_a0.4} vs R2.
Extra pairs: every rule + B also vs B (C2), R2 vs B and B vs R2 (C3/C4); E5/E7 pairs as CP1."""
import csv, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
import cp1_stats as S
from cp1_common import ROOT, now

P7 = ROOT / "P4" / "P7"; OUT = P7 / "stats_cp3"
ROOTS = {t: [P7 / r / t for r in ("eval", "eval_cp2", "eval_cp3")] for t in ("msrs", "m3fdN", "fmb", "fmb7", "kaistN")}
EXPL = ["R2-sym", "E1_a0.4", "E8_k3"]
E8X = ["E8_k3"]
_cl0 = S.clusters


def clusters3(dom):
    if dom == "kaistN":
        return {Path(r["file"]).stem: r["cluster"] for r in csv.DictReader(open(ROOT / "data" / "KAIST_v2" / "eval_set.csv", encoding="utf-8"))}
    return _cl0(dom)


S.clusters = clusters3


def load_cp2(tag):
    img, obj = [], []
    for root in ROOTS[tag]:
        if not root.exists():
            continue
        for d in sorted(root.iterdir()):
            if d.name.startswith("e8grid"):
                continue
            if (d / "per_image.csv").exists():
                img += list(csv.DictReader(open(d / "per_image.csv", encoding="utf-8")))
            if (d / "per_object.csv").exists():
                obj += list(csv.DictReader(open(d / "per_object.csv", encoding="utf-8")))
    # CP3: de-duplicate rows evaluated twice (e.g. an ensemble re-run in eval_cp3 after more seeds existed): the later root
    # (eval < eval_cp2 < eval_cp3) wins; key = (config, seed, name) for images, + object id fields for objects
    def dedup(rows, key):
        out = {}
        for r in rows:
            out[key(r)] = r
        if len(out) < len(rows):
            print(f"dedup: {len(rows) - len(out)} duplicate rows replaced by the later root")
        return list(out.values())
    img = dedup(img, lambda r: (r["config"], r["seed"], r["name"]))
    okeys = [k for k in (obj[0].keys() if obj else []) if k in ("domain", "config", "seed", "stem", "name", "obj", "cls", "model")]
    obj = dedup(obj, lambda r: tuple(r[k] for k in okeys)) if okeys else obj
    # drop the non-TG rows of a seed whose B images are incomplete (a seed still being generated / evaluated incrementally):
    # D25 averages over the images common to all seeds, so a partial seed would silently shrink the image set
    nb = {}
    for r in img:
        if r["config"] == "B" and r["seed"] != "ens":
            nb.setdefault(r["seed"], set()).add(r["name"])
    if nb:
        full = max(len(v) for v in nb.values())
        part = {k for k, v in nb.items() if len(v) < full}
        if part:
            print("incomplete B seeds dropped (non-TG rows):", sorted(part), {k: len(nb[k]) for k in part}, "of", full)
            img = [r for r in img if not (r["seed"] in part and r["config"] != "TG")]
            obj = [r for r in obj if not (r["seed"] in part and r["config"] != "TG")]
    # CP3: also drop any (config, seed) with fewer images than the fullest (config, seed) (e.g. E8_k3 run while B was still
    # being generated); 'ens' rows are kept (checked at packaging)
    cs = {}
    for r in img:
        if r["seed"] != "ens":
            cs.setdefault((r["config"], r["seed"]), set()).add(r["name"])
    if cs:
        full = max(len(v) for v in cs.values())
        bad = {k for k, v in cs.items() if len(v) < full}
        if bad:
            print("incomplete (config, seed) dropped:", sorted(bad)[:12], "..." if len(bad) > 12 else "", "of", full)
            img = [r for r in img if (r["config"], r["seed"]) not in bad]
            obj = [r for r in obj if (r["config"], r["seed"]) not in bad]
    return img, obj


S.load = load_cp2   # runtime patch of the loader only (file unchanged)


def main(tag, subset_name=None):
    base = "fmb" if tag == "fmb7" else tag
    subset = S.zs_names("fmb") if (subset_name == "ZS" and base == "fmb") else None
    D = S.Data(tag, subset)
    D.cl = S.clusters(base)
    name = tag + (f"_{subset_name}" if subset_name else "")
    od = OUT / name; od.mkdir(parents=True, exist_ok=True)
    cfgs = [c for c in D.I if c != "E1_a0.5"]
    ps_rows = []
    for c in sorted(cfgs):
        for k in D.seeds(c):
            for m in S.IMG_M:
                v = D.seed_agg(c, k, m)
                if v is not None:
                    ps_rows.append({"domain": name, "config": c, "seed": k, "metric": m, "value": v})
            for cls in ("person", "vehicle"):
                v = D.seed_recall(c, k, cls)
                if v is not None:
                    ps_rows.append({"domain": name, "config": c, "seed": k, "metric": f"recall_{cls}", "value": v})
    with open(od / "per_seed.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["domain", "config", "seed", "metric", "value"]); w.writeheader(); w.writerows(ps_rows)
    MET = ["recall_person", "recall_vehicle", "pearson", "dists", "false_hot_per_img", "psnr", "ssim", "lpips", "hot_frac",
           "hot_precision", "mef1_stretch", "c_kept", "c_leak", "c_hall", "c_lost", "false_hot_on_lamp", "mean_int"]
    agg = defaultdict(list)
    for r in ps_rows:
        agg[(r["config"], r["metric"])].append(r["value"])
    main_rows = []
    for c in sorted(cfgs):
        row = {"domain": name, "config": c, "label": ("exploratory (D29)" if c in E8X else "exploratory (D27)") if c in EXPL else "", "n_seeds": len(D.seeds(c)), "seeds": " ".join(D.seeds(c))}
        for m in MET:
            v = agg.get((c, m), [])
            row[m] = f"{np.mean(v):.4f} ± {np.std(v, ddof=1):.4f}" if len(v) > 1 else (f"{v[0]:.4f}" if v else "")
        main_rows.append(row)
    with open(od / "main_table.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(main_rows[0])); w.writeheader(); w.writerows(main_rows)
    PM = ["recall_person", "recall_vehicle", "pearson", "dists", "false_hot_per_img", "psnr", "lpips", "hot_frac"]
    comps = [c for c in cfgs if c != "TG" and not c.startswith(("TG-ens", "Bp-ens", "R2-")) and c != "E5"]
    if "R2-sym" in D.I:
        comps.append("R2-sym")
    dl, deltas = [], {}

    def add(a, b, lab=""):
        if a not in D.I or b not in D.I or a == b:
            return
        for m in PM:
            est, lo, hi, p2, nu, s = S.pair_delta(D, a, b, m)
            deltas[(a, b, m)] = (est, lo, hi, p2, nu, s)
            if est is not None:
                dl.append({"domain": name, "config": a, "ref": b, "metric": m, "delta": est, "ci_lo": lo, "ci_hi": hi, "p_boot": p2,
                           "n_units": nu, "seeds": " ".join(s), "label": lab})
    for c in comps:
        lab = ("exploratory (D29)" if c in E8X else "exploratory (D27)") if c in EXPL else ""
        for ref in ("TG", "R2"):
            add(c, ref, lab)
        if c in EXPL or c in ("R2", "E2c-R2"):
            add(c, "B", lab)
    for a, b in (("R2-1", "TG-ens-2"), ("R2-1", "Bp-ens-2"), ("E5", "R2-K4"), ("R2-2", "R2-1"), ("R2-4", "R2-1"), ("R2-10", "R2-1"),
                 ("TG-ens-2", "TG-ens-1"), ("TG-ens-10", "TG-ens-1"), ("R2-10", "TG-ens-10"), ("E5", "TG-ens-4"), ("R2-K4", "TG-ens-4"),
                 ("Bp-ens-10", "Bp-ens-1"), ("R2-4", "TG-ens-4"), ("R2-4", "Bp-ens-4"), ("R2-2", "Bp-ens-2"), ("R2-2", "TG-ens-2")):
        add(a, b)
    with open(od / "deltas.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(dl[0])); w.writeheader(); w.writerows(dl)
    g = lambda c, r, m: deltas.get((c, r, m), (None,) * 6)
    crit = []
    for c in comps:
        rp, dp, dd, df = g(c, "TG", "recall_person"), g(c, "TG", "pearson"), g(c, "TG", "dists"), g(c, "TG", "false_hot_per_img")
        c1 = rp[0] is not None and rp[0] >= 0.05 and rp[1] > 0
        c2 = dp[0] is not None and dp[1] >= -0.01
        c3 = dd[0] is not None and dd[0] <= 0.01
        c4 = df[0] is not None and df[0] <= 1.5
        r = {"domain": name, "config": c, "label": ("exploratory (D29)" if c in E8X else "exploratory (D27)") if c in EXPL else "", "c1": c1, "c2": c2, "c3": c3, "c4": c4,
             "all_1_4": bool(c1 and c2 and c3 and c4), "c5_i": "", "c5_ii": "", "c5_better_than_R2": ""}
        if c != "R2" and "R2" in D.I:
            q, qp, qd, qf = g(c, "R2", "recall_person"), g(c, "R2", "pearson"), g(c, "R2", "dists"), g(c, "R2", "false_hot_per_img")
            i_ok = (q[0] is not None and q[0] >= 0.02 and q[1] > 0) or (qf[0] is not None and qf[0] <= -0.3 and qf[2] < 0)
            ii_ok = (qp[0] is not None and qp[1] >= -0.01) and (qd[0] is None or qd[0] <= 0.005) and (q[0] is not None and q[1] >= -0.03)
            r.update({"c5_i": bool(i_ok), "c5_ii": bool(ii_ok), "c5_better_than_R2": bool(i_ok and ii_ok)})
        crit.append(r)
    with open(od / "criteria.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(crit[0])); w.writeheader(); w.writerows(crit)
    hr = []
    fam_d24 = [c for c in comps if c not in ("R2", "B", "Bp", "R2-sym") + tuple(E8X) and not c.startswith("E6_")]
    for fam_name, fam in (("D24 registered", fam_d24), ("D27 exploratory", [c for c in EXPL if c in D.I and c not in E8X]),
                          ("D29 exploratory", [c for c in E8X if c in D.I])):
        for m in ("recall_person", "false_hot_per_img"):
            ps = {c: deltas[(c, "R2", m)][3] for c in fam if (c, "R2", m) in deltas}
            adj = S.holm(ps)
            for c, p in ps.items():
                hr.append({"domain": name, "family": fam_name, "metric": m, "config": c, "delta_vs_R2": deltas[(c, "R2", m)][0],
                           "p_boot": p, "p_holm": adj.get(c)})
    with open(od / "holm.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(hr[0])); w.writeheader(); w.writerows(hr)
    S.strata(D, od, name)
    levels(D, od, name)
    print(now(), name, "configs", len(cfgs), "seeds TG", D.seeds("TG"), "B", D.seeds("B"), "deltas", len(dl))


LEVEL_CFGS = ["TG", "B", "Bp", "R2", "R2-sym", "E2c-R2", "E8_k3", "E1_a0.4", "TG-ens-2", "R2-1", "Bp-ens-2"]
LEVEL_M = ["recall_person", "recall_vehicle", "pearson", "dists", "lpips", "psnr", "false_hot_per_img", "hot_precision"]


def levels(D, od, name):
    """level (not delta) of each main config: seed-averaged per unit, bootstrap 2000 seed 0 over images / clusters (D25 units)."""
    out = []
    for c in LEVEL_CFGS:
        if c not in D.I:
            continue
        for m in LEVEL_M:
            vb = defaultdict(list)
            if m.startswith("recall_"):
                s = D.seeds(c)
                for k, v in D.obj_avg(c, s, m.split("_", 1)[1]).items():
                    vb[D.unit(k[0])].append(v)
            else:
                s = [k for k in D.seeds(c) if m not in ("dists", "lpips") or any(S.fnum(r.get(m)) is not None for r in D.I[c][k].values())]
                for n, v in D.img_avg(c, s, m).items():
                    vb[D.unit(n)].append(v)
            est, lo, hi, _ = S.boot(None, vb)
            if est is not None:
                out.append({"domain": name, "config": c, "metric": m, "level": est, "ci_lo": lo, "ci_hi": hi, "n_units": len(vb), "seeds": " ".join(s)})
    with open(od / "levels.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
