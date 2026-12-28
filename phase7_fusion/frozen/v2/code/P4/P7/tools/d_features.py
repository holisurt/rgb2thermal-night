"""CP1 D-a step 1 + D-b/D-c inputs (new file). Reads FMB / M3FD straight from the downloaded zips (read-only).
Per image: RGB centre-square crop (FMB [100,0,700,600], M3FD [128,0,896,768]) -> 256 px BICUBIC ->
  Y (BT.601) median / p10 / p90 / frac(Y>200), sky = mean Y of the top 20 % rows, sat_mean = mean HSV S (0-1);
  thermal same crop -> 256 px (load_gray rule: convert L, BICUBIC, uint8) -> thermal_mean / thermal_std;
  thermal thumbnail 64x64 (full frame, BILINEAR, zero-mean unit-norm; CP0 D4 rule, here on THERMAL as the CP1 prompt says);
  thermal vector 32x24 (full frame; M3FD also centre crops 0.9 and 0.8 of the frame), zero-mean unit-norm.
Outputs: data/<set>_v2/features.csv, P4/P7/data_work/features_<set>.npz"""
import csv, io, sys, zipfile, time
from pathlib import Path
import numpy as np
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT, state_update, now

DL = Path(r"G:\RGB2Thermal_dl")
BOX = {"FMB": (100, 0, 700, 600), "M3FD": (128, 0, 896, 768)}
WORK = ROOT / "P4" / "P7" / "data_work"; WORK.mkdir(parents=True, exist_ok=True)


def records(ds):
    if ds == "FMB":
        for split in ("train", "test"):
            zf = zipfile.ZipFile(DL / "FMB" / f"{split}.zip")
            for n in sorted(zf.namelist()):
                if n.startswith(f"{split}/Visible/") and n.endswith(".png"):
                    st = Path(n).stem
                    yield zf, split, st, n, f"{split}/Infrared/{st}.png", f"{split}/Label/{st}.png"
    else:
        zf = zipfile.ZipFile(DL / "M3FD" / "M3FD_Detection.zip")
        for n in sorted(zf.namelist()):
            if n.startswith("Vis/") and n.endswith(".png"):
                st = Path(n).stem
                yield zf, "all", st, n, f"Ir/{st}.png", f"Annotation/{st}.xml"


def unit(a):
    a = a.astype(np.float64).ravel(); a = a - a.mean(); return a / (np.linalg.norm(a) + 1e-9)


def vec(im, c):
    w, h = im.size
    cw, ch = round(w * c), round(h * c); x0, y0 = (w - cw) // 2, (h - ch) // 2
    return unit(np.asarray(im.crop((x0, y0, x0 + cw, y0 + ch)).resize((32, 24), Image.BILINEAR)))


def main(ds):
    rows, th64, v32 = [], [], []
    scales = (1.0, 0.9, 0.8) if ds == "M3FD" else (1.0,)
    t0 = time.time()
    for k, (zf, split, st, rm, tm, lm) in enumerate(records(ds)):
        with Image.open(io.BytesIO(zf.read(rm))) as im:
            rgb = im.convert("RGB")
        W, H = rgb.size
        c = rgb.crop(BOX[ds]).resize((256, 256), Image.BICUBIC)
        a = np.asarray(c, dtype=np.float64)
        y = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
        s = np.asarray(c.convert("HSV"), dtype=np.float64)[..., 1] / 255.0
        with Image.open(io.BytesIO(zf.read(tm))) as im:
            ir = im.convert("L")
        g = np.asarray(ir.crop(BOX[ds]).resize((256, 256), Image.BICUBIC), dtype=np.uint8).astype(np.float64)
        rows.append({"set": ds, "split": split, "stem": st, "id": f"{split}/{st}" if ds == "FMB" else st, "w": W, "h": H,
                     "Y_med": float(np.median(y)), "Y_p10": float(np.percentile(y, 10)), "Y_p90": float(np.percentile(y, 90)),
                     "frac_Y200": float((y > 200).mean()), "sky": float(y[: int(round(0.2 * 256))].mean()), "sat_mean": float(s.mean()),
                     "thermal_mean": float(g.mean()), "thermal_std": float(g.std()), "rgb_member": rm, "thermal_member": tm, "label_member": lm})
        th64.append(unit(np.asarray(ir.resize((64, 64), Image.BILINEAR))))
        v32.append(np.stack([vec(ir, c) for c in scales]))
        if k % 500 == 0:
            print(now(), ds, k, f"{time.time() - t0:.0f}s", flush=True)
    out = ROOT / "data" / f"{ds}_v2"; out.mkdir(parents=True, exist_ok=True)
    with open(out / "features.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    np.savez_compressed(WORK / f"features_{ds}.npz", ids=np.array([r["id"] for r in rows]), th64=np.array(th64, np.float32),
                        v32=np.array(v32, np.float32), scales=np.array(scales))
    print(now(), ds, "done", len(rows), f"{time.time() - t0:.0f}s", flush=True)
    state_update(phase="D", step=f"D-a1 features {ds}", done=f"D-a1-features-{ds}", outputs={f"features_{ds}": f"data/{ds}_v2/features.csv"})


if __name__ == "__main__":
    for ds in sys.argv[1:]:
        main(ds)
