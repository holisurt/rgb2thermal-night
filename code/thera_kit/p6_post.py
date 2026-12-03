#!/usr/bin/env python
"""P6 helpers (CPU only, no model):
  setup                      -> P6/val12/{names.txt, rgb_all/} (12 uniform-index images of val30) + grid6 names
  monitor --run R --step N --pred D --eval E [--tag T]   append R/monitor.csv from diag_eval_v2 summary + grid R/samples/step_XXXX.png
  select  --run R --step N --pred D --eval E [--tag T]   append R/select.csv (+ copy per_image csv)
  pick    --run R            rule on select.csv (non-EMA rows + EMA rows considered as candidates): max pearson;
                             |dpearson| < 0.005 -> higher hot_frac  -> R/best.json
"""
import argparse, csv, json, shutil
from pathlib import Path
import numpy as np
from PIL import Image

P6 = Path(r"W:\RGB2Thermal\P4\P6"); V30 = Path(r"W:\RGB2Thermal\P4\P5\C1\val30_night")
COLS = ["pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists", "psnr", "ssim", "mean_int"]

def val30_stems():
    return sorted(p.stem for p in (V30 / "rgb_all").iterdir() if p.suffix.lower() == ".png")

def setup():
    s = val30_stems(); assert len(s) == 30, len(s)
    idx = [int(round(x)) for x in np.linspace(0, len(s) - 1, 12)]
    v12 = [s[i] for i in idx]; d = P6 / "val12" / "rgb_all"; d.mkdir(parents=True, exist_ok=True)
    for st in v12: shutil.copy2(V30 / "rgb_all" / f"{st}.png", d / f"{st}.png")
    (P6 / "val12" / "names.txt").write_text("\n".join(f"{x}.png" for x in v12), encoding="utf-8")
    (P6 / "val12" / "grid6.txt").write_text("\n".join(v12[::2]), encoding="utf-8")
    (P6 / "val12" / "README.txt").write_text(f"val12 = val30 sorted stems at indices {idx} (np.linspace(0,29,12).round()); "
                                             f"grid6 = every 2nd of val12\n", encoding="utf-8")
    print("val12", v12)

def summary_row(eval_dir, model):
    s = json.loads((Path(eval_dir) / "summary.json").read_text(encoding="utf-8"))
    m = s["models"][model]
    return {c: (m[c][0] if isinstance(m.get(c), list) else m.get(c, float("nan"))) for c in COLS}, s

def append(path, row):
    new = not path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(row));
        if new: w.writeheader()
        w.writerow(row)

def grid(pred_dir, out_png, step):
    names = (P6 / "val12" / "grid6.txt").read_text(encoding="utf-8").split()
    tiles = []
    for n in names:
        r = Image.open(V30 / "rgb_all" / f"{n}.png").convert("RGB").resize((192, 192))
        g = Image.open(V30 / "ir_all" / f"{n}.png").convert("RGB").resize((192, 192))
        pp = Path(pred_dir) / f"{n}.png"
        p = Image.open(pp).convert("RGB").resize((192, 192)) if pp.exists() else Image.new("RGB", (192, 192))
        tiles.append((r, g, p))
    W = Image.new("RGB", (192 * 6, 192 * 3), "white")
    for j, (r, g, p) in enumerate(tiles):
        for i, im in enumerate((r, g, p)): W.paste(im, (j * 192, i * 192))
    out_png.parent.mkdir(parents=True, exist_ok=True); W.save(out_png)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["setup", "monitor", "select", "pick"])
    ap.add_argument("--run"); ap.add_argument("--step", type=int); ap.add_argument("--pred"); ap.add_argument("--eval")
    ap.add_argument("--tag", default="lora"); ap.add_argument("--model", default="LoRA")
    a = ap.parse_args()
    if a.cmd == "setup": return setup()
    R = Path(a.run); R.mkdir(parents=True, exist_ok=True)
    if a.cmd in ("monitor", "select"):
        v, s = summary_row(a.eval, a.model)
        row = {"step": a.step, "weights": a.tag, "n": s["set"]["n"], **{k: f"{x:.6f}" for k, x in v.items()}}
        if a.cmd == "select":
            try:
                kid = s["models"][a.model]["kid"][0]; row["kid"] = f"{kid:.6f}"
            except Exception: row["kid"] = ""
            for ref in ("TherA_NIGHT_darkinit",):
                if ref in s["models"]: row[f"ref_{ref}_pearson"] = f"{s['models'][ref]['pearson'][0]:.6f}"
        row["eval_dir"] = str(a.eval); row["pred_dir"] = str(a.pred)
        # P6 S2: auxiliary ablations (tag contains "darkinit", e.g. E7 + dark init) -> select_aux.csv, never used by pick
        append(R / ("select_aux.csv" if a.cmd == "select" and "darkinit" in a.tag else f"{a.cmd}.csv"), row)
        if a.cmd == "monitor":
            grid(a.pred, R / "samples" / f"step_{a.step:04d}.png", a.step)
        else:
            shutil.copy2(Path(a.eval) / "per_image.csv", R / f"select_per_image_step{a.step:04d}_{a.tag}.csv")
        print(json.dumps(row))
    elif a.cmd == "pick":
        rows = list(csv.DictReader(open(R / "select.csv", encoding="utf-8")))
        c = sorted(rows, key=lambda r: -float(r["pearson"])); b = c[0]
        for r in c[1:]:
            if float(b["pearson"]) - float(r["pearson"]) < 0.005 and float(r["hot_frac"]) > float(b["hot_frac"]): b = r
        best = {"rule": "val30 (DDIM100, CFG 3.5/1.5, protocol init): max pearson; |dpearson|<0.005 -> higher hot_frac",
                "best_step": int(b["step"]), "best_weights": b["weights"], "pearson": float(b["pearson"]),
                "hot_frac": float(b["hot_frac"]), "candidates": rows}
        (R / "best.json").write_text(json.dumps(best, indent=1), encoding="utf-8"); print(json.dumps(best)[:400])

if __name__ == "__main__":
    main()
