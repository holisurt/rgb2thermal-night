"""CP1 Phase C evaluator (new file). EVAL-v1 metrics computed in-process with the evaluator's own functions (imported,
not re-implemented): diag_eval_v2 (pear, hot_blobs, hot_z, prec_cols, stretch), struct_eval (load_gray, mef1, three_way,
TorchMetrics/DISTS), lpips alex, skimage PSNR/SSIM; objects with eval_adapter (= p6_objects_v2 on MSRS).
Fused images are built in memory (fusion_rules.all_rules) as uint8 = exactly what a saved PNG would reload to; they are NOT
written to disk (prompt Â§2: fusion images only for the montage set).
  run  DOMAIN SEED [--heavy all|base|none]   per-seed rules (TG, B, B', E1 alphas, E2, E3, E4) + E6 sources (MSRS s42)
  ens  DOMAIN [--heavy ...]                  E5 (K=4, seeds 42-45) and E7 (k in 2,4,10 ... as available)
Outputs: P4/P7/eval/<domain>/s<seed>/{per_image.csv, per_object.csv}, .../ens/...; resumable (skips done (config,image)).
Images: MSRS GT = load_gray(ir_all) (diag rule) and eval_adapter.load_eval for objects (CP0 rule); new domains: gt256 (uint8,
load_gray rule on the registered crop) for both. Raw sources are read from their files with load_gray (pixels) and
load_eval (objects), fused images use their uint8 array for both. Blob metrics on new domains are flagged by n_blobs_gt."""
import argparse, csv, json, os, sys, time
from pathlib import Path
import numpy as np
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
for p in (r"W:\RGB2Thermal\P4\P7\tools", r"W:\RGB2Thermal\P4\thera_pid_kit", r"W:\RGB2Thermal\audit\tools"):
    sys.path.insert(0, p)
import torch
torch.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "1")))
from skimage.metrics import peak_signal_noise_ratio, structural_similarity
from struct_eval import load_gray, mef1, three_way
from diag_eval_v2 import pear, hot_blobs, hot_z, prec_cols, stretch
import eval_adapter as EA
import fusion_rules as F
from cp1_common import ROOT, now

P4 = ROOT / "P4"; MS = P4 / "C1" / "msrs"; MSR = ROOT / "ThermalGen" / "datasets_raw" / "MSRS" / "test"
EVAL = P4 / "P7" / "eval"
CLEAN = sorted(json.loads((P4 / "P6" / "night152_clean" / "night152_clean.json").read_text(encoding="utf-8"))["keep"])
BOX = {"fmb": (100, 0, 700, 600), "m3fdN": (128, 0, 896, 768)}
DDIR = {"fmb": ROOT / "data" / "FMB_v2", "m3fdN": ROOT / "data" / "M3FD_v2"}
HEAVY_BASE = {"TG", "B", "R2", "E2c-R2"}
TOL = 2


def tg_dir(dom, k):
    if dom == "msrs":
        return P4 / "runs" / ("thermalgen_L2e20_msrsN_s42" if k == 42 else f"thermalgen_L2e20_msrsN_night152_s{k}")
    return P4 / "runs" / f"thermalgen_L2e20_{dom}_s{k}"


def b_dir(dom, k):
    if dom == "msrs":
        return P4 / "P5" / "runs" / ("thera_vlm4b_night_darkinit_night152_s42" if k == 42 else f"thera_vlm4b_night_darkinit_clean98_s{k}")
    return P4 / "P5" / "runs" / f"thera_vlm4b_night_darkinit_{dom}_s{k}"


E6_SRC = {f"E6_{b}_t{t}": P4 / "P5" / "runs" / f"thera_vlm4b_sdedit_{b}_t{t}_clean98_s42" for b in ("TG", "R2B") for t in (200, 400, 600)}


class Domain:
    def __init__(self, dom):
        self.dom = dom
        if dom == "msrs":
            self.names = CLEAN
            man = json.loads((MS / "manifest_night152.json").read_text(encoding="utf-8"))
            self.box = {Path(i["name"]).stem: tuple(i["crop_box"]) for i in man["items"]}
        else:
            self.names = [Path(l).stem for l in (DDIR[dom] / "names.txt").read_text(encoding="utf-8").split()]
        self._c = {}

    def item(self, s):
        if s in self._c:
            return self._c[s]
        if self.dom == "msrs":
            g = load_gray(MS / "ir_all" / f"{s}.png", 256); ge = EA.load_eval(MS / "ir_all" / f"{s}.png")
            rgbp = MS / "rgb_all" / f"{s}.png"
            objs = EA.mask_objects(Image.open(MSR / "Segmentation_labels" / f"{s}.png"), EA.CLASSES["MSRS"], box=self.box[s])
        else:
            D = DDIR[self.dom]
            g = np.asarray(Image.open(D / "gt256" / f"{s}.png").convert("L")); ge = g.astype(np.float64)
            rgbp = D / "rgb_tg" / f"{s}.png"
            if self.dom == "fmb":
                objs = EA.mask_objects(Image.open(D / "labels" / f"{s}.png"), EA.CLASSES["FMB"], box=BOX["fmb"])
            else:
                from d_evalset import m3fd_boxes
                objs = EA.bbox_objects(m3fd_boxes((D / "labels" / f"{s}.xml").read_bytes()), EA.CLASSES["M3FD"], (1024, 768), box=BOX["m3fdN"])
        rgb_c = Image.open(rgbp).convert("RGB")
        rgb256 = np.asarray(rgb_c.resize((256, 256), Image.BICUBIC))
        rgb_gray = load_gray(rgbp, 256)
        L = F.lamp_mask(rgb256)
        it = {"g": g, "ge": ge, "rgb256": rgb256, "rgb_gray": rgb_gray, "L": L, "blobs": hot_blobs(g.astype(np.float64)),
              "objs": [o for o in objs if o["cls"] != "lamp"], "Ymean": float(np.asarray(rgb_c.convert("L"), np.float64).mean())}
        from scipy.ndimage import distance_transform_edt
        it["dL"] = distance_transform_edt(~L) if L.any() else None
        self._c = {s: it}   # keep one item
        return it


_tm = _lp = None


def heavy_metrics(p, g):
    global _tm, _lp
    if _tm is None:
        from struct_eval import TorchMetrics
        import lpips
        _tm = TorchMetrics("cpu"); _lp = lpips.LPIPS(net="alex", verbose=False).eval()
    to_t = lambda x: torch.from_numpy(x).float().div(127.5).sub(1)[None, None].repeat(1, 3, 1, 1)
    with torch.no_grad():
        l = float(_lp(to_t(p), to_t(g)))
    return {"dists": _tm(p, g)["dists"], "lpips": l}


def metrics(p, it, heavy):
    g = it["g"]; pf, gf = p.astype(np.float64), g.astype(np.float64)
    flat = pf.std() < 1e-6
    z = hot_z(pf, it["blobs"])
    r = {"pearson": float("nan") if flat else pear(pf, gf),
         "psnr": peak_signal_noise_ratio(g, p, data_range=255) if not np.array_equal(g, p) else 100.0,
         "ssim": structural_similarity(p, g, data_range=255),
         "mef1_stretch": mef1(stretch(pf).astype(np.uint8), stretch(gf).astype(np.uint8), TOL),
         "hot_frac": float(np.mean([v > 0.25 for v in z])) if z else float("nan"),
         "hot_z_med": float(np.median(z)) if z else float("nan"), "n_blobs_gt": len(it["blobs"]), "mean_int": float(pf.mean())}
    r.update({f"c_{k}": v for k, v in three_way(it["rgb_gray"], g, p, TOL).items()})
    r.update(prec_cols(p, g))
    fl = EA.false_hot_on_lamp(pf, gf, [it["L"]])
    r["false_hot_on_lamp"] = fl["n_false_on_lamp"]
    if heavy:
        r.update(heavy_metrics(p, g))
    return r


def done_keys(f, key=("config", "name")):
    if not f.exists():
        return set()
    return {tuple(r[k] for k in key) for r in csv.DictReader(open(f, encoding="utf-8"))}


class Writer:
    def __init__(self, d):
        d.mkdir(parents=True, exist_ok=True); self.d = d; self.fi = d / "per_image.csv"; self.fo = d / "per_object.csv"
        self.done = done_keys(self.fi); self.hi, self.ho = None, None

    def write(self, rows_i, rows_o):
        for f, rows, attr in ((self.fi, rows_i, "hi"), (self.fo, rows_o, "ho")):
            if not rows:
                continue
            new = not f.exists()
            with open(f, "a", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0]), extrasaction="ignore")
                if new:
                    w.writeheader()
                    setattr(self, attr, list(rows[0]))
                else:
                    w = csv.DictWriter(fh, fieldnames=getattr(self, attr) or next(csv.reader(open(f, encoding="utf-8"))), extrasaction="ignore", restval="")
                w.writerows(rows)


def eval_set(D, W, seed, s, imgs, heavy_set, files=None):
    """imgs: config -> uint8 array; files: config -> path for raw sources (objects via load_eval)."""
    it = D.item(s); rows_i, rows_o = [], []
    for cfg, p in imgs.items():
        if (cfg, s) in W.done:
            continue
        hv = cfg in heavy_set
        r = {"domain": D.dom, "seed": seed, "config": cfg, "name": s, "Ymean_rgb": it["Ymean"], **metrics(p, it, hv)}
        if not hv:
            r.update({"dists": "", "lpips": ""})
        rows_i.append(r)
        pe = EA.load_eval(files[cfg]) if files and cfg in files else p.astype(np.float64)
        for o in EA.object_rows(it["ge"], {cfg: pe}, it["objs"], s):
            ob = next(x for x in it["objs"] if x["obj"] == o["obj"])
            rows_o.append({"domain": D.dom, "seed": seed, "config": cfg, **o, "near_lamp": bool(it["dL"] is not None and it["dL"][ob["core"]].min() < 10)})
    W.write(rows_i, rows_o)


def near_lamp(core, L):
    """True if the object core lies < 10 px from the lamp region L (distance transform of ~L)."""
    if not L.any():
        return False
    from scipy.ndimage import distance_transform_edt
    d = distance_transform_edt(~L)
    return bool(d[core].min() < 10)


def heavy_for(heavy, seed, cfg):
    if heavy == "none":
        return False
    if heavy == "all":
        return True
    return cfg in HEAVY_BASE   # 'base'


def run(dom, seed, heavy, part=None):
    D = Domain(dom)
    if part:   # "i/n": images D.names[i::n] -> s<seed>_p<i> (stats read every subdir; rows carry seed)
        i, n_ = (int(x) for x in part.split("/")); D.names = D.names[i::n_]; W = Writer(EVAL / dom / f"s{seed}_p{i}")
    else:
        W = Writer(EVAL / dom / f"s{seed}")
    tgd, bd = tg_dir(dom, seed), b_dir(dom, seed)
    t0 = time.time(); n = 0
    for s in D.names:
        if not (tgd / f"{s}.png").exists():
            continue
        if not (bd / f"{s}.png").exists():   # TG-only seed (new domains: TG s43/s44 without TherA) -> TG row only
            if dom != "msrs":
                eval_set(D, W, seed, s, {"TG": load_gray(tgd / f"{s}.png", 256)}, {"TG"} if heavy_for(heavy, seed, "TG") else set(),
                         {"TG": tgd / f"{s}.png"})
                n += 1
            continue
        tg, b = load_gray(tgd / f"{s}.png", 256), load_gray(bd / f"{s}.png", 256)
        out, masks, L = F.all_rules(tg, b, D.item(s)["rgb256"])
        imgs = {k: v for k, v in out.items() if k != "E1_a0.5"}
        files = {"TG": tgd / f"{s}.png", "B": bd / f"{s}.png"}
        if dom == "msrs" and seed == 42:
            for k, d in E6_SRC.items():
                if (d / f"{s}.png").exists():
                    imgs[k] = load_gray(d / f"{s}.png", 256); files[k] = d / f"{s}.png"
        hs = {c for c in imgs if heavy_for(heavy, seed, c)}
        eval_set(D, W, seed, s, imgs, hs, files)
        n += 1
    print(now(), dom, seed, "images", n, f"{time.time() - t0:.0f}s", flush=True)


def run_ens(dom, heavy):
    D = Domain(dom); W = Writer(EVAL / dom / "ens")
    seeds_tg = [k for k in range(42, 52) if all((tg_dir(dom, k) / f"{s}.png").exists() for s in D.names)]
    seeds_b = [k for k in range(42, 52) if all((b_dir(dom, k) / f"{s}.png").exists() for s in D.names)]
    both = [k for k in seeds_tg if k in seeds_b]
    print(dom, "TG seeds", seeds_tg, "B seeds", seeds_b, flush=True)
    for s in D.names:
        tgs = {k: load_gray(tg_dir(dom, k) / f"{s}.png", 256).astype(np.float64) for k in seeds_tg}
        bps = {k: F.tone_match(load_gray(b_dir(dom, k) / f"{s}.png", 256).astype(np.float64), tgs[k]) for k in both}
        imgs = {}
        for k in (2, 4, 10):
            if len(seeds_tg) >= k:
                imgs[f"TG-ens-{k}"] = F.to_u8(F.ens([tgs[j] for j in seeds_tg[:k]]))
            if len(both) >= k:
                te = F.ens([tgs[j] for j in both[:k]]); be = F.ens([bps[j] for j in both[:k]])
                imgs[f"Bp-ens-{k}"] = F.to_u8(be); imgs[f"R2-{k}"] = F.to_u8(0.5 * te + 0.5 * be)
        if len(both) >= 4 and both[:4] == [42, 43, 44, 45]:
            e5, r2k, w = F.e5([tgs[j] for j in both[:4]], [bps[j] for j in both[:4]])
            imgs["E5"] = F.to_u8(e5); imgs["R2-K4"] = F.to_u8(r2k)
        hs = {c for c in imgs if heavy != "none"}
        eval_set(D, W, "ens", s, imgs, hs)
    print(now(), dom, "ens done", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("dom"); ap.add_argument("seed", nargs="?", type=int)
    ap.add_argument("--heavy", default="base"); ap.add_argument("--part", default=None)
    a = ap.parse_args()
    if a.cmd == "run":
        run(a.dom, a.seed, a.heavy, a.part)
    else:
        run_ens(a.dom, a.heavy)
