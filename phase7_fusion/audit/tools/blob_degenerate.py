"""CP0+ D4 add-on: share of night GT thermal images (256 px, C1-like crop) where the EVAL-v1 hot-blob threshold
max(p98.5, mu + 3 sigma) exceeds 255 (no hot blob possible) or where GT has 0 hot blobs. Appended to adapter_tests.md."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, r"W:\RGB2Thermal\audit\tools")
import eval_adapter as EA

L = ["", "## Add-on: EVAL-v1 hot-blob threshold on GT (night, 256 px)", ""]
sets = {"MSRS_night152": sorted(Path(r"W:\RGB2Thermal\P4\C1\msrs\rgb_night152").glob("*.png")),
        "FMB": sorted(Path(r"W:\RGB2Thermal\data\FMB\night\thermal").glob("*.png")),
        "M3FD": sorted(Path(r"W:\RGB2Thermal\data\M3FD\night\thermal").glob("*.png"))}
for s, files in sets.items():
    thr_over, zero, nb = 0, 0, []
    for p in files:
        src = Path(r"W:\RGB2Thermal\P4\C1\msrs\ir_all") / p.name if s.startswith("MSRS") else p
        g = EA.load_eval(Image.open(src))
        thr = max(np.percentile(g, 98.5), g.mean() + 3 * g.std())
        b = EA.hot_blobs(g)
        thr_over += thr > 255; zero += len(b) == 0; nb.append(len(b))
    L.append(f"- {s}: n = {len(files)}; threshold > 255 (no blob possible): {thr_over}; GT with 0 hot blobs: {zero}; "
             f"GT hot blobs/img median {np.median(nb):.1f}")
with open(r"W:\RGB2Thermal\checkpoints\adapter_tests.md", "a", encoding="utf-8") as f:
    f.write("\n".join(L) + "\n- T3b FMB 'caught = False': both FMB lamp images have mu + 3 sigma > 255 even after the +255 blob, so no "
            "predicted blob can exist; false_hot_on_lamp (and hot_frac / false_hot / hot_precision) is degenerate on such images.\n")
print("\n".join(L))
