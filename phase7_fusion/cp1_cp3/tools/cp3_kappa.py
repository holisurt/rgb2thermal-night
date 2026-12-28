"""CP3 C1 (D29, TEST_LOG #37): choose kappa* for E8 on MSRS (new file; cp1_stats imported, NOT modified).
Rows: CP1 MSRS rows (P4/P7/eval/msrs, config R2 etc.) + CP3 e8grid rows (P4/P7/eval_cp3/msrs/e8grid_s*).
Deltas = D25 paired, seed-averaged, image bootstrap 2000 seed 0 (cp1_stats.pair_delta), E8_k<kappa> - R2.
Selection on seeds 42-46: max delta recall_person subject to delta false_hot_per_img <= 0 and delta pearson >= -0.005 (point
estimates); ties -> larger kappa (fewer changes). If no kappa qualifies: kappa* = inf (E8 == R2). Reported also on seeds 47-51.
  -> P4/P7/stats_cp3/msrs_e8/kappa_grid.csv, kappa_star.json"""
import csv, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
import cp1_stats as S
from cp3_common import ROOT, now, state_update
import e8_cp3 as E8

P7 = ROOT / "P4" / "P7"; OUT = P7 / "stats_cp3" / "msrs_e8"
SETS = {"select_42_46": [str(k) for k in range(42, 47)], "report_47_51": [str(k) for k in range(47, 52)], "all_42_51": [str(k) for k in range(42, 52)]}
KEEP = {"R2", "TG", "B"}


def loader(seeds):
    def load(dom):
        img, obj = [], []
        for root, pat in ((P7 / "eval" / "msrs", "s*"), (P7 / "eval_cp3" / "msrs", "e8grid_s*")):
            for d in sorted(root.glob(pat)):
                if (d / "per_image.csv").exists():
                    img += [r for r in csv.DictReader(open(d / "per_image.csv", encoding="utf-8")) if r["seed"] in seeds and (r["config"] in KEEP or r["config"].startswith("E8_"))]
                if (d / "per_object.csv").exists():
                    obj += [r for r in csv.DictReader(open(d / "per_object.csv", encoding="utf-8")) if r["seed"] in seeds and (r["config"] in KEEP or r["config"].startswith("E8_"))]
        return img, obj
    return load


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows, best = [], {}
    for set_name, seeds in SETS.items():
        S.load = loader(seeds)
        D = S.Data("msrs")
        for k in E8.GRID:
            c = f"E8_k{k:g}"
            r = {"set": set_name, "kappa": k, "seeds": " ".join(D.common_seeds(c, "R2"))}
            for m in ("recall_person", "false_hot_per_img", "pearson", "psnr", "hot_precision"):
                est, lo, hi, p2, nu, s = S.pair_delta(D, c, "R2", m)
                r[f"d_{m}"], r[f"d_{m}_lo"], r[f"d_{m}_hi"] = est, lo, hi
            r["feasible"] = (r["d_false_hot_per_img"] is not None and r["d_false_hot_per_img"] <= 0 and r["d_pearson"] is not None and r["d_pearson"] >= -0.005)
            rows.append(r)
    sel = [r for r in rows if r["set"] == "select_42_46" and r["feasible"]]
    if sel:
        top = max(sel, key=lambda r: (round(r["d_recall_person"], 12), r["kappa"]))
        kstar = top["kappa"]
    else:
        kstar = float("inf")
    with open(OUT / "kappa_grid.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    res = {"kappa_star": kstar, "rule": "max d_recall_person s.t. d_false_hot <= 0 and d_pearson >= -0.005 on seeds 42-46; ties -> larger kappa",
           "feasible_on_select": [r["kappa"] for r in sel], "time": now()}
    (OUT / "kappa_star.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for r in rows:
        print(f"{r['set']:13s} k={r['kappa']:<5g} rec {r['d_recall_person']:+.4f} [{r['d_recall_person_lo']:+.4f},{r['d_recall_person_hi']:+.4f}] "
              f"fh {r['d_false_hot_per_img']:+.3f} [{r['d_false_hot_per_img_lo']:+.3f},{r['d_false_hot_per_img_hi']:+.3f}] pear {r['d_pearson']:+.4f} "
              f"psnr {r['d_psnr']:+.3f} feas {r['feasible']}")
    print("kappa*", kstar)
    state_update(phase="C1", step="kappa chosen", done="C1-kappa", outputs={"kappa_star": str(kstar)})


if __name__ == "__main__":
    main()
