"""CP3 C4 (TEST_LOG #37, exploratory; new file): near-threshold objects on MSRS clean98, seeds 42-51.
Population (CP1 per_object rows, same seed): person/vehicle/two-wheeler objects with gt_hot, TG pred_hot False, B pred_hot True
(TG missed, B caught; same selection as cp2_mech.amplitude). Groups: DROPPED (R2 pred_hot False) vs KEPT (R2 pred_hot True).
Features: area (px at 256), distance to lamp region L (px, min over the object core; 256 = no lamp in image), image brightness
(Ymean_rgb), z of B' (config Bp), z of TG, z of B (raw), z of GT.
Table: median [IQR] per group, Δ median (dropped − kept) with bootstrap 2000 seed 0 CI over images (seeds pooled within image),
AUC (Mann-Whitney, P(feature_dropped > feature_kept)).
  -> P4/P7/stats_cp3/msrs_nearthr/nearthr_points.csv, nearthr_table.csv; figure P4/P7/figures/cp3/nearthr_msrs.png (+ .pdf)"""
import csv, sys
from collections import defaultdict
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
import cp1_eval as E
from cp3_common import ROOT, now

P7 = ROOT / "P4" / "P7"; OUT = P7 / "stats_cp3" / "msrs_nearthr"; FIG = P7 / "figures" / "cp3"
FEATS = [("area", "Object area (px, 256²)"), ("d_lamp", "Distance to lamp region (px)"), ("Ymean_rgb", "RGB brightness (mean Y)"),
         ("z_Bp", "z of B′ (tone-matched B)"), ("z_TG", "z of TG"), ("z_GT", "z of GT")]


def points():
    D = E.Domain("msrs"); pts = []
    for k in range(42, 52):
        O = defaultdict(dict); Y = {}
        for r in csv.DictReader(open(P7 / "eval" / "msrs" / f"s{k}" / "per_object.csv", encoding="utf-8")):
            if r["config"] in ("TG", "B", "Bp", "R2"):
                O[(r["stem"], r["obj"])][r["config"]] = r
        for r in csv.DictReader(open(P7 / "eval" / "msrs" / f"s{k}" / "per_image.csv", encoding="utf-8")):
            Y[r["name"]] = float(r["Ymean_rgb"])
        for (s, ob), d in O.items():
            if len(d) < 4 or d["TG"]["gt_hot"] != "True" or d["TG"]["pred_hot"] == "True" or d["B"]["pred_hot"] != "True":
                continue
            it = D.item(s)
            core = next(o["core"] for o in it["objs"] if o["obj"] == ob)
            dl = float(it["dL"][core].min()) if it["dL"] is not None else 256.0
            pts.append({"seed": k, "name": s, "obj": ob, "cls": d["TG"]["cls"], "group": "kept" if d["R2"]["pred_hot"] == "True" else "dropped",
                        "area": int(d["TG"]["area"]), "d_lamp": dl, "Ymean_rgb": Y[s], "z_Bp": float(d["Bp"]["z_pred"]), "z_TG": float(d["TG"]["z_pred"]),
                        "z_B": float(d["B"]["z_pred"]), "z_R2": float(d["R2"]["z_pred"]), "z_GT": float(d["TG"]["z_gt"])})
    return pts


def main():
    OUT.mkdir(parents=True, exist_ok=True); FIG.mkdir(parents=True, exist_ok=True)
    pts = points()
    with open(OUT / "nearthr_points.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(pts[0])); w.writeheader(); w.writerows(pts)
    names = sorted({p["name"] for p in pts}); ix = {n: i for i, n in enumerate(names)}
    tab = []
    for fk, lab in FEATS + [("z_B", "z of B (raw)")]:
        a = np.array([p[fk] for p in pts if p["group"] == "dropped"], float); b = np.array([p[fk] for p in pts if p["group"] == "kept"], float)
        by = defaultdict(lambda: ([], []))
        for p in pts:
            by[p["name"]][0 if p["group"] == "dropped" else 1].append(p[fk])
        rng = np.random.default_rng(0); bs = []
        for _ in range(2000):
            j = rng.integers(0, len(names), len(names))
            da = [x for t in j for x in by[names[t]][0]]; db = [x for t in j for x in by[names[t]][1]]
            if da and db:
                bs.append(np.median(da) - np.median(db))
        auc = float(np.mean([(x > y) + 0.5 * (x == y) for x in a for y in b])) if len(a) and len(b) else None
        tab.append({"feature": fk, "label": lab, "n_dropped": len(a), "n_kept": len(b),
                    "dropped_median": float(np.median(a)), "dropped_q25": float(np.percentile(a, 25)), "dropped_q75": float(np.percentile(a, 75)),
                    "kept_median": float(np.median(b)), "kept_q25": float(np.percentile(b, 25)), "kept_q75": float(np.percentile(b, 75)),
                    "delta_median": float(np.median(a) - np.median(b)), "ci_lo": float(np.percentile(bs, 2.5)), "ci_hi": float(np.percentile(bs, 97.5)),
                    "auc_dropped_gt_kept": auc, "n_images": len(names), "seeds": "42-51", "label_study": "exploratory (TEST_LOG #37)"})
    with open(OUT / "nearthr_table.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(tab[0])); w.writeheader(); w.writerows(tab)
    for t in tab:
        print(f"{t['feature']:10s} drop {t['dropped_median']:8.3f} kept {t['kept_median']:8.3f} Δ {t['delta_median']:+8.3f} [{t['ci_lo']:+.3f},{t['ci_hi']:+.3f}] AUC {t['auc_dropped_gt_kept']:.2f} n {t['n_dropped']}/{t['n_kept']}")
    fig_(pts, tab)
    print(now(), "nearthr done", len(pts))


def fig_(pts, tab):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "Arial", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42})
    C = {"kept": "#257de0", "dropped": "#f47230"}
    fig, axs = plt.subplots(1, 6, figsize=(11, 2.8))
    rng = np.random.default_rng(0)
    for ax, (fk, lab) in zip(axs, FEATS):
        for j, g in enumerate(("kept", "dropped")):
            v = np.array([p[fk] for p in pts if p["group"] == g], float)
            ax.scatter(j + rng.uniform(-0.18, 0.18, len(v)), v, s=6, color=C[g], alpha=0.35, linewidths=0)
            q = np.percentile(v, [25, 50, 75])
            ax.plot([j - 0.28, j + 0.28], [q[1]] * 2, color="#222222", lw=2)
            ax.plot([j, j], [q[0], q[2]], color="#222222", lw=1.2)
        t = next(x for x in tab if x["feature"] == fk)
        ax.set_xticks([0, 1]); ax.set_xticklabels([f"kept\nn={t['n_kept']}", f"dropped\nn={t['n_dropped']}"])
        ax.set_title(f"{lab}\nAUC {t['auc_dropped_gt_kept']:.2f}", fontsize=8.5)
        if fk == "area":
            ax.set_yscale("log")
        ax.grid(axis="y", color="#e6e6e6", lw=0.6)
    fig.suptitle("MSRS, 10 seeds: objects TG missed and B caught — kept vs dropped by R2 (z_R2 ≤ 0.25). Bars: median and IQR", fontsize=9.5)
    fig.tight_layout()
    fig.savefig(FIG / "nearthr_msrs.png", dpi=300); fig.savefig(FIG / "nearthr_msrs.pdf"); plt.close(fig)


if __name__ == "__main__":
    main()
