#!/usr/bin/env python
"""P2c checks for the hot_precision / false_hot_per_img columns of diag_eval_v2.py.
  diff : every column of per_image.csv / summary.json of a NEW eval vs a reference eval (old code or an earlier run);
         reports max |diff| per column over the models both contain (NaN == NaN counts as equal).
  strip: pred hot blobs drawn on each model's output (green = real: GT ring z > 0.25, red = false) + GT blobs on GT,
         per-image counts from the same functions diag_eval_v2 uses.
  python hotprec_check.py diff --new RES_NEW --ref RES_OLD [--ref RES_OLD2 ...] --out diff.json
  python hotprec_check.py strip --gt GT_DIR --pred NAME=DIR ... --stems 00024N,... --out strip.png --csv counts.csv
"""
import argparse, csv, json, math, sys
from pathlib import Path
import numpy as np
import cv2
sys.path.insert(0, str(Path(__file__).resolve().parent))
from struct_eval import load_gray, index_dir
from diag_eval_v2 import hot_blobs, hot_z, kv

def _eq(a, b):
    try: a, b = float(a), float(b)
    except (TypeError, ValueError): return (0.0 if a == b else float("inf"))
    if math.isnan(a) and math.isnan(b): return 0.0
    return abs(a - b)

def diff(a):
    newd = Path(a.new); N = {(r["model"], r["name"]): r for r in csv.DictReader(open(newd / "per_image.csv", encoding="utf-8"))}
    SN = json.loads((newd / "summary.json").read_text(encoding="utf-8"))
    rep = {}
    for ref in a.ref:
        refd = Path(ref); O = {(r["model"], r["name"]): r for r in csv.DictReader(open(refd / "per_image.csv", encoding="utf-8"))}
        SO = json.loads((refd / "summary.json").read_text(encoding="utf-8"))
        keys = [k for k in O if k in N]; cols = [c for c in next(iter(O.values())) if c not in ("model", "kind", "name", "cond")]
        per = {c: max(_eq(O[k][c], N[k][c]) for k in keys) for c in cols}
        summ = {}
        for m in SO["models"]:
            if m not in SN["models"]: continue
            for c, v in SO["models"][m].items():
                if isinstance(v, list): summ[f"{m}.{c}"] = max(_eq(x, y) for x, y in zip(v, SN["models"][m][c]))
        for p in SO.get("pairs", {}):
            if p not in SN.get("pairs", {}): continue
            for c, v in SO["pairs"][p].items(): summ[f"pair {p}.{c}"] = max(_eq(x, y) for x, y in zip(v, SN["pairs"][p][c]))
        new_cols = [c for c in next(iter(N.values())) if c not in O[keys[0]]]
        rep[ref] = {"models": sorted({k[0] for k in keys}), "n_rows": len(keys), "per_image_maxabs": per,
                    "per_image_maxabs_all": max(per.values()), "summary_entries": len(summ),
                    "summary_maxabs_all": max(summ.values()) if summ else None,
                    "summary_nonzero": {k: v for k, v in summ.items() if v > 0}, "new_columns": new_cols}
        print(f"[diff] {ref}: {len(keys)} rows, models {rep[ref]['models']}; per-image max|d| {rep[ref]['per_image_maxabs_all']:.3g}; "
              f"summary {len(summ)} entries max|d| {rep[ref]['summary_maxabs_all']}; new columns {new_cols}")
        for c, v in per.items():
            if v > 0: print(f"    per_image {c}: {v:.3g}")
    Path(a.out).write_text(json.dumps(rep, indent=1), encoding="utf-8")

def strip(a):
    G = index_dir(a.gt); preds = [(n, index_dir(d)) for n, d in a.pred]; stems = a.stems.split(",")
    S, hdr = a.size, 18; up = a.tile / S
    W = np.full((hdr + a.tile * len(stems), a.tile * (1 + len(preds)), 3), 255, np.uint8)
    rows = []
    for j, n in enumerate(["GT (GT blobs)"] + [n for n, _ in preds]):
        cv2.putText(W, n, (j * a.tile + 4, 13), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0), 1, cv2.LINE_AA)
    for i, s in enumerate(stems):
        g = load_gray(G[s], S); gf = g.astype(np.float64)
        cols = [(g, [(m, True) for m in hot_blobs(gf)])]
        for n, P in preds:
            p = load_gray(P[s], S); pf = p.astype(np.float64)
            bl = hot_blobs(pf) if pf.std() >= 1e-6 else []
            z = hot_z(gf, bl); real = [v > 0.25 for v in z]
            cols.append((p, list(zip(bl, real))))
            rows.append({"name": s, "model": n, "n_hot_pred": len(bl), "n_real": int(sum(real)), "false_hot": len(bl) - int(sum(real)),
                         "z": " ".join(f"{v:.2f}" for v in z)})
        for j, (img, bl) in enumerate(cols):
            t = cv2.cvtColor(cv2.resize(img, (a.tile, a.tile), interpolation=cv2.INTER_CUBIC), cv2.COLOR_GRAY2BGR)
            for m, ok in bl:
                mm = cv2.resize(m.astype(np.uint8), (a.tile, a.tile), interpolation=cv2.INTER_NEAREST)
                cs, _ = cv2.findContours(mm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
                cv2.drawContours(t, cs, -1, (0, 220, 0) if ok else (0, 0, 255), 2)
            if j: cv2.putText(t, f"F{sum(1 for _, ok in bl if not ok)}/{len(bl)}", (4, a.tile - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1, cv2.LINE_AA)
            else: cv2.putText(t, s, (4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1, cv2.LINE_AA)
            W[hdr + i * a.tile: hdr + (i + 1) * a.tile, j * a.tile:(j + 1) * a.tile] = t
    cv2.imwrite(a.out, W)
    with open(a.csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    for r in rows: print(f"  {r['name']} {r['model']:<28} blobs {r['n_hot_pred']:2d} real {r['n_real']:2d} false {r['false_hot']:2d}  z [{r['z']}]")

def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    d = sp.add_parser("diff"); d.add_argument("--new", required=True); d.add_argument("--ref", action="append", required=True); d.add_argument("--out", required=True)
    s = sp.add_parser("strip"); s.add_argument("--gt", required=True); s.add_argument("--pred", action="append", type=kv, required=True)
    s.add_argument("--stems", required=True); s.add_argument("--size", type=int, default=256); s.add_argument("--tile", type=int, default=256)
    s.add_argument("--out", required=True); s.add_argument("--csv", required=True)
    a = ap.parse_args(); {"diff": diff, "strip": strip}[a.cmd](a)

if __name__ == "__main__":
    main()
