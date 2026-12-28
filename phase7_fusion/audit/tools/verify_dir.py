"""CP0+ seed completeness: a seed counts as done only with >= N images that all pass PIL.Image.verify.
usage: verify_dir.py DIR N -> prints 'COMPLETE n=..' or 'INCOMPLETE n=.. bad=..'"""
import sys
from pathlib import Path
from PIL import Image

d, n = Path(sys.argv[1]), int(sys.argv[2])
imgs = sorted(p for p in d.glob("*.png")) if d.exists() else []
bad = []
for p in imgs:
    try:
        with Image.open(p) as im:
            im.verify()
    except Exception:
        bad.append(p.name)
ok = len(imgs) >= n and not bad
print(f"{'COMPLETE' if ok else 'INCOMPLETE'} n={len(imgs)} bad={len(bad)} {bad[:5]}")
