"""CP0+ G2: seed-42 reproducibility gate. New images (audit\\gpu_tmp\\{TG_s42,B_s42}) vs the frozen s42 runs.
Per image: max|dpixel| and PSNR(new, old) at native resolution (uint8 gray); pearson / DISTS vs GT from diag_eval_v2
(256 px, tol 2, CPU) for new and old -> deltas. Gate on the first 5 images (sorted): TG PSNR >= 40 dB or identical;
TherA-B PSNR >= 35 dB and mean |dpearson| <= 0.01. Writes checkpoints\\repro_check.csv and audit\\g2_gate.json."""
import csv, json, os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

G = Path(r"W:\RGB2Thermal\audit\gpu_tmp"); CK = Path(r"W:\RGB2Thermal\checkpoints"); KIT = Path(r"W:\RGB2Thermal\P4\thera_pid_kit")
MS = Path(r"W:\RGB2Thermal\P4\C1\msrs")
PAIRS = {"TG": (G / "TG_s42", Path(r"W:\RGB2Thermal\P4\runs\thermalgen_L2e20_msrsN_s42")),
         "TherA-B": (G / "B_s42", Path(r"W:\RGB2Thermal\P4\P5\runs\thera_vlm4b_night_darkinit_night152_s42"))}
names = sorted(p.name for p in (G / "rgb10").glob("*.png"))
out = G / "g2_eval"
cmd = [sys.executable, str(KIT / "diag_eval_v2.py"), "--gt", str(MS / "ir_all"), "--rgb", str(MS / "rgb_all"),
       "--names-dir", str(G / "rgb10"), "--no-kid", "--no-baselines", "--device", "cpu", "--size", "256", "--tol", "2", "--out", str(out)]
for k, (new, old) in PAIRS.items():
    cmd += ["--pred", f"{k}_new={new}", "--pred", f"{k}_old={old}"]
env = dict(os.environ, CUDA_VISIBLE_DEVICES="")
r = subprocess.run(cmd, cwd=str(KIT), env=env, capture_output=True, text=True)
if r.returncode:
    print(r.stdout[-2000:], r.stderr[-2000:]); raise SystemExit("diag_eval failed")
per = {(x["model"], x["name"]): x for x in csv.DictReader(open(out / "per_image.csv", encoding="utf-8"))}
rows, gate = [], {}
for k, (new, old) in PAIRS.items():
    for i, n in enumerate(names):
        a = np.asarray(Image.open(new / n).convert("L"), dtype=np.float64); b = np.asarray(Image.open(old / n).convert("L"), dtype=np.float64)
        mx = float(np.abs(a - b).max()); mse = float(((a - b) ** 2).mean())
        psnr = float("inf") if mse == 0 else 10 * np.log10(255 ** 2 / mse)
        stem = Path(n).stem
        pn, po = per[(f"{k}_new", stem)], per[(f"{k}_old", stem)]
        dp = float(pn["pearson"]) - float(po["pearson"]); dd = float(pn["dists"]) - float(po["dists"])
        rows.append({"model": k, "image": n, "in_gate_first5": i < 5, "shape": f"{a.shape[1]}x{a.shape[0]}", "max_abs_dpixel": mx,
                     "psnr_new_vs_old_dB": psnr, "pearson_new": pn["pearson"], "pearson_old": po["pearson"], "d_pearson": dp,
                     "dists_new": pn["dists"], "dists_old": po["dists"], "d_dists": dd})
    f5 = [x for x in rows if x["model"] == k and x["in_gate_first5"]]
    minp = min(x["psnr_new_vs_old_dB"] for x in f5); ident = all(x["max_abs_dpixel"] == 0 for x in f5)
    mdp = float(np.mean([abs(x["d_pearson"]) for x in f5]))
    ok = (ident or minp >= 40) if k == "TG" else (minp >= 35 and mdp <= 0.01)
    gate[k] = {"identical_first5": ident, "min_psnr_first5": minp, "mean_abs_dpearson_first5": mdp,
               "max_abs_dpixel_first5": max(x["max_abs_dpixel"] for x in f5),
               "mean_abs_ddists_first5": float(np.mean([abs(x["d_dists"]) for x in f5])), "PASS": ok}
with open(CK / "repro_check.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
(G.parent / "g2_gate.json").write_text(json.dumps(gate, indent=1), encoding="utf-8")
print(json.dumps(gate, indent=1))
