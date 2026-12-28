"""CP2 C1 (D27a, exploratory; TEST_LOG #33): mechanism of R2 on MSRS clean98, seeds 42-51. New file.
Definitions (EVAL-v1, unchanged): pred hot blobs = diag_eval_v2.hot_blobs(X) on the uint8 image; a blob is REAL if
hot_z(GT, blob) > 0.25 else FALSE (NaN = false), exactly as diag_eval_v2.prec_cols / false_hot_per_img.
(a) decomposition: blobs of TG and of B' (= to_u8(tone_match(B, TG)), the evaluated 'Bp'), per class (false / real).
    A TG blob and a B' blob of the same class are matched when their 3-px dilations (ellipse 7x7) overlap. Matched blobs are
    merged into connected groups -> unit 'both'; unmatched TG blobs -> 'TG-only'; unmatched B' blobs -> 'B-only'.
    A unit SURVIVES in a fused image F when F has a blob of the same class overlapping the unit's 3-px-dilated region.
    Rules: R2 (= E1 a0.5), E1_a0.3, E1_a0.7, E2c-R2 (fusion_rules, D24 definitions).
(b) amplitude: CP1 per_object rows (seed k): objects with gt_hot, TG pred_hot False, B pred_hot True; z of Bp vs z of R2.
(c) lamp: CP1 per_image rows: sum false_hot_on_lamp / sum false_hot_per_img per config.
CI: bootstrap 2000 (seed 0) over images (seeds pooled within an image), ratio estimator.
  run SEED      -> P4/P7/stats/msrs/mech_parts/units_s<SEED>.csv
  summarize     -> P4/P7/stats/msrs/mech_survival.csv, mech_survival_diff.csv, mech_counts.csv, mech_amplitude.csv,
                   mech_amplitude_points.csv, mech_lamp.csv"""
import csv, sys, time
from collections import defaultdict
from pathlib import Path
import numpy as np
import cv2
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
import cp1_eval as E
import fusion_rules as F
from diag_eval_v2 import hot_blobs, hot_z
from struct_eval import load_gray
from cp1_common import ROOT, now

OUT = ROOT / "P4" / "P7" / "stats" / "msrs"; PARTS = OUT / "mech_parts"
K3 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
RULES = ["R2", "E1_a0.3", "E1_a0.7", "E2c-R2"]
GROUPS = ["TG-only", "B-only", "both"]
NB = 2000


def dil(m):
    return cv2.dilate(m.astype(np.uint8), K3) > 0


def classify(x_u8, g):
    bl = hot_blobs(x_u8.astype(np.float64))
    z = hot_z(g.astype(np.float64), bl)
    return [(b, bool(v > 0.25)) for b, v in zip(bl, z)]


def units(tg_bl, bp_bl):
    """tg_bl, bp_bl: lists of masks (one class). -> list of (group, region mask)"""
    dt = [dil(b) for b in tg_bl]; db = [dil(b) for b in bp_bl]
    n1 = len(dt); adj = defaultdict(set)
    for i in range(n1):
        for j in range(len(db)):
            if (dt[i] & db[j]).any():
                adj[i].add(n1 + j); adj[n1 + j].add(i)
    allm = dt + db; seen = set(); out = []
    for s in range(len(allm)):
        if s in seen:
            continue
        comp, st = [], [s]
        seen.add(s)
        while st:
            u = st.pop(); comp.append(u)
            for v in adj[u]:
                if v not in seen:
                    seen.add(v); st.append(v)
        reg = np.zeros_like(allm[0])
        for u in comp:
            reg |= allm[u]
        has_t = any(u < n1 for u in comp); has_b = any(u >= n1 for u in comp)
        out.append(("both" if has_t and has_b else ("TG-only" if has_t else "B-only"), reg))
    return out


def run(seed):
    D = E.Domain("msrs"); PARTS.mkdir(parents=True, exist_ok=True)
    tgd, bd = E.tg_dir("msrs", seed), E.b_dir("msrs", seed)
    rows = []; t0 = time.time()
    for s in D.names:
        it = D.item(s); g = it["g"]
        tg_u8, b_u8 = load_gray(tgd / f"{s}.png", 256), load_gray(bd / f"{s}.png", 256)
        tg, b = tg_u8.astype(np.float64), b_u8.astype(np.float64)
        bp = F.tone_match(b, tg); r2 = 0.5 * tg + 0.5 * bp
        m = F.e2_mask(tg, b, bp, it["rgb256"], "c", it["L"])
        fused = {"R2": F.to_u8(r2), "E1_a0.3": F.to_u8(F.e1(tg, bp, 0.3)), "E1_a0.7": F.to_u8(F.e1(tg, bp, 0.7)),
                 "E2c-R2": F.to_u8(m * bp + (1 - m) * r2)}
        ct, cb = classify(tg_u8, g), classify(F.to_u8(bp), g)
        cf = {k: classify(v, g) for k, v in fused.items()}
        for cls, real in (("false", False), ("real", True)):
            us = units([x for x, r in ct if r == real], [x for x, r in cb if r == real])
            fb = {k: [x for x, r in v if r == real] for k, v in cf.items()}
            for grp, reg in us:
                row = {"seed": seed, "name": s, "cls": cls, "group": grp, "area": int(reg.sum()),
                       "on_lamp": bool((reg & it["L"]).any())}
                for k in RULES:
                    row[k] = int(any((x & reg).any() for x in fb[k]))
                rows.append(row)
    with open(PARTS / f"units_s{seed}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(now(), "mech seed", seed, "units", len(rows), f"{time.time() - t0:.0f}s", flush=True)


def boot_ratio(num, den, nb=NB):
    """num, den: arrays per image -> (est, lo, hi, bootstrap array)"""
    num, den = np.asarray(num, float), np.asarray(den, float)
    if den.sum() == 0:
        return None, None, None, None
    rng = np.random.default_rng(0); bs = np.empty(nb)
    for i in range(nb):
        j = rng.integers(0, len(num), len(num)); d = den[j].sum()
        bs[i] = num[j].sum() / d if d else np.nan
    return float(num.sum() / den.sum()), float(np.nanpercentile(bs, 2.5)), float(np.nanpercentile(bs, 97.5)), bs


def summarize():
    rows = []
    for p in sorted(PARTS.glob("units_s*.csv")):
        rows += list(csv.DictReader(open(p, encoding="utf-8")))
    seeds = sorted({r["seed"] for r in rows}); names = sorted({r["name"] for r in rows})
    ix = {n: i for i, n in enumerate(names)}
    surv, cnt, diff = [], [], []
    for cls in ("false", "real"):
        for grp in GROUPS:
            sel = [r for r in rows if r["cls"] == cls and r["group"] == grp]
            den = np.zeros(len(names))
            for r in sel:
                den[ix[r["name"]]] += 1
            cnt.append({"cls": cls, "group": grp, "n_units": len(sel), "units_per_img_seed": len(sel) / (len(names) * len(seeds)),
                        "frac_on_lamp": float(np.mean([r["on_lamp"] == "True" for r in sel])) if sel else "",
                        "median_area_px": float(np.median([int(r["area"]) for r in sel])) if sel else ""})
            for k in RULES:
                num = np.zeros(len(names))
                for r in sel:
                    num[ix[r["name"]]] += int(r[k])
                est, lo, hi, _ = boot_ratio(num, den)
                surv.append({"cls": cls, "group": grp, "rule": k, "survival": est, "ci_lo": lo, "ci_hi": hi, "n_units": len(sel),
                             "seeds": len(seeds), "n_images": len(names), "label": "exploratory (D27a)"})
        # both - single, same bootstrap resamples
        for k in RULES:
            nd = {}
            for grp in GROUPS:
                num = np.zeros(len(names)); den = np.zeros(len(names))
                for r in rows:
                    if r["cls"] == cls and r["group"] == grp:
                        den[ix[r["name"]]] += 1; num[ix[r["name"]]] += int(r[k])
                nd[grp] = (num, den)
            rng = np.random.default_rng(0); bs = defaultdict(list)
            for _ in range(NB):
                j = rng.integers(0, len(names), len(names))
                v = {g_: nd[g_][0][j].sum() / max(nd[g_][1][j].sum(), 1e-12) for g_ in GROUPS}
                bs["TG-only"].append(v["both"] - v["TG-only"]); bs["B-only"].append(v["both"] - v["B-only"])
            for single in ("TG-only", "B-only"):
                est = nd["both"][0].sum() / nd["both"][1].sum() - nd[single][0].sum() / nd[single][1].sum()
                diff.append({"cls": cls, "rule": k, "contrast": f"both - {single}", "delta": est,
                             "ci_lo": float(np.percentile(bs[single], 2.5)), "ci_hi": float(np.percentile(bs[single], 97.5)),
                             "label": "exploratory (D27a)"})
    for fn, data in (("mech_survival.csv", surv), ("mech_counts.csv", cnt), ("mech_survival_diff.csv", diff)):
        with open(OUT / fn, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    amplitude(); lamp()
    print(now(), "summarize done", len(rows), "units")


def amplitude():
    """(b) objects TG missed (gt_hot, TG not hot) that B caught; z of Bp vs R2 (CP1 per_object rows, same seed)."""
    pts = []
    for k in range(42, 52):
        f = ROOT / "P4" / "P7" / "eval" / "msrs" / f"s{k}" / "per_object.csv"
        O = defaultdict(dict)
        for r in csv.DictReader(open(f, encoding="utf-8")):
            if r["config"] in ("TG", "B", "Bp", "R2"):
                O[(r["stem"], r["obj"])][r["config"]] = r
        for key, d in O.items():
            if len(d) < 4 or d["TG"]["gt_hot"] != "True" or d["TG"]["pred_hot"] == "True":
                continue
            pts.append({"seed": k, "stem": key[0], "obj": key[1], "cls": d["TG"]["cls"], "area": d["TG"]["area"],
                        "z_gt": float(d["TG"]["z_gt"]), "z_tg": float(d["TG"]["z_pred"]), "z_b": float(d["B"]["z_pred"]),
                        "z_bp": float(d["Bp"]["z_pred"]), "z_r2": float(d["R2"]["z_pred"]),
                        "b_caught": d["B"]["pred_hot"] == "True", "r2_caught": d["R2"]["pred_hot"] == "True"})
    with open(OUT / "mech_amplitude_points.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(pts[0])); w.writeheader(); w.writerows(pts)
    names = sorted({p["stem"] for p in pts}); ix = {n: i for i, n in enumerate(names)}
    res = []
    for sub, sel in (("TG-missed, B caught", [p for p in pts if p["b_caught"]]), ("TG-missed (all)", pts),
                     ("TG-missed, B caught, person", [p for p in pts if p["b_caught"] and p["cls"] == "person"])):
        zb = np.array([p["z_bp"] for p in sel]); zr = np.array([p["z_r2"] for p in sel]); zt = np.array([p["z_tg"] for p in sel])
        img = np.array([ix[p["stem"]] for p in sel])

        def stats(idx):
            b_, r_, t_ = zb[idx], zr[idx], zt[idx]
            slope = float((b_ @ r_) / (b_ @ b_)) if len(b_) else np.nan
            return {"ratio_median": float(np.median(r_ / b_)) if len(b_) else np.nan, "slope_through_0": slope,
                    "frac_r2_gt_0.25": float(np.mean(r_ > 0.25)) if len(b_) else np.nan,
                    "mean_z_bp": float(b_.mean()) if len(b_) else np.nan, "mean_z_r2": float(r_.mean()) if len(b_) else np.nan,
                    "mean_z_tg": float(t_.mean()) if len(b_) else np.nan,
                    "frac_b_caught": float(np.mean([sel[i]["b_caught"] for i in idx])) if len(idx) else np.nan}
        est = stats(np.arange(len(sel)))
        # least squares z_r2 = a z_bp + c z_tg
        A = np.stack([zb, zt], 1); coef = np.linalg.lstsq(A, zr, rcond=None)[0]
        rng = np.random.default_rng(0); bsd = defaultdict(list); groups = [np.where(img == i)[0] for i in range(len(names))]
        groups = [g_ for g_ in groups if len(g_)]
        for _ in range(NB):
            j = rng.integers(0, len(groups), len(groups)); idx = np.concatenate([groups[i] for i in j])
            for kk, v in stats(idx).items():
                bsd[kk].append(v)
        row = {"subset": sub, "n_obj_seed": len(sel), "n_images": len(groups), "fit_a_zbp": float(coef[0]), "fit_c_ztg": float(coef[1]),
               "label": "exploratory (D27a)"}
        for kk, v in est.items():
            row[kk] = v; row[kk + "_lo"] = float(np.nanpercentile(bsd[kk], 2.5)); row[kk + "_hi"] = float(np.nanpercentile(bsd[kk], 97.5))
        res.append(row)
    with open(OUT / "mech_amplitude.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)


def lamp():
    """(c) share of false hot blobs that touch the lamp region L, per config (CP1 per_image rows, 10 seeds)."""
    acc = defaultdict(lambda: defaultdict(lambda: [0.0, 0.0]))
    for k in range(42, 52):
        for r in csv.DictReader(open(ROOT / "P4" / "P7" / "eval" / "msrs" / f"s{k}" / "per_image.csv", encoding="utf-8")):
            if r["config"] in ("TG", "B", "Bp", "R2", "E2b-TG", "E2b-R2", "E2c-R2", "E1_a0.3", "E1_a0.7"):
                a = acc[r["config"]][r["name"]]; a[0] += float(r["false_hot_on_lamp"]); a[1] += float(r["false_hot_per_img"])
    res = []
    for c, d in acc.items():
        names = sorted(d); num = np.array([d[n][0] for n in names]); den = np.array([d[n][1] for n in names])
        est, lo, hi, _ = boot_ratio(num, den)
        res.append({"config": c, "frac_false_hot_on_lamp": est, "ci_lo": lo, "ci_hi": hi, "false_hot_on_lamp_per_img_seed": num.sum() / (len(names) * 10),
                    "false_hot_per_img_seed": den.sum() / (len(names) * 10), "n_images": len(names), "seeds": 10, "label": "exploratory (D27a)"})
    with open(OUT / "mech_lamp.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)


if __name__ == "__main__":
    if sys.argv[1] == "run":
        for sd in sys.argv[2:]:
            run(int(sd))
    else:
        summarize()
