"""CP0+ A3b add-on: bit comparison of regenerated D20 images (audit/repro_d20/img) vs frozen P4/P5/fusion_region/img."""
import numpy as np
from pathlib import Path
from PIL import Image
new, old = Path(r"W:\RGB2Thermal\audit\repro_d20\img"), Path(r"W:\RGB2Thermal\P4\P5\fusion_region\img")
for d in sorted(p.name for p in new.iterdir() if p.is_dir()):
    fs = sorted((new / d).glob("*.png")); md, ni = 0, 0
    for f in fs:
        a = np.asarray(Image.open(f), int); b = np.asarray(Image.open(old / d / f.name), int)
        m = int(np.abs(a - b).max()); md = max(md, m); ni += m == 0
    print(f"{d}: n {len(fs)} identical {ni} max|d| {md}")
