"""CP4a V3 (D31, TEST_LOG #39): GT-free agreement between TG and B' as a predictor of when to fuse. CPU only, v2 images only.
  feat TAG SEED   a1 = pearson(TG, B'), a2 = Dice(hot mask TG, hot mask B'), a3 = single-source area share (cp2_mech.units over
                  ALL blobs, no GT) per image -> P4/P8/v3/feat/<tag>_s<seed>.csv   (B' = to_u8(tone_match(B, TG)), 256 px)
  tau             tau* on MSRS U FMB-TG10 (pooled images) -> P4/P8/v3/tau_grid.csv, tau_star.json; CHANGELOG + RUN_STATUS
  eval            H7 (Spearman a1 vs D_img, CI), a2/a3 (Holm, KAIST-N), G_tau* vs R2 and B (v2 stats code), H8 -> P4/P8/v3/*.csv
  figs            scatter a1 vs D_img per domain -> P4/P8/figs/v3_scatter.png
TAG in msrs, fmb (FMB-ALL TG10), fmb7 (FMB-ALL TG7), m3fdN, kaistN. Seeds: D31."""
import csv, json, sys, time
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P8\tools")
from cp4a_common import ROOT, P8, changelog, status, now, sha256, state_update  # noqa: E402

OUT = P8 / "v3"; FEAT = OUT / "feat"
SEEDS = {"msrs": list(range(42, 52)), "fmb": list(range(42, 49)), "fmb7": list(range(42, 49)), "m3fdN": [42, 43], "kaistN": [42, 43, 44, 45]}
TAGS = ["msrs", "fmb", "fmb7", "m3fdN", "kaistN"]
LABEL = {"msrs": "MSRS clean98", "fmb": "FMB-ALL · TG10", "fmb7": "FMB-ALL · TG7", "m3fdN": "M3FD-N", "kaistN": "KAIST-N"}
DEV = ["msrs", "fmb"]
NB = 2000


# ------------------------------------------------------------------ features
def feat(tag, seed):
    import cp3_eval as C3   # noqa: F401  (Domain patch for kaistN)
    import cp1_eval as E
    import cp2_mech as M
    import fusion_rules as F
    from diag_eval_v2 import hot_blobs
    from struct_eval import load_gray
    dom = "fmb" if tag == "fmb7" else tag
    D = E.Domain(dom)
    tgd, bd = C3.C2.tg_dir(dom, seed, tag == "fmb7"), E.b_dir(dom, seed)
    rows = []; t0 = time.time()
    for s in D.names:
        if not ((tgd / f"{s}.png").exists() and (bd / f"{s}.png").exists()):
            continue
        tg_u8, b_u8 = load_gray(tgd / f"{s}.png", 256), load_gray(bd / f"{s}.png", 256)
        tg, b = tg_u8.astype(np.float64), b_u8.astype(np.float64)
        bp_u8 = F.to_u8(F.tone_match(b, tg))
        x, y = tg_u8.astype(np.float64).ravel(), bp_u8.astype(np.float64).ravel()
        a1 = float(np.corrcoef(x, y)[0, 1]) if x.std() > 0 and y.std() > 0 else float("nan")
        bt = hot_blobs(tg_u8.astype(np.float64)); bb = hot_blobs(bp_u8.astype(np.float64))
        mt = np.zeros(tg_u8.shape, bool); mb = np.zeros(tg_u8.shape, bool)
        for m in bt:
            mt |= m
        for m in bb:
            mb |= m
        den = mt.sum() + mb.sum()
        a2 = float(2 * (mt & mb).sum() / den) if den else float("nan")
        us = M.units(bt, bb) if (bt or bb) else []
        tot = sum(int(r.sum()) for _, r in us); single = sum(int(r.sum()) for g, r in us if g != "both")
        a3 = float(single / tot) if tot else float("nan")
        rows.append({"tag": tag, "seed": seed, "name": s, "a1": a1, "a2": a2, "a3": a3, "n_blob_tg": len(bt), "n_blob_bp": len(bb),
                     "n_units": len(us)})
    FEAT.mkdir(parents=True, exist_ok=True)
    with open(FEAT / f"{tag}_s{seed}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(now(), "feat", tag, seed, len(rows), f"{time.time() - t0:.0f}s", flush=True)


def load_feat(tag):
    """-> name -> dict(a1, a2, a3) averaged over the D31 seeds (NaN ignored per feature); also n seeds per name"""
    acc = defaultdict(lambda: defaultdict(list))
    for sd in SEEDS[tag]:
        p = FEAT / f"{tag}_s{sd}.csv"
        if not p.exists():
            raise SystemExit(f"missing {p}")
        for r in csv.DictReader(open(p, encoding="utf-8")):
            for k in ("a1", "a2", "a3"):
                v = float(r[k])
                if v == v:
                    acc[r["name"]][k].append(v)
            acc[r["name"]]["_n"].append(1)
    out = {}
    for n, d in acc.items():
        if len(d["_n"]) == len(SEEDS[tag]):
            out[n] = {k: (float(np.mean(d[k])) if d[k] else float("nan")) for k in ("a1", "a2", "a3")}
    return out


# ------------------------------------------------------------------ outcomes (v2 stats code)
_DATA = {}


def data(tag):
    if tag not in _DATA:
        import cp3_stats as S3
        import cp1_stats as S
        _DATA[tag] = S.Data(tag)
        _ = S3
    return _DATA[tag]


def fnum(x):
    try:
        v = float(x); return v if v == v else None
    except (TypeError, ValueError):
        return None


def seeds_used(tag):
    D = data(tag)
    return [str(s) for s in SEEDS[tag] if all(str(s) in D.I[c] for c in ("TG", "B", "R2"))]


def delta_img(tag):
    """name -> mean over seeds of pearson(R2) - max(pearson(TG), pearson(B))"""
    D = data(tag); ss = seeds_used(tag)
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


def unit_of(tag):
    D = data(tag)
    return D.unit


def spearman(x, y):
    from scipy.stats import spearmanr
    return float(spearmanr(x, y).correlation)


def boot_spearman(tag, fx, dimg, key):
    names = sorted(n for n in dimg if n in fx and fx[n][key] == fx[n][key])
    U = defaultdict(list); u = unit_of(tag)
    for n in names:
        U[u(n)].append(n)
    keys = sorted(U); x = {n: fx[n][key] for n in names}
    est = spearman([x[n] for n in names], [dimg[n] for n in names])
    rng = np.random.default_rng(0); bs = []
    for _ in range(NB):
        j = rng.integers(0, len(keys), len(keys))
        nn = [n for k in j for n in U[keys[k]]]
        xs = [x[n] for n in nn]; ys = [dimg[n] for n in nn]
        if np.std(xs) > 0 and np.std(ys) > 0:
            bs.append(spearman(xs, ys))
    bs = np.array(bs); lo, hi = np.percentile(bs, [2.5, 97.5])
    p2 = float(min(1.0, 2 * min((bs <= 0).mean(), (bs >= 0).mean())))
    return {"tag": tag, "feature": key, "n_images": len(names), "n_units": len(keys), "spearman": est, "lo": float(lo), "hi": float(hi), "p2": p2}


def add_gate(tag, a1, tau, cfg="G"):
    """config cfg in Data(tag): per image R2 if a1 >= tau else B (same seed, same rows)."""
    D = data(tag)
    for s in seeds_used(tag):
        D.I[cfg][s] = {}; D.O[cfg][s] = {}
        for n, r in D.I["R2"][s].items():
            if n in a1 and n in D.I["B"][s]:
                D.I[cfg][s][n] = D.I["R2" if a1[n] >= tau else "B"][s][n]
        for key, r in D.O["R2"][s].items():
            n = key[0]
            if n in a1 and key in D.O["B"][s]:
                D.O[cfg][s][key] = D.O["R2" if a1[n] >= tau else "B"][s][key]
    return D


def level(D, cfg, m):
    ss = [s for s in D.seeds(cfg) if s != "ens"]
    if m.startswith("recall_"):
        o = D.obj_avg(cfg, ss, m.split("_", 1)[1]); return float(np.mean(list(o.values()))) if o else None
    v = D.img_avg(cfg, ss, m); return float(np.mean(list(v.values()))) if v else None


# ------------------------------------------------------------------ tau
def tau():
    fx = {t: load_feat(t) for t in DEV}
    pooled = np.array([fx[t][n]["a1"] for t in DEV for n in fx[t] if fx[t][n]["a1"] == fx[t][n]["a1"]])
    qs = [round(q, 1) for q in np.arange(0, 1.0, 0.1)]
    grid = [("-inf", -np.inf)] + [(f"q{q:.1f}", float(np.quantile(pooled, q))) for q in qs] + [("+inf", np.inf)]
    rows = []
    for lab, t in grid:
        vals = []
        for tg in DEV:
            D = data(tg); ss = seeds_used(tg)
            a1 = {n: v["a1"] for n, v in fx[tg].items()}
            for n in a1:
                c = "R2" if a1[n] >= t else "B"
                p = [fnum(D.I[c][s][n]["pearson"]) for s in ss if n in D.I[c][s]]
                if len(p) == len(ss) and None not in p:
                    vals.append(float(np.mean(p)))
        frac = float(np.mean([fx[tg][n]["a1"] >= t for tg in DEV for n in fx[tg]]))
        rows.append({"label": lab, "tau": t, "mean_pearson_dev": float(np.mean(vals)), "n_images": len(vals), "frac_R2": frac})
    best = max(rows, key=lambda r: (round(r["mean_pearson_dev"], 12), -r["tau"]))  # ties -> smaller tau
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "tau_grid.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    js = {"tau_star": best["tau"], "label": best["label"], "mean_pearson_dev": best["mean_pearson_dev"], "frac_R2_dev": best["frac_R2"],
          "dev": DEV, "n_dev_images": best["n_images"], "time": now(),
          "structural": best["label"] in ("-inf", "+inf", "q0.0")}
    (OUT / "tau_star.json").write_text(json.dumps(js, indent=1), encoding="utf-8")
    for r in rows:
        print(f"{r['label']:>5} tau={r['tau']:+.4f} mean_pearson={r['mean_pearson_dev']:.4f} frac_R2={r['frac_R2']:.2f}")
    tx = "∞" if best["tau"] == np.inf else ("−∞" if best["tau"] == -np.inf else f"{best['tau']:.4f}")
    changelog("P4/P8/v3/tau_star.json", f"tau* = {tx} ({best['label']}, a1 = pearson(TG, Bp)); pearson trung bình dev {best['mean_pearson_dev']:.4f}; tỉ lệ ảnh dùng R2 trên dev {best['frac_R2']:.2f}; chốt TRƯỚC khi tính G_tau* trên KAIST-N và M3FD-N",
              "CP4a V3 chọn tau* trên MSRS và FMB-TG10", "D31; TEST_LOG #39", OUT / "tau_star.json")
    status(f"CP4a V3: τ* = {tx} ({best['label']}), chọn trên MSRS ∪ FMB-ALL·TG10 (pearson TB {best['mean_pearson_dev']:.4f}, {best['frac_R2'] * 100:.0f}% ảnh dùng R2). Chốt trước khi tính G_τ* trên KAIST-N/M3FD-N.")
    state_update(phase="3", step="tau", tau=best["label"])


# ------------------------------------------------------------------ eval
def evaluate():
    import cp1_stats as S
    js = json.loads((OUT / "tau_star.json").read_text(encoding="utf-8")); t = js["tau_star"]
    sp, gate, lev, dim = [], [], [], []
    for tag in TAGS:
        fx = load_feat(tag); di = delta_img(tag)
        for n in sorted(di):
            if n in fx:
                dim.append({"tag": tag, "name": n, **fx[n], "delta_img": di[n], "route": "R2" if fx[n]["a1"] >= t else "B"})
        for k in ("a1", "a2", "a3"):
            sp.append(boot_spearman(tag, fx, di, k))
        D = add_gate(tag, {n: v["a1"] for n, v in fx.items()}, t)
        frac = float(np.mean([fx[n]["a1"] >= t for n in fx]))
        for ref in ("R2", "B"):
            for m in ("pearson", "false_hot_per_img", "recall_person", "recall_vehicle", "dists"):
                est, lo, hi, p2, nu, ss = S.pair_delta(D, "G", ref, m)
                gate.append({"tag": tag, "comp": f"G - {ref}", "metric": m, "delta": est, "lo": lo, "hi": hi, "p2": p2, "n_units": nu,
                             "seeds": "/".join(ss), "frac_R2": frac})
        for c in ("TG", "B", "R2", "G"):
            for m in ("pearson", "false_hot_per_img", "recall_person", "recall_vehicle", "dists"):
                lev.append({"tag": tag, "config": c, "metric": m, "value": level(D, c, m)})
    # Holm a2, a3 (KAIST-N)
    k = {r["feature"]: r["p2"] for r in sp if r["tag"] == "kaistN" and r["feature"] in ("a2", "a3")}
    adj = S.holm(k)
    for r in sp:
        r["p_holm_a2a3_kaistN"] = adj.get(r["feature"]) if r["tag"] == "kaistN" and r["feature"] in adj else ""
    # H7
    g = {(r["tag"], r["feature"]): r for r in sp}
    kk = g[("kaistN", "a1")]
    same = all(g[(d, "a1")]["spearman"] > 0 for d in DEV)
    if kk["lo"] > 0 and same:
        h7 = "ĐẠT"
    elif kk["hi"] < 0 or (kk["lo"] > 0 and not same):
        h7 = "KHÔNG ĐẠT"
    else:
        h7 = "KHÔNG KẾT LUẬN"
    # H8
    gk = {(r["comp"], r["metric"]): r for r in gate if r["tag"] == "kaistN"}
    lk = {(r["config"], r["metric"]): r["value"] for r in lev if r["tag"] == "kaistN"}
    better = "R2" if lk[("R2", "recall_person")] >= lk[("B", "recall_person")] else "B"
    c1 = gk[("G - R2", "pearson")]["lo"] is not None and gk[("G - R2", "pearson")]["lo"] > 0
    c2 = gk[("G - B", "false_hot_per_img")]["hi"] is not None and gk[("G - B", "false_hot_per_img")]["hi"] < 0
    rr = gk[(f"G - {better}", "recall_person")]
    c3 = rr["lo"] is not None and rr["lo"] >= -0.03
    struct = js["structural"]
    h8 = "KHÔNG ĐẠT (theo cấu trúc: τ* ở biên)" if struct else ("ĐẠT" if (c1 and c2 and c3) else "KHÔNG ĐẠT")
    verdict = {"time": now(), "tau_star": t, "tau_label": js["label"], "H7": h7, "H7_kaistN": kk, "H7_dev_signs": {d: g[(d, "a1")]["spearman"] for d in DEV},
               "H8": h8, "H8_parts": {"G>R2 pearson (lo>0)": c1, "G<B false_hot (hi<0)": c2, f"recall G - {better} lo >= -0.03": c3},
               "better_recall_of_R2_B": better, "kaistN_frac_R2": next(r["frac_R2"] for r in gate if r["tag"] == "kaistN")}
    for name, rows in (("spearman.csv", sp), ("gate_vs_refs.csv", gate), ("levels.csv", lev), ("per_image_v3.csv", dim)):
        with open(OUT / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (OUT / "verdict_v3.json").write_text(json.dumps(verdict, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(verdict, indent=1, ensure_ascii=False))
    changelog("P4/P8/v3/verdict_v3.json", f"V3: H7 {h7}; H8 {h8}; tau* {js['label']}", "CP4a V3 đánh giá theo TEST_LOG #39", "D31; #39", OUT / "verdict_v3.json")
    state_update(phase="3", step="eval", H7=h7, H8=h8)


# ------------------------------------------------------------------ figure
def figs():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    js = json.loads((OUT / "tau_star.json").read_text(encoding="utf-8")); t = js["tau_star"]
    rows = list(csv.DictReader(open(OUT / "per_image_v3.csv", encoding="utf-8")))
    sp = {(r["tag"], r["feature"]): r for r in csv.DictReader(open(OUT / "spearman.csv", encoding="utf-8"))}
    fig, ax = plt.subplots(1, 5, figsize=(17, 3.9), sharey=True)
    for a, tag in zip(ax, TAGS):
        rr = [r for r in rows if r["tag"] == tag]
        x = np.array([float(r["a1"]) for r in rr]); y = np.array([float(r["delta_img"]) for r in rr])
        a.scatter(x, y, s=9, alpha=0.55, color="#2a6f97" if tag not in DEV else "#7a7a7a", edgecolors="none")
        a.axhline(0, color="black", lw=0.7)
        if np.isfinite(t):
            a.axvline(t, color="#c0392b", lw=1.2, ls="--")
        s = sp[(tag, "a1")]
        role = "phát triển" if tag in DEV else ("kiểm chính" if tag == "kaistN" else "chỉ báo")
        a.set_title(f"{LABEL[tag]} ({role})\nρ = {float(s['spearman']):+.2f} [{float(s['lo']):+.2f}; {float(s['hi']):+.2f}], n = {len(rr)}", fontsize=9)
        a.set_xlabel("a1 = pearson(TG, B′) (không dùng GT)", fontsize=8.5)
        a.grid(alpha=0.25, lw=0.5)
    ax[0].set_ylabel("Δ_img = pearson(R2) − max(TG, B)", fontsize=8.5)
    tl = "τ* = −∞ (luôn R2)" if t == -np.inf else ("τ* = +∞ (luôn B)" if t == np.inf else f"đường đỏ: τ* = {t:.3f}")
    fig.suptitle(f"V3: đồng thuận TG–B′ so với lợi ích của ghép, mỗi điểm một ảnh (trung bình theo seed). {tl}; CI bootstrap 2000 theo ảnh / cụm", fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    (P8 / "figs").mkdir(parents=True, exist_ok=True)
    fig.savefig(P8 / "figs" / "v3_scatter.png", dpi=200); print("fig ok")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "feat":
        feat(sys.argv[2], int(sys.argv[3]))
    else:
        {"tau": tau, "eval": evaluate, "figs": figs}[c]()
