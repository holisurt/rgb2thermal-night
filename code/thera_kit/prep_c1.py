#!/usr/bin/env python
"""Protocol C1 (common track): center-square crop RGB + GT IR, keep native crop resolution.

Every model (ThermalGen, TherA, PID) receives the SAME square crops, so PID's internal
center-crop becomes a no-op and all outputs cover the same field of view.
Evaluation later resizes everything to 256x256 with one shared function.

Usage (MSRS test):
  python prep_c1.py --dataset msrs --rgb-dir <MSRS>/test/vi --ir-dir <MSRS>/test/ir --out C1/msrs
Usage (FLIR, reuse ThermalGen's 361-name list so the subset is identical to Phase 1.2/1.3):
  python prep_c1.py --dataset flir --rgb-dir <FLIR>/rgb --ir-dir <FLIR>/thermal --names-file flir361.txt --out C1/flir
"""
import argparse, hashlib, json, re, shutil
from pathlib import Path
from PIL import Image

EXTS = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]

def center_square(img):
    w, h = img.size
    s = min(w, h)
    l, t = (w - s) // 2, (h - s) // 2
    return img.crop((l, t, l + s, t + s)), (l, t, l + s, t + s)

def find_by_stem(d, stem):
    for e in EXTS:
        for c in (d / f"{stem}{e}", d / f"{stem}{e.upper()}"):
            if c.exists():
                return c
    return None

def condition(stem, dataset):
    if dataset == "msrs":
        m = re.search(r"([DN])$", stem)
        if m:
            return "night" if m.group(1) == "N" else "day"
    return "unknown"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", choices=["msrs", "flir", "other"], required=True)
    ap.add_argument("--rgb-dir", required=True)
    ap.add_argument("--ir-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--names-file", default=None, help="txt (one stem/filename per line) or json list")
    a = ap.parse_args()

    rgb_dir, ir_dir, out = Path(a.rgb_dir), Path(a.ir_dir), Path(a.out)
    if a.names_file:
        txt = Path(a.names_file).read_text(encoding="utf-8").strip()
        names = json.loads(txt) if txt.startswith("[") else [l.strip() for l in txt.splitlines() if l.strip()]
        stems = [Path(n).stem for n in names]
    else:
        stems = sorted({p.stem for p in rgb_dir.iterdir() if p.suffix.lower() in EXTS})

    for sub in ["rgb_all", "ir_all", "rgb_night", "rgb_day"]:
        (out / sub).mkdir(parents=True, exist_ok=True)

    rows, missing = [], []
    for s in stems:
        rp, ip = find_by_stem(rgb_dir, s), find_by_stem(ir_dir, s)
        if rp is None or ip is None:
            missing.append(s); continue
        rgb = Image.open(rp).convert("RGB"); ir = Image.open(ip).convert("L")
        if rgb.size != ir.size:
            print(f"[WARN] size mismatch {s}: rgb {rgb.size} ir {ir.size} -> IR resized to RGB size before crop")
            ir = ir.resize(rgb.size, Image.BICUBIC)
        rgb_c, box = center_square(rgb); ir_c, _ = center_square(ir)
        rgb_c.save(out / "rgb_all" / f"{s}.png"); ir_c.save(out / "ir_all" / f"{s}.png")
        cond = condition(s, a.dataset)
        if cond in ("night", "day"):
            shutil.copy2(out / "rgb_all" / f"{s}.png", out / f"rgb_{cond}" / f"{s}.png")
        rows.append({"name": f"{s}.png", "cond": cond, "orig_size": list(rgb.size), "crop_box": list(box),
                     "src_rgb_sha16": sha(rp), "src_ir_sha16": sha(ip)})

    n_night = sum(r["cond"] == "night" for r in rows); n_day = sum(r["cond"] == "day" for r in rows)
    man = {"protocol": "C1_center_square_native_res", "dataset": a.dataset, "n": len(rows),
           "n_night": n_night, "n_day": n_day, "missing": missing, "items": rows}
    (out / "manifest_c1.json").write_text(json.dumps(man, indent=1), encoding="utf-8")
    # 30-image uniform-index subset of NIGHT for seed-stability runs (NOT stratified sampling)
    night = [r["name"] for r in rows if r["cond"] == "night"] or [r["name"] for r in rows]
    k = min(30, len(night)); idx = [round(i * (len(night) - 1) / max(k - 1, 1)) for i in range(k)]
    sub = out / "rgb_night30"; sub.mkdir(exist_ok=True)
    for i in idx:
        shutil.copy2(out / "rgb_all" / night[i], sub / night[i])
    print(f"done: n={len(rows)} night={n_night} day={n_day} missing={len(missing)} -> {out}")
    if a.dataset == "msrs" and n_night + n_day == 0:
        print("[WARN] no D/N suffix found in MSRS names: check naming before claiming a night split")

if __name__ == "__main__":
    main()
