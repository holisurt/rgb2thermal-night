"""CP3 report tables (new file): generated markdown snippets in P4/P7/report_parts_cp3/ from P4/P7/final/T*.csv and stats_cp3.
  03c_hyp_table.md   T6 verdicts
  04b_e8_table.md    E8_k3 (exploratory) vs R2 on every domain
  05b_mech_table.md  survival in R2 by group, every domain
  07_tables.md       short version of T1-T6 (T1 + key T2 rows + counts of T3/T4) with pointers"""
import csv, sys
from collections import defaultdict
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp3_common import ROOT, now

P7 = ROOT / "P4" / "P7"; FIN = P7 / "final"; RP = P7 / "report_parts_cp3"; ST = P7 / "stats_cp3"


def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8-sig"))) if Path(p).exists() else []


def f(x, d=3, s=True):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return "—"
    return (f"{v:+.{d}f}" if s else f"{v:.{d}f}").replace(".", ",")


def ci(r, k="delta", d=3):
    return f"{f(r[k], d)} [{f(r['ci_lo'], d)}; {f(r['ci_hi'], d)}]" if r else "—"


TAGS = [("msrs", "MSRS"), ("fmb", "FMB-ALL · TG10"), ("fmb_ZS", "FMB-ZS · TG10"), ("fmb7", "FMB-ALL · TG7"), ("fmb7_ZS", "FMB-ZS · TG7"), ("m3fdN", "M3FD-N"), ("kaistN", "KAIST-N")]


def hyp():
    L = ["### 3.3 Kết luận H1–H6", "", "| H | kết luận | số liệu (Δ [CI 95%], bootstrap theo cụm) |", "|---|---|---|"]
    for r in rd(FIN / "T6_hypotheses.csv"):
        L.append(f"| {r['hypothesis']} | **{r['verdict']}** | {r['numbers']} |")
    (RP / "03c_hyp_table.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def e8():
    L = ["| domain / pipeline | seed B | Δrecall người | Δfalse_hot | Δpearson | ΔDISTS | tiêu chí 5 (i)/(ii) |", "|---|---|---|---|---|---|---|"]
    for t, lab in TAGS:
        dl = {(r["config"], r["ref"], r["metric"]): r for r in rd(ST / t / "deltas.csv")}
        cr = {r["config"]: r for r in rd(ST / t / "criteria.csv")}
        g = lambda m: dl.get(("E8_k3", "R2", m))
        if not g("pearson"):
            continue
        c = cr.get("E8_k3", {})
        L.append(f"| {lab} | {len(g('pearson')['seeds'].split())} | {ci(g('recall_person'))} | {ci(g('false_hot_per_img'))} | {ci(g('pearson'))} | {ci(g('dists'))} | "
                 f"{'✓' if c.get('c5_i') == 'True' else '✗'} / {'✓' if c.get('c5_ii') == 'True' else '✗'} → {'**hơn R2**' if c.get('c5_better_than_R2') == 'True' else 'không'} |")
    L.append("\nΔ = E8_k3 − R2, CI 95% (bootstrap theo ảnh; theo cụm ở M3FD-N và KAIST-N). Họ Holm riêng \"D29 exploratory\".")
    (RP / "04b_e8_table.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def mech():
    L = ["| domain / pipeline | seed B | loại blob | TG-only | B′-only | both | both − TG-only | both − B′-only |", "|---|---|---|---|---|---|---|---|"]
    T5 = rd(FIN / "T5_mechanism.csv")
    for d in dict.fromkeys(r["domain_pipeline"] for r in T5):
        for cls in ("false", "real"):
            s = {r["group"]: r for r in T5 if r["domain_pipeline"] == d and r["cls"] == cls and r["rule"] == "R2" and r["kind"] == "survival"}
            df = {r["group"]: r for r in T5 if r["domain_pipeline"] == d and r["cls"] == cls and r["rule"] == "R2" and r["kind"].startswith("diff")}
            if not s:
                continue
            c = lambda r: f"{f(r['survival'], 2, False)} [{f(r['ci_lo'], 2, False)}; {f(r['ci_hi'], 2, False)}]" if r else "—"
            cd = lambda r: f"{f(r['survival'], 2)} [{f(r['ci_lo'], 2)}; {f(r['ci_hi'], 2)}]" if r else "—"
            L.append(f"| {d} | {len(next(iter(s.values()))['seeds'].split())} | {'giả' if cls == 'false' else 'thật'} | {c(s.get('TG-only'))} | {c(s.get('B-only'))} | {c(s.get('both'))} | "
                     f"{cd(df.get('both - TG-only'))} | {cd(df.get('both - B-only'))} |")
    L.append("\nTỉ lệ còn sống trong R2 (blob giả: vẫn là blob giả; blob thật: vẫn được giữ), CI 95% bootstrap theo ảnh (cụm cho KAIST-N, M3FD-N).")
    (RP / "05b_mech_table.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def tables():
    L = ["## 7. Bảng T1–T6 (tóm tắt)", "", "Bản đầy đủ: `P4\\P7\\final\\TABLES_FINAL.md` và `T1_datasets.csv` … `T6_hypotheses.csv` (trong zip, thư mục `final/`).", "",
         "**T1 — dữ liệu**", "", "| domain / pipeline | vai trò | ảnh | đơn vị bootstrap | người nóng | xe nóng | seed TG / B | MDE |", "|---|---|---|---|---|---|---|---|"]
    for r in rd(FIN / "T1_datasets.csv"):
        L.append(f"| {r['domain_pipeline']} | {r['role']} | {r['n_images']} | {r['n_units']} {r['bootstrap_unit']} | {r['n_hot_person']} | {r['n_hot_vehicle']} | {r['n_seeds_TG']} / {r['n_seeds_B']} | {r['MDE_delta_recall_person (rho 0.082 / 0.2)']} |")
    L += ["", "**T2 — mốc chính (mean ± sd theo seed)**", "", "| domain / pipeline | cấu hình | recall người | pearson | DISTS | false_hot/ảnh | PSNR |", "|---|---|---|---|---|---|---|"]
    T2 = rd(FIN / "T2_main.csv")
    for t, lab in TAGS:
        for cfg in ("TG", "B (TherA-B)", "R2", "E2c-R2", "E8 κ=3 (khám phá)"):
            cell = {}
            for m in ("recall_person", "pearson", "dists", "false_hot_per_img", "psnr"):
                r = next((x for x in T2 if x["tag"] == t and x["config"] == cfg and x["metric"] == m), None)
                cell[m] = (f"{f(r['mean'], 2 if m == 'psnr' else 3, False)} ± {f(r['sd'], 2 if m == 'psnr' else 3, False)}" if r and r["sd"] else (f(r["mean"], 3, False) if r else "—"))
            if any(v != "—" for v in cell.values()):
                L.append(f"| {lab} | {cfg} | " + " | ".join(cell[m] for m in ("recall_person", "pearson", "dists", "false_hot_per_img", "psnr")) + " |")
    T3 = rd(FIN / "T3_rules_vs_R2.csv")
    L += ["", "**T3 — luật hơn R2 theo tiêu chí 5** (mọi domain; đầy đủ Δ, CI, p Holm trong T3_rules_vs_R2.csv)", ""]
    for t, lab in TAGS:
        b = [r["config"] for r in T3 if r["tag"] == t and r["c5_better_than_R2"] == "True"]
        if any(r["tag"] == t for r in T3):
            L.append(f"- {lab}: {', '.join(b) if b else 'không có'}")
    L += ["", "**T4 — đối chứng E5/E6/E7**, **T5 — cơ chế**, **T6 — giả thuyết KAIST**: xem §3, §5 và TABLES_FINAL.md.", ""]
    (RP / "07_tables.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def gpu():
    agg = {}
    for r in rd(P7 / "gpu_progress_cp3.csv"):
        k = (r["job"], r["domain"], r["seed"])
        a = agg.setdefault(k, {"done": 0, "sec": 0.0, "other": 0})
        if r["status"] == "done":
            a["done"] += 1; a["sec"] += float(r["sec"] or 0)
        else:
            a["other"] += 1
    L = ["| job | domain | seed | ảnh xong | khác (skip/lỗi) | GPU-giờ | s/ảnh |", "|---|---|---|---|---|---|---|"]
    for (j, d, s), a in agg.items():
        L.append(f"| {j} | {d} | {s} | {a['done']} | {a['other']} | {a['sec']/3600:.2f} | {a['sec']/max(a['done'],1):.1f} |")
    L.append("\nNguồn: `gpu_progress_cp3.csv` (một dòng/ảnh). Dòng rc và số ảnh đếm sau mỗi job: `g_cp3_log.txt` (dòng `[cp3q]`).")
    (RP / "02b_gpu_table.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    hyp(); e8(); mech(); tables(); gpu(); print(now(), "parts ok")
