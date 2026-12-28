"""CP0+ D4: visual check of FMB label ids: for each id 1..14 the crop (RGB | thermal) around the largest component of that id
in the image where the id covers most pixels (first 600 train labels + all test), mask outlined in red. -> figures/fmb_label_ids.png"""
import io, zipfile
import numpy as np
import cv2
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

best = {}
for split, lim in (("train", 600), ("test", 10**9)):
    z = zipfile.ZipFile(rf"G:\RGB2Thermal_dl\FMB\{split}.zip")
    names = sorted(n for n in z.namelist() if n.startswith(f"{split}/Label/") and n.endswith(".png"))[:lim]
    for n in names:
        a = np.asarray(Image.open(io.BytesIO(z.read(n))))
        u, c = np.unique(a, return_counts=True)
        for v, k in zip(u, c):
            v = int(v)
            if 1 <= v <= 14 and k > best.get(v, (0,))[0]:
                best[v] = (int(k), split, n)
tw, th = 300, 170
W = Image.new("RGB", (2 * tw * 2, 20 + 7 * (th + 16)), "white"); d = ImageDraw.Draw(W)
d.text((4, 4), "FMB label ids 1-14: RGB crop | thermal crop, red = pixels of that id (largest component)", fill="black")
for j, v in enumerate(sorted(best)):
    _, split, n = best[v]
    z = zipfile.ZipFile(rf"G:\RGB2Thermal_dl\FMB\{split}.zip")
    a = np.asarray(Image.open(io.BytesIO(z.read(n))))
    rgb = np.asarray(Image.open(io.BytesIO(z.read(n.replace("/Label/", "/Visible/")))).convert("RGB")).copy()
    ir = np.asarray(Image.open(io.BytesIO(z.read(n.replace("/Label/", "/Infrared/")))).convert("RGB")).copy()
    lab, k = ndi.label(a == v)
    sizes = ndi.sum(np.ones_like(lab), lab, range(1, k + 1)); big = int(np.argmax(sizes)) + 1
    m = lab == big; ys, xs = np.nonzero(m)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    pad = max(20, int(0.6 * max(y1 - y0, x1 - x0)))
    y0, y1, x0, x1 = max(0, y0 - pad), min(a.shape[0], y1 + pad), max(0, x0 - pad), min(a.shape[1], x1 + pad)
    cnts, _ = cv2.findContours((a == v).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for im in (rgb, ir):
        cv2.drawContours(im, cnts, -1, (255, 0, 0), 2)
    x = (j % 2) * 2 * tw; y = 20 + (j // 2) * (th + 16)
    for t, im in enumerate((rgb, ir)):
        c = Image.fromarray(im[y0:y1, x0:x1]); c.thumbnail((tw, th)); W.paste(c, (x + t * tw, y))
    d.text((x + 2, y + th), f"id {v}  ({split}/{n.split('/')[-1]})", fill="black")
W.save(r"W:\RGB2Thermal\checkpoints\figures\fmb_label_ids.png")
print({v: best[v][1:] for v in sorted(best)})
