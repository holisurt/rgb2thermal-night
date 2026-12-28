"""CP3 evaluator (new file; cp1_eval.py / cp2_eval.py / fusion_rules.py imported, NOT modified). Same EVAL-v1 metrics and
object rows as CP1/CP2; fused images in memory only. Outputs: P4/P7/eval_cp3/<tag>/<sub>/{per_image.csv, per_object.csv},
tag = domain, 'fmb7' (FMB with TG style 7), 'kaistN'.
KAIST-N (D28): Domain patched at runtime for dom 'kaistN' (data/KAIST_v2: gt256, rgb_tg, labels/<stem>.json; person = boxes
with ignore 0; bbox objects with the bbox ring rule of eval_adapter; crop [64,0,576,512] of 640x512).
  full   DOM SEED [--tg7] [--part i/n]          = cp2_eval full (all D24 rules + R2-sym; TG-only row if B missing)  -> s<seed>[_p<i>]
  ens    DOM [--tg7] [--part i/n]               = cp2_eval ens (E5 / E7 with the seeds available now)            -> ens[_p<i>]
  e8grid DOM SEED [--tg7] [--part i/n]          E8 for every kappa of the D29 grid, light metrics (no DISTS/LPIPS) -> e8grid_s<seed>[_p<i>]
  e8     DOM SEED --kappa K [--tg7] [--part i/n] E8 with a fixed kappa, all metrics (config 'E8_k<K>')          -> e8k<K>_s<seed>[_p<i>]
kappa* (D29) = inf: E8(kappa*) is bit-identical to R2 (unit test), so its rows are the R2 rows (alias in cp3_stats); the
exploratory E8_k3 (kappa = 3, the least-violating grid value) is evaluated with 'e8 ... --kappa 3'."""
import argparse, json, os, sys, time
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT, now
EVAL3 = Path(os.environ.get("CP3_EVAL_ROOT", str(ROOT / "P4" / "P7" / "eval_cp3")))
os.environ["CP2_EVAL_ROOT"] = str(EVAL3)          # cp2_eval writes under eval_cp3 in this process
import cp1_eval as E
from PIL import Image
import eval_adapter as EA
import fusion_rules as F
from struct_eval import load_gray
from diag_eval_v2 import hot_blobs
import e8_cp3 as E8

KDIR = ROOT / "data" / "KAIST_v2"
E.DDIR["kaistN"] = KDIR
E.BOX["kaistN"] = (64, 0, 576, 512)
_orig_item = E.Domain.item


def _item(self, s):
    if self.dom != "kaistN":
        return _orig_item(self, s)
    if s in self._c:
        return self._c[s]
    from k_kaist_cp3 import objects
    g = np.asarray(Image.open(KDIR / "gt256" / f"{s}.png").convert("L")); ge = g.astype(np.float64)
    rgbp = KDIR / "rgb_tg" / f"{s}.png"
    objs = objects(json.loads((KDIR / "labels" / f"{s}.json").read_text(encoding="utf-8")))
    rgb_c = Image.open(rgbp).convert("RGB")
    rgb256 = np.asarray(rgb_c.resize((256, 256), Image.BICUBIC))
    L = F.lamp_mask(rgb256)
    it = {"g": g, "ge": ge, "rgb256": rgb256, "rgb_gray": load_gray(rgbp, 256), "L": L, "blobs": hot_blobs(g.astype(np.float64)),
          "objs": [o for o in objs if o["cls"] != "lamp"], "Ymean": float(np.asarray(rgb_c.convert("L"), np.float64).mean())}
    from scipy.ndimage import distance_transform_edt
    it["dL"] = distance_transform_edt(~L) if L.any() else None
    self._c = {s: it}
    return it


E.Domain.item = _item
import cp2_eval as C2   # noqa: E402  (after the patch; EVAL2 = EVAL3)
assert C2.EVAL2 == EVAL3


def run_e8(cmd, dom, seed, tg7, part=None, kappa=None):
    tag = "fmb7" if tg7 else dom
    D = E.Domain(dom)
    cfg_e8 = f"E8_k{kappa:g}" if kappa is not None else None   # kappa* = inf -> E8 == R2 (aliased in stats, not recomputed)
    sub = ("e8grid_" if cmd == "e8grid" else f"e8k{kappa:g}_") + f"s{seed}"
    if part:
        i, n_ = (int(x) for x in part.split("/")); D.names = D.names[i::n_]; sub += f"_p{i}"
    W = E.Writer(EVAL3 / tag / sub)
    tgd, bd = C2.tg_dir(dom, seed, tg7), E.b_dir(dom, seed)
    t0 = time.time(); n = 0
    for s in D.names:
        if not ((tgd / f"{s}.png").exists() and (bd / f"{s}.png").exists()):
            continue
        tg = load_gray(tgd / f"{s}.png", 256).astype(np.float64); b = load_gray(bd / f"{s}.png", 256).astype(np.float64)
        bp = F.tone_match(b, tg); pre = E8.singles(tg, bp)
        if cmd == "e8grid":
            imgs = {f"E8_k{k:g}": F.to_u8(E8.e8(tg, bp, k, pre)[0]) for k in E8.GRID}
            E.eval_set(D, W, seed, s, imgs, set())
        else:
            imgs = {cfg_e8: F.to_u8(E8.e8(tg, bp, kappa, pre)[0])}
            E.eval_set(D, W, seed, s, imgs, set(imgs))
        n += 1
    print(now(), cmd, tag, seed, part or "", "kappa", kappa, "images", n, f"{time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("dom"); ap.add_argument("seed", nargs="?", type=int)
    ap.add_argument("--tg7", action="store_true"); ap.add_argument("--part", default=None); ap.add_argument("--kappa", type=float, default=None)
    a = ap.parse_args()
    if a.cmd == "full":
        C2.run("full", a.dom, a.seed, a.tg7, a.part)
    elif a.cmd == "ens":
        C2.run_ens(a.dom, a.tg7, a.part)
    elif a.cmd == "e8grid":
        run_e8("e8grid", a.dom, a.seed, a.tg7, a.part)
    elif a.cmd == "e8":
        assert a.kappa is not None
        run_e8("e8", a.dom, a.seed, a.tg7, a.part, a.kappa)
