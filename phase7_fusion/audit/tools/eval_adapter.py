"""CP0+ D4: EVAL-v1 object adapter for new domains (new module; no existing script modified).

Same object rule as p6_objects_v2.py (copied verbatim, see objz) and the same hot-blob rule as diag_eval_v2.py (imported):
  * images: C1-like geometry = centre square crop of side min(W, H), then PIL BICUBIC -> 256x256 gray float64
    (for MSRS this equals the C1 crop box [80, 0, 560, 480] of 640x480)
  * mask objects (MSRS, FMB): connected components (scipy.ndimage.label) of the class mask (union of the class ids) after
    NEAREST resize of the cropped label, >= 15 px; ring = dilate(core, ellipse 15x15) minus core (p6_objects_v2.objz)
  * bbox objects (M3FD): core = bbox rectangle in 256 px coordinates (clipped to the crop), >= 15 px;
    ring = bbox enlarged by R = 7 px on each side (= reach of the 15x15 ellipse dilation) minus core
  * z = (mean(core) - mean(ring)) / (std(ring) + std(core) + 1e-6); ring < 5 px -> object skipped (as p6_objects_v2)
  * GT hot = z_GT > 0.25; pred hot = z_pred > 0.25; recall = TP / (TP + FN) over GT-hot objects of a class
  * false_hot_on_lamp: predicted hot blobs (diag_eval_v2.hot_blobs on the prediction) that are FALSE (hot_z on GT <= 0.25 or
    NaN, exactly diag_eval_v2.prec_cols) and overlap a lamp mask / lamp bbox core (>= 1 px)
"""
import sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, r"W:\RGB2Thermal\P4\thera_pid_kit")
from diag_eval_v2 import hot_blobs, hot_z  # noqa: E402  (evaluator rule, not re-implemented)

SIZE = 256; THR = 0.25; MIN_PX = 15; R_BOX = 7
K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
CLASSES = {  # D22 mapping (prompt CP0+ §5 D4)
    "FMB": {"person": [8], "vehicle": [9, 10, 11], "two_wheeler": [12, 13], "lamp": [4]},
    "M3FD": {"person": ["People"], "vehicle": ["Car", "Bus", "Truck"], "two_wheeler": ["Motorcycle"], "lamp": ["Lamp"]},
    "MSRS": {"person": [2], "vehicle": [1], "two_wheeler": [3], "lamp": []},   # p6_objects_v2 NAMES {1: car, 2: person, 3: bike}
}


def crop_box(w, h):
    s = min(w, h); x0 = (w - s) // 2; y0 = (h - s) // 2
    return (x0, y0, x0 + s, y0 + s)


def load_eval(src, box=None, size=SIZE):
    im = src if isinstance(src, Image.Image) else Image.open(src)
    im = im.convert("L")
    box = box or crop_box(*im.size)
    return np.asarray(im.crop(box).resize((size, size), Image.BICUBIC), dtype=np.float64)


def objz(p, m, ring=None):
    """verbatim p6_objects_v2.objz, plus an optional explicit ring (bbox adapter)"""
    if ring is None:
        ring = (cv2.dilate(m.astype(np.uint8), K) > 0) & ~m
    if ring.sum() < 5:
        return np.nan
    return (p[m].mean() - p[ring].mean()) / (p[ring].std() + p[m].std() + 1e-6)


def mask_objects(label, ids_by_class, box=None, size=SIZE):
    """label: PIL image or array at native resolution -> list of dict(cls, core, ring=None)"""
    lab = label if isinstance(label, Image.Image) else Image.fromarray(np.asarray(label))
    box = box or crop_box(*lab.size)
    a = np.asarray(lab.crop(box).resize((size, size), Image.NEAREST))
    if a.ndim == 3:
        a = a[..., 0]
    out = []
    for cls, ids in ids_by_class.items():
        if not ids:
            continue
        cc, n = ndi.label(np.isin(a, ids))
        for i in range(1, n + 1):
            m = cc == i
            if m.sum() >= MIN_PX:
                out.append({"cls": cls, "obj": f"{cls}{i}", "core": m, "ring": None, "area": int(m.sum())})
    return out


def rect(shape, x0, y0, x1, y1):
    m = np.zeros(shape, bool)
    x0, y0 = max(0, int(np.floor(x0))), max(0, int(np.floor(y0))); x1, y1 = min(shape[1], int(np.ceil(x1))), min(shape[0], int(np.ceil(y1)))
    if x1 > x0 and y1 > y0:
        m[y0:y1, x0:x1] = True
    return m


def bbox_objects(boxes, names_by_class, img_wh, box=None, size=SIZE):
    """boxes: list of (name, xmin, ymin, xmax, ymax) in native pixels -> list of dict(cls, core, ring)"""
    box = box or crop_box(*img_wh)
    s = size / (box[2] - box[0])
    inv = {n: c for c, ns in names_by_class.items() for n in ns}
    out = []
    for k, (name, x0, y0, x1, y1) in enumerate(boxes):
        cls = inv.get(name)
        if cls is None:
            continue
        X0, Y0, X1, Y1 = (x0 - box[0]) * s, (y0 - box[1]) * s, (x1 - box[0]) * s, (y1 - box[1]) * s
        core = rect((size, size), X0, Y0, X1, Y1)
        if core.sum() < MIN_PX:
            continue
        ring = rect((size, size), X0 - R_BOX, Y0 - R_BOX, X1 + R_BOX, Y1 + R_BOX) & ~core
        out.append({"cls": cls, "obj": f"{cls}{k}", "core": core, "ring": ring, "area": int(core.sum())})
    return out


def mask_to_bbox_objects(objs, size=SIZE):
    """MSRS check: bbox (tight rectangle of each mask component) with the bbox ring rule"""
    out = []
    for o in objs:
        ys, xs = np.nonzero(o["core"])
        core = rect((size, size), xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
        ring = rect((size, size), xs.min() - R_BOX, ys.min() - R_BOX, xs.max() + 1 + R_BOX, ys.max() + 1 + R_BOX) & ~core
        out.append({**o, "core": core, "ring": ring})
    return out


def object_rows(gt, preds, objs, stem=""):
    rows = []
    for o in objs:
        zg = objz(gt, o["core"], o["ring"])
        if not np.isfinite(zg):
            continue
        for k, p in preds.items():
            zp = objz(p, o["core"], o["ring"])
            if not np.isfinite(zp):
                continue
            rows.append({"stem": stem, "cls": o["cls"], "obj": o["obj"], "area": o["area"], "model": k, "z_gt": float(zg),
                         "z_pred": float(zp), "gt_hot": bool(zg > THR), "pred_hot": bool(zp > THR)})
    return rows


def recall(rows, cls, model):
    pos = [r for r in rows if r["cls"] == cls and r["model"] == model and r["gt_hot"]]
    return (sum(r["pred_hot"] for r in pos) / len(pos) if pos else float("nan")), len(pos)


def false_hot_on_lamp(pred, gt, lamp_cores):
    """-> dict(n_pred_blobs, n_false, n_false_on_lamp)"""
    if pred.std() < 1e-6:
        return {"n_pred_blobs": 0, "n_false": 0, "n_false_on_lamp": 0}
    blobs = hot_blobs(pred)
    zs = hot_z(gt, blobs)
    lamp = np.zeros(pred.shape, bool)
    for m in lamp_cores:
        lamp |= m
    n_false = n_on = 0
    for b, z in zip(blobs, zs):
        if not (z > 0.25):   # NaN counts as not real, as diag_eval_v2.prec_cols
            n_false += 1
            n_on += int((b & lamp).any())
    return {"n_pred_blobs": len(blobs), "n_false": n_false, "n_false_on_lamp": n_on}
