"""CP3 C3 / C2-H3 (new file; cp2_mech.py imported, NOT modified): mechanism of R2 (blob survival by group TG-only / B-only /
both, false vs real) on other domains, with the CP2 definitions unchanged (cp2_mech.classify / units / boot_ratio).
Rules checked: R2, E1_a0.3, E1_a0.7, E2c-R2 (as CP2) + E8_k3 (exploratory, D29).
Bootstrap 2000 seed 0 over images (msrs, fmb, fmb7) or 10-s / scene clusters (kaistN, m3fdN), ratio estimator.
  run TAG SEED          TAG in fmb, fmb7, m3fdN, kaistN  -> P4/P7/stats_cp3/mech/<tag>/units_s<seed>.csv
  summarize TAG         -> P4/P7/stats_cp3/mech/<tag>/mech_survival.csv, mech_survival_diff.csv, mech_counts.csv
                           (TAG msrs reads the CP2 units P4/P7/stats/msrs/mech_parts, without E8_k3)"""
import csv, sys, time
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
import cp3_eval as C3   # Domain patch for kaistN
import cp1_eval as E
import cp2_mech as M
import fusion_rules as F
import e8_cp3 as E8
from struct_eval import load_gray
from cp3_common import ROOT, now

OUT = ROOT / "P4" / "P7" / "stats_cp3" / "mech"
RULES = ["R2", "E1_a0.3", "E1_a0.7", "E2c-R2", "E8_k3"]
GROUPS = M.GROUPS; NB = 2000


def run(tag, seed):
    dom = "fmb" if tag == "fmb7" else tag
    D = E.Domain(dom); od = OUT / tag; od.mkdir(parents=True, exist_ok=True)
    tgd, bd = C3.C2.tg_dir(dom, seed, tag == "fmb7"), E.b_dir(dom, seed)
    rows = []; t0 = time.time()
    for s in D.names:
        if not ((tgd / f"{s}.png").exists() and (bd / f"{s}.png").exists()):
            continue
        it = D.item(s); g = it["g"]
        tg_u8, b_u8 = load_gray(tgd / f"{s}.png", 256), load_gray(bd / f"{s}.png", 256)
        tg, b = tg_u8.astype(np.float64), b_u8.astype(np.float64)
        bp = F.tone_match(b, tg); r2 = 0.5 * tg + 0.5 * bp
        m = F.e2_mask(tg, b, bp, it["rgb256"], "c", it["L"])
        fused = {"R2": F.to_u8(r2), "E1_a0.3": F.to_u8(F.e1(tg, bp, 0.3)), "E1_a0.7": F.to_u8(F.e1(tg, bp, 0.7)),
                 "E2c-R2": F.to_u8(m * bp + (1 - m) * r2), "E8_k3": F.to_u8(E8.e8(tg, bp, 3.0)[0])}
        ct, cb = M.classify(tg_u8, g), M.classify(F.to_u8(bp), g)
        cf = {k: M.classify(v, g) for k, v in fused.items()}
        for cls, real in (("false", False), ("real", True)):
            us = M.units([x for x, r in ct if r == real], [x for x, r in cb if r == real])
            fb = {k: [x for x, r in v if r == real] for k, v in cf.items()}
            for grp, reg in us:
                row = {"seed": seed, "name": s, "cls": cls, "group": grp, "area": int(reg.sum()), "on_lamp": bool((reg & it["L"]).any())}
                for k in RULES:
                    row[k] = int(any((x & reg).any() for x in fb[k]))
                rows.append(row)
    with open(od / f"units_s{seed}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["seed", "name", "cls", "group", "area", "on_lamp"] + RULES); w.writeheader(); w.writerows(rows)
    print(now(), "mech", tag, seed, "units", len(rows), f"{time.time() - t0:.0f}s", flush=True)


def unit_map(tag):
    f = {"m3fdN": ROOT / "data" / "M3FD_v2" / "eval_set.csv", "kaistN": ROOT / "data" / "KAIST_v2" / "eval_set.csv"}.get(tag)
    if f is None:
        return None
    return {Path(r["file"]).stem: r["cluster"] for r in csv.DictReader(open(f, encoding="utf-8"))}


def summarize(tag):
    src = ROOT / "P4" / "P7" / "stats" / "msrs" / "mech_parts" if tag == "msrs" else OUT / tag
    rows = []
    for p in sorted(src.glob("units_s*.csv")):
        rows += list(csv.DictReader(open(p, encoding="utf-8")))
    rules = [k for k in RULES if rows and k in rows[0]]
    um = unit_map(tag)
    key = (lambda n: um[n]) if um else (lambda n: n)
    seeds = sorted({r["seed"] for r in rows}); units_ = sorted({key(r["name"]) for r in rows}); ix = {u: i for i, u in enumerate(units_)}
    surv, cnt, diff = [], [], []
    for cls in ("false", "real"):
        nd = {}
        for grp in GROUPS:
            sel = [r for r in rows if r["cls"] == cls and r["group"] == grp]
            den = np.zeros(len(units_))
            for r in sel:
                den[ix[key(r["name"])]] += 1
            cnt.append({"domain": tag, "cls": cls, "group": grp, "n_units": len(sel), "units_per_img_seed": len(sel) / max(1, len({r['name'] for r in rows}) * len(seeds)),
                        "frac_on_lamp": float(np.mean([r["on_lamp"] == "True" for r in sel])) if sel else ""})
            for k in rules:
                num = np.zeros(len(units_))
                for r in sel:
                    num[ix[key(r["name"])]] += int(r[k])
                est, lo, hi, _ = M.boot_ratio(num, den)
                surv.append({"domain": tag, "cls": cls, "group": grp, "rule": k, "survival": est, "ci_lo": lo, "ci_hi": hi, "n_units": len(sel),
                             "seeds": " ".join(seeds), "n_boot_units": len(units_), "boot_unit": "cluster" if um else "image"})
                nd[(grp, k)] = (num, den)
        for k in rules:
            rng = np.random.default_rng(0); bs = defaultdict(list)
            for _ in range(NB):
                j = rng.integers(0, len(units_), len(units_))
                v = {g_: nd[(g_, k)][0][j].sum() / max(nd[(g_, k)][1][j].sum(), 1e-12) for g_ in GROUPS}
                bs["TG-only"].append(v["both"] - v["TG-only"]); bs["B-only"].append(v["both"] - v["B-only"])
                sn = nd[("TG-only", k)][0][j].sum() + nd[("B-only", k)][0][j].sum(); sd = nd[("TG-only", k)][1][j].sum() + nd[("B-only", k)][1][j].sum()
                bs["single"].append(v["both"] - sn / max(sd, 1e-12))
            for single in ("TG-only", "B-only", "single"):
                if single == "single":
                    n_ = nd[("TG-only", k)][0].sum() + nd[("B-only", k)][0].sum(); d_ = nd[("TG-only", k)][1].sum() + nd[("B-only", k)][1].sum()
                else:
                    n_, d_ = nd[(single, k)][0].sum(), nd[(single, k)][1].sum()
                bd_ = nd[("both", k)][1].sum()
                est = (nd[("both", k)][0].sum() / bd_ - n_ / d_) if bd_ and d_ else None
                diff.append({"domain": tag, "cls": cls, "rule": k, "contrast": f"both - {single}", "delta": est,
                             "ci_lo": float(np.nanpercentile(bs[single], 2.5)), "ci_hi": float(np.nanpercentile(bs[single], 97.5)),
                             "seeds": " ".join(seeds), "boot_unit": "cluster" if um else "image"})
    od = OUT / tag; od.mkdir(parents=True, exist_ok=True)
    for fn, data in (("mech_survival.csv", surv), ("mech_counts.csv", cnt), ("mech_survival_diff.csv", diff)):
        with open(od / fn, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    print(now(), "summarize", tag, len(rows), "units, seeds", seeds)


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run(sys.argv[2], int(sys.argv[3]))
    else:
        summarize(sys.argv[2])
