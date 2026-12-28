"""Step 0 (D20): compare re-run diag_eval_v2 (CPU, 256, tol 2) with P5/results/night152_hotprec/summary.json."""
import json
from pathlib import Path
old = json.loads(Path(r"W:\RGB2Thermal\P4\P5\results\night152_hotprec\summary.json").read_text(encoding="utf-8"))
new = json.loads(Path(r"W:\RGB2Thermal\P4\P5\fusion_region\step0_check\summary.json").read_text(encoding="utf-8"))
REQ = ["pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists"]
ALL = [k for k in new["models"]["ThermalGen"] if isinstance(new["models"]["ThermalGen"][k], list) and k != "kid"]
assert old["set"]["names"] == new["set"]["names"], "image set differs"
ok, lines, worst_all = True, [], 0.0
for m in new["models"]:
    for k in ALL:
        d = max(abs(a - b) for a, b in zip(old["models"][m][k], new["models"][m][k]) if a == a and b == b)
        worst_all = max(worst_all, d)
        if k in REQ:
            ok &= d <= 1e-6
            lines.append(f"| {m} | {k} | {old['models'][m][k][0]:.6f} | {new['models'][m][k][0]:.6f} | {d:.2e} |")
txt = "\n".join(["# Bước 0: so diag_eval_v2 chạy lại với night152_hotprec (max |Δ| trên mean, CI thấp, CI cao)", "",
                 "| model | metric | cũ | mới | max abs diff |", "|---|---|---|---|---|"] + lines +
                ["", f"Mọi cột số khác (psnr, ssim, lpips, ...): max abs diff = {worst_all:.2e}", "",
                 f"KẾT QUẢ: {'KHỚP (±1e-6)' if ok else 'KHÔNG KHỚP -> DỪNG'}"])
Path(r"W:\RGB2Thermal\P4\P5\fusion_region\step0_compare.md").write_text(txt + "\n", encoding="utf-8"); print(txt)
