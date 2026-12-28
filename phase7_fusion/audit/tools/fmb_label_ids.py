"""CP0+ D4: FMB label ids -> pixel counts, image counts, and the colour used for that id in color/ (read from zips)."""
import io, json, sys, zipfile
from collections import Counter, defaultdict
import numpy as np
from PIL import Image

out = {}
cnt, imgs, col = Counter(), Counter(), defaultdict(Counter)
for split in ("train", "test"):
    z = zipfile.ZipFile(rf"G:\RGB2Thermal_dl\FMB\{split}.zip")
    names = [n for n in z.namelist() if n.startswith(f"{split}/Label/") and n.endswith(".png")]
    for k, n in enumerate(names):
        lab = Image.open(io.BytesIO(z.read(n)))
        mode = lab.mode
        a = np.asarray(lab)
        if a.ndim == 3:
            a = a[..., 0]
        c = np.asarray(Image.open(io.BytesIO(z.read(n.replace("/Label/", "/color/")))).convert("RGB"))
        u, uc = np.unique(a, return_counts=True)
        for v, m in zip(u, uc):
            cnt[int(v)] += int(m); imgs[int(v)] += 1
            if k % 10 == 0:
                ys, xs = np.nonzero(a == v)
                sel = np.linspace(0, len(ys) - 1, min(50, len(ys))).astype(int)
                for y, x in zip(ys[sel], xs[sel]):
                    col[int(v)][tuple(int(t) for t in c[y, x])] += 1
res = {int(v): {"pixels": cnt[v], "n_images": imgs[v], "color_mode": str(col[v].most_common(1)[0][0]) if col[v] else None}
       for v in sorted(cnt)}
print("label mode", mode)
print(json.dumps(res, indent=1))
open(r"W:\RGB2Thermal\audit\fmb_label_ids.json", "w").write(json.dumps(res, indent=1))
