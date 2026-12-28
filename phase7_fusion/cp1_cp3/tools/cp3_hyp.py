"""CP3 C2 (D28, TEST_LOG #35): verdicts H1-H6 on KAIST-N with the decision rules written in TEST_LOG #35 before evaluation
(new file). Reads P4/P7/stats_cp3/kaistN/{deltas,criteria}.csv and P4/P7/stats_cp3/mech/kaistN/mech_survival_diff.csv.
-> P4/P7/final/T6_hypotheses.csv (verdict ĐẠT / KHÔNG ĐẠT / KHÔNG KẾT LUẬN, numbers, rule text)."""
import csv, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp3_common import ROOT, now

P7 = ROOT / "P4" / "P7"; ST = P7 / "stats_cp3" / "kaistN"; MECH = P7 / "stats_cp3" / "mech" / "kaistN" / "mech_survival_diff.csv"
OUT = P7 / "final"; PASS, FAIL, NC = "ĐẠT", "KHÔNG ĐẠT", "KHÔNG KẾT LUẬN"
REGION = ["E2a-TG", "E2b-TG", "E2c-TG", "E2a-R2", "E2b-R2", "E2c-R2", "E3_p1", "E3_pinf", "E4-TG", "E4-R2"]


def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def f3(x):
    return f"{float(x):+.3f}"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    if not (ST / "deltas.csv").exists():
        for h in ("H1", "H2", "H3", "H4", "H5", "H6"):
            rows.append({"hypothesis": h, "verdict": "không chạy", "numbers": "KAIST không có dữ liệu", "rule": ""})
    else:
        dl = {(r["config"], r["ref"], r["metric"]): r for r in rd(ST / "deltas.csv")}
        cr = {r["config"]: r for r in rd(ST / "criteria.csv")}
        d = lambda a, b, m: dl.get((a, b, m))
        ci = lambda r: f"{f3(r['delta'])} [{f3(r['ci_lo'])}; {f3(r['ci_hi'])}]" if r else "n/a"
        seeds = d("R2", "TG", "pearson")["seeds"] if d("R2", "TG", "pearson") else ""
        # H1
        c = cr.get("R2")
        if c:
            v = PASS if c["all_1_4"] == "True" else FAIL
            num = (f"tiêu chí 1–4 = {c['c1']}/{c['c2']}/{c['c3']}/{c['c4']}; Δrecall người {ci(d('R2','TG','recall_person'))}, Δpearson {ci(d('R2','TG','pearson'))}, "
                   f"ΔDISTS {ci(d('R2','TG','dists'))}, Δfalse_hot {ci(d('R2','TG','false_hot_per_img'))}")
        else:
            v, num = NC, "thiếu R2"
        rows.append({"hypothesis": "H1", "verdict": v, "numbers": num, "rule": "R2 đạt tiêu chí 1–4 so với TG", "seeds": seeds})
        # H2
        have = [r for r in REGION if r in cr]
        e2c = d("E2c-R2", "R2", "false_hot_per_img")
        if len(have) == len(REGION) and e2c:
            better = [r for r in have if cr[r]["c5_better_than_R2"] == "True"]
            v = PASS if (not better and float(e2c["delta"]) > 0) else FAIL
            num = f"luật đạt tiêu chí 5: {', '.join(better) if better else 'không có'}; Δfalse_hot(E2c-R2 − R2) {ci(e2c)}"
        else:
            v, num = NC, f"thiếu luật: {sorted(set(REGION) - set(have))}"
        rows.append({"hypothesis": "H2", "verdict": v, "numbers": num, "rule": "không luật vùng/trọng số nào đạt tiêu chí 5 so với R2; Δfalse_hot(E2c-R2 − R2) > 0 (ước lượng điểm)", "seeds": seeds})
        # H3
        md = {r["contrast"]: r for r in rd(MECH) if r["rule"] == "R2" and r["cls"] == "false"}
        a, b = md.get("both - TG-only"), md.get("both - B-only")
        if a and b and a["delta"] and b["delta"]:
            ok = all(float(x["delta"]) >= 0.2 and float(x["ci_lo"]) > 0 for x in (a, b))
            bad = any(float(x["ci_hi"]) < 0.2 for x in (a, b))
            v = PASS if ok else (FAIL if bad else NC)
            num = f"both − TG-only {ci(a)}; both − B-only {ci(b)}; gộp {ci(md.get('both - single'))} (bootstrap theo cụm, seed {a['seeds']})"
        else:
            v, num = NC, "thiếu đơn vị cơ chế"
        rows.append({"hypothesis": "H3", "verdict": v, "numbers": num, "rule": "Δ sống(both − nhóm đơn nguồn) ≥ 0,2 và CI dưới > 0 cho cả TG-only và B-only; CI trên < 0,2 ở một nhóm → KHÔNG ĐẠT", "seeds": a["seeds"] if a else ""})
        # H4
        g = d("B", "TG", "pearson")
        if g:
            gv = float(g["delta"]); ref = "B" if gv > 0 else "TG"; r = d("R2", ref, "pearson")
            lo, hi = float(r["ci_lo"]), float(r["ci_hi"])
            if abs(gv) <= 0.10:
                v = PASS if lo > 0 else (FAIL if hi < 0 else NC); br = "|g| ≤ 0,10 → dự đoán R2 > nguồn tốt hơn"
            else:
                v = PASS if hi < 0 else (FAIL if lo > 0 else NC); br = "|g| > 0,10 → dự đoán R2 < nguồn tốt hơn"
            num = f"g = pearson(B) − pearson(TG) = {ci(g)}; nguồn tốt hơn = {ref}; pearson(R2) − pearson({ref}) = {ci(r)}; {br}"
        else:
            v, num = NC, "thiếu B"
        rows.append({"hypothesis": "H4", "verdict": v, "numbers": num, "rule": "theo nhánh |g| (TEST_LOG #35)", "seeds": g["seeds"] if g else ""})
        # H5
        r = d("R2-1", "TG-ens-2", "recall_person")
        if r:
            v = PASS if float(r["ci_lo"]) > 0 else (FAIL if float(r["ci_hi"]) < 0 else NC)
            num = f"recall người R2-1 − TG-ens-2 = {ci(r)}; thêm: R2-1 − B′-ens-2 = {ci(d('R2-1','Bp-ens-2','recall_person'))}"
        else:
            v, num = NC, "thiếu ensemble (cần TG 2 seed + B 1 seed)"
        rows.append({"hypothesis": "H5", "verdict": v, "numbers": num, "rule": "CI dưới Δrecall(R2-1 − TG-ens-2) > 0", "seeds": "ens"})
        # H6
        k3 = cr.get("E8_k3")
        num = ("κ* = ∞ (D29: không κ nào thỏa ràng buộc trên MSRS) → E8 ≡ R2 giống từng bit → không thể đạt tiêu chí 5. "
               + (f"Khám phá E8_k3: tiêu chí 5 (i) {k3['c5_i']} (ii) {k3['c5_ii']}; Δrecall người {ci(d('E8_k3','R2','recall_person'))}, Δfalse_hot {ci(d('E8_k3','R2','false_hot_per_img'))}" if k3 else ""))
        rows.append({"hypothesis": "H6", "verdict": FAIL, "numbers": num, "rule": "E8 (κ*) đạt tiêu chí 5 so với R2", "seeds": seeds})
    with open(OUT / "T6_hypotheses.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["hypothesis", "verdict", "numbers", "rule", "seeds"]); w.writeheader(); w.writerows(rows)
    for r in rows:
        print(r["hypothesis"], r["verdict"], "|", r["numbers"])
    print(now(), "T6 written")


if __name__ == "__main__":
    main()
