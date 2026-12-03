#!/usr/bin/env python
"""P6 6b/6c summary: per smoke config s/step, total GPU peak (nvidia-smi, from the 5-s queue log) in the train and the
generation window, torch peaks, val loss 0->50, val12 metrics; 6c check of the E7 images; gate -> smoke_gate.json + .md.
Gate: total GPU <= 7885 MiB (7.7 GiB). Gradient checkpointing + fp16 base are already on in every config, so a config
above the gate is marked SKIP (B0 above the gate -> B0_pass false -> queue stops)."""
import argparse, csv, json
from datetime import datetime
from pathlib import Path
import numpy as np
from PIL import Image

GATE = 7885
IDS = ["B0", "E1", "E2", "E3a", "E3b", "E4", "E5", "E6", "E7"]

def gpu_rows(p):
    rows = []
    for r in csv.DictReader(open(p, encoding="utf-8-sig")):
        try: rows.append((r["t"], int(r["mem_used_MiB"]), int(r["py_shared_MiB"] or 0)))
        except Exception: pass
    return rows

def peak(rows, t0, t1):
    a, b = t0.strftime("%H:%M:%S"), t1.strftime("%H:%M:%S")
    sel = [(m, s) for t, m, s in rows if a <= t <= b]
    return (max(m for m, _ in sel), max(s for _, s in sel)) if sel else (None, None)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--smoke", required=True); ap.add_argument("--gpu-log", required=True)
    a = ap.parse_args(); S = Path(a.smoke); G = gpu_rows(a.gpu_log)
    win = {}
    if (S / "windows.csv").exists():
        for line in open(S / "windows.csv", encoding="utf-8-sig"):
            p = line.strip().split(",")
            if len(p) >= 3: win.setdefault(p[0], {})[p[1]] = datetime.fromisoformat(p[2])
    res, skip = {}, []
    for i in IDS:
        D = S / i; r = {"id": i, "done": (D / ".DONE").exists(), "failed": (D / "FAILED.txt").read_text(encoding="utf-8")[:300] if (D / "FAILED.txt").exists() else ""}
        if (D / "run_summary.json").exists():
            sm = json.loads((D / "run_summary.json").read_text(encoding="utf-8"))
            r.update(s_per_step=sm.get("s_per_step_mean_excl_first"), torch_reserved_MiB=sm.get("reserved_peak_MiB"),
                     train_gpu_used_max_MiB=sm.get("gpu_used_max_MiB"), loss_first50=sm.get("loss_first50"))
        if (D / "val_loss.csv").exists():
            v = list(csv.DictReader(open(D / "val_loss.csv", encoding="utf-8")))
            r["val_loss"] = [(int(x["step"]), float(x["val_loss"]), float(x["val_eps_mse"]), float(x["sec"])) for x in v]
        if (D / "monitor.csv").exists():
            m = list(csv.DictReader(open(D / "monitor.csv", encoding="utf-8")))[-1]
            r["val12"] = {k: m[k] for k in ("pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists", "psnr", "ssim", "mean_int")}
        w = win.get(i, {})
        if "train" in w and "train_end" in w: r["train_total_peak_MiB"], r["train_shared_peak_MiB"] = peak(G, w["train"], w["train_end"])
        if "train_end" in w and "gen_end" in w: r["gen_total_peak_MiB"], r["gen_shared_peak_MiB"] = peak(G, w["train_end"], w["gen_end"])
        if "gen_end" in w and "c_end" in w: r["c_total_peak_MiB"], r["c_shared_peak_MiB"] = peak(G, w["gen_end"], w["c_end"])
        if (D / "gen_val12" / "_timing.csv").exists():
            t = [float(l.split(",")[1]) for l in open(D / "gen_val12" / "_timing.csv", encoding="utf-8")]
            r["val12_s_per_img_fp16_ddim50"] = float(np.mean(t[1:] if len(t) > 1 else t))
        peaks = [x for x in (r.get("train_total_peak_MiB"), r.get("gen_total_peak_MiB"), r.get("c_total_peak_MiB"), r.get("train_gpu_used_max_MiB")) if x]
        r["total_peak_MiB"] = max(peaks) if peaks else None
        r["pass"] = bool(r["done"] and r["total_peak_MiB"] is not None and r["total_peak_MiB"] <= GATE)
        if not r["pass"]:
            skip.append(i); r["skip_reason"] = r["failed"] or (f"total GPU {r['total_peak_MiB']} MiB > {GATE}" if r["total_peak_MiB"] else "not run")
        res[i] = r
    # 6c
    c = {"pass": False, "images": []}
    cd = S / "E7" / "c_val30"
    if cd.exists():
        for p in sorted(cd.glob("*.png")):
            x = np.asarray(Image.open(p).convert("L"), dtype=float)
            c["images"].append({"name": p.name, "mean": float(x.mean()), "std": float(x.std()), "min": float(x.min()), "max": float(x.max())})
        c["pass"] = len(c["images"]) == 3 and all(3 < im["mean"] < 252 and im["std"] > 2 for im in c["images"])
        if (cd / "_timing.csv").exists():
            c["s_per_img_fp32_ddim100"] = [float(l.split(",")[1]) for l in open(cd / "_timing.csv", encoding="utf-8")]
    gate = {"B0_pass": bool(res["B0"]["pass"]), "c_pass": c["pass"], "skip": skip, "gate_MiB": GATE, "c": c, "configs": res,
            "summary": " ".join(f"{i}:{'ok' if res[i]['pass'] else 'SKIP'}" for i in IDS)}
    (S / "smoke_gate.json").write_text(json.dumps(gate, indent=1, default=str), encoding="utf-8")
    L = ["| cfg | s/step | train total peak MiB | gen total peak MiB | shared peak MiB | torch reserved | val loss 0 -> 50 | val12 pearson | hot_frac | DISTS | mean_int | s/img val12 | status |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    f = lambda x, n=3: "-" if x is None else (f"{x:.{n}f}" if isinstance(x, float) else str(x))
    for i in IDS:
        r = res[i]; vl = r.get("val_loss") or []
        vtxt = " -> ".join(f"{x[1]:.5f}" for x in vl) if vl else "-"
        v12 = r.get("val12", {})
        sh = max([x for x in (r.get("train_shared_peak_MiB"), r.get("gen_shared_peak_MiB")) if x is not None], default=None)
        L.append(f"| {i} | {f(r.get('s_per_step'))} | {f(r.get('train_total_peak_MiB'))} | {f(r.get('gen_total_peak_MiB'))} | {f(sh)} | "
                 f"{f(r.get('torch_reserved_MiB'), 0)} | {vtxt} | {v12.get('pearson', '-')[:6]} | {v12.get('hot_frac', '-')[:6]} | "
                 f"{v12.get('dists', '-')[:6]} | {v12.get('mean_int', '-')[:6]} | {f(r.get('val12_s_per_img_fp16_ddim50'), 1)} | "
                 f"{'PASS' if r['pass'] else 'SKIP: ' + r.get('skip_reason', '')} |")
    L += ["", f"6c (E7, 3 val30 images, fp32 DDIM100, standard init, rescale 0.7): **{'PASS' if c['pass'] else 'FAIL'}** - " +
          "; ".join(f"{im['name']} mean {im['mean']:.1f} std {im['std']:.1f} [{im['min']:.0f},{im['max']:.0f}]" for im in c["images"])]
    (S / "smoke_table.md").write_text("\n".join(L), encoding="utf-8"); print("\n".join(L))

if __name__ == "__main__":
    main()
