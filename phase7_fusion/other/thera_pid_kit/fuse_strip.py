#!/usr/bin/env python
"""Side-by-side strips for fusion checks: one row per stem, one labelled column per NAME=DIR (gray, resized to --tile).

  python fuse_strip.py --col TG=runs/tg --col TherA=runs/thera --col F0=P5/fusion/F0 ... --names-dir rgb5 --out strip.png
"""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw

EXTS = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")

def index_dir(d):
    return {p.stem: p for p in Path(d).iterdir() if p.suffix.lower() in EXTS}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--col", action="append", required=True, help="NAME=DIR (repeatable, left to right)")
    ap.add_argument("--names-dir", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--tile", type=int, default=240)
    a = ap.parse_args()
    cols = [c.split("=", 1) for c in a.col]
    idx = [(n, index_dir(d)) for n, d in cols]
    stems = sorted(index_dir(a.names_dir))
    t, hdr = a.tile, 18
    W = Image.new("L", (t * len(cols), hdr + t * len(stems)), 255)
    dr = ImageDraw.Draw(W)
    for j, (n, _) in enumerate(cols):
        dr.text((j * t + 4, 3), n, fill=0)
    for i, s in enumerate(stems):
        for j, (n, P) in enumerate(idx):
            if s in P:
                W.paste(Image.open(P[s]).convert("L").resize((t, t), Image.BICUBIC), (j * t, hdr + i * t))
        dr.text((4, hdr + i * t + 4), s, fill=255)
    W.save(a.out)
    print(f"[strip] {len(stems)} rows x {len(cols)} cols -> {a.out}")

if __name__ == "__main__":
    main()
