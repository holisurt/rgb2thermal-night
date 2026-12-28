#!/usr/bin/env python
"""Per-channel latent mean zbar of a set of TRAIN thermal GT images for dark init (thera_infer_lora.py --init-mean).
Same encode path as core_overfit.py --latent-mean (TherA VAE via thera_train_core.load_thera, fp16, latent_dist.mode() * sf,
gray -> 3 channels, [-1,1], mean over H,W per image, then mean over images).
  --ir-dir DIR        thermal images (C1 ir_all, 480 px) ... or
  --list TXT --img-dir DIR --suffix S --center-square
                      FLIR align: names from align_train.txt, file <name><suffix>, C1 protocol center-square crop
  --n K               K images at uniform indices round(linspace(0, N-1, K)) of the sorted list (0 = all)
  python latent_mean.py --ir-dir P5/C1/train_night/ir_all --n 10 --out P5/darkinit/zbar_train_night_n10.pt
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
import torch
from PIL import Image

import thera_train_core as core

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ir-dir", default=None); ap.add_argument("--list", default=None); ap.add_argument("--img-dir", default=None)
    ap.add_argument("--suffix", default=""); ap.add_argument("--center-square", action="store_true")
    ap.add_argument("--n", type=int, default=0); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.ir_dir:
        files = sorted(p for p in Path(a.ir_dir).iterdir() if p.suffix.lower() in core.EXTS)
    else:
        names = [l.strip() for l in open(a.list, encoding="utf-8") if l.strip()]
        files = sorted(Path(a.img_dir) / f"{n}{a.suffix}" for n in names)
        miss = [f for f in files if not f.exists()]
        if miss:
            raise SystemExit(f"{len(miss)} missing, e.g. {miss[0]}")
    N = len(files)
    idx = sorted(set(np.round(np.linspace(0, N - 1, a.n)).astype(int).tolist())) if a.n else list(range(N))
    files = [files[i] for i in idx]
    M = core.load_thera("cuda"); dev = M["device"]
    acc = torch.zeros(4, dtype=torch.float64)
    for f in files:
        im = Image.open(f).convert("L")
        if a.center_square:
            w, h = im.size; s = min(w, h); x, y = (w - s) // 2, (h - s) // 2
            im = im.crop((x, y, x + s, y + s))
        t = core.C1Pairs._t(np.asarray(im.convert("RGB")))
        with torch.no_grad():
            z = M["vae"].encode(t.to(dev, torch.float16)).latent_dist.mode() * M["sf"]
        acc += z.float().mean((0, 2, 3)).double().cpu()
    zbar = (acc / len(files)).float()
    src = a.ir_dir or f"{a.list} -> {a.img_dir}/*{a.suffix}" + (" (center square)" if a.center_square else "")
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    torch.save({"channel_mean": zbar, "n": len(files), "n_pool": N, "source": f"{src}, VAE mode * sf",
                "names": [f.name for f in files] if len(files) <= 50 else None}, out)
    info = {"out": str(out), "channel_mean": zbar.tolist(), "n": len(files), "n_pool": N, "source": src,
            "names": [f.name for f in files] if len(files) <= 50 else None}
    out.with_suffix(".json").write_text(json.dumps(info, indent=1), encoding="utf-8")
    print(json.dumps(info))

if __name__ == "__main__":
    main()
