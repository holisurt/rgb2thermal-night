"""CP1 statistics (D25), new file. Reads P4/P7/eval/<dom>/{s<k>,ens}/per_image.csv + per_object.csv.
  python cp1_stats.py DOM      -> P4/P7/stats/<dom>/{per_seed.csv, main_table.csv, criteria.csv, holm.csv, strata.csv, summary.md}
Rules (D25): mean ± sd over seeds (ddof 1) of per-seed aggregates; CI = bootstrap 2000 (seed 0) of per-image metrics averaged
over the seeds available for BOTH configs of a pair (objects: per-object hit rate averaged over seeds, cluster bootstrap);
bootstrap unit: image (msrs, fmb), scene cluster (m3fdN); objects clustered by image (msrs, fmb) / scene cluster (m3fdN).
false_hot / hot_frac / hot_precision on new domains: only images whose GT has >= 1 EVAL-v1 blob (D23); MSRS: all images (as D20).
Holm across rules vs R2, separately for recall person and false_hot (two-sided bootstrap p = 2 min(P(d<=0), P(d>=0)))."""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT, now

EVAL = ROOT / "P4" / "P7" / "eval"; OUT = ROOT / "P4" / "P7" / "stats"
IMG_M = ["pearson", "dists", "lpips", "psnr", "ssim", "mef1_stretch", "hot_frac", "hot_precision", "false_hot_per_img",
         "false_hot_on_lamp", "c_kept", "c_leak", "c_hall", "c_lost", "mean_int"]
BLOB_M = {"hot_frac", "hot_precision", "false_hot_per_img", "false_hot_on_lamp"}
RULES = ["B", "Bp"] + [f"E1_a{a:.1f}" for a in np.round(np.arange(0.1, 1.01, 0.1), 1) if abs(a - 0.5) > 1e-9 and a < 1] + \
        [f"E2{v}-{g}" for v in "abc" for g in ("TG", "R2")] + ["E3_p1", "E3_pinf", "E4-TG", "E4-R2"]
NB = 2000


def fnum(x):
    try:
        v = float(x); return v if v == v else None
    except (TypeError, ValueError):
        return None


def load(dom):
    img, obj = [], []
    for d in sorted((EVAL / dom).iterdir()):
        if (d / "per_image.csv").exists():
            img += list(csv.DictReader(open(d / "per_image.csv", encoding="utf-8")))
        if (d / "per_object.csv").exists():
            obj += list(csv.DictReader(open(d / "per_object.csv", encoding="utf-8")))
    return img, obj


def clusters(dom):
    if dom == "m3fdN":
        return {Path(r["file"]).stem: r["cluster"] for r in csv.DictReader(open(ROOT / "data" / "M3FD_v2" / "eval_set.csv", encoding="utf-8"))}
    return None


def zs_names(dom):
    if dom != "fmb":
        return None
    return {Path(r["file"]).stem for r in csv.DictReader(open(ROOT / "data" / "FMB_v2" / "eval_set.csv", encoding="utf-8")) if r["zs"] == "True"}


class Data:
    def __init__(self, dom, subset=None):
        self.dom = dom
        img, obj = load(dom)
        if subset is not None:
            img = [r for r in img if r["name"] in subset]; obj = [r for r in obj if r["stem"] in subset]
        self.cl = clusters(dom)
        # I[cfg][seed][name] = row ; O[cfg][seed][(stem,obj)] = row
        self.I = defaultdict(lambda: defaultdict(dict)); self.O = defaultdict(lambda: defaultdict(dict))
        for r in img:
            self.I[r["config"]][r["seed"]][r["name"]] = r
        for r in obj:
            self.O[r["config"]][r["seed"]][(r["stem"], r["obj"])] = r
        # ens configs: k = 1 aliases from seed 42
        for a, b in (("TG-ens-1", "TG"), ("Bp-ens-1", "Bp"), ("R2-1", "R2")):
            if "42" in self.I.get(b, {}):
                self.I[a]["ens"] = self.I[b]["42"]; self.O[a]["ens"] = self.O[b]["42"]

    def seeds(self, cfg):
        return sorted(self.I[cfg].keys())

    def valid(self, row, m):
        if m in BLOB_M and self.dom != "msrs":
            return int(row["n_blobs_gt"]) > 0
        return True

    def seed_agg(self, cfg, seed, m):
        rows = [r for r in self.I[cfg][seed].values() if self.valid(r, m)]
        v = [fnum(r.get(m)) for r in rows]; v = [x for x in v if x is not None]
        return float(np.mean(v)) if v else None

    def seed_recall(self, cfg, seed, cls):
        o = [r for r in self.O[cfg][seed].values() if r["cls"] == cls and r["gt_hot"] == "True"]
        return (sum(r["pred_hot"] == "True" for r in o) / len(o)) if o else None

    # ---- paired, seed-averaged
    def common_seeds(self, a, b, m=None):
        s = [k for k in self.seeds(a) if k in self.I[b]]
        if m in ("dists", "lpips"):
            s = [k for k in s if any(fnum(r.get(m)) is not None for r in self.I[a][k].values()) and any(fnum(r.get(m)) is not None for r in self.I[b][k].values())]
        return s

    def img_avg(self, cfg, seeds, m):
        out = {}
        for n in set.intersection(*[set(self.I[cfg][k]) for k in seeds]) if seeds else set():
            v = [fnum(self.I[cfg][k][n].get(m)) for k in seeds if self.valid(self.I[cfg][k][n], m)]
            v = [x for x in v if x is not None]
            if v and len(v) == len(seeds):
                out[n] = float(np.mean(v))
        return out

    def obj_avg(self, cfg, seeds, cls):
        out = {}
        for key in set.intersection(*[set(self.O[cfg][k]) for k in seeds]) if seeds else set():
            r0 = self.O[cfg][seeds[0]][key]
            if r0["cls"] != cls or r0["gt_hot"] != "True":
                continue
            out[key] = float(np.mean([self.O[cfg][k][key]["pred_hot"] == "True" for k in seeds]))
        return out

    def unit(self, name):
        return self.cl[name] if self.cl else name


def boot(units, values_by_unit, nb=NB, ratio=None):
    """values_by_unit: unit -> list of values (mean over all values); ratio: unit -> (num list) for recall-like means."""
    U = sorted(values_by_unit)
    if not U:
        return None, None, None, []
    allv = [x for u in U for x in values_by_unit[u]]
    est = float(np.mean(allv))
    rng = np.random.default_rng(0); bs = []
    sums = np.array([np.sum(values_by_unit[u]) for u in U]); cnts = np.array([len(values_by_unit[u]) for u in U])
    for _ in range(nb):
        j = rng.integers(0, len(U), len(U))
        c = cnts[j].sum()
        if c:
            bs.append(sums[j].sum() / c)
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return est, float(lo), float(hi), bs


def pair_delta(D, a, b, m):
    """Δ = a − b on the metric m, seed-averaged over common seeds; returns (est, lo, hi, p2, n_units, seeds)."""
    if m.startswith("recall_"):
        cls = m.split("_", 1)[1]
        s = D.common_seeds(a, b)
        oa, ob = D.obj_avg(a, s, cls), D.obj_avg(b, s, cls)
        keys = [k for k in oa if k in ob]
        vb = defaultdict(list)
        for k in keys:
            vb[D.unit(k[0])].append(oa[k] - ob[k])
    else:
        s = D.common_seeds(a, b, m)
        ia, ib = D.img_avg(a, s, m), D.img_avg(b, s, m)
        vb = defaultdict(list)
        for n in ia:
            if n in ib:
                vb[D.unit(n)].append(ia[n] - ib[n])
    est, lo, hi, bs = boot(None, vb)
    if est is None:
        return None, None, None, None, 0, s
    bs = np.array(bs); p2 = float(min(1.0, 2 * min((bs <= 0).mean(), (bs >= 0).mean())))
    return est, lo, hi, p2, len(vb), s


def holm(ps):
    """ps: dict name -> p; returns adjusted p (Holm step-down)."""
    items = sorted((p, k) for k, p in ps.items() if p is not None)
    m = len(items); adj = {}; run = 0.0
    for i, (p, k) in enumerate(items):
        run = max(run, min(1.0, (m - i) * p)); adj[k] = run
    return adj


def main(dom, subset_name=None):
    subset = zs_names(dom) if subset_name == "ZS" else None
    D = Data(dom, subset)
    tag = dom + (f"_{subset_name}" if subset_name else "")
    od = OUT / tag; od.mkdir(parents=True, exist_ok=True)
    cfgs = [c for c in D.I if c not in ("E1_a0.5",)]
    # ---- per seed
    ps_rows = []
    for c in sorted(cfgs):
        for k in D.seeds(c):
            for m in IMG_M:
                v = D.seed_agg(c, k, m)
                if v is not None:
                    ps_rows.append({"domain": tag, "config": c, "seed": k, "metric": m, "value": v})
            for cls in ("person", "vehicle"):
                v = D.seed_recall(c, k, cls)
                if v is not None:
                    ps_rows.append({"domain": tag, "config": c, "seed": k, "metric": f"recall_{cls}", "value": v})
    with open(od / "per_seed.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["domain", "config", "seed", "metric", "value"]); w.writeheader(); w.writerows(ps_rows)
    MET = ["recall_person", "recall_vehicle", "pearson", "dists", "false_hot_per_img", "psnr", "ssim", "lpips", "hot_frac",
           "hot_precision", "mef1_stretch", "c_kept", "c_leak", "c_hall", "c_lost", "false_hot_on_lamp"]
    agg = defaultdict(list)
    for r in ps_rows:
        if r["seed"] != "ens":
            agg[(r["config"], r["metric"])].append(r["value"])
        else:
            agg[(r["config"], r["metric"])].append(r["value"])
    main_rows = []
    for c in sorted(cfgs):
        row = {"domain": tag, "config": c, "n_seeds": len(D.seeds(c)), "seeds": " ".join(D.seeds(c))}
        for m in MET:
            v = agg.get((c, m), [])
            row[m] = f"{np.mean(v):.4f} ± {np.std(v, ddof=1):.4f}" if len(v) > 1 else (f"{v[0]:.4f}" if v else "")
            row[f"{m}__n"] = len(v)
        main_rows.append(row)
    with open(od / "main_table.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(main_rows[0])); w.writeheader(); w.writerows(main_rows)
    # ---- deltas, criteria, Holm
    PM = ["recall_person", "recall_vehicle", "pearson", "dists", "false_hot_per_img", "psnr", "lpips", "hot_frac"]
    crit, dl = [], []
    comps = [c for c in cfgs if c not in ("TG",) and not c.startswith(("TG-ens", "Bp-ens", "R2-")) and c != "E5"]
    deltas = {}
    for c in comps:
        for ref in ("TG", "R2"):
            if c == ref or ref not in D.I:
                continue
            for m in PM:
                est, lo, hi, p2, nu, s = pair_delta(D, c, ref, m)
                deltas[(c, ref, m)] = (est, lo, hi, p2, nu, s)
                if est is not None:
                    dl.append({"domain": tag, "config": c, "ref": ref, "metric": m, "delta": est, "ci_lo": lo, "ci_hi": hi, "p_boot": p2,
                               "n_units": nu, "seeds": " ".join(s)})
    # E5 / E7 registered comparisons (D24): equal sample count R2-1 vs TG-ens-2 / Bp-ens-2; E5 vs R2-K4; k-ensembles vs R2-1
    for a, b in (("R2-1", "TG-ens-2"), ("R2-1", "Bp-ens-2"), ("E5", "R2-K4"), ("R2-2", "R2-1"), ("R2-4", "R2-1"), ("R2-10", "R2-1"),
                 ("TG-ens-2", "TG-ens-1"), ("TG-ens-10", "TG-ens-1"), ("R2-10", "TG-ens-10"), ("E5", "TG-ens-4"), ("R2-K4", "TG-ens-4"),
                 ("Bp-ens-10", "Bp-ens-1")) + tuple((f"E6_{b}_t{t}", "B") for b in ("TG", "R2B") for t in (200, 400, 600)):
        if a in D.I and b in D.I:
            for m in PM:
                est, lo, hi, p2, nu, s = pair_delta(D, a, b, m)
                if est is not None:
                    dl.append({"domain": tag, "config": a, "ref": b, "metric": m, "delta": est, "ci_lo": lo, "ci_hi": hi, "p_boot": p2,
                               "n_units": nu, "seeds": " ".join(s)})
    with open(od / "deltas.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(dl[0])); w.writeheader(); w.writerows(dl)
    g = lambda c, r, m: deltas.get((c, r, m), (None,) * 6)
    for c in comps:
        rp, dp, dd, df = g(c, "TG", "recall_person"), g(c, "TG", "pearson"), g(c, "TG", "dists"), g(c, "TG", "false_hot_per_img")
        c1 = rp[0] is not None and rp[0] >= 0.05 and rp[1] > 0
        c2 = dp[0] is not None and dp[1] >= -0.01
        c3 = dd[0] is not None and dd[0] <= 0.01
        c4 = df[0] is not None and df[0] <= 1.5
        r = {"domain": tag, "config": c, "c1": c1, "c2": c2, "c3": c3, "c4": c4, "all_1_4": bool(c1 and c2 and c3 and c4)}
        if c != "R2" and "R2" in D.I:
            q, qp, qd, qf = g(c, "R2", "recall_person"), g(c, "R2", "pearson"), g(c, "R2", "dists"), g(c, "R2", "false_hot_per_img")
            i_ok = (q[0] is not None and q[0] >= 0.02 and q[1] > 0) or (qf[0] is not None and qf[0] <= -0.3 and qf[2] < 0)
            ii_ok = (qp[0] is not None and qp[1] >= -0.01) and (qd[0] is None or qd[0] <= 0.005) and (q[0] is not None and q[1] >= -0.03)
            r.update({"c5_i": bool(i_ok), "c5_ii": bool(ii_ok), "c5_better_than_R2": bool(i_ok and ii_ok), "dists_vs_R2_available": qd[0] is not None})
        crit.append(r)
    with open(od / "criteria.csv", "w", newline="", encoding="utf-8") as f:
        keys = sorted({k for r in crit for k in r}, key=lambda k: list(crit[-1].keys()).index(k) if k in crit[-1] else 99)
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(crit)
    hr = []
    for m in ("recall_person", "false_hot_per_img"):
        ps = {c: deltas[(c, "R2", m)][3] for c in comps if c not in ("R2", "B", "Bp") and (c, "R2", m) in deltas and not c.startswith(("TG-ens", "Bp-ens", "R2-", "E6_"))}
        adj = holm(ps)
        for c, p in ps.items():
            hr.append({"domain": tag, "metric": m, "config": c, "delta_vs_R2": deltas[(c, "R2", m)][0], "p_boot": p, "p_holm": adj.get(c)})
    with open(od / "holm.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["domain", "metric", "config", "delta_vs_R2", "p_boot", "p_holm"]); w.writeheader(); w.writerows(hr)
    strata(D, od, tag)
    print(now(), tag, "configs", len(cfgs), "rows", len(ps_rows), "deltas", len(dl))


def strata(D, od, tag):
    """D25 strata on person recall (pooled over common seeds of TG and each config): size tertile, class, TG caught/missed,
    near lamp, RGB brightness tertile; win/loss per image on pearson and person recall."""
    rows = []
    cfgs = [c for c in ("B", "R2", "E2c-R2", "E2c-TG", "E3_p1", "E4-R2") if c in D.O]
    s = [k for k in D.seeds("TG") if all(k in D.O[c] for c in cfgs)]
    if not s:
        return
    tg = D.O["TG"]
    keys = [k for k in tg[s[0]] if tg[s[0]][k]["gt_hot"] == "True"]
    areas = sorted(float(tg[s[0]][k]["area"]) for k in keys if tg[s[0]][k]["cls"] == "person")
    t1, t2 = (np.percentile(areas, [100 / 3, 200 / 3]) if areas else (0, 0))
    ymean = {}
    for k in s:
        for n, r in D.I["TG"][k].items():
            ymean[n] = float(r["Ymean_rgb"])
    yv = sorted(ymean.values()); y1, y2 = np.percentile(yv, [100 / 3, 200 / 3])

    def strata_of(key, seed):
        r = tg[seed][key]; a = float(r["area"])
        out = [("class", r["cls"]), ("near_lamp", "lt10px" if r["near_lamp"] == "True" else "ge10px"),
               ("tg_caught", "caught" if r["pred_hot"] == "True" else "missed"),
               ("rgb_brightness", "T1" if ymean.get(key[0], 0) <= y1 else ("T2" if ymean.get(key[0], 0) <= y2 else "T3"))]
        if r["cls"] == "person":
            out.append(("size_person", "small" if a <= t1 else ("medium" if a <= t2 else "large")))
        return out
    acc = defaultdict(lambda: [0, 0])
    for k in s:
        for key in keys:
            if key not in tg[k]:
                continue
            for stv in strata_of(key, k):
                for c in ["TG"] + cfgs:
                    if key in D.O[c][k]:
                        a_ = acc[(stv, c)]; a_[0] += D.O[c][k][key]["pred_hot"] == "True"; a_[1] += 1
    for (stv, c), (h, n) in sorted(acc.items()):
        rows.append({"domain": tag, "stratum": stv[0], "level": stv[1], "config": c, "recall": h / n if n else "", "n_obj_seed": n})
    # win/loss per image vs TG (seed-averaged)
    for c in cfgs:
        for m in ("pearson",):
            ss = D.common_seeds(c, "TG", m); ia, ib = D.img_avg(c, ss, m), D.img_avg("TG", ss, m)
            d = [ia[n] - ib[n] for n in ia if n in ib]
            rows.append({"domain": tag, "stratum": "win_loss_pearson", "level": "win/tie/loss", "config": c,
                         "recall": f"{sum(x > 1e-9 for x in d)}/{sum(abs(x) <= 1e-9 for x in d)}/{sum(x < -1e-9 for x in d)}", "n_obj_seed": len(d)})
    with open(od / "strata.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["domain", "stratum", "level", "config", "recall", "n_obj_seed"]); w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
