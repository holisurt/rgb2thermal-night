#!/usr/bin/env python
"""Per-image timing analysis from a _timing.csv (name,sec,MiB), in processing order.
  python timing_analysis.py --csv runs/thera_matched_msrs_s42/_timing.csv --tag TherA_NIGHT_MSRSnight \
      --out results/timing_TherA_NIGHT_MSRSnight.png [--ref 30.34]
"""
import argparse, csv, json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True); ap.add_argument("--tag", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--k", type=int, default=20)
    ap.add_argument("--ref", type=float, default=None, help="reference s/img (e.g. smoke) drawn as a line")
    a = ap.parse_args()
    rows = [r for r in csv.reader(open(a.csv, encoding="utf-8")) if r]
    sec = np.array([float(r[1]) for r in rows]); mib = np.array([float(r[2]) for r in rows])
    k = a.k
    st = {"tag": a.tag, "n": len(sec), "mean_s": float(sec.mean()), "median_s": float(np.median(sec)),
          "std_s": float(sec.std(ddof=1)), "min_s": float(sec.min()), "max_s": float(sec.max()),
          f"mean_first{k}_s": float(sec[:k].mean()), f"mean_last{k}_s": float(sec[-k:].mean()),
          "total_h": float(sec.sum() / 3600), "peak_MiB": float(mib.max())}
    st["last_vs_first_pct"] = 100 * (st[f"mean_last{k}_s"] / st[f"mean_first{k}_s"] - 1)
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    out.with_suffix(".json").write_text(json.dumps(st, indent=1), encoding="utf-8")

    fig, ax = plt.subplots(figsize=(10, 4), dpi=120)
    x = np.arange(1, len(sec) + 1)
    ax.plot(x, sec, lw=1, marker=".", ms=3, label="s/ảnh")
    if len(sec) >= 9:
        w = 9; rm = np.array([np.median(sec[max(0, i - w // 2): i + w // 2 + 1]) for i in range(len(sec))])
        ax.plot(x, rm, lw=2, label=f"rolling median ({w})")
    ax.axhline(st["mean_s"], ls="--", c="gray", lw=1, label=f"mean {st['mean_s']:.2f}s")
    if a.ref is not None:
        ax.axhline(a.ref, ls=":", c="red", lw=1, label=f"smoke {a.ref:.2f}s")
    ax.set_xlabel("thứ tự ảnh (processing order)"); ax.set_ylabel("giây / ảnh")
    ax.set_title(f"{a.tag}: n={st['n']}, median {st['median_s']:.2f}s, "
                 f"first{k} {st[f'mean_first{k}_s']:.2f}s vs last{k} {st[f'mean_last{k}_s']:.2f}s")
    ax.grid(alpha=.3); ax.legend(loc="lower right", fontsize=8); fig.tight_layout(); fig.savefig(out)
    print(json.dumps(st, indent=1))


if __name__ == "__main__":
    main()
