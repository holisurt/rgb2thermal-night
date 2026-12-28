"""CP5 statistics (new file; cp1_stats / cp3_stats imported, NOT modified; same D25 rules: mean ± sd over seeds, bootstrap 2000 seed 0,
unit image (MSRS, FMB) / cluster (M3FD-N, KAIST-N, LLVIP-N), false_hot only on images with >= 1 GT blob (not MSRS), (config, seed)
pairs with all images only). Rows: CP1-CP3 roots (P4/P7/eval, eval_cp2, eval_cp3) + P4/P9/eval (later root wins on duplicates).
  python cp5_stats.py TAG   -> P4/P9/stats/<tag>/{per_seed, main_table, deltas, criteria, holm, strata, levels}.csv (cp3_stats.main)
Library: e7_pairs (D32 disjoint pairs), v3 features a1 / Δ_img / gate G_tau (D31/#39 definitions), boot_spearman."""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
import cp3_stats as S3   # noqa: E402  (patches cp1_stats.load / clusters)
import cp1_stats as S    # noqa: E402
from cp5_common import ROOT, P9, now   # noqa: E402

P7 = ROOT / "P4" / "P7"; EV9 = P9 / "eval"; OUT = P9 / "stats"
TAGS = ["msrs", "fmb", "fmb7", "m3fdN", "kaistN", "llvipN", "llvipN10"]
for t in TAGS:
    S3.ROOTS[t] = [P7 / r / t for r in ("eval", "eval_cp2", "eval_cp3")] + [EV9 / t]
S3.OUT = OUT
_cl3 = S3.clusters3


def clusters5(dom):
    if dom in ("llvipN", "llvipN10"):
        return {Path(r["file"]).stem: r["cluster"] for r in csv.DictReader(open(ROOT / "data" / "LLVIP_v2" / "eval_set.csv", encoding="utf-8"))}
    return _cl3(dom)


S.clusters = clusters5
S3.clusters3 = clusters5
_load3 = S3.load_cp2


def load5(tag):
    """cp3_stats loader + D32 pair rows (seed 'p<i>_<j>', written by cp5_eval pair as TG-ens-2 / Bp-ens-2) renamed to
    'TG-ens-2 (pair)' / 'Bp-ens-2 (pair)', so they never mix with the k-seed ensemble rows (seed 'ens') in per_seed / levels / F_ens."""
    img, obj = _load3(tag)
    for r in img + obj:
        if r["seed"].startswith("p"):
            r["config"] = r["config"] + " (pair)"
    return img, obj


S.load = load5
TAU = json.loads((ROOT / "P4" / "P8" / "v3" / "tau_star.json").read_text(encoding="utf-8"))["tau_star"]   # 0.2224, fixed (D31/D32)
PAIRS = [(42, 43), (44, 45), (46, 47), (48, 49), (50, 51)]
NB = 2000
_DATA = {}


def data(tag, subset=None):
    k = (tag, tuple(sorted(subset)) if subset else None)
    if k not in _DATA:
        D = S.Data(tag, subset); D.cl = S.clusters("fmb" if tag == "fmb7" else tag); _DATA[k] = D
    return _DATA[k]


def fnum(x):
    return S.fnum(x)


def boot_units(vb):
    est, lo, hi, bs = S.boot(None, vb)
    if est is None:
        return None, None, None, None, 0
    bs = np.array(bs); p2 = float(min(1.0, 2 * min((bs <= 0).mean(), (bs >= 0).mean())))
    return est, lo, hi, p2, len(vb)


# ------------------------------------------------------------------ D32 E7 with disjoint pairs
def pair_delta(D, pairs, ref, m, assign="first"):
    """Δ = R2-1 − ref-ens-2 per image (or per hot object for recall_*), averaged over the pairs; ref in {'TG-ens-2', 'Bp-ens-2'}.
    pair (i, j): R2-1 = R2 seed i (assign='first', D32) or mean of R2 seed i and R2 seed j (assign='both', #41 H10);
    ref = rows with seed 'p<i>_<j>' (cp5_eval pair). Returns est, lo, hi, p2, n_units, pairs used."""
    per = defaultdict(list); used = []
    ref = ref if ref.endswith(" (pair)") else ref + " (pair)"
    for i, j in pairs:
        lab = f"p{i}_{j}"
        r2s = [str(i)] if assign == "first" else [str(i), str(j)]
        if lab not in D.I.get(ref, {}) or any(s not in D.I.get("R2", {}) for s in r2s):
            continue
        used.append((i, j))
        if m.startswith("recall_"):
            cls = m.split("_", 1)[1]
            a, b = D.obj_avg("R2", r2s, cls), D.obj_avg(ref, [lab], cls)
        else:
            a, b = D.img_avg("R2", r2s, m), D.img_avg(ref, [lab], m)
        for k in a:
            if k in b:
                per[k].append(a[k] - b[k])
    vb = defaultdict(list)
    for k, v in per.items():
        if len(v) == len(used):
            vb[D.unit(k[0] if isinstance(k, tuple) else k)].append(float(np.mean(v)))
    est, lo, hi, p2, nu = boot_units(vb)
    return est, lo, hi, p2, nu, used


# ------------------------------------------------------------------ V3 (#39 definitions; tau fixed)
def a1_feat(tag, seeds):
    """name -> mean over seeds of a1 = pearson(TG, to_u8(tone_match(B, TG))) at 256 px (as v3_cp4a.feat)."""
    import os
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    import cp5_eval as CE   # Domain / dir patches (llvipN, kaistN)
    import fusion_rules as F
    from struct_eval import load_gray
    dom = "fmb" if tag == "fmb7" else tag
    Dm = CE.E.Domain(dom); acc = defaultdict(list)
    cache = P9 / "v3" / "feat"; cache.mkdir(parents=True, exist_ok=True)
    for sd in seeds:
        f = cache / f"{tag}_s{sd}.csv"
        if not f.exists():
            tgd, bd = CE.C3.C2.tg_dir(dom, sd, tag == "fmb7"), CE.E.b_dir(dom, sd)
            rows = []
            for s in Dm.names:
                if not ((tgd / f"{s}.png").exists() and (bd / f"{s}.png").exists()):
                    continue
                tg_u8, b_u8 = load_gray(tgd / f"{s}.png", 256), load_gray(bd / f"{s}.png", 256)
                bp = F.to_u8(F.tone_match(b_u8.astype(np.float64), tg_u8.astype(np.float64)))
                x, y = tg_u8.astype(np.float64).ravel(), bp.astype(np.float64).ravel()
                rows.append({"name": s, "a1": float(np.corrcoef(x, y)[0, 1]) if x.std() > 0 and y.std() > 0 else float("nan")})
            with open(f, "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=["name", "a1"]); w.writeheader(); w.writerows(rows)
        for r in csv.DictReader(open(f, encoding="utf-8")):
            v = float(r["a1"])
            if v == v:
                acc[r["name"]].append(v)
    return {n: float(np.mean(v)) for n, v in acc.items() if len(v) == len(seeds)}


def seeds_full(D):
    return [s for s in sorted(D.I.get("B", {})) if s != "ens" and all(s in D.I.get(c, {}) for c in ("TG", "R2"))]


def delta_img(D, ss):
    names = set.intersection(*[set(D.I[c][s]) for c in ("TG", "B", "R2") for s in ss])
    out = {}
    for n in names:
        v = []
        for s in ss:
            p = [fnum(D.I[c][s][n]["pearson"]) for c in ("R2", "TG", "B")]
            if None not in p:
                v.append(p[0] - max(p[1], p[2]))
        if len(v) == len(ss):
            out[n] = float(np.mean(v))
    return out


def boot_spearman(D, x, y):
    from scipy.stats import spearmanr
    names = sorted(n for n in y if n in x and x[n] == x[n])
    U = defaultdict(list)
    for n in names:
        U[D.unit(n)].append(n)
    keys = sorted(U)
    est = float(spearmanr([x[n] for n in names], [y[n] for n in names]).correlation)
    rng = np.random.default_rng(0); bs = []
    for _ in range(NB):
        j = rng.integers(0, len(keys), len(keys))
        nn = [n for k in j for n in U[keys[k]]]
        xs, ys = [x[n] for n in nn], [y[n] for n in nn]
        if np.std(xs) > 0 and np.std(ys) > 0:
            bs.append(float(spearmanr(xs, ys).correlation))
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return {"spearman": est, "lo": float(lo), "hi": float(hi), "n_images": len(names), "n_units": len(keys)}


def add_gate(D, a1, ss, tau=TAU, cfg="G"):
    for s in ss:
        D.I[cfg][s] = {}; D.O[cfg][s] = {}
        for n in D.I["R2"][s]:
            if n in a1 and n in D.I["B"][s]:
                D.I[cfg][s][n] = D.I["R2" if a1[n] >= tau else "B"][s][n]
        for key in D.O["R2"][s]:
            if key[0] in a1 and key in D.O["B"][s]:
                D.O[cfg][s][key] = D.O["R2" if a1[key[0]] >= tau else "B"][s][key]
    return D


def level(D, cfg, m, ss=None):
    ss = ss or [s for s in D.seeds(cfg) if s != "ens"]
    vb = defaultdict(list)
    if m.startswith("recall_"):
        for k, v in D.obj_avg(cfg, ss, m.split("_", 1)[1]).items():
            vb[D.unit(k[0])].append(v)
    else:
        for n, v in D.img_avg(cfg, ss, m).items():
            vb[D.unit(n)].append(v)
    est, lo, hi, _, nu = boot_units(vb)
    return est, lo, hi, nu


def h8(D, a1, ss):
    """#39 H8 parts with tau fixed: G − R2 pearson CI lo > 0; G − B false_hot CI hi < 0; recall G − (better of R2/B) CI lo >= −0.03."""
    add_gate(D, a1, ss)
    g = {}
    for ref in ("R2", "B"):
        for m in ("pearson", "false_hot_per_img", "recall_person", "dists"):
            g[(ref, m)] = S.pair_delta(D, "G", ref, m)
    lr, lb = level(D, "R2", "recall_person", ss)[0], level(D, "B", "recall_person", ss)[0]
    better = "R2" if (lr or 0) >= (lb or 0) else "B"
    c1 = g[("R2", "pearson")][1] is not None and g[("R2", "pearson")][1] > 0
    c2 = g[("B", "false_hot_per_img")][2] is not None and g[("B", "false_hot_per_img")][2] < 0
    rr = g[(better, "recall_person")]
    c3 = rr[1] is not None and rr[1] >= -0.03
    frac = float(np.mean([a1[n] >= TAU for n in a1])) if a1 else None
    return {"verdict": "ĐẠT" if (c1 and c2 and c3) else "KHÔNG ĐẠT", "parts": {"G−R2 pearson lo>0": c1, "G−B false_hot hi<0": c2,
            f"recall G−{better} lo≥−0.03": c3}, "deltas": {f"G−{k[0]} {k[1]}": v[:5] for k, v in g.items()}, "frac_R2": frac, "tau": TAU}


if __name__ == "__main__":
    S3.main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
