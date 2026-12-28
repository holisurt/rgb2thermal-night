"""CP2 evaluator (new file; cp1_eval.py / fusion_rules.py are imported, NOT modified). Same EVAL-v1 metrics and object rows as
CP1 (cp1_eval.metrics / eval_set / Writer); fused images in memory only (never written).
Outputs: P4/P7/eval_cp2/<tag>/<sub>/{per_image.csv, per_object.csv}; tag = domain, or 'fmb7' for the D26 pipeline
(FMB with TG style 7 = thermalgen_L2e20_fmb_style7_s<k>; B' = tone_match(B, TG7)).
  sym  DOM SEED [--tg7] [--part i/n]   only R2-sym (D27b) for a seed whose D24 rules were evaluated in CP1   -> sym_s<seed>[_p<i>]
  full DOM SEED [--tg7] [--part i/n]   every D24 per-seed rule (fusion_rules.all_rules) + R2-sym; TG-only row if B is missing
                                       (new domains)                                                     -> s<seed>[_p<i>]
  ens  DOM [--tg7]                     E5 / E7 ensembles as cp1_eval.run_ens (seeds available now)       -> ens
R2-sym (D27b): ref = ((mu_TG + mu_B)/2, (sd_TG + sd_B)/2) per image; TG'' = tone(TG -> ref), B'' = tone(B -> ref) (raw B),
F = 0.5 TG'' + 0.5 B''. Note: tone() is the same linear mean/std map as fusion_region.tone_match, so before rounding
R2-sym = mu_ref + (sd_ref / sd_TG) * (R2 - mu_TG), an increasing affine map of R2 (analytic remark, CP2 report)."""
import argparse, sys, time
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
import cp1_eval as E
import fusion_rules as F
from struct_eval import load_gray
from cp1_common import ROOT, now

import os
EVAL2 = Path(os.environ.get("CP2_EVAL_ROOT", str(ROOT / "P4" / "P7" / "eval_cp2")))   # override only for self-tests


def tone(x, mu, sd):
    s = x.std()
    return (x - x.mean()) / s * sd + mu if s > 1e-9 else np.full_like(x, mu)


def r2_sym(tg, b):
    tg = np.asarray(tg, np.float64); b = np.asarray(b, np.float64)
    mu, sd = (tg.mean() + b.mean()) / 2, (tg.std() + b.std()) / 2
    return 0.5 * tone(tg, mu, sd) + 0.5 * tone(b, mu, sd)


def tg_dir(dom, k, tg7):
    if tg7:
        assert dom == "fmb"
        return ROOT / "P4" / "runs" / f"thermalgen_L2e20_fmb_style7_s{k}"
    return E.tg_dir(dom, k)


def run(cmd, dom, seed, tg7, part=None):
    tag = "fmb7" if tg7 else dom
    D = E.Domain(dom)
    sub = ("sym_" if cmd == "sym" else "") + f"s{seed}"
    if part:
        i, n_ = (int(x) for x in part.split("/")); D.names = D.names[i::n_]; sub += f"_p{i}"
    W = E.Writer(EVAL2 / tag / sub)
    tgd, bd = tg_dir(dom, seed, tg7), E.b_dir(dom, seed)
    t0 = time.time(); n = 0
    names = list(reversed(D.names)) if os.environ.get("CP2_REVERSE") == "1" else D.names
    sib = [d / "per_image.csv" for d in (EVAL2 / tag).glob(f"{'sym_' if cmd == 'sym' else ''}s{seed}*") if d != W.d]

    def done_elsewhere(s, need):
        """(config, image) pairs already written by a sibling dir of the same tag/seed (parallel workers); re-read per image"""
        got = set()
        for f in sib:
            if f.exists():
                got |= {k for k in E.done_keys(f) if k[1] == s}
        return need <= {k[0] for k in got}
    for s in names:
        if not (tgd / f"{s}.png").exists():
            continue
        if cmd == "full" and done_elsewhere(s, {"TG", "R2", "R2-sym"} if (bd / f"{s}.png").exists() else {"TG"}):
            continue
        if not (bd / f"{s}.png").exists():
            if cmd == "full" and dom != "msrs":
                E.eval_set(D, W, seed, s, {"TG": load_gray(tgd / f"{s}.png", 256)}, {"TG"}, {"TG": tgd / f"{s}.png"}); n += 1
            continue
        tg, b = load_gray(tgd / f"{s}.png", 256), load_gray(bd / f"{s}.png", 256)
        imgs = {"R2-sym": F.to_u8(r2_sym(tg, b))}
        files = {}
        if cmd == "full":
            out, masks, L = F.all_rules(tg, b, D.item(s)["rgb256"])
            imgs.update({k: v for k, v in out.items() if k != "E1_a0.5"})
            files = {"TG": tgd / f"{s}.png", "B": bd / f"{s}.png"}
        E.eval_set(D, W, seed, s, imgs, set(imgs), files)
        n += 1
    print(now(), cmd, tag, seed, part or "", "images", n, f"{time.time() - t0:.0f}s", flush=True)


def run_ens(dom, tg7, part=None):
    tag = "fmb7" if tg7 else dom
    D = E.Domain(dom); sub = "ens"
    all_names = list(D.names)
    if part:   # seed lists are decided on ALL images; only the evaluated images are split
        i, n_ = (int(x) for x in part.split("/")); sub += f"_p{i}"
    W = E.Writer(EVAL2 / tag / sub)
    seeds_tg = [k for k in range(42, 52) if all((tg_dir(dom, k, tg7) / f"{s}.png").exists() for s in D.names)]
    seeds_b = [k for k in range(42, 52) if all((E.b_dir(dom, k) / f"{s}.png").exists() for s in D.names)]
    both = [k for k in seeds_tg if k in seeds_b]
    print(tag, "TG seeds", seeds_tg, "B seeds", seeds_b, flush=True)
    for s in (all_names[i::n_] if part else all_names):
        tgs = {k: load_gray(tg_dir(dom, k, tg7) / f"{s}.png", 256).astype(np.float64) for k in seeds_tg}
        bps = {k: F.tone_match(load_gray(E.b_dir(dom, k) / f"{s}.png", 256).astype(np.float64), tgs[k]) for k in both}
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
        E.eval_set(D, W, "ens", s, imgs, set(imgs))
    print(now(), tag, "ens done; TG", seeds_tg, "B", both, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("dom"); ap.add_argument("seed", nargs="?", type=int)
    ap.add_argument("--tg7", action="store_true"); ap.add_argument("--part", default=None)
    a = ap.parse_args()
    if a.cmd in ("sym", "full"):
        run(a.cmd, a.dom, a.seed, a.tg7, a.part)
    elif a.cmd == "ens":
        run_ens(a.dom, a.tg7, a.part)
