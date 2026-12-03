#!/usr/bin/env python
"""Common-track image metrics for ONE table: PSNR, SSIM, LPIPS(alex), FID, KID.

Rule: every model in a comparison table must be scored by THIS script on the SAME C1 GT set,
including a fresh ThermalGen run on C1. Absolute FID here is not comparable with Phase 0/1.x numbers
(different crop, evaluator, N). Night subsets are small -> FID is biased; read KID alongside it.

  pip install torchmetrics torch-fidelity lpips scikit-image
  python eval_common.py --gt C1/msrs/ir_all --pred runs/thera_msrs --manifest C1/msrs/manifest_c1.json \
      --tag TherA_NIGHTcache_MSRS --out results/common
"""
import argparse, json, csv
from pathlib import Path
import numpy as np
import torch
from PIL import Image
from skimage.metrics import peak_signal_noise_ratio, structural_similarity

EXTS = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")

def index_dir(d):
    return {p.stem: p for p in Path(d).iterdir() if p.suffix.lower() in EXTS}

def load_gray(p, size):
    return np.asarray(Image.open(p).convert("L").resize((size, size), Image.BICUBIC), dtype=np.uint8)

def to_rgb_u8(batch_gray):
    return torch.from_numpy(np.stack(batch_gray))[:, None].repeat(1, 3, 1, 1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True); ap.add_argument("--pred", required=True)
    ap.add_argument("--manifest", default=None); ap.add_argument("--tag", required=True)
    ap.add_argument("--out", default="results/common"); ap.add_argument("--size", type=int, default=256)
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    from torchmetrics.image.fid import FrechetInceptionDistance
    from torchmetrics.image.kid import KernelInceptionDistance
    import lpips
    lp = lpips.LPIPS(net="alex", verbose=False).to(a.device).eval()
    cond = {}
    if a.manifest:
        for it in json.loads(Path(a.manifest).read_text(encoding="utf-8"))["items"]:
            cond[Path(it["name"]).stem] = it["cond"]
    G, P = index_dir(a.gt), index_dir(a.pred)
    stems = sorted(set(G) & set(P))
    print(f"[{a.tag}] matched {len(stems)} (gt={len(G)}, pred={len(P)})")
    rows, gts, prs = [], {}, {}
    for s in stems:
        g, p = load_gray(G[s], a.size), load_gray(P[s], a.size)
        gts[s], prs[s] = g, p
        with torch.no_grad():
            tg = torch.from_numpy(g).float().div(127.5).sub(1)[None, None].repeat(1, 3, 1, 1).to(a.device)
            tp = torch.from_numpy(p).float().div(127.5).sub(1)[None, None].repeat(1, 3, 1, 1).to(a.device)
            l = float(lp(tp, tg))
        rows.append({"name": s, "cond": cond.get(s, "unknown"),
                     "psnr": peak_signal_noise_ratio(g, p, data_range=255),
                     "ssim": structural_similarity(g, p, data_range=255), "lpips": l})
    with open(out / f"{a.tag}_per_image.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

    def dist_metrics(names):
        fid = FrechetInceptionDistance(feature=2048).to(a.device)
        torch.manual_seed(0)   # KID draws random subsets -> fixed seed makes it repeatable
        kid = KernelInceptionDistance(subset_size=min(50, len(names)), subsets=50).to(a.device)
        for i in range(0, len(names), 32):
            ch = names[i:i + 32]
            r = to_rgb_u8([gts[s] for s in ch]).to(a.device); f_ = to_rgb_u8([prs[s] for s in ch]).to(a.device)
            fid.update(r, real=True); fid.update(f_, real=False); kid.update(r, real=True); kid.update(f_, real=False)
        torch.manual_seed(0)
        km, ks = kid.compute()
        return float(fid.compute()), float(km), float(ks)

    summary = {"tag": a.tag, "size": a.size, "evaluator": "eval_common.py (torchmetrics FID/KID, lpips-alex, skimage)"}
    groups = {"all": stems}
    for c in ("night", "day"):
        g = [s for s in stems if cond.get(s) == c]
        if len(g) >= 10: groups[c] = g
    for gname, names in groups.items():
        sel = [r for r in rows if r["name"] in set(names)]
        fid, kidm, kids = dist_metrics(names)
        summary[gname] = {"n": len(names), "psnr": float(np.mean([r["psnr"] for r in sel])),
                          "ssim": float(np.mean([r["ssim"] for r in sel])),
                          "lpips": float(np.mean([r["lpips"] for r in sel])),
                          "fid": fid, "kid_mean": kidm, "kid_std": kids}
        print(gname, summary[gname])
    (out / f"{a.tag}_summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")

if __name__ == "__main__":
    main()
