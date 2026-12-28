"""CP1 G4 pre-check (new file): PSNR of re-generated images vs the frozen s42 images (same names). Prints PASS/FAIL last.
usage: repro_check.py NEW_DIR OLD_DIR MIN_DB"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image

new, old, thr = Path(sys.argv[1]), Path(sys.argv[2]), float(sys.argv[3])
res = []
for p in sorted(new.glob("*.png")):
    a = np.asarray(Image.open(p).convert("RGB"), np.float64); b = np.asarray(Image.open(old / p.name).convert("RGB"), np.float64)
    mse = ((a - b) ** 2).mean()
    res.append({"image": p.name, "psnr_db": 100.0 if mse == 0 else 10 * np.log10(255 ** 2 / mse), "max_abs": float(np.abs(a - b).max())})
ok = len(res) >= 3 and all(r["psnr_db"] >= thr for r in res)
(new.parent / "repro_check.json").write_text(json.dumps({"threshold_db": thr, "images": res, "pass": ok}, indent=1), encoding="utf-8")
print(json.dumps(res))
print(("PASS" if ok else "FAIL") + f" n={len(res)} min_psnr={min((r['psnr_db'] for r in res), default=float('nan')):.2f}")
