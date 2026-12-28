"""CP5 evaluator (new file; cp1_eval / cp2_eval / cp3_eval / cp3_mech imported, NOT modified). Same EVAL-v1 metrics, same D24 rules,
R2-sym, E8_k3, mechanism C3 as CP3; outputs under P4/P9/eval/<tag>/<sub>/ (v3). Fused images in memory only.
Domains added at runtime:
  llvipN   : data/LLVIP_v2 (D33): gt256, rgb_tg (crop [128,0,1152,1024] of 1280x1024), labels/<stem>.xml (VOC; 'person' boxes ->
             EA.bbox_objects with the bbox ring rule, like KAIST-N); TG = thermalgen_L2e20_llvipN_s<k> (style 5),
             B = thera_vlm4b_night_darkinit_llvipN_s<k>
  llvipN10 : same images, TG = thermalgen_L2e20_llvipN_tg10_s<k> (style 10, sensitivity), same B
Commands (as cp3_eval):
  full DOM SEED [--tg7] [--part i/n]          every D24 rule + R2-sym (TG-only row if B missing)       -> s<seed>[_p<i>]
  e8   DOM SEED --kappa 3 [--tg7] [--part i/n] E8_k3, all metrics                                     -> e8k3_s<seed>[_p<i>]
  ens  DOM [--tg7] [--part i/n]                E5 / E7 ensembles with the seeds available now (cp2_eval) -> ens[_p<i>]
  pair DOM I J [--tg7] [--part i/n]            D32 disjoint pair (I, J): TG-ens-2 = mean(TG_I, TG_J), Bp-ens-2 = mean(B'_I, B'_J),
                                               B' = tone_match(B_k, TG_k); seed label 'p<I>_<J>'      -> pair_<I>_<J>[_p<i>]
  mech TAG SEED                                C3 mechanism units (cp3_mech.run)   -> P4/P9/stats/mech/<tag>/units_s<seed>.csv
  mechsum TAG                                  cp3_mech.summarize                  -> P4/P9/stats/mech/<tag>/*.csv"""
import argparse, csv, json, os, sys, time
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
P9EVAL = Path(os.environ.get("CP5_EVAL_ROOT", r"W:\RGB2Thermal\P4\P9\eval"))   # override only for self-tests
os.environ["CP3_EVAL_ROOT"] = str(P9EVAL)
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
import cp3_eval as C3   # noqa: E402  (kaistN patch; EVAL3 = P9/eval; cp2_eval EVAL2 = P9/eval)
import cp1_eval as E    # noqa: E402
import fusion_rules as F   # noqa: E402
from PIL import Image   # noqa: E402
from struct_eval import load_gray   # noqa: E402
from diag_eval_v2 import hot_blobs  # noqa: E402
from cp1_common import ROOT, now    # noqa: E402
assert C3.EVAL3 == P9EVAL and C3.C2.EVAL2 == P9EVAL

LDIR = ROOT / "data" / "LLVIP_v2"
LBOX = (128, 0, 1152, 1024)
for d in ("llvipN", "llvipN10"):
    E.DDIR[d] = LDIR; E.BOX[d] = LBOX
_tg0, _b0, _item0 = E.tg_dir, E.b_dir, E.Domain.item


def tg_dir(dom, k):
    if dom == "llvipN10":
        return ROOT / "P4" / "runs" / f"thermalgen_L2e20_llvipN_tg10_s{k}"
    return _tg0(dom, k)


def b_dir(dom, k):
    return _b0("llvipN" if dom == "llvipN10" else dom, k)


def llvip_objects(xml_bytes):
    sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
    import llvip_build as LB
    return LB.objects(xml_bytes)


def item(self, s):
    if self.dom not in ("llvipN", "llvipN10"):
        return _item0(self, s)
    if s in self._c:
        return self._c[s]
    g = np.asarray(Image.open(LDIR / "gt256" / f"{s}.png").convert("L")); ge = g.astype(np.float64)
    rgbp = LDIR / "rgb_tg" / f"{s}.png"
    objs = llvip_objects((LDIR / "labels" / f"{s}.xml").read_bytes())
    rgb_c = Image.open(rgbp).convert("RGB")
    rgb256 = np.asarray(rgb_c.resize((256, 256), Image.BICUBIC))
    L = F.lamp_mask(rgb256)
    it = {"g": g, "ge": ge, "rgb256": rgb256, "rgb_gray": load_gray(rgbp, 256), "L": L, "blobs": hot_blobs(g.astype(np.float64)),
          "objs": [o for o in objs if o["cls"] != "lamp"], "Ymean": float(np.asarray(rgb_c.convert("L"), np.float64).mean())}
    from scipy.ndimage import distance_transform_edt
    it["dL"] = distance_transform_edt(~L) if L.any() else None
    self._c = {s: it}
    return it


E.tg_dir, E.b_dir, E.Domain.item = tg_dir, b_dir, item


def run_pair(dom, i, j, tg7, part=None):
    tag = "fmb7" if tg7 else dom
    D = E.Domain(dom); sub = f"pair_{i}_{j}"
    names = list(D.names)
    if part:
        a, n_ = (int(x) for x in part.split("/")); names = names[a::n_]; sub += f"_p{a}"
    W = E.Writer(P9EVAL / tag / sub)
    td = {k: C3.C2.tg_dir(dom, k, tg7) for k in (i, j)}; bd = {k: E.b_dir(dom, k) for k in (i, j)}
    for k in (i, j):
        assert all((td[k] / f"{s}.png").exists() and (bd[k] / f"{s}.png").exists() for s in D.names), f"seed {k} incomplete"
    t0 = time.time(); n = 0
    for s in names:
        tgs = {k: load_gray(td[k] / f"{s}.png", 256).astype(np.float64) for k in (i, j)}
        bps = {k: F.tone_match(load_gray(bd[k] / f"{s}.png", 256).astype(np.float64), tgs[k]) for k in (i, j)}
        imgs = {"TG-ens-2": F.to_u8(F.ens([tgs[i], tgs[j]])), "Bp-ens-2": F.to_u8(F.ens([bps[i], bps[j]]))}
        E.eval_set(D, W, f"p{i}_{j}", s, imgs, set(imgs)); n += 1
    print(now(), "pair", tag, i, j, part or "", "images", n, f"{time.time() - t0:.0f}s", flush=True)


def mech(cmd, tag, seed=None):
    import cp3_mech as M
    M.OUT = ROOT / "P4" / "P9" / "stats" / "mech"
    um0 = M.unit_map

    def unit_map(t):
        if t in ("llvipN", "llvipN10"):
            return {Path(r["file"]).stem: r["cluster"] for r in csv.DictReader(open(LDIR / "eval_set.csv", encoding="utf-8"))}
        return um0(t)
    M.unit_map = unit_map
    if cmd == "mech":
        M.run(tag, seed)
    else:
        M.summarize(tag)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("dom"); ap.add_argument("seed", nargs="?", type=int)
    ap.add_argument("seed2", nargs="?", type=int)
    ap.add_argument("--tg7", action="store_true"); ap.add_argument("--part", default=None); ap.add_argument("--kappa", type=float, default=None)
    a = ap.parse_args()
    if a.cmd == "full":
        C3.C2.run("full", a.dom, a.seed, a.tg7, a.part)
    elif a.cmd == "e8":
        C3.run_e8("e8", a.dom, a.seed, a.tg7, a.part, a.kappa)
    elif a.cmd == "ens":
        C3.C2.run_ens(a.dom, a.tg7, a.part)
    elif a.cmd == "pair":
        run_pair(a.dom, a.seed, a.seed2, a.tg7, a.part)
    elif a.cmd in ("mech", "mechsum"):
        mech(a.cmd, a.dom, a.seed)
