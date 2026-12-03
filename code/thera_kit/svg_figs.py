#!/usr/bin/env python
"""P6 S4 figures as SVG, standard library only (Smart App Control blocked matplotlib's _path.pyd on 2026-11-15 although its
hash matches the wheel RECORD; SAC stays on). Writes P6/figures/:
  forest_vs_B0_4000.svg  paired Δ (run@4000 − B0@4000) with 95% CI on val30, one panel per metric (paired/summary_4000.csv);
                         filled dot = CI excludes 0, hollow = CI contains 0.
  sm_val_loss.svg        val30 loss (fixed noise) vs step, one panel per run (blue) with B0 (gray) as reference.
  sm_monitor_pearson.svg / sm_monitor_hot_frac.svg   val12 monitor metric vs step, same layout.
  python svg_figs.py [--root P6]"""
import argparse, csv, math
from pathlib import Path
import numpy as np
from xml.sax.saxutils import escape

BLUE, GRAY, INK, INK2, GRID, BG = "#2a78d6", "#a3a29d", "#0b0b0b", "#52514e", "#e4e3df", "#ffffff"
ORDER = ["B0", "E1", "E2", "E3a", "E3b", "E6", "E7", "DAY", "E4"]

def rd(p): return list(csv.DictReader(open(p, encoding="utf-8"))) if Path(p).exists() else []

def f(x):
    try: return float(x)
    except Exception: return math.nan

def nice_ticks(lo, hi, n=4):
    if not (math.isfinite(lo) and math.isfinite(hi)) or hi <= lo: return [lo]
    raw = (hi - lo) / n; mag = 10 ** math.floor(math.log10(raw)); step = min((m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw), default=raw)
    t = math.ceil(lo / step) * step; out = []
    while t <= hi + 1e-12: out.append(round(t, 10)); t += step
    return out

def fmt(v):
    a = abs(v)
    return f"{v:.0f}" if a >= 100 or v == 0 else f"{v:.2f}" if a >= 0.1 else f"{v:.3f}"

class Svg:
    def __init__(s, w, h): s.w, s.h, s.el = w, h, []
    def text(s, x, y, t, size=11, color=INK, anchor="start", weight="normal"):
        s.el.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(t))}</text>')
    def line(s, x1, y1, x2, y2, color=GRID, w=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}"{d}/>')
    def poly(s, pts, color, w=2):
        if len(pts) < 2: return
        s.el.append(f'<polyline fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" points="' +
                    " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>')
    def dot(s, x, y, r, color, filled=True):
        s.el.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color if filled else BG}" stroke="{color if not filled else BG}" stroke-width="{2 if not filled else 1.5}"/>')
    def save(s, p):
        p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}" '
                     f'font-family="Segoe UI, Helvetica, Arial, sans-serif"><rect width="100%" height="100%" fill="{BG}"/>' + "".join(s.el) + "</svg>",
                     encoding="utf-8")

def forest(root, out):
    rows = [r for r in rd(root / "paired" / "summary_4000.csv") if r["run"] != "B0" and r.get("d_pearson")]
    if not rows: return None
    mets = [("pearson", "↑"), ("hot_frac", "↑"), ("hot_precision", "↑"), ("false_hot_per_img", "↓"), ("dists", "↓"), ("lpips", "↓")]
    pw, gap, left, top, rh = 150, 18, 52, 58, 26; H = top + rh * len(rows) + 40; W = left + len(mets) * (pw + gap)
    s = Svg(W, H)
    s.text(8, 18, "val30 (n = 30): paired Δ = run@4000 − B0@4000, 95% bootstrap CI", 13, INK, weight="bold")
    s.text(8, 34, "filled dot = CI excludes 0; hollow = CI contains 0. Arrow = better direction.", 11, INK2)
    for i, r in enumerate(rows): s.text(left - 8, top + rh * i + rh / 2 + 4, r["run"], 11, INK, "end")
    for j, (k, good) in enumerate(mets):
        x0 = left + j * (pw + gap); lo = [f(r[f"lo_{k}"]) for r in rows]; hi = [f(r[f"hi_{k}"]) for r in rows]
        a, b = min(min(lo), 0), max(max(hi), 0); pad = 0.08 * (b - a or 1); a, b = a - pad, b + pad
        X = lambda v: x0 + (v - a) / (b - a) * pw
        s.text(x0, top - 10, f"Δ {k} ({good})", 11, INK, weight="bold")
        ybot = top + rh * len(rows)
        for t in nice_ticks(a, b, 3):
            s.line(X(t), top, X(t), ybot, GRID); s.text(X(t), ybot + 14, fmt(t), 9, INK2, "middle")
        s.line(X(0), top, X(0), ybot, INK2, 1, "4,3")
        for i, r in enumerate(rows):
            y = top + rh * i + rh / 2; d = f(r[f"d_{k}"]); l, h = lo[i], hi[i]
            s.line(X(l), y, X(h), y, BLUE, 2); s.dot(X(d), y, 4.5, BLUE, filled=(l > 0 or h < 0))
    p = out / "forest_vs_B0_4000.svg"; s.save(p); return p

def small_multiples(root, out, src, key, title, name, step_mod=None):
    runs = [r for r in ORDER if (root / "runs" / r / src).exists()]
    extra = sorted(p.name for p in (root / "runs").iterdir() if p.is_dir() and p.name not in ORDER and (p / src).exists())
    runs += extra
    if not runs: return None
    def series(rid):
        pts = [(f(r["step"]), f(r[key])) for r in rd(root / "runs" / rid / src)]
        if step_mod: pts = [p for p in pts if p[0] % step_mod == 0]
        return [p for p in pts if math.isfinite(p[0]) and math.isfinite(p[1])]
    S = {r: series(r) for r in runs}; b0 = S.get("B0", [])
    allx = [x for v in S.values() for x, _ in v]; ally = [y for rid, v in S.items() if rid != "E7" or key != "val_loss" for _, y in v]
    if not allx or not ally: return None
    xa, xb = 0, max(allx); ya, yb = min(ally), max(ally); pad = 0.06 * (yb - ya or 1); ya, yb = ya - pad, yb + pad
    cols = 3; pw, ph, gx, gy, left, top = 210, 120, 56, 46, 52, 56; nr = math.ceil(len(runs) / cols)
    s = Svg(left + cols * (pw + gx), top + nr * (ph + gy) + 10)
    s.text(8, 18, title, 13, INK, weight="bold")
    s.text(8, 34, "blue = run, gray = B0 (reference)" + ("; E7 uses the v-objective, its loss is not on the same scale (clipped)" if key == "val_loss" else ""), 11, INK2)
    for i, rid in enumerate(runs):
        cx, cy = left + (i % cols) * (pw + gx), top + (i // cols) * (ph + gy)
        X = lambda v: cx + (v - xa) / (xb - xa or 1) * pw; Y = lambda v: cy + ph - (min(max(v, ya), yb) - ya) / (yb - ya) * ph
        s.text(cx, cy - 6, rid, 11, INK, weight="bold")
        for t in nice_ticks(ya, yb, 3): s.line(cx, Y(t), cx + pw, Y(t), GRID); s.text(cx - 4, Y(t) + 3, fmt(t), 9, INK2, "end")
        for t in nice_ticks(xa, xb, 3): s.text(X(t), cy + ph + 13, fmt(t), 9, INK2, "middle")
        s.line(cx, cy + ph, cx + pw, cy + ph, INK2)
        if rid != "B0": s.poly([(X(x), Y(y)) for x, y in b0], GRAY, 2)
        pts = [(X(x), Y(y)) for x, y in S[rid]]; s.poly(pts, BLUE, 2)
        if len(pts) <= 12:
            for x, y in pts: s.dot(x, y, 3, BLUE)
    p = out / f"{name}.svg"; s.save(p); return p

# ---------------------------------------------------------------- S5b (final report): generic helpers
def grid(panels, title, subtitle, path, cols=3, ylog=False, yref=None, pw=210, ph=120):
    """panels: list of {"title": str, "ref": [(x, y)] (gray, optional), "series": [[(x, y)], ...] (blue)}. Shared axes.
    yref: draw a dashed horizontal line at this y (e.g. 1.0 for ratios)."""
    panels = [p for p in panels if any(p["series"])]
    if not panels: return None
    T = (lambda v: math.log10(v)) if ylog else (lambda v: v)
    allx = [x for p in panels for s in p["series"] + [p.get("ref") or []] for x, _ in s]
    ally = [T(y) for p in panels for s in p["series"] + [p.get("ref") or []] for _, y in s if (y > 0 or not ylog)]
    xa, xb = min(allx), max(allx); lo, hi = np.percentile(ally, 1), np.percentile(ally, 99)
    if yref is not None: lo, hi = min(lo, T(yref)), max(hi, T(yref))
    pad = 0.06 * (hi - lo or 1); ya, yb = lo - pad, hi + pad
    gx, gy, left, top = 56, 46, 52, 56; nr = math.ceil(len(panels) / cols)
    s = Svg(left + cols * (pw + gx), top + nr * (ph + gy) + 10)
    s.text(8, 18, title, 13, INK, weight="bold"); s.text(8, 34, subtitle, 11, INK2)
    for i, p in enumerate(panels):
        cx, cy = left + (i % cols) * (pw + gx), top + (i // cols) * (ph + gy)
        X = lambda v: cx + (v - xa) / (xb - xa or 1) * pw
        Y = lambda v: cy + ph - (min(max(T(v), ya), yb) - ya) / (yb - ya) * ph
        s.text(cx, cy - 6, p["title"], 11, INK, weight="bold")
        for t in nice_ticks(ya, yb, 3):
            s.line(cx, cy + ph - (t - ya) / (yb - ya) * ph, cx + pw, cy + ph - (t - ya) / (yb - ya) * ph, GRID)
            s.text(cx - 4, cy + ph - (t - ya) / (yb - ya) * ph + 3, fmt(10 ** t if ylog else t), 9, INK2, "end")
        for t in nice_ticks(xa, xb, 3): s.text(X(t), cy + ph + 13, fmt(t), 9, INK2, "middle")
        s.line(cx, cy + ph, cx + pw, cy + ph, INK2)
        if yref is not None: s.line(cx, Y(yref), cx + pw, Y(yref), INK2, 1, "4,3")
        if p.get("ref"): s.poly([(X(x), Y(y)) for x, y in p["ref"] if (y > 0 or not ylog)], GRAY, 1.5)
        for ser in p["series"]:
            pts = [(X(x), Y(y)) for x, y in ser if (y > 0 or not ylog)]
            s.poly(pts, BLUE, 1.5 if len(p["series"]) > 1 else 2)
            if len(pts) <= 12:
                for x, y in pts: s.dot(x, y, 3, BLUE)
    s.save(Path(path)); return Path(path)

def forest_rows(rows, mets, title, subtitle, path, pw=150):
    """rows: list of (label, {metric: (d, lo, hi)}); mets: list of (metric, '↑'/'↓'). Filled dot = CI excludes 0."""
    rows = [r for r in rows if r[1]]
    if not rows: return None
    gap, top, rh = 18, 58, 24; left = 14 + 7 * max(len(r[0]) for r in rows); H = top + rh * len(rows) + 40
    s = Svg(left + len(mets) * (pw + gap), H)
    s.text(8, 18, title, 13, INK, weight="bold"); s.text(8, 34, subtitle, 11, INK2)
    for i, r in enumerate(rows): s.text(left - 8, top + rh * i + rh / 2 + 4, r[0], 11, INK, "end")
    for j, (k, good) in enumerate(mets):
        x0 = left + j * (pw + gap); vals = [r[1].get(k) for r in rows]
        lo_all = [v[1] for v in vals if v]; hi_all = [v[2] for v in vals if v]
        if not lo_all: continue
        a, b = min(min(lo_all), 0), max(max(hi_all), 0); pad = 0.08 * (b - a or 1); a, b = a - pad, b + pad
        X = lambda v: x0 + (v - a) / (b - a) * pw; ybot = top + rh * len(rows)
        s.text(x0, top - 10, f"Δ {k} ({good})", 11, INK, weight="bold")
        for t in nice_ticks(a, b, 3): s.line(X(t), top, X(t), ybot, GRID); s.text(X(t), ybot + 14, fmt(t), 9, INK2, "middle")
        s.line(X(0), top, X(0), ybot, INK2, 1, "4,3")
        for i, v in enumerate(vals):
            if not v: continue
            y = top + rh * i + rh / 2; d, l, h = v
            s.line(X(l), y, X(h), y, BLUE, 2); s.dot(X(d), y, 4.5, BLUE, filled=(l > 0 or h < 0))
    s.save(Path(path)); return Path(path)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--root", default=r"W:\RGB2Thermal\P4\P6"); a = ap.parse_args()
    root = Path(a.root); out = root / "figures"; out.mkdir(parents=True, exist_ok=True)
    made = [forest(root, out),
            small_multiples(root, out, "val_loss.csv", "val_loss", "val30 loss (fixed noise) vs step", "sm_val_loss"),
            small_multiples(root, out, "monitor.csv", "pearson", "val12 monitor: pearson vs step (DDIM50, UNet fp16)", "sm_monitor_pearson"),
            small_multiples(root, out, "monitor.csv", "hot_frac", "val12 monitor: hot_frac vs step (DDIM50, UNet fp16)", "sm_monitor_hot_frac")]
    for p in made:
        if p: print(p)

if __name__ == "__main__":
    main()
