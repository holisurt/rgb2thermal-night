#!/usr/bin/env python
"""CP0-finish (new file): M3FD MDE with scene clustering -> checkpoints/power_MDE_v2.csv.
Inputs: power_MDE.csv (MSRS clean98 reference: var_d, icc_rho at IMAGE level, from D20 per-object R2-B vs TG), scene_clusters.csv
(D4 M3FD night scene clusters) and per-image GT-hot person counts recomputed exactly as d4_labels.label_stats (eval_adapter, GT only).
Design effect for unequal cluster sizes (Kish): deff = 1 + (m_eff - 1) * rho, m_eff = sum(m_c^2) / sum(m_c), m_c = GT-hot persons
in scene cluster c. rho at scene level is NOT measurable here (no paired model output on M3FD); rows give rho = MSRS image-level ICC
and a sensitivity range up to rho = 1 (consecutive frames of one scene often show the same persons). MDE = z * sqrt(var_d * deff / n),
z = z(0.975) + z(0.80). Nothing is selected from this."""
import csv, sys
from pathlib import Path
from statistics import NormalDist
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import d4_labels as D4  # noqa: E402  (module constants only; its main() is not run)
import eval_adapter as EA  # noqa: E402

CK = Path(r"W:\RGB2Thermal\checkpoints")
ref = next(r for r in csv.DictReader(open(CK / "power_MDE.csv", encoding="utf-8-sig")) if r["set"].startswith("MSRS_clean98"))
v1 = next(r for r in csv.DictReader(open(CK / "power_MDE.csv", encoding="utf-8-sig")) if r["set"] == "M3FD")
s2, rho_img = float(ref["var_d"]), float(ref["icc_rho"])
z = NormalDist().inv_cdf(0.975) + NormalDist().inv_cdf(0.80)
cl = {r["stem"]: int(r["cluster"]) for r in csv.DictReader(open(CK / "scene_clusters.csv", encoding="utf-8-sig"))}
per_img = {}
for st, g, objs, lamp, wh in D4.set_items("M3FD"):
    rows = EA.object_rows(g, {"GT": g}, objs, st)
    per_img[st] = sum(1 for r in rows if r["cls"] == "person" and r["gt_hot"])
n = sum(per_img.values()); ki = len(per_img)
mc = {}
for st, k in per_img.items():
    mc[cl[st]] = mc.get(cl[st], 0) + k
m = np.array([v for v in mc.values() if v > 0], float)
m_eff = float((m ** 2).sum() / m.sum())
mi = np.array([v for v in per_img.values() if v > 0], float); m_eff_img = float((mi ** 2).sum() / mi.sum())
out = []


def row(label, unit, rho, mbar, note):
    deff = max(1.0, 1 + (mbar - 1) * rho)
    out.append({"set": "M3FD", "cluster_unit": unit, "n_hot_person": n, "n_images": ki, "n_clusters_total": len(mc) if unit == "scene" else ki,
                "n_clusters_with_hot_person": len(m) if unit == "scene" else len(mi), "m_eff": mbar, "rho": rho, "deff": deff,
                "n_effective": n / deff, "var_d": s2, "MDE": z * np.sqrt(s2 * deff / n), "variant": label, "note": note})


row("v1 reproduced (image, mean m)", "image", rho_img, n / ki, f"= power_MDE.csv M3FD MDE_deff_scaled {float(v1['MDE_deff_scaled']):.4f} (mean persons/image incl. 0)")
row("image, Kish m_eff", "image", rho_img, m_eff_img, "images as clusters, unequal sizes")
for rho, note in ((rho_img, "rho = MSRS image-level ICC (optimistic for scenes)"), (0.2, "sensitivity"), (0.5, "sensitivity"),
                  (1.0, "upper bound: all GT-hot persons of a scene fully correlated (deff = m_eff)")):
    row(f"scene, rho={rho:.3f}", "scene", rho, m_eff, note)
with open(CK / "power_MDE_v2.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for r in out:
    print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items() if k != "note"})
print(f"scene clusters: {len(mc)} total, {len(m)} with >=1 GT-hot person; sizes (persons) median {np.median(m):.0f}, max {m.max():.0f}; m_eff {m_eff:.2f}")
