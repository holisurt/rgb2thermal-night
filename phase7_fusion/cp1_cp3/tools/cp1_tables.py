"""CP1 markdown tables for the report (new file). Reads P4/P7/stats/* -> P4/P7/stats/report_tables.md and checkpoints/seed_variance_cp1.csv"""
import csv, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT
ST = ROOT / "P4" / "P7" / "stats"
ORDER = ["TG", "B", "Bp", "R2"] + [f"E1_a{a / 10:.1f}" for a in (1, 2, 3, 4, 6, 7, 8, 9)] + [f"E2{v}-{g}" for v in "abc" for g in ("TG", "R2")] + \
        ["E3_p1", "E3_pinf", "E4-TG", "E4-R2"] + [f"E6_{b}_t{t}" for b in ("TG", "R2B") for t in (200, 400, 600)] + \
        ["TG-ens-2", "TG-ens-4", "TG-ens-10", "Bp-ens-2", "Bp-ens-4", "Bp-ens-10", "R2-2", "R2-4", "R2-10", "E5", "R2-K4"]
MS = [("recall_person", "rec người"), ("recall_vehicle", "rec xe"), ("pearson", "pearson"), ("dists", "DISTS"), ("false_hot_per_img", "false_hot"),
      ("lpips", "LPIPS"), ("psnr", "PSNR"), ("hot_precision", "hot_prec"), ("false_hot_on_lamp", "fh_lamp")]
out = []


def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def f(x, n=3):
    try:
        return f"{float(x):+.{n}f}"
    except (TypeError, ValueError):
        return ""


sv = []
for tag in ("msrs", "m3fdN", "fmb", "fmb_ZS"):
    ps = rd(ST / tag / "per_seed.csv")
    if not ps:
        continue
    t = defaultdict(lambda: defaultdict(list))
    for r in ps:
        t[r["config"]][r["metric"]].append(float(r["value"]))
    for c in t:
        for m, v in t[c].items():
            sv.append({"domain": tag, "config": c, "metric": m, "n_seeds": len(v), "mean": np.mean(v), "sd_ddof1": np.std(v, ddof=1) if len(v) > 1 else ""})
    dl = {(r["config"], r["ref"], r["metric"]): r for r in rd(ST / tag / "deltas.csv")}
    out.append(f"\n### {tag}: bảng chính (mean ± sd theo seed; n seed trong ngoặc ở cột cuối)\n")
    out.append("| cấu hình | " + " | ".join(l for _, l in MS) + " | n seed |")
    out.append("|---" * (len(MS) + 2) + "|")
    for c in ORDER:
        if c not in t:
            continue
        cells = []
        for m, _ in MS:
            v = t[c].get(m, [])
            cells.append(f"{np.mean(v):.3f} ± {np.std(v, ddof=1):.3f}" if len(v) > 1 else (f"{v[0]:.3f}" if v else ""))
        out.append(f"| {c} | " + " | ".join(cells) + f" | {len(t[c].get('pearson', []))} |")
    out.append(f"\n### {tag}: Δ so với TG và so với R2 (CI 95 % bootstrap; metric theo ảnh/vật TB qua seed chung)\n")
    out.append("| cấu hình | Δrec người vs TG | Δpearson vs TG | ΔDISTS vs TG | Δfalse_hot vs TG | Δrec người vs R2 | Δpearson vs R2 | ΔDISTS vs R2 | Δfalse_hot vs R2 |")
    out.append("|---" * 9 + "|")
    for c in ORDER:
        if c == "TG":
            continue
        cells = []
        for ref in ("TG", "R2"):
            for m in ("recall_person", "pearson", "dists", "false_hot_per_img"):
                r = dl.get((c, ref, m))
                cells.append(f"{f(r['delta'])} [{f(r['ci_lo'])}, {f(r['ci_hi'])}]" if r else "")
        if any(cells):
            out.append(f"| {c} | " + " | ".join(cells) + " |")
    cr = rd(ST / tag / "criteria.csv")
    if cr:
        out.append(f"\n### {tag}: tiêu chí D20 1–4 (vs TG) và tiêu chí 5 (vs R2, D25)\n")
        out.append("| cấu hình | 1 | 2 | 3 | 4 | đạt 1–4 | 5(i) | 5(ii) | hơn R2 |")
        out.append("|---" * 9 + "|")
        yn = lambda x: "✔" if x == "True" else ("✘" if x == "False" else "")
        for r in sorted(cr, key=lambda r: ORDER.index(r["config"]) if r["config"] in ORDER else 99):
            out.append(f"| {r['config']} | {yn(r['c1'])} | {yn(r['c2'])} | {yn(r['c3'])} | {yn(r['c4'])} | {yn(r['all_1_4'])} | {yn(r.get('c5_i', ''))} | {yn(r.get('c5_ii', ''))} | {yn(r.get('c5_better_than_R2', ''))} |")
    hl = rd(ST / tag / "holm.csv")
    if hl:
        out.append(f"\n### {tag}: Holm (so với R2)\n")
        out.append("| metric | cấu hình | Δ vs R2 | p bootstrap | p Holm |")
        out.append("|---|---|---|---|---|")
        for r in sorted(hl, key=lambda r: (r["metric"], float(r["p_holm"] or 1))):
            if r["p_boot"] in ("", None):
                continue
            out.append(f"| {r['metric']} | {r['config']} | {f(r['delta_vs_R2'])} | {float(r['p_boot']):.4f} | {float(r['p_holm']):.4f} |")
    ex = [r for r in rd(ST / tag / "deltas.csv") if r["ref"] not in ("TG", "R2")]
    if ex:
        out.append(f"\n### {tag}: so sánh E5 / E7 đăng ký trước\n")
        out.append("| so sánh | Δrec người | Δpearson | ΔDISTS | Δfalse_hot |")
        out.append("|---|---|---|---|---|")
        pairs = list(dict.fromkeys((r["config"], r["ref"]) for r in ex))
        for a, b in pairs:
            cells = []
            for m in ("recall_person", "pearson", "dists", "false_hot_per_img"):
                r = next((x for x in ex if x["config"] == a and x["ref"] == b and x["metric"] == m), None)
                cells.append(f"{f(r['delta'])} [{f(r['ci_lo'])}, {f(r['ci_hi'])}]" if r else "")
            out.append(f"| {a} − {b} | " + " | ".join(cells) + " |")
    s = rd(ST / tag / "strata.csv")
    if s:
        out.append(f"\n### {tag}: phân tầng recall (gộp vật × seed)\n")
        cf = list(dict.fromkeys(r["config"] for r in s if not r["stratum"].startswith("win")))
        out.append("| tầng | mức | " + " | ".join(cf) + " | n (vật×seed) |")
        out.append("|---" * (len(cf) + 3) + "|")
        lv = list(dict.fromkeys((r["stratum"], r["level"]) for r in s if not r["stratum"].startswith("win")))
        for st_, l in lv:
            rr = {r["config"]: r for r in s if r["stratum"] == st_ and r["level"] == l}
            out.append(f"| {st_} | {l} | " + " | ".join(f"{float(rr[c]['recall']):.3f}" if c in rr else "" for c in cf) + f" | {rr[cf[0]]['n_obj_seed'] if cf[0] in rr else ''} |")
        wl = [r for r in s if r["stratum"].startswith("win")]
        if wl:
            out.append("\nThắng/hòa/thua theo ảnh (pearson TB qua seed, so với TG): " + "; ".join(f"{r['config']} {r['recall']}" for r in wl))
e0 = rd(ST / "msrs" / "e0_summary.csv")
if e0:
    out.append("\n### MSRS E0 (10 seed, mean ± sd)\n")
    out.append("| chỉ số | mean | sd |"); out.append("|---|---|---|")
    for r in e0:
        out.append(f"| {r['metric']} | {r['mean']} | {r['sd_ddof1']} |")
lo = rd(ST / "alpha_lodo.csv")
if lo:
    out.append("\n### α*_LODO (E1)\n")
    out.append("| domain giữ lại | chọn trên | α* | Δrec người (TB domain khác) | trên domain giữ lại: Δrec người | Δpearson | ΔDISTS | Δfalse_hot |")
    out.append("|---" * 8 + "|")
    for r in lo:
        out.append(f"| {r['held_out']} | {r['others']} | {r['alpha_star']} | {r['mean_d_rec_person_others']} | {r.get('held_recall_person', '')} | {r.get('held_pearson', '')} | {r.get('held_dists', '')} | {r.get('held_false_hot_per_img', '')} |")
(ST / "report_tables.md").write_text("\n".join(out) + "\n", encoding="utf-8")
with open(ROOT / "checkpoints" / "seed_variance_cp1.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["domain", "config", "metric", "n_seeds", "mean", "sd_ddof1"]); w.writeheader(); w.writerows(sv)
print("tables", len(out), "lines; seed_variance rows", len(sv))
