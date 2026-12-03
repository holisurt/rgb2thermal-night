#!/usr/bin/env python
"""P1 palette probe table from a diag_eval_v2 summary.json: model -> mean_int, pearson, road_ratio, hot_frac (+ refs)."""
import argparse, json
from pathlib import Path

COLS = ["mean_int", "pearson", "road_ratio", "hot_frac", "mef1_stretch", "c_leak", "hot_z_med"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--summary", required=True); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    S = json.loads(Path(a.summary).read_text(encoding="utf-8"))
    st, M = S["set"], S["models"]
    f = lambda v: f"{v[0]:.3f} [{v[1]:.3f},{v[2]:.3f}]"
    L = [f"# Palette probe (n={st['n']}, {st['size']} px, GT `{st['gt']}`)", "",
         f"GT reference: mean_int {st['gt_ref']['mean_int']:.2f} · road_ratio {st['gt_ref']['road_ratio']:.3f} · "
         f"hot blobs {st['gt_ref']['n_hot_blobs']} in {st['gt_ref']['n_images_with_hot_blobs']}/{st['n']} images", "",
         "road_ratio = mean(bottom 28% rows)/p99 of the image; hot_frac NaN-images (no GT blob) dropped. mean [95% CI].", "",
         "| model | " + " | ".join(COLS) + " |", "|---|" + "---|" * len(COLS)]
    order = sorted(M, key=lambda k: (not k.startswith("TherA_"), M[k]["kind"] != "model", k))
    for k in order:
        L.append(f"| {k} | " + " | ".join(f(M[k][c]) for c in COLS) + " |")
    Path(a.out).write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))

if __name__ == "__main__":
    main()
