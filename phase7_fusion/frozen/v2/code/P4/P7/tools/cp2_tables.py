"""CP2 tables (new file): P4/P7/stats_cp2/<tag>/*.csv -> P4/P7/stats_cp2/report_tables_cp2.md (+ checkpoints copy at packing).
Numbers with a decimal comma (Vietnamese report)."""
import csv, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ST2 = Path(r"W:\RGB2Thermal\P4\P7\stats_cp2")
TAGS = [("msrs", "MSRS clean98 (phát triển)"), ("fmb", "FMB-ALL, TG style 10 (mốc chính D23)"), ("fmb_ZS", "FMB-ZS, TG style 10 (mốc chính D23)"),
        ("fmb7", "FMB-ALL, TG style 7 (D26, độ nhạy)"), ("fmb7_ZS", "FMB-ZS, TG style 7 (D26, độ nhạy)"), ("m3fdN", "M3FD-N (đối chứng rò rỉ)")]
ORDER = ["TG", "B", "Bp", "R2", "R2-sym", "E1_a0.1", "E1_a0.2", "E1_a0.3", "E1_a0.4", "E1_a0.6", "E1_a0.7", "E1_a0.8", "E1_a0.9",
         "E2a-TG", "E2a-R2", "E2b-TG", "E2b-R2", "E2c-TG", "E2c-R2", "E3_p1", "E3_pinf", "E4-TG", "E4-R2",
         "TG-ens-2", "TG-ens-4", "TG-ens-10", "Bp-ens-2", "Bp-ens-4", "R2-2", "R2-4", "R2-10", "E5", "R2-K4"]
KEY = ["B", "R2", "R2-sym", "E1_a0.4", "E2c-R2", "E2c-TG", "E3_p1", "E4-R2"]


def vn(x, d=3):
    try:
        return f"{float(x):.{d}f}".replace(".", ",")
    except (TypeError, ValueError):
        return str(x).replace(".", ",")


def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def main():
    L = ["# Bảng kết quả CP2 (13/12/2026)", "",
         "Nguồn: `P4\\P7\\stats_cp2\\<tag>\\*.csv` (cp2_stats.py). mean ± sd theo seed (ddof 1). Δ = cấu hình − tham chiếu, trung bình qua các seed chung, CI 95% bootstrap 2000 (ảnh; M3FD: cụm cảnh). "
         "R2-sym và E1 α 0,4 là **exploratory (D27)**. Pipeline TG7 là phân tích độ nhạy (D26), không thay mốc chính D23.", ""]
    for tag, title in TAGS:
        mt = {r["config"]: r for r in rd(ST2 / tag / "main_table.csv")}
        if not mt:
            continue
        L += [f"## {title} (`{tag}`)", "", "### Trung bình theo seed", "",
              "| cấu hình | seed | recall người | recall xe | pearson | DISTS | false_hot/ảnh | PSNR |", "|---|---|---|---|---|---|---|---|"]
        for c in ORDER + sorted(set(mt) - set(ORDER)):
            if c in mt:
                r = mt[c]
                L.append(f"| {c}{' (expl.)' if r.get('label') else ''} | {r['n_seeds']} | " + " | ".join(vn(r[m]) if r[m] else "" for m in
                         ("recall_person", "recall_vehicle", "pearson", "dists", "false_hot_per_img", "psnr")) + " |")
        dl = {(r["config"], r["ref"], r["metric"]): r for r in rd(ST2 / tag / "deltas.csv")}
        L += ["", "### Δ so với TG, R2 và B (cấu hình chính)", "", "| cấu hình | so với | Δ recall người [CI] | Δ pearson [CI] | Δ DISTS [CI] | Δ false_hot [CI] |", "|---|---|---|---|---|---|"]
        for c in KEY:
            for ref in ("TG", "R2", "B"):
                cells = []
                for m in ("recall_person", "pearson", "dists", "false_hot_per_img"):
                    r = dl.get((c, ref, m))
                    cells.append(f"{vn(r['delta'])} [{vn(r['ci_lo'])}; {vn(r['ci_hi'])}]" if r else "")
                if any(cells):
                    L.append(f"| {c} | {ref} | " + " | ".join(cells) + " |")
        ens = [k for k in dl if k[0] in ("R2-1", "R2-2", "R2-4", "R2-10", "E5", "R2-K4", "TG-ens-2") and k[2] in ("recall_person", "pearson")]
        if ens:
            L += ["", "### E5 / E7 (cặp đăng ký)", "", "| cấu hình | so với | metric | Δ [CI] | seed |", "|---|---|---|---|---|"]
            for k in sorted(ens):
                r = dl[k]; L.append(f"| {k[0]} | {k[1]} | {k[2]} | {vn(r['delta'])} [{vn(r['ci_lo'])}; {vn(r['ci_hi'])}] | {r['seeds']} |")
        cr = rd(ST2 / tag / "criteria.csv")
        L += ["", "### Tiêu chí (1–4 so với TG; 5 so với R2)", "", "| cấu hình | 1 | 2 | 3 | 4 | 1–4 | 5(i) | 5(ii) | hơn R2 |", "|---|---|---|---|---|---|---|---|---|"]
        tick = lambda v: {"True": "✓", "False": "✗", "": "–"}.get(v, v)
        for c in ORDER:
            r = next((x for x in cr if x["config"] == c), None)
            if r:
                L.append(f"| {c}{' (expl.)' if r.get('label') else ''} | " + " | ".join(tick(r[k]) for k in ("c1", "c2", "c3", "c4", "all_1_4", "c5_i", "c5_ii", "c5_better_than_R2")) + " |")
        ho = rd(ST2 / tag / "holm.csv")
        sig = [r for r in ho if r["p_holm"] and float(r["p_holm"]) < 0.05]
        L += ["", f"### Holm so với R2 (p_holm < 0,05: {len(sig)} / {len(ho)} phép so sánh)", "", "| họ | metric | cấu hình | Δ so với R2 | p_boot | p_holm |", "|---|---|---|---|---|---|"]
        for r in sig:
            L.append(f"| {r['family']} | {r['metric']} | {r['config']} | {vn(r['delta_vs_R2'])} | {vn(r['p_boot'])} | {vn(r['p_holm'])} |")
        L.append("")
    (ST2 / "report_tables_cp2.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("tables", len(L), "lines")


if __name__ == "__main__":
    main()
