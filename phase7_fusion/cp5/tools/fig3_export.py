"""Fig. 3 export (new file; every evaluator module is imported, NOT modified). CPU only, existing seed-42 images, nothing generated.
Pass 1 re-measures all 9 scenes (E.metrics) and writes fig3/check.csv; any missing file or mismatch -> exit 1 BEFORE any image is written.
Pass 2 writes fig3/<dom>_<name>/{rgb,real,thermalgen,thera,tabfuse}.png + persons.json, fig3/contact.png, fig3_export.zip.
TAB-Fuse here = R2-sym = F.to_u8(C2.r2_sym(tg, b)), NOT R2.
persons.json: bbox = [x0, y0, x1, y1] on the 256 grid, x1 / y1 exclusive (tight box of the object core); 'contrast' = EA.objz
(the evaluator's object z, same quantity as the > 0.25 rule); 'gray_diff' = mean(core) - mean(ring) in gray levels."""
import os
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
os.environ.setdefault("OMP_NUM_THREADS", "1")
import csv, json, sys, zipfile
from pathlib import Path
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
import cp5_eval   # noqa: F401,E402  (first: kaistN patch)
import cp1_eval as E   # noqa: E402
import cp2_eval as C2   # noqa: E402
import fusion_rules as F   # noqa: E402
import eval_adapter as EA   # noqa: E402
from struct_eval import load_gray   # noqa: E402
import cv2   # noqa: E402
import numpy as np   # noqa: E402
from PIL import Image, ImageDraw   # noqa: E402

P9 = Path(r"W:\RGB2Thermal\P4\P9"); OUT = P9 / "fig3"; ZIP = P9 / "fig3_export.zip"
SEED = 42; TOL_R, TOL_D = 0.001, 0.002
METHODS = ("thermalgen", "thera", "tabfuse")
SCENES = [  # dom, name, r (TG, TherA, fusion), DISTS (TG, TherA, fusion)
    ("msrs", "01258N", (0.5882, 0.5061, 0.6392), (0.1956, 0.2177, 0.2031)),
    ("msrs", "00802N", (0.6489, 0.5787, 0.6953), (0.1840, 0.2097, 0.1816)),
    ("msrs", "00902N", (0.6873, 0.5996, 0.7405), (0.1868, 0.2570, 0.2108)),
    ("m3fdN", "00515", (0.9679, 0.8544, 0.9472), (0.1128, 0.1746, 0.1740)),
    ("m3fdN", "00639", (0.9637, 0.8543, 0.9452), (0.1358, 0.1713, 0.1417)),
    ("m3fdN", "03887", (0.9748, 0.8501, 0.9500), (0.0770, 0.1542, 0.1222)),
    ("kaistN", "set11_V000_I00259", (0.2901, 0.7760, 0.6454), (0.2774, 0.1829, 0.2018)),
    ("kaistN", "set11_V000_I00319", (0.2637, 0.7285, 0.6261), (0.2795, 0.1743, 0.1828)),
    ("kaistN", "set11_V001_I01119", (0.4280, 0.8469, 0.7353), (0.2866, 0.1732, 0.1907)),
]


def rgb_path(dom, s):   # same files as Domain.item
    return (E.MS / "rgb_all" if dom == "msrs" else E.DDIR[dom] / "rgb_tg") / f"{s}.png"


def persons(it, imgs):
    out = []
    for o in it["objs"]:
        if o["cls"] != "person" or not EA.objz(it["ge"], o["core"], o["ring"]) > EA.THR:
            continue
        core = o["core"]
        ring = o["ring"] if o["ring"] is not None else (cv2.dilate(core.astype(np.uint8), EA.K) > 0) & ~core   # objz default ring
        ys, xs = np.nonzero(core)
        out.append({"obj": o["obj"], "bbox": [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1], "area": o["area"],
                    "contrast": {k: float(EA.objz(p.astype(np.float64), core, o["ring"])) for k, p in imgs.items()},
                    "gray_diff": {k: float(p[core].mean() - p[ring].mean()) for k, p in imgs.items()}})
    return out


def measure():
    doms = {}; data, rows, missing = [], [], []
    for dom, s, er, ed in SCENES:
        for f in (E.tg_dir(dom, SEED) / f"{s}.png", E.b_dir(dom, SEED) / f"{s}.png", rgb_path(dom, s)):
            if not f.exists():
                missing.append(str(f))
    if missing:
        sys.exit("STOP, missing files:\n" + "\n".join(missing))
    for dom, s, er, ed in SCENES:
        D = doms.setdefault(dom, E.Domain(dom)); it = D.item(s)
        tg = load_gray(E.tg_dir(dom, SEED) / f"{s}.png", 256); b = load_gray(E.b_dir(dom, SEED) / f"{s}.png", 256)
        imgs = {"real": it["g"], "thermalgen": tg, "thera": b, "tabfuse": F.to_u8(C2.r2_sym(tg, b))}
        assert all(p.shape == (256, 256) and p.dtype == np.uint8 for p in imgs.values())
        rgb = Image.open(rgb_path(dom, s)).convert("RGB")
        assert np.array_equal(np.asarray(rgb.resize((256, 256), Image.BICUBIC)), it["rgb256"])
        row = {"dom": dom, "name": s}; ok = True
        for i, m in enumerate(METHODS):
            r = E.metrics(imgs[m], it, True)
            for k, got, exp, tol in (("r", r["pearson"], er[i], TOL_R), ("dists", r["dists"], ed[i], TOL_D)):
                err = abs(got - exp); ok &= bool(err <= tol)
                row.update({f"{k}_{m}": f"{got:.6f}", f"{k}_{m}_expected": f"{exp:.4f}", f"{k}_{m}_err": f"{err:.6f}"})
        row["status"] = "PASS" if ok else "FAIL"
        rows.append(row); data.append((dom, s, imgs, rgb, persons(it, imgs)))
        print(dom, s, row["status"], "rgb", rgb.size, "persons", len(data[-1][4]),
              *(f"{k}={row[f'{k}_{m}']}(err {row[f'{k}_{m}_err']})" for k in ("r", "dists") for m in METHODS), flush=True)
    return data, rows


def contact(data):
    c, gap, left, top = 256, 6, 150, 24
    cols = ("RGB", "Real thermal", "ThermalGen", "TherA", "TAB-Fuse")
    im = Image.new("RGB", (left + 5 * (c + gap), top + len(data) * (c + gap)), "white"); dr = ImageDraw.Draw(im)
    for j, t in enumerate(cols):
        dr.text((left + j * (c + gap) + 4, 6), t, fill="black")
    for i, (dom, s, imgs, rgb, _) in enumerate(data):
        y = top + i * (c + gap); dr.text((4, y + 110), f"{dom}\n{s}", fill="black")
        im.paste(rgb.resize((c, c), Image.BICUBIC), (left, y))
        lo, hi = np.percentile(imgs["real"], (1, 99))
        for j, k in enumerate(("real",) + METHODS, 1):
            v = np.clip((imgs[k].astype(np.float64) - lo) / max(hi - lo, 1e-6), 0, 1) * 255
            im.paste(Image.fromarray(np.rint(v).astype(np.uint8)).convert("RGB"), (left + j * (c + gap), y))
    im.save(OUT / "contact.png")


def main():
    data, rows = measure()
    OUT.mkdir(exist_ok=True)
    with open(OUT / "check.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    if any(r["status"] != "PASS" for r in rows):
        sys.exit("STOP: mismatch, see check.csv; no image exported")
    files = [OUT / "check.csv", OUT / "contact.png"]
    for dom, s, imgs, rgb, ps in data:
        d = OUT / f"{dom}_{s}"; d.mkdir(exist_ok=True)
        rgb.save(d / "rgb.png")
        for k, p in imgs.items():
            Image.fromarray(p).save(d / f"{k}.png")
            back = Image.open(d / f"{k}.png")
            assert back.mode == "L" and np.array_equal(np.asarray(back), p)
        (d / "persons.json").write_text(json.dumps({"dom": dom, "name": s, "seed": SEED, "grid": 256,
            "bbox_format": "[x0, y0, x1, y1], x1/y1 exclusive", "contrast": "EA.objz: (mean core - mean ring)/(std ring + std core)",
            "gray_diff": "mean core - mean ring, gray levels", "persons": ps}, indent=1), encoding="utf-8")
        files += [d / f for f in ("rgb.png", "real.png", "thermalgen.png", "thera.png", "tabfuse.png", "persons.json")]
    contact(data)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.relative_to(P9))
    with zipfile.ZipFile(ZIP) as z:
        assert z.testzip() is None and len(z.namelist()) == len(files)
    print("ALL PASS;", len(files), "files;", ZIP, ZIP.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
