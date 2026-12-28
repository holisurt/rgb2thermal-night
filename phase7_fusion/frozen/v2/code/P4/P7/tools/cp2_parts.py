"""CP2 report tables (new file): writes the auto-generated table blocks of the CP2 report from stats_cp2 CSVs
  -> P4/P7/report_parts_cp2/04b_c2_tables.md, 05b_c3_tables.md, 06b_c4_tables.md, and stats_cp2/fmb_seedsets.csv
C4 seed-set analysis: B vs R2 and R2/B vs TG recomputed with the TherA seeds restricted to {42}, {42,43}, {42..44}, {42..45}
(D25 statistics, same code: cp1_stats.Data / pair_delta on the filtered rows)."""
import csv, sys
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
import cp1_stats as S
import cp2_stats as S2   # patches S.load
P7 = Path(r"W:\RGB2Thermal\P4\P7"); ST2 = P7 / "stats_cp2"; RP = P7 / "report_parts_cp2"
M4 = [("recall_person", "Δ recall người"), ("pearson", "Δ pearson"), ("dists", "Δ DISTS"), ("false_hot_per_img", "Δ false_hot"), ("psnr", "Δ PSNR")]
NAMES = {"msrs": "MSRS", "fmb": "FMB-ALL TG10", "fmb_ZS": "FMB-ZS TG10", "fmb7": "FMB-ALL TG7", "fmb7_ZS": "FMB-ZS TG7", "m3fdN": "M3FD-N (rò rỉ)"}


def vn(x, d=3):
    try:
        return f"{float(x):+.{d}f}".replace(".", ",") if d else str(x)
    except (TypeError, ValueError):
        return ""


def v0(x, d=3):
    try:
        return f"{float(x):.{d}f}".replace(".", ",")
    except (TypeError, ValueError):
        return ""


def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def dl(tag):
    return {(r["config"], r["ref"], r["metric"]): r for r in rd(ST2 / tag / "deltas.csv")}


def cell(r, d=3):
    return f"{vn(r['delta'], d)} [{v0(r['ci_lo'], d)}; {v0(r['ci_hi'], d)}]" if r else ""


def crit(tag, c):
    r = next((x for x in rd(ST2 / tag / "criteria.csv") if x["config"] == c), None)
    if not r:
        return "", ""
    t = lambda v: {"True": "✓", "False": "✗"}.get(v, "–")
    return (f"{t(r['c1'])}{t(r['c2'])}{t(r['c3'])}{t(r['c4'])}", f"{t(r['c5_i'])}{t(r['c5_ii'])} → {'**hơn R2**' if r['c5_better_than_R2'] == 'True' else 'không'}")


def seeds_of(tag, c):
    r = next((x for x in rd(ST2 / tag / "main_table.csv") if x["config"] == c), None)
    return r["seeds"] if r else ""


def c2():
    L = ["### Bảng C2 (exploratory, D27): R2-sym và E1 α 0,4", "",
         "Δ = biến thể − tham chiếu, CI 95%. Tiêu chí 1–4 (so với TG) và 5 (so với R2) theo D25, chỉ để mô tả.", ""]
    for tag in ("msrs", "fmb", "fmb_ZS", "fmb7", "fmb7_ZS", "m3fdN"):
        d = dl(tag)
        if not d:
            continue
        L += [f"**{NAMES[tag]}** (seed B: {seeds_of(tag, 'B')}; seed TG: {seeds_of(tag, 'TG')})", "",
              "| biến thể | so với | " + " | ".join(l for _, l in M4) + " |", "|---|---|" + "---|" * len(M4)]
        for c in ("R2-sym", "E1_a0.4"):
            for ref in ("TG", "R2", "B"):
                L.append(f"| {c} | {ref} | " + " | ".join(cell(d.get((c, ref, m)), 2 if m == "psnr" else 3) for m, _ in M4) + " |")
        a, b = crit(tag, "R2-sym"); a2, b2 = crit(tag, "E1_a0.4")
        L += ["", f"Tiêu chí 1–4 / 5(i)(ii): R2-sym {a} / {b}; E1 α 0,4 {a2} / {b2}.", ""]
    (RP / "04b_c2_tables.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def mt(tag):
    return {r["config"]: r for r in rd(ST2 / tag / "main_table.csv")}


def c3():
    L = ["### Bảng C3: FMB, TG style 10 (mốc D23) so với TG style 7 (D26, độ nhạy)", "",
         "mean ± sd theo seed. TG: 3 seed (style 10) / 10 seed (style 7); B: các seed TherA-B có sẵn (cùng ảnh B ở hai pipeline; B′ = tone_match(B, TG) đổi theo TG).", ""]
    for sub in ("", "_ZS"):
        L += [f"**FMB-{'ZS' if sub else 'ALL'}**", "", "| cấu hình | pipeline | seed | recall người | pearson | DISTS | false_hot/ảnh | PSNR |", "|---|---|---|---|---|---|---|---|"]
        for c in ("TG", "B", "R2", "R2-sym", "E1_a0.4", "E2c-R2", "E3_p1", "E4-R2", "R2-2", "R2-4", "TG-ens-10", "E5"):
            for tag, pl in (("fmb" + sub, "TG10"), ("fmb7" + sub, "TG7")):
                r = mt(tag).get(c)
                if r:
                    f = lambda m: r[m].replace(".", ",")
                    L.append(f"| {c} | {pl} | {r['n_seeds']} | {f('recall_person')} | {f('pearson')} | {f('dists')} | {f('false_hot_per_img')} | {f('psnr')} |")
        L.append("")
    L += ["**Câu hỏi C3: khi TG có style phù hợp, R2 có hơn cả TG lẫn B không?** (Δ R2 − nguồn, CI 95%)", "",
          "| tập | pipeline | so với | " + " | ".join(l for _, l in M4[:4]) + " |", "|---|---|---|" + "---|" * 4]
    for sub in ("", "_ZS"):
        for tag, pl in (("fmb" + sub, "TG10"), ("fmb7" + sub, "TG7")):
            d = dl(tag)
            for ref in ("TG", "B"):
                L.append(f"| FMB-{'ZS' if sub else 'ALL'} | {pl} | {ref} | " + " | ".join(cell(d.get(("R2", ref, m))) for m, _ in M4[:4]) + " |")
    L += ["", "**Tiêu chí theo pipeline** (số luật D24 đạt; B, R2-sym ghi riêng)", "", "| tập | pipeline | luật đạt 1–4 | luật hơn R2 (tiêu chí 5) | B: 1–4 / 5 | R2-sym: 1–4 / 5 |", "|---|---|---|---|---|---|"]
    for sub in ("", "_ZS"):
        for tag, pl in (("fmb" + sub, "TG10"), ("fmb7" + sub, "TG7")):
            cr = rd(ST2 / tag / "criteria.csv")
            reg = [r for r in cr if r["config"] not in ("B", "Bp", "R2", "R2-sym") and not r["config"].startswith("E6")]
            p14 = [r["config"] for r in reg if r["all_1_4"] == "True"]; p5 = [r["config"] for r in reg if r["c5_better_than_R2"] == "True"]
            a, b = crit(tag, "B"); a2, b2 = crit(tag, "R2-sym")
            L.append(f"| FMB-{'ZS' if sub else 'ALL'} | {pl} | {len(p14)}/{len(reg)} | {', '.join(p5) if p5 else 'không có'} | {a} / {b} | {a2} / {b2} |")
    ens = []
    for tag, pl in (("fmb7", "TG7"), ("fmb", "TG10")):
        d = dl(tag)
        for a, b in (("R2-1", "TG-ens-2"), ("R2-1", "Bp-ens-2"), ("E5", "R2-K4"), ("R2-4", "R2-1"), ("R2-10", "TG-ens-10") if False else ("R2-4", "TG-ens-4")):
            for m in ("recall_person", "pearson"):
                r = d.get((a, b, m))
                if r:
                    ens.append(f"| {pl} | {a} − {b} | {m} | {cell(r)} | {r['seeds']} |")
    if ens:
        L += ["", "**E5 / E7 trên FMB-ALL**", "", "| pipeline | cặp | metric | Δ [CI] | seed |", "|---|---|---|---|---|"] + ens
    (RP / "05b_c3_tables.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def seedsets():
    """C4: FMB TG10 (and TG7) with TherA seeds restricted to growing sets."""
    out = []
    for tag in ("fmb", "fmb_ZS", "fmb7", "fmb7_ZS"):
        base = tag.split("_")[0]
        img, obj = S2.load_cp2(base)
        bseeds = sorted({r["seed"] for r in img if r["config"] == "B" and r["seed"] != "ens"})
        sub = S.zs_names("fmb") if tag.endswith("ZS") else None
        for k in range(1, len(bseeds) + 1):
            keep = set(bseeds[:k])
            fi = [r for r in img if r["seed"] != "ens" and (r["config"] == "TG" or r["seed"] in keep)]
            fo = [r for r in obj if r["seed"] != "ens" and (r["config"] == "TG" or r["seed"] in keep)]
            S.load = lambda _d, fi=fi, fo=fo: (fi, fo)
            D = S.Data(base, sub); D.cl = None
            for a, b in (("B", "R2"), ("R2", "TG"), ("B", "TG")):
                for m in ("recall_person", "pearson", "dists", "false_hot_per_img"):
                    est, lo, hi, p2, nu, s = S.pair_delta(D, a, b, m)
                    out.append({"tag": tag, "b_seeds": " ".join(sorted(keep)), "n_b_seeds": k, "config": a, "ref": b, "metric": m,
                                "delta": est, "ci_lo": lo, "ci_hi": hi, "p_boot": p2, "seeds_used": " ".join(s)})
    S.load = S2.load_cp2
    with open(ST2 / "fmb_seedsets.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    return out


def c5_from(rows, tag, k):
    g = {(r["config"], r["ref"], r["metric"]): r for r in rows if r["tag"] == tag and r["n_b_seeds"] == k}
    q, qp, qd, qf = (g.get(("B", "R2", m)) for m in ("recall_person", "pearson", "dists", "false_hot_per_img"))
    if None in (q, qp, qd, qf) or any(r["delta"] in ("", None) for r in (q, qp, qd, qf)):
        return False, False
    fl = lambda r, k_: float(r[k_])
    i_ok = (fl(q, "delta") >= 0.02 and fl(q, "ci_lo") > 0) or (fl(qf, "delta") <= -0.3 and fl(qf, "ci_hi") < 0)
    ii_ok = fl(qp, "ci_lo") >= -0.01 and fl(qd, "delta") <= 0.005 and fl(q, "ci_lo") >= -0.03
    return i_ok, ii_ok


def c4():
    rows = seedsets()
    L = ["### Bảng C4: FMB, câu hỏi \"B so với R2\" khi thêm seed TherA-B", "",
         "Δ = B − R2 (CI 95%, metric trung bình qua các seed B dùng; TG ghép theo cặp seed). Tiêu chí 5 cho B: (i) Δrecall ≥ +0,02 với CI > 0, hoặc Δfalse_hot ≤ −0,3 với CI < 0; (ii) cận dưới Δpearson ≥ −0,01, ΔDISTS ≤ +0,005, cận dưới Δrecall ≥ −0,03.", ""]
    for tag in ("fmb", "fmb_ZS", "fmb7", "fmb7_ZS"):
        L += [f"**{NAMES[tag]}**", "", "| seed B | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot | 5(i) | 5(ii) | B hơn R2? |", "|---|---|---|---|---|---|---|---|"]
        for k in sorted({r["n_b_seeds"] for r in rows if r["tag"] == tag}):
            g = {r["metric"]: r for r in rows if r["tag"] == tag and r["n_b_seeds"] == k and r["config"] == "B" and r["ref"] == "R2"}
            i_ok, ii_ok = c5_from(rows, tag, k)
            sd = g["pearson"]["b_seeds"]
            L.append(f"| {sd} | " + " | ".join(cell(g.get(m)) for m in ("recall_person", "pearson", "dists", "false_hot_per_img")) +
                     f" | {'✓' if i_ok else '✗'} | {'✓' if ii_ok else '✗'} | {'**có**' if i_ok and ii_ok else 'không'} |")
        L.append("")
    L += ["**R2 so với TG khi thêm seed** (recall người, Δ [CI])", "", "| tập | " + " | ".join(f"{k} seed B" for k in range(1, 5)) + " |", "|---|---|---|---|---|"]
    for tag in ("fmb", "fmb_ZS", "fmb7", "fmb7_ZS"):
        cells = []
        for k in range(1, 5):
            r = next((x for x in rows if x["tag"] == tag and x["n_b_seeds"] == k and x["config"] == "R2" and x["ref"] == "TG" and x["metric"] == "recall_person"), None)
            cells.append(cell(r) if r else "")
        L.append(f"| {NAMES[tag]} | " + " | ".join(cells) + " |")
    m = mt("fmb")
    L += ["", "**FMB-ALL TG10 (mốc D23), mean ± sd theo seed với mọi seed hiện có**", "", "| cấu hình | seed | recall người | recall xe | pearson | DISTS | false_hot/ảnh | PSNR |", "|---|---|---|---|---|---|---|---|"]
    for c in ("TG", "B", "Bp", "R2", "R2-sym", "E1_a0.3", "E1_a0.4", "E1_a0.6", "E1_a0.7", "E1_a0.8", "E2a-R2", "E2b-R2", "E2c-R2", "E2c-TG", "E3_p1", "E3_pinf", "E4-R2", "E4-TG"):
        r = m.get(c)
        if r:
            f = lambda k_: r[k_].replace(".", ",")
            L.append(f"| {c} | {r['n_seeds']} | {f('recall_person')} | {f('recall_vehicle')} | {f('pearson')} | {f('dists')} | {f('false_hot_per_img')} | {f('psnr')} |")
    cr = rd(ST2 / "fmb" / "criteria.csv"); ho = rd(ST2 / "fmb" / "holm.csv")
    p5 = [r["config"] for r in cr if r["c5_better_than_R2"] == "True"]
    p14 = [r["config"] for r in cr if r["all_1_4"] == "True"]
    sig = [f"{r['config']} ({r['metric']}, Δ {vn(r['delta_vs_R2'])}, p_holm {v0(r['p_holm'])})" for r in ho if r["family"].startswith("D24") and r["p_holm"] and float(r["p_holm"]) < 0.05]
    L += ["", f"Tiêu chí 1–4 đạt: {', '.join(p14)}.", "", f"Tiêu chí 5 (hơn R2): {', '.join(p5) if p5 else 'không có'}.", "",
          f"Holm (họ D24, so với R2, p_holm < 0,05): {'; '.join(sig) if sig else 'không có'}.", ""]
    (RP / "06b_c4_tables.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    c2(); c3(); c4()
    print("parts ok")
