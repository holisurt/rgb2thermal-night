"""Render markdown tables from analysis.json (D20) -> tables.md."""
import json
from pathlib import Path
D = Path(r"W:\RGB2Thermal\P4\P5\fusion_region"); R = json.loads((D / "analysis.json").read_text(encoding="utf-8"))
ORDER = [("TG", "ThermalGen"), ("A", "TherA_NIGHT_darkinit"), ("B", "TherA_VLM4b_night_darkinit"),
         ("R1-A", "R1-A"), ("R2-A", "R2-A"), ("R1-B", "R1-B"), ("R2-B", "R2-B")]
ABS = ["pearson", "hot_frac", "hot_z_med", "hot_precision", "false_hot_per_img", "dists", "lpips", "psnr", "ssim",
       "mef1_stretch", "c_kept", "c_leak", "c_hall", "c_lost", "mean_int"]
PAIR = ["pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists", "lpips", "psnr", "ssim", "mef1_stretch", "c_lost"]
L = []
for st, r in R.items():
    L += [f"## {st} (n = {r['n']})", "", "### Giá trị tuyệt đối (mean)", "",
          "| | " + " | ".join(ABS) + " | rec người | rec xe |", "|---|" + "---|" * (len(ABS) + 2)]
    for lab, n in ORDER:
        a = r["abs"][n]; o = r["objects"][n]
        L.append(f"| {lab} | " + " | ".join(f"{a[m][0]:.3f}" if m not in ("psnr", "mean_int", "false_hot_per_img") else f"{a[m][0]:.2f}" for m in ABS)
                 + f" | {o['person'][0]:.3f} | {o['car'][0]:.3f} |")
    L += ["", f"GT-hot: người {r['objects']['ThermalGen']['person'][1]}, xe {r['objects']['ThermalGen']['car'][1]}. "
          f"Hợp TG∪A: người {r['union']['A']['person'][0]:.3f}, xe {r['union']['A']['car'][0]:.3f}; "
          f"hợp TG∪B: người {r['union']['B']['person'][0]:.3f}, xe {r['union']['B']['car'][0]:.3f}.", "",
          "### So theo cặp theo ảnh (Δ mean [CI 95%], bootstrap 2000)", "",
          "| cặp | " + " | ".join(PAIR) + " |", "|---|" + "---|" * len(PAIR)]
    for pn, p in r["pairs"].items():
        L.append(f"| {pn.replace('TG', 'TG')} | " + " | ".join(f"{p[m][0]:+.3f} [{p[m][1]:+.3f}, {p[m][2]:+.3f}]" for m in PAIR) + " |")
    L += ["", "### Tỉ lệ trần đạt được (recall người)", "", "| cấu hình | rec TG | rec cấu hình | rec hợp TG∪S | tỉ lệ |", "|---|---|---|---|---|"]
    for c, v in r["ceiling"].items():
        S = c[-1]
        L.append(f"| {c} | {r['objects']['ThermalGen']['person'][0]:.3f} | {r['objects'][c]['person'][0]:.3f} | "
                 f"{r['union'][S]['person'][0]:.3f} | {v:.2f} |")
    L += ["", "### 4 tiêu chí (so với TG)", "",
          "| cấu hình | (1) Δ rec người ≥ +0,05, CI > 0 | (2) CI thấp Δ pearson ≥ −0,01 | (3) Δ DISTS ≤ +0,01 | (4) Δ false_hot ≤ +1,5 | có ích? |",
          "|---|---|---|---|---|---|"]
    for c, cr in r["criteria"].items():
        ok = all(v[0] for v in cr.values())
        L.append(f"| {c} | " + " | ".join(f"{'đạt' if v[0] else '**không**'} {v[1]}" for v in cr.values()) + f" | **{'CÓ' if ok else 'không'}** |")
    L.append("")
(D / "tables.md").write_text("\n".join(L), encoding="utf-8"); print("\n".join(L))
