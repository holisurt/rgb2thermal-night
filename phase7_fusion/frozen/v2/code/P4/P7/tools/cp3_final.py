"""CP3 §6 (new file): final tables and paper figures.
  tables  -> P4/P7/final/T1_datasets.csv, T2_main.csv, T3_rules_vs_R2.csv, T4_controls.csv, T5_mechanism.csv, TABLES_FINAL.md
             (T6_hypotheses.csv is written by cp3_hyp.py and only included in TABLES_FINAL.md)
  figs    -> P4/P7/final/figs/F_qual, F_seeds, F_forest, F_mechanism, F_when, F_alpha, F_ens (.png 300 dpi + .pdf)
Sources: P4/P7/stats_cp3/<tag>/{per_seed,levels,deltas,criteria,holm}.csv, P4/P7/stats_cp3/mech/<tag>/*.csv, label stats.
E8 at kappa* = inf (D29) is bit-identical to R2 (unit test): its rows are reported as 'E8 (κ*=∞) ≡ R2' copies of R2.
Figures: matplotlib, Arial, English labels, font >= 8 pt, one categorical palette in fixed order (dataviz reference slots)."""
import csv, json, random, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp3_common import ROOT, now

P7 = ROOT / "P4" / "P7"; ST = P7 / "stats_cp3"; FIN = P7 / "final"; FIGD = FIN / "figs"
DP = [("msrs", "MSRS", "phát triển (development)"), ("fmb", "FMB-ALL · TG10", "mốc đã đăng ký D23"), ("fmb_ZS", "FMB-ZS · TG10", "mốc D23, tập con zero-shot"),
      ("fmb7", "FMB-ALL · TG7", "độ nhạy D26"), ("fmb7_ZS", "FMB-ZS · TG7", "độ nhạy D26, tập con zero-shot"),
      ("m3fdN", "M3FD-N", "đối chứng rò rỉ"), ("kaistN", "KAIST-N", "xác nhận D28 (chưa chạm)")]
LEAK = {"msrs": "TG: train gồm MSRS (val30 trong train; clean98 = MSRS test cùng phân bố). TherA-B: fine-tune trên MSRS train đêm; κ*, α chọn trên MSRS",
        "fmb": "TG: FMB không thấy trong train đã biết; 27 khung trùng M3FD (có trong train TG và TherA gốc) → FMB-ZS loại các cụm trùng",
        "fmb_ZS": "như FMB, đã loại cụm trùng M3FD", "fmb7": "như FMB", "fmb7_ZS": "như FMB-ZS",
        "m3fdN": "TG: M3FD trong train (pearson TG–GT 0,967); TherA gốc: M3FD trong MIRAGE_HD train → rò rỉ cả hai",
        "kaistN": "TG: kaist_train = set00–05, test set09–11 ngoài train (V19); TherA gốc: KAIST không có trong danh sách MIRAGE_HD của code, IR500K chưa kiểm"}
MAIN_CFG = [("TG", "TG"), ("B", "B (TherA-B)"), ("R2", "R2"), ("R2-sym", "R2-sym (khám phá)"), ("E2c-R2", "E2c-R2"), ("E8", "E8 (κ*=∞) ≡ R2"), ("E8_k3", "E8 κ=3 (khám phá)")]
T2_M = ["recall_person", "recall_vehicle", "pearson", "dists", "lpips", "psnr", "false_hot_per_img", "hot_precision"]


def rd(p):
    p = Path(p)
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def wr(p, rows):
    if not rows:
        return
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


def fnum(x):
    try:
        v = float(x); return v if v == v else None
    except (TypeError, ValueError):
        return None


def vn(x, d=3, sign=False):
    if x is None:
        return "—"
    s = f"{x:+.{d}f}" if sign else f"{x:.{d}f}"
    return s.replace(".", ",")


def tags_present():
    return [t for t in DP if (ST / t[0] / "per_seed.csv").exists()]


def per_seed(tag):
    t = defaultdict(lambda: defaultdict(dict))
    for r in rd(ST / tag / "per_seed.csv"):
        t[r["config"]][r["metric"]][r["seed"]] = float(r["value"])
    return t


# ------------------------------------------------------------------ T1
def hot_counts(tag):
    """unique GT-hot objects by class, from the TG rows of the first seed (same objects for every config)."""
    base = {"fmb7": "fmb", "fmb7_ZS": "fmb", "fmb_ZS": "fmb"}.get(tag, tag)
    roots = [P7 / r / base for r in ("eval", "eval_cp2", "eval_cp3")]
    zs = None
    if tag.endswith("_ZS"):
        zs = {Path(r["file"]).stem for r in rd(ROOT / "data" / "FMB_v2" / "eval_set.csv") if r["zs"] == "True"}
    seen = defaultdict(set); names = set()
    for root in roots:
        for d in sorted(root.glob("s42*")):
            for r in rd(d / "per_object.csv"):
                if r["config"] == "TG" and r["seed"] == "42" and (zs is None or r["stem"] in zs):
                    if r["gt_hot"] == "True":
                        seen[r["cls"]].add((r["stem"], r["obj"]))
            for r in rd(d / "per_image.csv"):
                if r["config"] == "TG" and r["seed"] == "42" and (zs is None or r["name"] in zs):
                    names.add(r["name"])
    return len(names), {k: len(v) for k, v in seen.items()}


def mde(tag):
    if tag == "msrs":
        r = next((x for x in rd(ROOT / "checkpoints" / "power_MDE.csv") if x["set"].startswith("MSRS_clean98")), None)
        return f"{float(r['MDE_deff_msrs']):.3f}" if r else ""
    if tag == "kaistN":
        v = rd(ROOT / "data" / "KAIST_v2" / "power_MDE.csv")
        return " / ".join(f"{float(x['MDE_delta_recall_person']):.3f}" for x in v)
    dom = {"fmb": "FMB", "fmb7": "FMB", "m3fdN": "M3FD"}.get(tag)
    if not dom:
        return "n/a (tập con)"
    return " / ".join(f"{float(x['MDE_delta_recall_person']):.3f}" for x in rd(ROOT / "checkpoints" / "power_MDE_v3.csv") if x["domain"] == dom)


def t1():
    rows = []
    ncl = {"m3fdN": len({r["cluster"] for r in rd(ROOT / "data" / "M3FD_v2" / "eval_set.csv")}),
           "kaistN": len({r["cluster"] for r in rd(ROOT / "data" / "KAIST_v2" / "eval_set.csv")})}
    for tag, lab, role in tags_present():
        n, hc = hot_counts(tag)
        lv = {(r["config"], r["metric"]): r for r in rd(ST / tag / "levels.csv")}
        sd_tg = lv.get(("TG", "pearson"), {}).get("seeds", ""); sd_b = lv.get(("B", "pearson"), {}).get("seeds", "")
        rows.append({"domain_pipeline": lab, "tag": tag, "role": role, "n_images": n,
                     "bootstrap_unit": "cụm 10 s" if tag == "kaistN" else ("cụm cảnh" if tag == "m3fdN" else "ảnh"),
                     "n_units": ncl.get(tag, n), "n_hot_person": hc.get("person", 0), "n_hot_vehicle": hc.get("vehicle", 0),
                     "n_hot_two_wheeler": hc.get("two_wheeler", 0), "leak_status": LEAK[tag],
                     "seeds_TG": sd_tg, "seeds_B": sd_b, "n_seeds_TG": len(sd_tg.split()), "n_seeds_B": len(sd_b.split()),
                     "MDE_delta_recall_person (rho 0.082 / 0.2)": mde(tag)})
    return rows


# ------------------------------------------------------------------ T2
def t2():
    rows = []
    for tag, lab, role in tags_present():
        ps = per_seed(tag); lv = {(r["config"], r["metric"]): r for r in rd(ST / tag / "levels.csv")}
        for cfg, clab in MAIN_CFG:
            src = "R2" if cfg == "E8" else cfg
            if src not in ps:
                continue
            for m in T2_M:
                v = list(ps[src].get(m, {}).values()); l = lv.get((src, m))
                if not v and not l:
                    continue
                rows.append({"domain_pipeline": lab, "tag": tag, "config": clab, "metric": m, "n_seeds": len(v),
                             "mean": float(np.mean(v)) if v else "", "sd": float(np.std(v, ddof=1)) if len(v) > 1 else "",
                             "level_seedavg": l["level"] if l else "", "ci_lo": l["ci_lo"] if l else "", "ci_hi": l["ci_hi"] if l else "",
                             "n_units": l["n_units"] if l else ""})
    return rows


# ------------------------------------------------------------------ T3
T3_M = ["recall_person", "recall_vehicle", "pearson", "dists", "false_hot_per_img", "psnr"]


def t3():
    rows = []
    for tag, lab, role in tags_present():
        dl = {(r["config"], r["ref"], r["metric"]): r for r in rd(ST / tag / "deltas.csv")}
        cr = {r["config"]: r for r in rd(ST / tag / "criteria.csv")}
        hm = {(r["config"], r["metric"]): r for r in rd(ST / tag / "holm.csv")}
        for c in sorted({k[0] for k in dl if k[1] == "R2"}):
            if c.startswith(("TG-ens", "Bp-ens", "R2-")) or c in ("E5",):
                continue
            row = {"domain_pipeline": lab, "tag": tag, "config": c, "label": cr.get(c, {}).get("label", "")}
            for m in T3_M:
                r = dl.get((c, "R2", m))
                row[f"d_{m}"] = r["delta"] if r else ""; row[f"d_{m}_lo"] = r["ci_lo"] if r else ""; row[f"d_{m}_hi"] = r["ci_hi"] if r else ""
            row.update({"c1_4_vs_TG": cr.get(c, {}).get("all_1_4", ""), "c5_i": cr.get(c, {}).get("c5_i", ""), "c5_ii": cr.get(c, {}).get("c5_ii", ""),
                        "c5_better_than_R2": cr.get(c, {}).get("c5_better_than_R2", ""),
                        "holm_family": (hm.get((c, "recall_person")) or hm.get((c, "false_hot_per_img")) or {}).get("family", ""),
                        "p_holm_recall_person": (hm.get((c, "recall_person")) or {}).get("p_holm", ""),
                        "p_holm_false_hot": (hm.get((c, "false_hot_per_img")) or {}).get("p_holm", ""),
                        "seeds": (dl.get((c, "R2", "pearson")) or {}).get("seeds", "")})
            rows.append(row)
        rows.append({"domain_pipeline": lab, "tag": tag, "config": "E8 (κ*=∞)", "label": "D29: ≡ R2 giống từng bit (unit test); Δ = 0 theo định nghĩa",
                     **{f"d_{m}": 0.0 for m in T3_M}, "c5_better_than_R2": False})
    return rows


# ------------------------------------------------------------------ T4
CTRL = [("E5", "R2-K4"), ("E5", "TG-ens-4"), ("R2-K4", "TG-ens-4"), ("R2-1", "TG-ens-2"), ("R2-1", "Bp-ens-2"), ("R2-2", "R2-1"), ("R2-4", "R2-1"),
        ("R2-10", "R2-1"), ("R2-2", "TG-ens-2"), ("R2-2", "Bp-ens-2"), ("R2-4", "TG-ens-4"), ("R2-4", "Bp-ens-4"), ("R2-10", "TG-ens-10"),
        ("TG-ens-2", "TG-ens-1"), ("TG-ens-10", "TG-ens-1"), ("Bp-ens-10", "Bp-ens-1")]


def t4():
    rows = []
    for tag, lab, role in tags_present():
        dl = rd(ST / tag / "deltas.csv")
        pairs = set(CTRL)
        for r in dl:
            e6 = r["config"].startswith("E6_") and r["ref"] in ("R2", "TG")
            if (r["config"], r["ref"]) in pairs or e6:
                if r["metric"] in ("recall_person", "pearson", "dists", "false_hot_per_img"):
                    rows.append({"domain_pipeline": lab, "tag": tag, "control": "E6" if e6 else ("E5" if "E5" in (r["config"], r["ref"]) or "R2-K4" in r["config"] else "E7"),
                                 "config": r["config"], "ref": r["ref"], "metric": r["metric"], "delta": r["delta"], "ci_lo": r["ci_lo"], "ci_hi": r["ci_hi"],
                                 "n_units": r["n_units"], "seeds": r["seeds"]})
    return rows


# ------------------------------------------------------------------ T5
def t5():
    rows = []
    labs = {t: l for t, l, _ in DP}
    for tag in ("msrs", "fmb", "fmb7", "m3fdN", "kaistN"):
        for r in rd(ST / "mech" / tag / "mech_survival.csv"):
            rows.append({"domain_pipeline": labs[tag], "kind": "survival", **{k: r.get(k, "") for k in ("cls", "group", "rule", "survival", "ci_lo", "ci_hi", "n_units", "seeds", "boot_unit")}})
        for r in rd(ST / "mech" / tag / "mech_survival_diff.csv"):
            rows.append({"domain_pipeline": labs[tag], "kind": "diff " + r["contrast"], "cls": r["cls"], "group": r["contrast"], "rule": r["rule"],
                         "survival": r["delta"], "ci_lo": r["ci_lo"], "ci_hi": r["ci_hi"], "n_units": "", "seeds": r["seeds"], "boot_unit": r["boot_unit"]})
    return rows


# ------------------------------------------------------------------ markdown
def md(T1, T2, T3, T4, T5):
    L = ["# TABLES_FINAL — bảng tổng hợp CP3 (bản nháp cho bài báo)", "",
         f"Sinh lúc {now()} bởi `P4\\P7\\tools\\cp3_final.py` từ `P4\\P7\\stats_cp3\\`. Số thập phân dùng dấu phẩy. CI = 95%, bootstrap 2000 (seed 0) theo ảnh (MSRS, FMB) hoặc cụm (M3FD-N: cụm cảnh; KAIST-N: cụm 10 s), trên metric trung bình qua các seed chung (D25).",
         "E8 với κ* = ∞ (D29) giống R2 từng bit (unit test), nên dòng E8 chính là R2; E8 κ = 3 là khám phá.", ""]
    L += ["## T1 — Dữ liệu", "", "| domain / pipeline | vai trò | ảnh | đơn vị bootstrap | người nóng | xe nóng | seed TG | seed B | MDE Δrecall người | rò rỉ |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in T1:
        L.append(f"| {r['domain_pipeline']} | {r['role']} | {r['n_images']} | {r['n_units']} ({r['bootstrap_unit']}) | {r['n_hot_person']} | {r['n_hot_vehicle']} | "
                 f"{r['n_seeds_TG']} | {r['n_seeds_B']} | {r['MDE_delta_recall_person (rho 0.082 / 0.2)']} | {r['leak_status']} |")
    L += ["", "MDE: hiệu nhỏ nhất phát hiện được cho Δrecall người (80%, α 0,05), ρ 0,082 / 0,2.", ""]
    L += ["## T2 — Mốc và luật chính (mean ± sd theo seed; [CI] của mức trung bình qua seed)", ""]
    byd = defaultdict(list)
    for r in T2:
        byd[r["domain_pipeline"]].append(r)
    ms = ["recall_person", "recall_vehicle", "pearson", "dists", "lpips", "psnr", "false_hot_per_img", "hot_precision"]
    for d, rows in byd.items():
        L += [f"**{d}**", "", "| cấu hình | n seed | " + " | ".join(ms) + " |", "|---|---|" + "---|" * len(ms)]
        for clab in dict.fromkeys(r["config"] for r in rows):
            cells = []
            nn = ""
            for m in ms:
                r = next((x for x in rows if x["config"] == clab and x["metric"] == m), None)
                if not r:
                    cells.append("—"); continue
                nn = r["n_seeds"]
                mu = fnum(r["mean"]); sd = fnum(r["sd"]); lo = fnum(r["ci_lo"]); hi = fnum(r["ci_hi"])
                dd = 2 if m == "psnr" else 3
                cells.append(f"{vn(mu, dd)}" + (f" ± {vn(sd, dd)}" if sd is not None else "") + (f" [{vn(lo, dd)}; {vn(hi, dd)}]" if lo is not None else ""))
            L.append(f"| {clab} | {nn} | " + " | ".join(cells) + " |")
        L.append("")
    L += ["## T3 — Mọi luật so với R2 (Δ = luật − R2, CI 95%; tiêu chí 5; p Holm)", ""]
    byd = defaultdict(list)
    for r in T3:
        byd[r["domain_pipeline"]].append(r)
    for d, rows in byd.items():
        L += [f"**{d}**", "", "| luật | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot | 1–4 vs TG | tiêu chí 5 | p Holm (recall / false_hot) |", "|---|---|---|---|---|---|---|---|"]
        for r in rows:
            def c(m, dd=3):
                e, lo, hi = fnum(r.get(f"d_{m}")), fnum(r.get(f"d_{m}_lo")), fnum(r.get(f"d_{m}_hi"))
                return vn(e, dd, True) + (f" [{vn(lo, dd, True)}; {vn(hi, dd, True)}]" if lo is not None else "")
            c5 = r.get("c5_better_than_R2", "")
            L.append(f"| {r['config']} | {c('recall_person')} | {c('pearson')} | {c('dists')} | {c('false_hot_per_img')} | {'✓' if r.get('c1_4_vs_TG') == 'True' else ('✗' if r.get('c1_4_vs_TG') == 'False' else '—')} | "
                     f"{'**hơn R2**' if c5 in ('True', True) else 'không'} | {vn(fnum(r.get('p_holm_recall_person')))} / {vn(fnum(r.get('p_holm_false_hot')))} |")
        L.append("")
    L += ["## T4 — Đối chứng E5, E6, E7", "", "| domain / pipeline | đối chứng | so sánh | metric | Δ [CI] | seed |", "|---|---|---|---|---|---|"]
    for r in T4:
        L.append(f"| {r['domain_pipeline']} | {r['control']} | {r['config']} − {r['ref']} | {r['metric']} | {vn(fnum(r['delta']), 3, True)} [{vn(fnum(r['ci_lo']), 3, True)}; {vn(fnum(r['ci_hi']), 3, True)}] | {r['seeds']} |")
    L += ["", "## T5 — Cơ chế: tỉ lệ còn sống trong R2 theo nhóm (blob giả / thật)", "", "| domain / pipeline | loại blob | TG-only | B-only | both | both − đơn nguồn (gộp) | seed |", "|---|---|---|---|---|---|---|"]
    for d in dict.fromkeys(r["domain_pipeline"] for r in T5):
        for cls in ("false", "real"):
            g = {r["group"]: r for r in T5 if r["domain_pipeline"] == d and r["cls"] == cls and r["rule"] == "R2" and r["kind"] == "survival"}
            df = next((r for r in T5 if r["domain_pipeline"] == d and r["cls"] == cls and r["rule"] == "R2" and r["group"] == "both - single"), None)
            if not g:
                continue
            cell = lambda r: f"{vn(fnum(r['survival']), 2)} [{vn(fnum(r['ci_lo']), 2)}; {vn(fnum(r['ci_hi']), 2)}]" if r else "—"
            L.append(f"| {d} | {'giả' if cls == 'false' else 'thật'} | {cell(g.get('TG-only'))} | {cell(g.get('B-only'))} | {cell(g.get('both'))} | "
                     f"{(vn(fnum(df['survival']), 2, True) + ' [' + vn(fnum(df['ci_lo']), 2, True) + '; ' + vn(fnum(df['ci_hi']), 2, True) + ']') if df else '—'} | {next(iter(g.values()))['seeds']} |")
    T6 = rd(FIN / "T6_hypotheses.csv")
    L += ["", "## T6 — Giả thuyết đăng ký trước trên KAIST-N (D28)", "", "| H | kết luận | số liệu | quy tắc |", "|---|---|---|---|"]
    for r in T6:
        L.append(f"| {r['hypothesis']} | **{r['verdict']}** | {r['numbers']} | {r['rule']} |")
    (FIN / "TABLES_FINAL.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def tables():
    FIN.mkdir(parents=True, exist_ok=True)
    T1, T2, T3, T4, T5 = t1(), t2(), t3(), t4(), t5()
    for name, rows in (("T1_datasets.csv", T1), ("T2_main.csv", T2), ("T3_rules_vs_R2.csv", T3), ("T4_controls.csv", T4), ("T5_mechanism.csv", T5)):
        wr(FIN / name, rows)
    md(T1, T2, T3, T4, T5)
    print(now(), "tables", {n: len(r) for n, r in (("T1", T1), ("T2", T2), ("T3", T3), ("T4", T4), ("T5", T5))})


# ================================================================== figures
def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "Arial", "font.size": 8.5, "axes.titlesize": 9, "axes.labelsize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
                         "legend.fontsize": 8, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#999999",
                         "axes.labelcolor": "#191919", "xtick.color": "#666666", "ytick.color": "#666666", "axes.grid": True, "grid.color": "#e6e6e6",
                         "grid.linewidth": 0.6, "axes.axisbelow": True, "pdf.fonttype": 42, "ps.fonttype": 42})
    return plt


C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2 = "#191919", "#666666"
CFG_COL = {"TG": C[1], "B": C[2], "R2": C[0], "E2c-R2": C[3], "E8_k3": C[6], "R2-sym": C[4], "Bp": C[2]}
CFG_LAB = {"TG": "TG", "B": "B (TherA-B)", "R2": "R2", "E2c-R2": "E2c-R2", "E8_k3": "E8, κ=3 (exploratory)", "R2-sym": "R2-sym"}
FIG_DOMS = [("msrs", "MSRS (development)"), ("fmb", "FMB-ALL, TG10 (registered)"), ("fmb_ZS", "FMB-ZS, TG10"), ("fmb7", "FMB-ALL, TG7 (sensitivity)"),
            ("fmb7_ZS", "FMB-ZS, TG7"), ("m3fdN", "M3FD-N (leakage control)"), ("kaistN", "KAIST-N (confirmation)")]
DOM_COL = {"msrs": C[0], "fmb": C[1], "fmb_ZS": C[1], "fmb7": C[3], "fmb7_ZS": C[3], "m3fdN": C[5], "kaistN": C[6]}


def save(fig, name):
    FIGD.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGD / f"{name}.png", dpi=300); fig.savefig(FIGD / f"{name}.pdf")


def deltas(tag):
    return {(r["config"], r["ref"], r["metric"]): r for r in rd(ST / tag / "deltas.csv")}


def f_forest():
    plt = _plt()
    mets = [("recall_person", "Δ person recall vs TG"), ("pearson", "Δ Pearson r vs TG"), ("false_hot_per_img", "Δ false hot blobs / image vs TG"), ("dists", "Δ DISTS vs TG (↓ better)")]
    cfgs = ["B", "R2", "E2c-R2", "E8_k3"]
    doms = [(t, l) for t, l in FIG_DOMS if (ST / t / "deltas.csv").exists()]
    fig, axs = plt.subplots(1, 4, figsize=(13, 0.45 + 0.2 * len(doms) * (len(cfgs) + 1)), sharey=True)
    for k, (m, title) in enumerate(mets):
        ax = axs[k]; y = 0; yt, yl = [], []
        for t, l in doms:
            d = deltas(t)
            for c in cfgs:
                r = d.get((c, "TG", m))
                if r and fnum(r["delta"]) is not None:
                    ax.plot([float(r["ci_lo"]), float(r["ci_hi"])], [y, y], color=CFG_COL[c], lw=1.8, solid_capstyle="round")
                    ax.plot(float(r["delta"]), y, "o", color=CFG_COL[c], ms=4.5, mec="white", mew=0.8, label=CFG_LAB[c] if t == doms[0][0] else None)
                yt.append(y); yl.append(l if c == cfgs[0] else "")
                y -= 1
            y -= 0.8
        ax.axvline(0, color=INK2, lw=0.8); ax.set_title(title, loc="left", color=INK)
    axs[0].set_yticks(yt); axs[0].set_yticklabels(yl); axs[0].tick_params(axis="y", length=0)
    h, l_ = axs[0].get_legend_handles_labels(); fig.legend(h, l_, frameon=False, loc="upper left", bbox_to_anchor=(0.17, 0.995), ncol=4)
    fig.text(0.01, 0.005, "Points: seed-averaged Δ over common seeds; bars: 95% bootstrap CI (2000; images, or scene / 10-s clusters for M3FD-N / KAIST-N). "
             "M3FD-N is a leakage control. E8 at the registered κ* = ∞ equals R2.", fontsize=7.5, color=INK2)
    fig.subplots_adjust(left=0.17, right=0.99, top=0.9, bottom=0.07, wspace=0.12); save(fig, "F_forest"); plt.close(fig)


def f_seeds():
    plt = _plt()
    doms = [(t, l) for t, l in FIG_DOMS if not t.endswith("_ZS") and (ST / t / "per_seed.csv").exists()]
    mets = [("recall_person", "Person recall"), ("pearson", "Pearson r"), ("false_hot_per_img", "False hot blobs / image")]
    cfgs = ["TG", "B", "R2"]
    fig, axs = plt.subplots(len(mets), len(doms), figsize=(2.3 * len(doms), 2.1 * len(mets)), squeeze=False)
    rng = np.random.default_rng(0)
    for j, (t, l) in enumerate(doms):
        ps = per_seed(t)
        for i, (m, ml) in enumerate(mets):
            ax = axs[i][j]
            for x, c in enumerate(cfgs):
                v = np.array(list(ps.get(c, {}).get(m, {}).values()))
                if not len(v):
                    continue
                ax.scatter(x + rng.uniform(-0.12, 0.12, len(v)), v, s=9, color=CFG_COL[c], alpha=0.55, linewidths=0)
                ax.errorbar(x + 0.28, v.mean(), yerr=v.std(ddof=1) if len(v) > 1 else 0, fmt="o", color=INK, ms=3.5, capsize=2.5, elinewidth=1)
                ax.text(x, ax.get_ylim()[0], "", fontsize=7)
            ax.set_xticks(range(len(cfgs))); ax.set_xticklabels([f"{c}\n(n={len(ps.get(c, {}).get(m, {}))})" for c in cfgs])
            if j == 0:
                ax.set_ylabel(ml)
            if i == 0:
                ax.set_title(l, loc="left", color=INK)
    fig.text(0.01, 0.005, "Dots: one seed each; black: mean ± sd over seeds. TG and B have their own seed counts (n).", fontsize=7.5, color=INK2)
    fig.tight_layout(rect=(0, 0.025, 1, 1)); save(fig, "F_seeds"); plt.close(fig)


def f_mechanism():
    plt = _plt()
    doms = [(t, l) for t, l in (("msrs", "MSRS"), ("kaistN", "KAIST-N"), ("fmb", "FMB · TG10"), ("fmb7", "FMB · TG7"), ("m3fdN", "M3FD-N (leak)"))
            if (ST / "mech" / t / "mech_survival.csv").exists()]
    groups = ["TG-only", "B-only", "both"]
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.6), sharey=True)
    w = 0.8 / len(doms)
    for ax, cls, title in ((axs[0], "false", "False hot blobs that stay false-hot in R2"), (axs[1], "real", "Real hot blobs kept in R2")):
        for i, (t, l) in enumerate(doms):
            S = {r["group"]: r for r in rd(ST / "mech" / t / "mech_survival.csv") if r["cls"] == cls and r["rule"] == "R2"}
            xs = [g + (i - (len(doms) - 1) / 2) * w for g in range(3)]
            ys = [fnum(S[g]["survival"]) if g in S else np.nan for g in groups]
            lo = [fnum(S[g]["ci_lo"]) if g in S else np.nan for g in groups]; hi = [fnum(S[g]["ci_hi"]) if g in S else np.nan for g in groups]
            ys, lo, hi = np.array(ys, float), np.array(lo, float), np.array(hi, float)
            ax.bar(xs, ys, w * 0.92, color=DOM_COL[t], label=l, edgecolor="white", linewidth=0.8)
            ax.errorbar(xs, ys, yerr=[ys - lo, hi - ys], fmt="none", ecolor=INK, elinewidth=0.8, capsize=1.8)
        ax.set_xticks(range(3)); ax.set_xticklabels(["TG only", "B′ only", "both sources"]); ax.set_ylim(0, 1.05)
        ax.set_title(title, loc="left", color=INK)
    axs[0].set_ylabel("Survival rate in R2 (95% CI)"); axs[1].legend(frameon=False, loc="upper left")
    fig.text(0.01, 0.005, "Blob units of TG and B′ (EVAL-v1 hot blobs, real if z_GT > 0.25), matched by 3-px dilation (CP2 definitions). Bootstrap over images (clusters for KAIST-N, M3FD-N).",
             fontsize=7.5, color=INK2)
    fig.tight_layout(rect=(0, 0.03, 1, 1)); save(fig, "F_mechanism"); plt.close(fig)


def f_when():
    plt = _plt()
    pts = []
    for t, l in FIG_DOMS:
        d = deltas(t)
        if not d:
            continue
        row = {"tag": t, "lab": l}
        for m in ("pearson", "recall_person"):
            bt, r_tg, r_b = d.get(("B", "TG", m)), d.get(("R2", "TG", m)), d.get(("R2", "B", m))
            if bt and r_tg and r_b:
                better = r_tg if float(bt["delta"]) < 0 else r_b
                row[m] = (float(bt["delta"]), float(better["delta"]), float(better["ci_lo"]), float(better["ci_hi"]), better["ref"])
        pts.append(row)
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.0))
    for k, (m, xl, yl) in enumerate((("pearson", "Pearson r(B) − Pearson r(TG)", "Δ Pearson r: R2 − better source"),
                                      ("recall_person", "Person recall(B) − person recall(TG)", "Δ person recall: R2 − better source"))):
        ax = axs[k]
        for p in pts:
            if m not in p:
                continue
            x, e, lo, hi, ref = p[m]; kai = p["tag"] == "kaistN"
            col = DOM_COL[p["tag"]]
            ax.plot([x, x], [lo, hi], color=col, lw=1.8, ls="-" if not p["tag"].endswith("_ZS") else (0, (2, 1)))
            ax.plot(x, e, "*" if kai else ("s" if ref == "B" else "o"), color=col, ms=12 if kai else 6.5, mec="white", mew=0.9,
                    label=p["lab"] + (" — prediction test" if kai else ""))
        ax.axhline(0, color=INK2, lw=0.8); ax.axvline(0, color="#bbbbbb", lw=0.7)
        ax.set_xlabel(xl); ax.set_ylabel(yl)
    if m == "pearson":
        pass
    axs[0].axvspan(-0.10, 0.10, color="#f0f0f0", zorder=0, lw=0)
    axs[0].text(-0.095, axs[0].get_ylim()[1], "|g| ≤ 0.10 (H4)", fontsize=7.5, color=INK2, va="top", ha="left",
                bbox=dict(facecolor="#f0f0f0", edgecolor="none", pad=1))
    # legend outside the plotting area (it covered the M3FD-N point); colour + line style identify the domain, marker shape is per panel
    from matplotlib.lines import Line2D
    hs = [Line2D([0], [0], color=DOM_COL[p["tag"]], lw=1.8, ls="-" if not p["tag"].endswith("_ZS") else (0, (2, 1)),
                 marker="*" if p["tag"] == "kaistN" else None, ms=10, mec="white",
                 label=p["lab"] + (" — prediction test" if p["tag"] == "kaistN" else "")) for p in pts]
    fig.legend(handles=hs, loc="lower center", ncol=4, frameon=False, fontsize=8, bbox_to_anchor=(0.5, 0.045))
    fig.text(0.01, 0.005, "Marker: circle = TG is the better source, square = B is the better source (per panel); star: KAIST-N (registered prediction, D28 H4). "
             "Dashed bars: zero-shot subsets. Bars: 95% CI.", fontsize=7.5, color=INK2)
    fig.tight_layout(rect=(0, 0.16, 1, 1)); save(fig, "F_when"); plt.close(fig)


def f_alpha():
    plt = _plt()
    mets = [("recall_person", "Person recall"), ("pearson", "Pearson r"), ("false_hot_per_img", "False hot blobs / image"), ("dists", "DISTS (lower = better)")]
    lines = [(t, l) for t, l in FIG_DOMS if not t.endswith("_ZS") and (ST / t / "per_seed.csv").exists()]
    fig, axs = plt.subplots(1, 4, figsize=(13, 3.3))
    al = np.round(np.arange(0, 1.01, 0.1), 1)
    for t, l in lines:
        ps = per_seed(t)
        names = ["TG"] + ["R2" if abs(a - 0.5) < 1e-9 else f"E1_a{a:.1f}" for a in al[1:-1]] + ["Bp"]
        seeds = sorted(ps.get("Bp", {}).get("pearson", {}).keys())
        if not seeds:
            continue
        for k, (m, ml) in enumerate(mets):
            mu = np.array([np.mean([ps[n][m][s] for s in seeds if s in ps[n][m]]) if ps[n][m] else np.nan for n in names])
            sd = np.array([np.std([ps[n][m][s] for s in seeds if s in ps[n][m]], ddof=1) if len(ps[n][m]) > 1 else 0 for n in names])
            axs[k].fill_between(al, mu - sd, mu + sd, color=DOM_COL[t], alpha=0.12, lw=0)
            axs[k].plot(al, mu, color=DOM_COL[t], lw=1.6, marker="o", ms=3, label=f"{l} ({len(seeds)} seeds)")
            axs[k].set_title(ml, loc="left", color=INK); axs[k].set_xlabel("α  (0 = TG, 0.5 = R2, 1 = B′)")
            axs[k].axvline(0.5, color="#cccccc", lw=0.7)
    hs, ls_ = axs[0].get_legend_handles_labels()   # legend below the panels (inside panel 1 it covered the curves)
    fig.legend(hs, ls_, loc="lower center", ncol=len(hs), frameon=False, fontsize=8, bbox_to_anchor=(0.5, 0.05))
    fig.text(0.01, 0.005, "E1(α) = (1 − α)·TG + α·B′; mean ± sd over the seeds with B (TG restricted to the same seeds).", fontsize=7.5, color=INK2)
    fig.tight_layout(rect=(0, 0.13, 1, 1)); save(fig, "F_alpha"); plt.close(fig)


def f_ens():
    plt = _plt()
    ps = per_seed("msrs"); dl = deltas("msrs")
    mets = [("recall_person", "Person recall"), ("pearson", "Pearson r"), ("false_hot_per_img", "False hot blobs / image")]
    fam = [("TG-ens", "TG ensemble (k seeds)", CFG_COL["TG"]), ("Bp-ens", "B′ ensemble (k seeds)", CFG_COL["B"]), ("R2", "R2 of k-seed ensembles", CFG_COL["R2"])]
    fig, axs = plt.subplots(1, 3, figsize=(10.5, 3.2))
    for k, (m, ml) in enumerate(mets):
        for pre, lab, col in fam:
            ks, vs = [], []
            for kk in (1, 2, 4, 10):
                c = f"{pre}-{kk}"
                v = ps.get(c, {}).get(m, {})
                if v:
                    ks.append(kk); vs.append(np.mean(list(v.values())))
            axs[k].plot(ks, vs, color=col, lw=1.6, marker="o", ms=4, label=lab)
        axs[k].set_xscale("log"); axs[k].set_xticks([1, 2, 4, 10]); axs[k].set_xticklabels(["1", "2", "4", "10"])
        axs[k].set_xlabel("k (number of seeds averaged)"); axs[k].set_title(ml, loc="left", color=INK)
    axs[0].legend(frameon=False)
    r = dl.get(("R2-1", "TG-ens-2", "recall_person"))
    note = f"E7 at equal sample count: person recall R2-1 − TG-ens-2 = {float(r['delta']):+.3f} [{float(r['ci_lo']):+.3f}, {float(r['ci_hi']):+.3f}]." if r else ""
    fig.text(0.01, 0.005, "MSRS clean98. One ensemble per k (seeds 42…42+k−1). " + note, fontsize=7.5, color=INK2)
    fig.tight_layout(rect=(0, 0.04, 1, 1)); save(fig, "F_ens"); plt.close(fig)


def f_qual():
    plt = _plt()
    import cp3_eval as C3
    import cp1_eval as E
    import fusion_rules as F
    import e8_cp3 as E8
    from struct_eval import load_gray
    rows = [("msrs", False, "MSRS"), ("fmb", True, "FMB · TG7"), ("kaistN", False, "KAIST-N"), ("m3fdN", False, "M3FD-N (leakage control)")]
    rows = [r for r in rows if r[0] != "kaistN" or (ROOT / "P4" / "P5" / "runs" / "thera_vlm4b_night_darkinit_kaistN_s42").exists()]
    cols = ["RGB", "GT (thermal)", "TG", "B (TherA-B)", "R2", "E8, κ=3 (expl.)"]
    fig, axs = plt.subplots(len(rows), len(cols), figsize=(1.75 * len(cols), 1.85 * len(rows)), squeeze=False)
    picks = []
    for i, (dom, tg7, lab) in enumerate(rows):
        D = E.Domain(dom); tgd, bd = C3.C2.tg_dir(dom, 42, tg7), E.b_dir(dom, 42)
        cand = []
        for s in sorted(D.names):
            if not ((tgd / f"{s}.png").exists() and (bd / f"{s}.png").exists()):
                continue
            it = D.item(s)
            import eval_adapter as EA
            if any(o["cls"] == "person" and EA.objz(it["ge"], o["core"], o["ring"]) > 0.25 for o in it["objs"]):
                cand.append(s)
        s = random.Random(0).choice(cand); picks.append((dom, s, len(cand)))
        it = D.item(s); g = it["g"].astype(np.float64)
        tg = load_gray(tgd / f"{s}.png", 256).astype(np.float64); b = load_gray(bd / f"{s}.png", 256).astype(np.float64)
        bp = F.tone_match(b, tg); r2 = F.to_u8(0.5 * tg + 0.5 * bp); e8 = F.to_u8(E8.e8(tg, bp, 3.0)[0])
        lo, hi = np.percentile(g, [1, 99])
        ims = [it["rgb256"], g, tg, b, r2, e8]
        for j, im in enumerate(ims):
            ax = axs[i][j]; ax.grid(False)
            if j == 0:
                ax.imshow(im)
            else:
                ax.imshow(im, cmap="gray", vmin=lo, vmax=hi)
            ax.set_xticks([]); ax.set_yticks([])
            for sp in ax.spines.values():
                sp.set_visible(False)
            if i == 0:
                ax.set_title(cols[j], fontsize=8.5, color=INK)
        axs[i][0].set_ylabel(lab, fontsize=8.5, color=INK)
    fig.text(0.01, 0.005, "Seed 42; one image per row drawn at random (seed 0) among images with ≥ 1 hot person. Thermal panels share the GT p1–p99 range of the row. "
             "E8 at the registered κ* = ∞ equals R2.", fontsize=7, color=INK2)
    fig.tight_layout(rect=(0, 0.025, 1, 1)); save(fig, "F_qual"); plt.close(fig)
    (FIGD / "F_qual_picks.json").write_text(json.dumps(picks), encoding="utf-8")


def figs(which=None):
    for name, fn in (("forest", f_forest), ("seeds", f_seeds), ("mechanism", f_mechanism), ("when", f_when), ("alpha", f_alpha), ("ens", f_ens), ("qual", f_qual)):
        if which and name not in which:
            continue
        try:
            fn(); print("fig", name, "ok")
        except Exception as e:   # one failing figure must not block the others
            import traceback; traceback.print_exc(); print("fig", name, "FAILED", e)


if __name__ == "__main__":
    if sys.argv[1] == "tables":
        tables()
    elif sys.argv[1] == "figs":
        figs(sys.argv[2:] or None)
