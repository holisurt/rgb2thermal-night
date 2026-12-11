#!/usr/bin/env python
"""Check that a prepared image folder holds exactly the stems of one split in handover/prompt_tuning/splits/,
and (optionally) that every image is a 480 x 480 C1 crop.
  python handover/prompt_tuning/scripts/check_data.py --split night152 --dir DATA/C1/msrs/rgb_night152 [--size 480]
  python handover/prompt_tuning/scripts/check_data.py --split val30_night --dir DATA/C1/val30_night/rgb_all --size 480
--subset: the folder may hold MORE images than the split (e.g. C1/msrs/ir_all = all 361 test images).
Exit code 0 = OK, 1 = mismatch."""
import argparse, sys
from pathlib import Path
from PIL import Image

SPLITS = Path(__file__).resolve().parents[1] / "splits"
EXTS = {".png", ".jpg", ".jpeg"}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--split", required=True, help="name of splits/<name>.txt")
    ap.add_argument("--dir", required=True); ap.add_argument("--size", type=int, default=0)
    ap.add_argument("--subset", action="store_true", help="split must be a subset of the folder (not equal)")
    a = ap.parse_args()
    want = {l.strip() for l in (SPLITS / f"{a.split}.txt").read_text(encoding="utf-8").splitlines() if l.strip()}
    files = {p.stem: p for p in Path(a.dir).iterdir() if p.suffix.lower() in EXTS}
    missing = sorted(want - set(files)); extra = sorted(set(files) - want)
    ok = not missing and (a.subset or not extra)
    print(f"{a.split}: want {len(want)}, folder {len(files)}, missing {len(missing)}, extra {len(extra)}"
          + (f"  e.g. missing {missing[:3]}" if missing else "") + (f"  e.g. extra {extra[:3]}" if extra and not a.subset else ""))
    if a.size:
        bad = [s for s in sorted(want & set(files)) if Image.open(files[s]).size != (a.size, a.size)]
        print(f"size {a.size}x{a.size}: {len(bad)} image(s) differ" + (f", e.g. {bad[:3]}" if bad else ""))
        ok &= not bad
    print("OK" if ok else "MISMATCH"); sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
