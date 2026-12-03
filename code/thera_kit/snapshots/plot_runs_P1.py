#!/usr/bin/env python
"""P6 paper figures (PNG + PDF) from every run in P6/runs (or --runs a,b): per run: train loss (raw + smoothed),
val loss total, val loss per t-band, train loss per t-band, grad norm / clip, ||dW|| per block, monitor metrics by step;
comparison across runs: val loss, monitor pearson / hot_frac.  python plot_runs.py [--root P6] [--out P6/figures]"""
import argparse, csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

CAT = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]   # fixed order
SEQ = ["#cde2fb", "#b7d3f6", "#9ec5f4", "#86b6ef", "#6da7ec", "#5598e7", "#3987e5", "#2a78d6", "#1c5cab", "#104281"]  # t-bands light->dark
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.spines.top": False,
                     "axes.spines.right": False, "lines.linewidth": 1.6, "legend.frameon": False, "figure.dpi": 150,
                     "savefig.bbox": "tight", "pdf.fonttype": 42})

def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if Path(p).exists() else []

def col(rows, k, f=float):
    out = []
    for r in rows:
        try: out.append(f(r[k]))
        except Exception: out.append(np.nan)
    return np.array(out)

def smooth(y, w=50):
    if len(y) < w: return y
    k = np.ones(w) / w; ys = np.convolve(np.nan_to_num(y), k, mode="valid")
    return np.concatenate([np.full(w - 1, np.nan), ys])

def save(fig, out, name):
    out.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"): fig.savefig(out / f"{name}.{ext}")
    plt.close(fig)

def per_run(R, out):
    rid = R.name; tl = rd(R / "train_log.csv")
    if tl:
        s = col(tl, "step", int); y = col(tl, "loss_raw")
        fig, ax = plt.subplots(figsize=(5, 3))
        ax.plot(s, y, color=CAT[0], alpha=0.18, linewidth=0.6, label="per step")
        ax.plot(s, smooth(y), color=CAT[0], label="50-step mean")
        ax.set_yscale("log"); ax.set_xlabel("step"); ax.set_ylabel("train loss (raw MSE)"); ax.set_title(f"{rid}: train loss", loc="left")
        ax.legend(); save(fig, out, f"{rid}_train_loss")
        fig, axs = plt.subplots(1, 2, figsize=(8, 3))
        axs[0].plot(s, col(tl, "grad_norm"), color=CAT[0], linewidth=0.6); axs[0].axhline(1.0, color=INK2, linewidth=0.8, linestyle="--")
        axs[0].set_yscale("log"); axs[0].set_xlabel("step"); axs[0].set_ylabel("grad norm (pre-clip)"); axs[0].set_title("gradient norm (clip = 1.0, dashed)", loc="left")
        axs[1].plot(s, col(tl, "lr"), color=CAT[0]); axs[1].set_xlabel("step"); axs[1].set_ylabel("lr"); axs[1].set_title("learning rate", loc="left")
        save(fig, out, f"{rid}_gradnorm_lr")
    vl = rd(R / "val_loss.csv")
    if vl:
        s = col(vl, "step", int)
        fig, axs = plt.subplots(1, 2, figsize=(9, 3.2))
        axs[0].plot(s, col(vl, "val_loss"), color=CAT[0], marker="o", markersize=3)
        axs[0].set_xlabel("step"); axs[0].set_ylabel("val loss (fixed noise)"); axs[0].set_title(f"{rid}: val30 loss", loc="left")
        for b in range(10):
            y = col(vl, f"band{b}"); y0 = y[0] if len(y) and y[0] > 0 else np.nan
            axs[1].plot(s, y / y0, color=SEQ[b], label=f"t {b*100}-{b*100+99}")
        axs[1].set_xlabel("step"); axs[1].set_ylabel("val loss / step-0 value"); axs[1].set_title("val loss by t-band (relative)", loc="left")
        axs[1].legend(fontsize=7, loc="upper left", bbox_to_anchor=(1.02, 1)); save(fig, out, f"{rid}_val_loss")
    tb = rd(R / "train_bands.csv")
    if tb:
        s = col(tb, "step_end", int); fig, ax = plt.subplots(figsize=(5, 3.2))
        for b in range(10): ax.plot(s, smooth(col(tb, f"band{b}"), 5), color=SEQ[b], label=f"t {b*100}-{b*100+99}")
        ax.set_yscale("log"); ax.set_xlabel("step"); ax.set_ylabel("train loss (50-step window, 5-window mean)")
        ax.set_title(f"{rid}: train loss by t-band", loc="left"); ax.legend(fontsize=7, loc="upper left", bbox_to_anchor=(1.02, 1)); save(fig, out, f"{rid}_train_bands")
    nr = rd(R / "lora_norms.csv")
    if nr:
        s = col(nr, "step", int); keys = [k for k in nr[0] if k != "step"]
        fig, ax = plt.subplots(figsize=(5, 3.2))
        for i, k in enumerate(keys[:8]): ax.plot(s, col(nr, k), color=CAT[i], label=k)
        ax.set_xlabel("step"); ax.set_ylabel("||Î”W||_F (LoRA)"); ax.set_title(f"{rid}: LoRA update norm by block", loc="left")
        ax.legend(fontsize=7, loc="upper left", bbox_to_anchor=(1.02, 1)); save(fig, out, f"{rid}_dW")
    mo = rd(R / "monitor.csv")
    if mo:
        s = col(mo, "step", int); ms = ["pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists", "psnr", "ssim", "mean_int"]
        fig, axs = plt.subplots(2, 4, figsize=(11, 4.6))
        for ax, m in zip(axs.ravel(), ms):
            ax.plot(s, col(mo, m), color=CAT[0], marker="o", markersize=4); ax.set_title(m, loc="left"); ax.set_xlabel("step")
        fig.suptitle(f"{rid}: monitor (val12, DDIM50, dark init, fp16)", x=0.01, ha="left"); fig.tight_layout(); save(fig, out, f"{rid}_monitor")

def compare(runs, out):
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.2)); any_ = False
    for i, R in enumerate(runs[:8]):
        vl, mo = rd(R / "val_loss.csv"), rd(R / "monitor.csv")
        if vl: axs[0].plot(col(vl, "step", int), col(vl, "val_eps_mse"), color=CAT[i], label=R.name); any_ = True
        if mo:
            axs[1].plot(col(mo, "step", int), col(mo, "pearson"), color=CAT[i], marker="o", markersize=3, label=R.name)
            axs[2].plot(col(mo, "step", int), col(mo, "hot_frac"), color=CAT[i], marker="o", markersize=3, label=R.name)
    for ax, t in zip(axs, ["val30 eps-MSE (fixed noise)", "val12 pearson", "val12 hot_frac"]):
        ax.set_title(t, loc="left"); ax.set_xlabel("step")
    if any_: axs[0].legend(fontsize=7)
    save(fig, out, "compare_runs")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--root", default=r"W:\RGB2Thermal\P4\P6")
    ap.add_argument("--out", default=None); ap.add_argument("--runs", default=None)
    a = ap.parse_args(); root = Path(a.root); out = Path(a.out) if a.out else root / "figures"
    runs = sorted(p for p in (root / "runs").iterdir() if p.is_dir()) if (root / "runs").exists() else []
    if a.runs: runs = [root / "runs" / r for r in a.runs.split(",")]
    for R in runs: per_run(R, out)
    if runs: compare(runs, out)
    print(f"figures -> {out}")

if __name__ == "__main__":
    main()
