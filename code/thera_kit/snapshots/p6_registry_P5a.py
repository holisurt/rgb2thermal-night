#!/usr/bin/env python
"""Rebuild P6/RUNS.csv: historic P5 weekend rows (numbers that exist, NOT re-run) + one row per P6 run (runs/<id>)."""
import csv, json
from pathlib import Path

P6 = Path(r"W:\RGB2Thermal\P4\P6"); P5 = Path(r"W:\RGB2Thermal\P4\P5")
HDR = ["run_id", "idea", "diff_vs_B0", "steps_planned", "steps_done", "train_time_h", "ckpt_selected", "val30_metric", "night152_metric",
       "status", "source"]
KEYS = ["train", "palette", "cond_cache_dir", "lr", "rank", "alpha", "use_dora", "lora_conv", "noise_offset", "min_snr_gamma",
        "input_perturbation", "zt_snr", "prediction_type", "accum", "crop", "warmup", "seed", "steps", "ema_decay"]

def historic():
    sm = {}
    p = P5 / "lora_smoke" / "smoke_all.json"
    if p.exists():
        try: sm = json.loads(p.read_text(encoding="utf-8-sig"))
        except Exception: sm = {}
    def smk(tag):
        x = sm.get(tag) if isinstance(sm, dict) else None
        return json.dumps(x)[:160] if x else "smoke 50 steps only (P3_REPORT §3)"
    note = "NOT RUN: P5 weekend queue (run_weekend.ps1, NotBefore 2026-10-30 19:00) never started (machine rebooted 2026-11-11); no val30/night152 numbers exist"
    return [
        {"run_id": "P5_S1", "idea": "LoRA night r16, noise offset 0", "diff_vs_B0": "same config as B0 but 4000 steps (cosine to 0 at 4000)",
         "steps_planned": 4000, "steps_done": "50 (smoke)", "train_time_h": "", "ckpt_selected": "", "val30_metric": "val eps-MSE 0.15649 -> 0.15277 @50 (smoke)",
         "night152_metric": "", "status": note, "source": "P5/P3_REPORT.md §3, P5/lora_smoke/S1_night_r16_o0"},
        {"run_id": "P5_S2", "idea": "LoRA night r16, noise offset 0.1", "diff_vs_B0": "--noise-offset 0.1; 4000 steps",
         "steps_planned": 4000, "steps_done": "50 (smoke)", "train_time_h": "", "ckpt_selected": "", "val30_metric": "val eps-MSE 0.15649 -> 0.15311 @50 (smoke)",
         "night152_metric": "", "status": note, "source": "P5/P3_REPORT.md §3"},
        {"run_id": "P5_S3", "idea": "LoRA day r16 (control)", "diff_vs_B0": "--train train_day; 4000 steps",
         "steps_planned": 4000, "steps_done": "50 (smoke)", "train_time_h": "", "ckpt_selected": "", "val30_metric": "val eps-MSE 0.15649 -> 0.15349 @50 (smoke)",
         "night152_metric": "", "status": note, "source": "P5/P3_REPORT.md §3"},
        {"run_id": "P5_S8", "idea": "best LoRA + VLM4b night cache + dark init", "diff_vs_B0": "cond = per-image VLM cache (inference only)",
         "steps_planned": "", "steps_done": "0", "train_time_h": "", "ckpt_selected": "", "val30_metric": "", "night152_metric": "",
         "status": "NOT RUN: waits for weekend S7 which never ran (run_s8.ps1 PID 29216 lost at reboot)", "source": "P5/P2c_REPORT.md §6"},
    ]

def n152_metric(name):
    p = P6 / "n152" / name / "eval_full_256" / "summary.json"
    if not p.exists(): return ""
    m = json.loads(p.read_text(encoding="utf-8"))["models"].get(name, {})
    return f"night152@256 ({name}): pearson {m['pearson'][0]:.4f} hot_frac {m['hot_frac'][0]:.4f}" if m else ""

def main():
    rows = historic(); b0 = None
    p = P6 / "runs" / "B0" / "config.json"
    if p.exists(): b0 = json.loads(p.read_text(encoding="utf-8"))
    for R in sorted((P6 / "runs").iterdir()) if (P6 / "runs").exists() else []:
        cp = R / "config.json"
        if not cp.exists(): continue
        c = json.loads(cp.read_text(encoding="utf-8"))
        diff = "-" if R.name == "B0" or not b0 else "; ".join(f"{k}={c.get(k)}" for k in KEYS if c.get(k) != b0.get(k)) or "none"
        tl = list(csv.DictReader(open(R / "train_log.csv", encoding="utf-8"))) if (R / "train_log.csv").exists() else []
        th = sum(float(r["s_per_step"]) for r in tl) / 3600 if tl else 0
        best = json.loads((R / "best.json").read_text(encoding="utf-8")) if (R / "best.json").exists() else None
        sel = list(csv.DictReader(open(R / "select.csv", encoding="utf-8"))) if (R / "select.csv").exists() else []
        if best: v = f"best pearson {best['pearson']:.4f} hot_frac {best['hot_frac']:.4f}"
        elif sel: v = "; ".join(f"s{r['step']}{'' if r['weights']=='lora' else '_'+r['weights']}: r {float(r['pearson']):.4f} hf {float(r['hot_frac']):.4f}" for r in sel)
        else: v = ""
        n152 = ""
        if (R / "eval_night152" / "summary.json").exists(): n152 = "see eval_night152/summary.json"
        nm = {"B0": ["B0_s6000"], "E7": ["E7_s4000"], "E3b": ["F_s0", "FV_s0"]}.get(R.name)   # S4 / S5a (E3b = F_s0): night152 report dirs
        if nm: n152 = "; ".join(x for x in (n152_metric(k) for k in nm) if x) or n152
        rows.append({"run_id": R.name, "idea": c.get("idea", ""), "diff_vs_B0": diff, "steps_planned": c.get("steps"),
                     "steps_done": tl[-1]["step"] if tl else 0, "train_time_h": f"{th:.2f}",
                     "ckpt_selected": f"step_{best['best_step']:04d} ({best['best_weights']})" if best else "",
                     "val30_metric": v, "night152_metric": n152,
                     "status": "DONE" if (R / ".DONE").exists() else "in progress / stopped at deadline", "source": str(R)})
    i1 = P6 / "inf" / "I1"   # S3: inference-only experiment (no training)
    if i1.exists():
        v = ""
        if (i1 / "eval" / "summary.json").exists():
            m = json.loads((i1 / "eval" / "summary.json").read_text(encoding="utf-8"))["models"].get("I1", {})
            if m: v = f"val30 pearson {m['pearson'][0]:.4f} hot_frac {m['hot_frac'][0]:.4f} (no selection)"
        rows.append({"run_id": "I1", "idea": "B0 step 6000 + per-image VLM night cache (P5/vlm_cache/night) + dark init; inference only",
                     "diff_vs_B0": "cond = per-image VLM cache at inference (trained with NIGHT palette)", "steps_planned": 0, "steps_done": 0,
                     "train_time_h": "0", "ckpt_selected": "B0 step_6000 (D1)", "val30_metric": v, "night152_metric": n152_metric("I1_s6000"),
                     "status": "DONE" if (i1 / ".DONE").exists() else "in progress / stopped at deadline", "source": str(i1)})
    with open(P6 / "RUNS.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=HDR); w.writeheader(); w.writerows(rows)
    print(f"RUNS.csv: {len(rows)} rows")

if __name__ == "__main__":
    main()
