import sys
import numpy as np
from PIL import Image
sys.path.insert(0, r"W:\RGB2Thermal\audit\tools")
import eval_adapter as EA
D = r"W:\RGB2Thermal\data\FMB\night"
for st in ("00137", "00138"):
    g = EA.load_eval(Image.open(rf"{D}\thermal\{st}.png"))
    objs = EA.mask_objects(Image.open(rf"{D}\labels\{st}.png"), {"lamp": [4]})
    for o in objs:
        lc = o["core"]; p = g.copy(); p[lc] = 255.0
        thr = max(np.percentile(p, 98.5), p.mean() + 3 * p.std())
        print(st, "lamp px", int(lc.sum()), "GT p98.5", np.percentile(g, 98.5), "max", g.max(), "thr(pred)", thr,
              "n>=thr", int((p >= thr).sum()), "blobs", len(EA.hot_blobs(p)), EA.false_hot_on_lamp(p, g, [lc]))
