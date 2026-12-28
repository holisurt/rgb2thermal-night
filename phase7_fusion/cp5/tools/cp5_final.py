"""CP5 Pha 4 (new file; cp3_final / cp3_hyp / cp3_mech imported, NOT modified): v3 draft of T1-T6, E7 with disjoint pairs (D32),
V3 with all seeds (tau* fixed), comparison with v2 (TEST_LOG #40), figures. Inputs: P4/P9/stats/<tag>/* (cp5_stats.py), P4/P9/eval.
  mech     copy the v2 mechanism units (P4/P7/stats_cp3/mech/<tag>/units_s*.csv, never overwriting) to P4/P9/stats/mech/<tag>, then summarize
  hyp      T6 v3 (H1-H6 on KAIST-N, rules of TEST_LOG #35) -> P4/P9/final/T6_hypotheses.csv
  e7       D32 E7 with disjoint pairs, every domain -> P4/P9/stats/e7_pairs.csv
  v3       V3 'v3 — đủ seed' (a1, Δ_img, H7, H8, tau* = 0.2224 fixed) -> P4/P9/v3/*
  tables   T1-T5 (+ LLVIP-N), v2 columns in T2/T3/T6, #40 changes -> P4/P9/final/*.csv, TABLES_FINAL_v3.md, changes_vs_v2.csv
  figs     F_seeds, F_forest, F_when, F_alpha, F_mechanism, F_ens (every domain), F_v3, F_qual -> P4/P9/figs (300 dpi PNG + PDF)"""
import csv, json, shutil, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp5_common import ROOT, P9, now, changelog, status   # noqa: E402
import cp3_final as CF   # noqa: E402

ST = P9 / "stats"; FIN = P9 / "final"; FIGD = P9 / "figs"; V2RAW = ROOT / "FROZEN" / "v2" / "raw" / "P4" / "P7"
CF.ST, CF.FIN, CF.FIGD = ST, FIN, FIGD
CF.DP = CF.DP + [("llvipN", "LLVIP-N", "V2 đêm tối (D33; TG trong phân phối)")]
CF.LEAK["llvipN"] = "TG: LLVIP train trong tập train TG, LLVIP test là val của TG (trong phân phối cho TG); TherA-B: chưa rõ"
CF.FIG_DOMS = CF.FIG_DOMS + [("llvipN", "LLVIP-N (V2, dark night)")]
CF.DOM_COL["llvipN"] = CF.C[7]
TAGS = ["msrs", "fmb", "fmb7", "m3fdN", "kaistN"]
LAB = {t: l for t, l, _ in CF.DP}
rd, wr, fnum = CF.rd, CF.wr, CF.fnum


def _hot_counts(tag):
    base = {"fmb7": "fmb", "fmb7_ZS": "fmb", "fmb_ZS": "fmb"}.get(tag, tag)
    roots = [ROOT / "P4" / "P7" / r / base for r in ("eval", "eval_cp2", "eval_cp3")] + [P9 / "eval" / base]
    zs = {Path(r["file"]).stem for r in rd(ROOT / "data" / "FMB_v2" / "eval_set.csv") if r["zs"] == "True"} if tag.endswith("_ZS") else None
    seen = defaultdict(set); names = set()
    for root in roots:
        for d in sorted(root.glob("s42*")):
            for r in rd(d / "per_object.csv"):
                if r["config"] == "TG" and r["seed"] == "42" and (zs is None or r["stem"] in zs) and r["gt_hot"] == "True":
                    seen[r["cls"]].add((r["stem"], r["obj"]))
            for r in rd(d / "per_image.csv"):
                if r["config"] == "TG" and r["seed"] == "42" and (zs is None or r["name"] in zs):
                    names.add(r["name"])
    return len(names), {k: len(v) for k, v in seen.items()}


_mde0 = CF.mde


def _mde(tag):
    if tag == "llvipN":
        return " / ".join(f"{float(x['MDE_delta_recall_person']):.3f}" for x in rd(ROOT / "data" / "LLVIP_v2" / "power_MDE.csv"))
    return _mde0(tag)


CF.hot_counts, CF.mde = _hot_counts, _mde

_save0 = CF.save


def _save(fig, name):
    """F_alpha: with 6 domains the one-row legend (ncol = 6) ran past the right edge; re-flow it to 3 columns below the panels."""
    if name == "F_alpha" and fig.legends:
        lg = fig.legends[0]; hs, ls_ = lg.legend_handles, [t.get_text() for t in lg.get_texts()]
        lg.remove()
        fig.set_size_inches(13, 3.9)
        fig.legend(hs, ls_, loc="lower center", ncol=3, frameon=False, fontsize=8, bbox_to_anchor=(0.5, 0.045))
        fig.tight_layout(rect=(0, 0.2, 1, 1))
    _save0(fig, name)


CF.save = _save


# ------------------------------------------------------------------ mechanism
def mech():
    import cp5_eval as CE
    for t in ("fmb", "fmb7", "m3fdN", "kaistN"):
        od = ST / "mech" / t; od.mkdir(parents=True, exist_ok=True)
        for p in sorted((ROOT / "P4" / "P7" / "stats_cp3" / "mech" / t).glob("units_s*.csv")):
            if not (od / p.name).exists():
                shutil.copy2(p, od / p.name)
    for t in TAGS + ["llvipN"]:
        CE.mech("mechsum", t)


# ------------------------------------------------------------------ T6 (H1-H6, KAIST-N)
def hyp():
    import cp3_hyp as H
    H.ST = ST / "kaistN"; H.MECH = ST / "mech" / "kaistN" / "mech_survival_diff.csv"; H.OUT = FIN
    H.main()


# ------------------------------------------------------------------ D32 E7 disjoint pairs
def e7():
    import cp5_stats as T
    rows = []
    for tag in TAGS:
        D = T.data(tag)
        for ref in ("TG-ens-2", "Bp-ens-2"):
            for m in ("recall_person", "pearson", "dists", "false_hot_per_img"):
                est, lo, hi, p2, nu, used = T.pair_delta(D, T.PAIRS, ref, m)
                rows.append({"tag": tag, "domain_pipeline": LAB[tag], "contrast": f"R2-1 − {ref}", "metric": m, "delta": est, "ci_lo": lo, "ci_hi": hi,
                             "p_boot": p2, "n_units": nu, "pairs": " ".join(f"{i}-{j}" for i, j in used), "n_pairs": len(used)})
    wr(ST / "e7_pairs.csv", rows)
    for r in rows:
        if r["metric"] in ("recall_person", "pearson"):
            print(r["tag"], r["contrast"], r["metric"], r["delta"], r["ci_lo"], r["ci_hi"], r["n_pairs"])


# ------------------------------------------------------------------ V3 'v3 — đủ seed'
def v3():
    import cp5_stats as T
    out = P9 / "v3"; out.mkdir(parents=True, exist_ok=True)
    sp, dim, gate, lev = [], [], [], []
    res = {}
    for tag in TAGS:
        D = T.data(tag); ss = T.seeds_full(D)
        a1 = T.a1_feat(tag, [int(s) for s in ss]); di = T.delta_img(D, ss)
        r = T.boot_spearman(D, a1, di); r.update({"tag": tag, "seeds": " ".join(ss), "n_seeds": len(ss)}); sp.append(r)
        for n in sorted(di):
            if n in a1:
                dim.append({"tag": tag, "name": n, "a1": a1[n], "delta_img": di[n], "route": "R2" if a1[n] >= T.TAU else "B"})
        h = T.h8(T.data(tag), a1, ss); res[tag] = h
        for k, v in h["deltas"].items():
            gate.append({"tag": tag, "comp": k, "delta": v[0], "lo": v[1], "hi": v[2], "p2": v[3], "n_units": v[4], "frac_R2": h["frac_R2"]})
        for c in ("TG", "B", "R2", "G"):
            for m in ("pearson", "false_hot_per_img", "recall_person", "dists"):
                lv = T.level(T.data(tag), c, m, ss)
                lev.append({"tag": tag, "config": c, "metric": m, "level": lv[0], "lo": lv[1], "hi": lv[2]})
    g = {r["tag"]: r for r in sp}; kk = g["kaistN"]; same = all(g[d]["spearman"] > 0 for d in ("msrs", "fmb"))
    h7 = "ĐẠT" if (kk["lo"] > 0 and same) else ("KHÔNG ĐẠT" if (kk["hi"] < 0 or (kk["lo"] > 0 and not same)) else "KHÔNG KẾT LUẬN")
    verdict = {"label": "v3 — đủ seed", "time": now(), "tau_star": T.TAU, "H7": h7, "H7_kaistN": kk, "H7_dev": {d: g[d] for d in ("msrs", "fmb")},
               "H8": res["kaistN"]["verdict"], "H8_parts": res["kaistN"]["parts"], "H8_frac_R2_kaistN": res["kaistN"]["frac_R2"],
               "v2_ref (CP4a)": json.loads((ROOT / "P4" / "P8" / "v3" / "verdict_v3.json").read_text(encoding="utf-8")).get("H7"),
               "v2_ref_H8 (CP4a)": json.loads((ROOT / "P4" / "P8" / "v3" / "verdict_v3.json").read_text(encoding="utf-8")).get("H8")}
    for name, rows in (("spearman.csv", sp), ("per_image_v3.csv", dim), ("gate_vs_refs.csv", gate), ("levels.csv", lev)):
        wr(out / name, rows)
    (out / "verdict_v3_fullseeds.json").write_text(json.dumps(verdict, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(verdict, indent=1, ensure_ascii=False))
    return verdict


# ------------------------------------------------------------------ tables + v2 columns + #40
def _v2(name):
    return rd(V2RAW / "final" / name)


def tables():
    CF.tables()   # T1-T5 + TABLES_FINAL.md from P9/stats (T6 from P9/final/T6_hypotheses.csv)
    # T1: LLVIP-N units
    t1 = rd(FIN / "T1_datasets.csv")
    for r in t1:
        if r["tag"] == "llvipN":
            r["bootstrap_unit"] = "cụm (cảnh, frame // 50)"; r["n_units"] = len({x["cluster"] for x in rd(ROOT / "data" / "LLVIP_v2" / "eval_set.csv")})
    wr(FIN / "T1_datasets.csv", t1)
    # T5 + LLVIP-N mechanism
    t5 = rd(FIN / "T5_mechanism.csv")
    for r in rd(ST / "mech" / "llvipN" / "mech_survival.csv"):
        t5.append({"domain_pipeline": "LLVIP-N", "kind": "survival", **{k: r.get(k, "") for k in ("cls", "group", "rule", "survival", "ci_lo", "ci_hi", "n_units", "seeds", "boot_unit")}})
    for r in rd(ST / "mech" / "llvipN" / "mech_survival_diff.csv"):
        t5.append({"domain_pipeline": "LLVIP-N", "kind": "diff " + r["contrast"], "cls": r["cls"], "group": r["contrast"], "rule": r["rule"],
                   "survival": r["delta"], "ci_lo": r["ci_lo"], "ci_hi": r["ci_hi"], "n_units": "", "seeds": r["seeds"], "boot_unit": r["boot_unit"]})
    wr(FIN / "T5_mechanism.csv", t5)
    changes = []
    # T2 + v2 columns
    v2 = {(r["tag"], r["config"], r["metric"]): r for r in _v2("T2_main.csv")}
    t2 = rd(FIN / "T2_main.csv")
    for r in t2:
        o = v2.get((r["tag"], r["config"], r["metric"]))
        r.update({"v2_n_seeds": o["n_seeds"] if o else "", "v2_mean": o["mean"] if o else "", "v2_sd": o["sd"] if o else "",
                  "v2_level_seedavg": o["level_seedavg"] if o else "", "v2_ci_lo": o["ci_lo"] if o else "", "v2_ci_hi": o["ci_hi"] if o else ""})
        x, lo, hi = fnum(r["level_seedavg"]), fnum(r["v2_ci_lo"]), fnum(r["v2_ci_hi"])
        sh = (x is not None and lo is not None and hi is not None and not (lo <= x <= hi))
        r["shift_outside_v2_ci"] = sh if o else ""
        if sh:
            changes.append({"table": "T2", "tag": r["tag"], "item": f"{r['config']} / {r['metric']}", "kind": "dịch đáng kể",
                            "v2": f"{float(o['level_seedavg']):.4f} [{lo:.4f}; {hi:.4f}] ({o['n_seeds']} seed)", "v3": f"{x:.4f} ({r['n_seeds']} seed)"})
    wr(FIN / "T2_main.csv", t2)
    # T3 + v2 columns
    v3c = {(r["tag"], r["config"]): r for r in _v2("T3_rules_vs_R2.csv")}
    t3 = rd(FIN / "T3_rules_vs_R2.csv")
    for r in t3:
        o = v3c.get((r["tag"], r["config"]))
        for m in CF.T3_M:
            for suf in ("", "_lo", "_hi"):
                r[f"v2_d_{m}{suf}"] = o.get(f"d_{m}{suf}", "") if o else ""
            x, lo, hi = fnum(r.get(f"d_{m}")), fnum(r.get(f"v2_d_{m}_lo")), fnum(r.get(f"v2_d_{m}_hi"))
            if x is not None and lo is not None and hi is not None and not (lo <= x <= hi):
                changes.append({"table": "T3", "tag": r["tag"], "item": f"{r['config']} − R2 / {m}", "kind": "dịch đáng kể",
                                "v2": f"{float(o['d_' + m]):+.4f} [{lo:+.4f}; {hi:+.4f}]", "v3": f"{x:+.4f}"})
        for k in ("c1_4_vs_TG", "c5_better_than_R2"):
            r[f"v2_{k}"] = o.get(k, "") if o else ""
            if o and str(o.get(k, "")) != "" and str(r.get(k, "")) != "" and str(o[k]) != str(r[k]):
                changes.append({"table": "T3", "tag": r["tag"], "item": f"{r['config']} {k}", "kind": "đổi", "v2": o[k], "v3": r[k]})
    wr(FIN / "T3_rules_vs_R2.csv", t3)
    # criteria of the baselines / R2 vs TG (criteria 1-4) for every config, also R2 itself
    for tag in [t[0] for t in CF.DP if t[0] != "llvipN"]:
        c2 = {r["config"]: r for r in rd(V2RAW / "stats_cp3" / tag / "criteria.csv")}
        c3 = {r["config"]: r for r in rd(ST / tag / "criteria.csv")}
        for c in sorted(set(c2) & set(c3)):
            for k in ("c1", "c2", "c3", "c4", "all_1_4", "c5_better_than_R2"):
                if c2[c].get(k, "") != c3[c].get(k, "") and (c2[c].get(k, ""), c3[c].get(k, "")) != ("", ""):
                    changes.append({"table": "criteria", "tag": tag, "item": f"{c} {k}", "kind": "đổi", "v2": c2[c].get(k, ""), "v3": c3[c].get(k, "")})
    # T6 + v2 verdict
    v6 = {r["hypothesis"]: r for r in _v2("T6_hypotheses.csv")}
    t6 = rd(FIN / "T6_hypotheses.csv")
    for r in t6:
        o = v6.get(r["hypothesis"]); r["v2_verdict"] = o["verdict"] if o else ""; r["v2_numbers"] = o["numbers"] if o else ""
        if o and o["verdict"] != r["verdict"]:
            changes.append({"table": "T6", "tag": "kaistN", "item": r["hypothesis"], "kind": "đổi", "v2": o["verdict"], "v3": r["verdict"]})
    wr(FIN / "T6_hypotheses.csv", t6)
    # E7 signs per domain: v2 (T4, seed-42 R2-1 vs ens) vs v3 (D32 disjoint pairs)
    v4 = {(r["tag"], r["config"], r["ref"], r["metric"]): r for r in _v2("T4_controls.csv")}
    for r in rd(ST / "e7_pairs.csv"):
        ref = r["contrast"].split(" − ")[1]
        o = v4.get((r["tag"], "R2-1", ref, r["metric"]))
        x = fnum(r["delta"])
        if o and x is not None:
            s2, s3 = np.sign(float(o["delta"])), np.sign(x)
            if s2 != s3:
                changes.append({"table": "E7", "tag": r["tag"], "item": f"{r['contrast']} / {r['metric']} (dấu)", "kind": "đổi",
                                "v2": f"{float(o['delta']):+.4f}", "v3": f"{x:+.4f} (5 cặp rời)"})
            lo, hi = float(o["ci_lo"]), float(o["ci_hi"])
            if not (lo <= x <= hi):
                changes.append({"table": "E7", "tag": r["tag"], "item": f"{r['contrast']} / {r['metric']}", "kind": "dịch đáng kể",
                                "v2": f"{float(o['delta']):+.4f} [{lo:+.4f}; {hi:+.4f}]", "v3": f"{x:+.4f}"})
    # H7 / H8 (reference: CP4a V3 values)
    vf = P9 / "v3" / "verdict_v3_fullseeds.json"
    if vf.exists():
        v = json.loads(vf.read_text(encoding="utf-8"))
        for h in ("H7", "H8"):
            ref = v.get(f"v2_ref (CP4a)") if h == "H7" else v.get("v2_ref_H8 (CP4a)")
            if ref and ref != v[h]:
                changes.append({"table": "V3", "tag": "kaistN", "item": h, "kind": "đổi", "v2": ref, "v3": v[h]})
    wr(FIN / "changes_vs_v2.csv", changes or [{"table": "", "tag": "", "item": "không có", "kind": "", "v2": "", "v3": ""}])
    md = (FIN / "TABLES_FINAL.md").read_text(encoding="utf-8").replace("# TABLES_FINAL — bảng tổng hợp CP3 (bản nháp cho bài báo)",
                                                                       "# TABLES_FINAL_v3 — bảng tổng hợp CP5, bản nháp v3 (đủ seed)")
    md = md.replace("bởi `P4\\P7\\tools\\cp3_final.py` từ `P4\\P7\\stats_cp3\\`", "bởi `P4\\P9\\tools\\cp5_final.py` (gọi `cp3_final.py`) từ `P4\\P9\\stats\\`")
    L = [md, "", "## So với v2 (TEST_LOG #40)", "",
         f"Kết luận \"đổi\": {sum(1 for c in changes if c['kind'] == 'đổi')}; con số \"dịch đáng kể\" (ước lượng v3 ngoài CI 95 % của v2): {sum(1 for c in changes if c['kind'] == 'dịch đáng kể')}. Chi tiết: `changes_vs_v2.csv`.", "",
         "| bảng | domain | mục | loại | v2 | v3 |", "|---|---|---|---|---|---|"]
    for c in changes:
        L.append(f"| {c['table']} | {c['tag']} | {c['item']} | {c['kind']} | {c['v2']} | {c['v3']} |")
    L += ["", "## E7 với cặp seed rời (D32): R2-1 − X-ens-2, trung bình 5 cặp", "", "| domain | so sánh | metric | Δ [CI] | cặp |", "|---|---|---|---|---|"]
    for r in rd(ST / "e7_pairs.csv"):
        L.append(f"| {r['domain_pipeline']} | {r['contrast']} | {r['metric']} | {CF.vn(fnum(r['delta']), 3, True)} [{CF.vn(fnum(r['ci_lo']), 3, True)}; {CF.vn(fnum(r['ci_hi']), 3, True)}] | {r['pairs']} |")
    (FIN / "TABLES_FINAL_v3.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (FIN / "TABLES_FINAL.md").unlink()
    print(now(), "tables v3; changes", len(changes))
    return changes


# ------------------------------------------------------------------ figures
def f_ens_all():
    plt = CF._plt()
    doms = [(t, l) for t, l in CF.FIG_DOMS if not t.endswith("_ZS") and (ST / t / "per_seed.csv").exists()]
    mets = [("recall_person", "Person recall"), ("pearson", "Pearson r"), ("false_hot_per_img", "False hot blobs / image")]
    fam = [("TG-ens", "TG ensemble (k seeds)", CF.CFG_COL["TG"]), ("Bp-ens", "B′ ensemble (k seeds)", CF.CFG_COL["B"]), ("R2", "R2 of k-seed ensembles", CF.CFG_COL["R2"])]
    fig, axs = plt.subplots(len(doms), 3, figsize=(10.5, 2.35 * len(doms)), squeeze=False)
    for i, (t, l) in enumerate(doms):
        ps = CF.per_seed(t)
        for k, (m, ml) in enumerate(mets):
            ax = axs[i][k]
            for pre, lab, col in fam:
                ks, vs = [], []
                for kk in (1, 2, 4, 10):
                    v = ps.get(f"{pre}-{kk}", {}).get(m, {})
                    if v:
                        ks.append(kk); vs.append(np.mean(list(v.values())))
                if ks:
                    ax.plot(ks, vs, color=col, lw=1.6, marker="o", ms=4, label=lab)
            ax.set_xscale("log"); ax.set_xticks([1, 2, 4, 10]); ax.set_xticklabels(["1", "2", "4", "10"])
            if i == len(doms) - 1:
                ax.set_xlabel("k (number of seeds averaged)")
            ax.set_title(f"{l} — {ml}" if k == 0 else ml, loc="left", color=CF.INK, fontsize=8.5)
    h, l_ = axs[0][0].get_legend_handles_labels()
    fig.legend(h, l_, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.0))
    fig.text(0.01, 0.003, "One ensemble per k (seeds 42…42+k−1); R2-k = 0.5·TG-ens-k + 0.5·B′-ens-k. E7 at equal cost with disjoint seed pairs: TABLES_FINAL_v3 (D32).",
             fontsize=7.5, color=CF.INK2)
    fig.tight_layout(rect=(0, 0.015, 1, 0.975)); CF.save(fig, "F_ens"); plt.close(fig)


def f_v3():
    plt = CF._plt()
    import cp5_stats as T
    rows = rd(P9 / "v3" / "per_image_v3.csv"); sp = {r["tag"]: r for r in rd(P9 / "v3" / "spearman.csv")}
    doms = [t for t in TAGS if any(r["tag"] == t for r in rows)]
    fig, axs = plt.subplots(1, len(doms), figsize=(2.6 * len(doms), 2.9), sharey=True)
    for a, t in zip(axs, doms):
        rr = [r for r in rows if r["tag"] == t]
        x = np.array([float(r["a1"]) for r in rr]); y = np.array([float(r["delta_img"]) for r in rr])
        a.scatter(x, y, s=8, alpha=0.55, color=CF.DOM_COL[t], edgecolors="none")
        a.axhline(0, color=CF.INK2, lw=0.8); a.axvline(T.TAU, color=CF.C[7], lw=1.1, ls="--")
        s = sp[t]
        a.set_title(f"{dict(CF.FIG_DOMS)[t]}\nρ = {float(s['spearman']):+.2f} [{float(s['lo']):+.2f}, {float(s['hi']):+.2f}], {s['n_seeds']} seeds", loc="left", fontsize=8, color=CF.INK)
        a.set_xlabel("a1 = Pearson r(TG, B′) (no GT)")
    axs[0].set_ylabel("Δ_img = r(R2) − max(r(TG), r(B))")
    fig.text(0.01, 0.005, f"One point per image (mean over seeds). Dashed: τ* = {T.TAU:.4f} (fixed in CP4a, D31). ρ: Spearman, 95% bootstrap CI over images / clusters.",
             fontsize=7.5, color=CF.INK2)
    fig.tight_layout(rect=(0, 0.04, 1, 1)); CF.save(fig, "F_v3"); plt.close(fig)


def figs():
    import cp5_eval   # noqa: F401  (kaistN / llvipN domain patches for F_qual)
    CF.figs(["forest", "seeds", "mechanism", "when", "alpha", "qual"])
    for fn in (f_ens_all, f_v3):
        try:
            fn(); print("fig", fn.__name__, "ok")
        except Exception as e:   # noqa: BLE001
            import traceback; traceback.print_exc(); print("fig", fn.__name__, "FAILED", e)


if __name__ == "__main__":
    {"mech": mech, "hyp": hyp, "e7": e7, "v3": v3, "tables": tables, "figs": figs}[sys.argv[1]]()
