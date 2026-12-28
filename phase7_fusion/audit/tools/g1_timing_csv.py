"""CP0+ G1: assemble checkpoints/timing.csv from the G1 timing files (+ the frozen s42 run timings for reference)."""
import csv, json, statistics as st
from pathlib import Path

G = Path(r"W:\RGB2Thermal\audit\gpu_tmp")
rows = []
tg = json.loads((G / "timing_TG.json").read_text(encoding="utf-8"))
b = json.loads((G / "timing_B.json").read_text(encoding="utf-8"))
v = json.loads((G / "vlm10" / "_extract_config.json").read_text(encoding="utf-8"))
def add(comp, phase, vals, note):
    vals = [float(x) for x in vals]
    rows.append({"component": comp, "phase": phase, "n": len(vals), "mean_s": round(st.mean(vals), 3),
                 "sd_s": round(st.stdev(vals), 3) if len(vals) > 1 else "", "min_s": round(min(vals), 3), "max_s": round(max(vals), 3), "note": note})
add("ThermalGen L/2 (euler20, cfg2)", "python import (+ utils.metrics stub)", [tg["import_s"]], "CP0+ G1 2026-12-12; CPU jobs at IDLE running concurrently")
add("ThermalGen L/2 (euler20, cfg2)", "model load (from_pretrained, local)", [tg["model_load_s"]], "")
add("ThermalGen L/2 (euler20, cfg2)", "warmup (2 forward)", [tg["warmup_s"]], "")
add("ThermalGen L/2 (euler20, cfg2)", "per image 256 px (GPU, synchronized)", tg["per_image_s"], "first 10 clean98")
old = [float(l.split(",")[1]) for l in open(r"W:\RGB2Thermal\P4\runs\thermalgen_L2e20_msrsN_s42\_timing.csv", encoding="utf-8")]
add("ThermalGen L/2 (euler20, cfg2)", "per image, frozen s42 run (reference)", old, "P4\\runs\\thermalgen_L2e20_msrsN_s42\\_timing.csv (182 images)")
add("TherA-VLM LLaVA-1.5-7B 4-bit (prompt v1)", "model load (4-bit + LoRA)", [v["load_s"]], "G:\\fresh_test\\venv_vlm; HF offline")
add("TherA-VLM LLaVA-1.5-7B 4-bit (prompt v1)", "per image embedding", [x["s"] for x in v["images"]], "first 10 clean98; seed-independent, cache reusable")
add("TherA (DDIM100, CFG 3.5/1.5, dark init, fp32)", "python import", [b["import_s"]], "")
add("TherA (DDIM100, CFG 3.5/1.5, dark init, fp32)", "model load (infer_custom.load_models)", [b["model_load_s"]], "")
pi = [float(r[1]) for r in b["per_image"]]
add("TherA (DDIM100, CFG 3.5/1.5, dark init, fp32)", "per image 480 px, all 10", pi, "incl. cache + image load; images 2-10 ran with CPU jobs (A3, D2) at IDLE")
add("TherA (DDIM100, CFG 3.5/1.5, dark init, fp32)", "per image 480 px, image 1 only (no concurrent CPU job)", pi[:1], "")
old = [float(l.split(",")[1]) for l in open(r"W:\RGB2Thermal\P4\P5\runs\thera_vlm4b_night_darkinit_night152_s42\_timing.csv", encoding="utf-8")]
add("TherA (DDIM100, CFG 3.5/1.5, dark init, fp32)", "per image, frozen s42 run (reference)", old, "P5\\runs\\thera_vlm4b_night_darkinit_night152_s42\\_timing.csv (152)")
for f in sorted(G.glob("timing_B_s*.json")):
    t = json.loads(f.read_text(encoding="utf-8"))
    if t.get("per_image"):
        add("TherA (DDIM100, CFG 3.5/1.5, dark init, fp32)", f"per image, G3 seed {f.stem.split('_s')[-1]} (clean98)", [r[1] for r in t["per_image"]], "G3 queue")
with open(r"W:\RGB2Thermal\checkpoints\timing.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for r in rows:
    print(r)
