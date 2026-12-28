"""CP5 Pha V.4: V2 verdicts on LLVIP-N (D33, TEST_LOG #41), rules exactly as registered; bootstrap 2000 seed 0 by cluster.
Needs P4/P9/stats/llvipN (cp5_stats.py llvipN), pair_42_43 rows (cp5_eval pair llvipN 42 43), mechanism summary (cp5_eval mechsum).
  -> P4/P9/v2/{v2_hypotheses.csv, v2_e7.csv, v2_levels.csv, v2_v3.json, v2_verdict.json, v2_dark.csv}; CHANGELOG + RUN_STATUS"""
import csv, json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
import cp5_stats as T   # noqa: E402
import cp1_stats as S   # noqa: E402
from cp5_common import ROOT, P9, now, changelog, status   # noqa: E402

OUT = P9 / "v2"; ST = P9 / "stats" / "llvipN"
PASS, FAIL = "ĐẠT", "KHÔNG ĐẠT"
REGION = ["E2a-TG", "E2b-TG", "E2c-TG", "E2a-R2", "E2b-R2", "E2c-R2", "E3_p1", "E3_pinf", "E4-TG", "E4-R2"]


def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def ci(t):
    return f"{t[0]:+.3f} [{t[1]:+.3f}; {t[2]:+.3f}]" if t and t[0] is not None else "n/a"


def h9(D):
    """returns verdict, numbers (g, better, R2 − better) on Data D (all B seeds)"""
    g = S.pair_delta(D, "B", "TG", "pearson")
    gv = g[0]; better = "B" if gv > 0 else "TG"
    r = S.pair_delta(D, "R2", better, "pearson")
    if abs(gv) <= 0.10:
        v = PASS if r[1] > 0 else FAIL; br = "|g| ≤ 0,10 → cần pearson(R2) > max(TG, B), CI loại 0"
    else:
        v = PASS if r[2] < 0 else FAIL; br = "|g| > 0,10 → cần pearson(R2) < nguồn tốt hơn, CI loại 0"
    return v, {"g": g[:5], "better": better, "R2_minus_better": r[:5], "branch": br, "seeds": g[5]}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    D = T.data("llvipN")
    ss = T.seeds_full(D)
    assert ss == ["42", "43"], ss
    hyp = []
    # H9
    v9, n9 = h9(D)
    hyp.append({"hypothesis": "H9", "verdict": v9, "numbers": f"g = pearson(B) − pearson(TG) = {ci(n9['g'])}; nguồn tốt hơn {n9['better']}; "
                f"pearson(R2) − pearson({n9['better']}) = {ci(n9['R2_minus_better'])}; {n9['branch']}", "seeds": "/".join(n9["seeds"])})
    # H10: R2-1 (mean of the two seed assignments 42, 43) − S-ens-2 (pair 42-43)
    S_ens = "Bp-ens-2" if n9["better"] == "B" else "TG-ens-2"
    e = T.pair_delta(D, [(42, 43)], S_ens, "pearson", assign="both")
    gv = n9["g"][0]
    v10 = (PASS if e[1] > 0 else FAIL) if abs(gv) <= 0.10 else (PASS if e[2] < 0 else FAIL)
    hyp.append({"hypothesis": "H10", "verdict": v10, "numbers": f"S = {n9['better']}; pearson(R2-1, TB 2 cách gán seed 42/43) − pearson({S_ens}, cặp 42–43) = {ci(e)}; "
                + ("|g| ≤ 0,10 → cần CI dưới > 0" if abs(gv) <= 0.10 else "|g| > 0,10 → cần CI trên < 0"), "seeds": "42/43"})
    # H11
    cr = {r["config"]: r for r in rd(ST / "criteria.csv")}
    dl = {(r["config"], r["ref"], r["metric"]): r for r in rd(ST / "deltas.csv")}
    have = [r for r in REGION if r in cr]
    better5 = [r for r in have if cr[r]["c5_better_than_R2"] == "True"]
    e2c = dl.get(("E2c-R2", "R2", "false_hot_per_img"))
    v11 = (PASS if not better5 else FAIL) if len(have) == len(REGION) else "KHÔNG KẾT LUẬN (thiếu luật)"
    hyp.append({"hypothesis": "H11", "verdict": v11, "numbers": f"luật đạt tiêu chí 5 so với R2: {', '.join(better5) if better5 else 'không có'} (kiểm {len(have)}/10 luật); "
                f"thêm: Δfalse_hot(E2c-R2 − R2) = {ci((float(e2c['delta']), float(e2c['ci_lo']), float(e2c['ci_hi']))) if e2c else 'n/a'}", "seeds": "42/43"})
    # H12 + H8 (tau fixed)
    a1 = T.a1_feat("llvipN", [42, 43]); di = T.delta_img(D, ss)
    sp = T.boot_spearman(D, {n: a1[n] for n in a1}, di)
    v12 = PASS if sp["lo"] > 0 else FAIL
    hyp.append({"hypothesis": "H12", "verdict": v12, "numbers": f"Spearman(a1, Δ_img) = {sp['spearman']:+.3f} [{sp['lo']:+.3f}; {sp['hi']:+.3f}], {sp['n_images']} ảnh, {sp['n_units']} cụm", "seeds": "42/43"})
    D8 = T.data("llvipN")
    hh8 = T.h8(D8, a1, ss)
    hyp.append({"hypothesis": "H8 (kiểm trên V2)", "verdict": hh8["verdict"], "numbers": f"τ* = {T.TAU:.4f} cố định; tỉ lệ ảnh dùng R2 {hh8['frac_R2']:.2f}; "
                + "; ".join(f"{k}: {ci(v)}" for k, v in hh8["deltas"].items() if k.split()[1] in ("pearson", "false_hot_per_img", "recall_person")) + f"; phần: {hh8['parts']}", "seeds": "42/43"})
    with open(OUT / "v2_hypotheses.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["hypothesis", "verdict", "numbers", "seeds"]); w.writeheader(); w.writerows(hyp)
    # E7 (pair 42-43), both R2-1 definitions
    e7 = []
    for assign, lab in (("first", "R2-1 = R2 seed 42 (D32)"), ("both", "R2-1 = TB R2 seed 42 và 43 (#41 H10)")):
        for ref in ("TG-ens-2", "Bp-ens-2"):
            for m in ("recall_person", "pearson", "dists", "false_hot_per_img"):
                r = T.pair_delta(D, [(42, 43)], ref, m, assign)
                e7.append({"contrast": f"R2-1 − {ref}", "R2-1": lab, "metric": m, "delta": r[0], "lo": r[1], "hi": r[2], "p_boot": r[3], "n_units": r[4]})
    with open(OUT / "v2_e7.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(e7[0])); w.writeheader(); w.writerows(e7)
    # levels TG/B/R2 (+ TG10 sensitivity)
    lev = []
    for tag in ("llvipN", "llvipN10"):
        Dx = T.data(tag)
        for c in ("TG", "B", "Bp", "R2", "R2-sym", "E2c-R2", "E8_k3", "TG-ens-2", "TG-ens-10"):
            if c not in Dx.I:
                continue
            for m in ("pearson", "recall_person", "dists", "false_hot_per_img", "psnr"):
                v = T.level(Dx, c, m)
                if v[0] is not None:
                    lev.append({"tag": tag, "config": c, "metric": m, "level": v[0], "lo": v[1], "hi": v[2], "n_units": v[3],
                                "seeds": " ".join(s for s in Dx.seeds(c) if s != "ens") or "ens"})
    with open(OUT / "v2_levels.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(lev[0])); w.writeheader(); w.writerows(lev)
    # TG10 sensitivity: H9 with TG10 as TG (report only)
    D10 = T.data("llvipN10")
    v9_10, n9_10 = h9(D10)
    # dark stratum Y < 40 (report only, if >= 40 images)
    ysub = {r["file"][:-4] for r in csv.DictReader(open(ROOT / "data" / "LLVIP_v2" / "label_stats_per_image.csv", encoding="utf-8")) if float(r["Ymean_rgb"]) < 40}
    dark = {"n_images": len(ysub)}
    if len(ysub) >= 40:
        Dd = T.data("llvipN", ysub); vd, nd = h9(Dd)
        dark.update({"H9_dark": vd, "g": nd["g"][:3], "better": nd["better"], "R2_minus_better": nd["R2_minus_better"][:3], "n_clusters": nd["g"][4]})
        for c in ("TG", "B", "R2"):
            dark[f"pearson_{c}"] = T.level(Dd, c, "pearson")[:3]
    # mechanism (report only)
    mech = [r for r in rd(P9 / "stats" / "mech" / "llvipN" / "mech_survival_diff.csv") if r["rule"] == "R2"]
    verdict = {"time": now(), "H9": v9, "H10": v10, "H11": v11, "H12": v12, "H8_v2": hh8["verdict"], "H9_numbers": n9, "H10_numbers": e[:5],
               "H12_numbers": sp, "H8_numbers": hh8, "TG10_sensitivity_H9": {"verdict": v9_10, **n9_10}, "dark_Y_lt_40": dark,
               "mechanism_R2": mech, "seeds_B": ss}
    (OUT / "v2_verdict.json").write_text(json.dumps(verdict, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    for r in hyp:
        print(r["hypothesis"], r["verdict"], "::", r["numbers"])
    print("TG10 sensitivity H9:", v9_10, ci(n9_10["g"]), ci(n9_10["R2_minus_better"]))
    print("dark:", dark)
    changelog("P4/P9/v2/v2_verdict.json", f"V2 LLVIP-N theo #41: H9 {v9}; H10 {v10}; H11 {v11}; H12 {v12}; H8 (kiểm trên V2) {hh8['verdict']}", "CP5 Pha V.4", "D33; TEST_LOG #41",
              OUT / "v2_verdict.json")
    status(f"CP5 V2 (LLVIP-N, #41): H9 {v9} (g = {ci(n9['g'])}); H10 {v10}; H11 {v11}; H12 {v12} (ρ = {sp['spearman']:+.2f} [{sp['lo']:+.2f}; {sp['hi']:+.2f}]); "
           f"H8 kiểm trên V2 {hh8['verdict']}. Bootstrap 2000 theo cụm, seed B 42–43.")


if __name__ == "__main__":
    main()
