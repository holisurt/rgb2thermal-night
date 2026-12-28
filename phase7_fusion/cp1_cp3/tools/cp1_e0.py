"""CP1 E0 (D24, MSRS clean98, seeds 42-51), new file.
Per seed: pixel correlation of |TG - GT| and |B' - GT| (B' = tone_match(B, TG)) pooled over the 98 images in 3 regions:
  hot = GT hot blobs (EVAL-v1) U cores of labelled objects that are hot in GT (z_GT > 0.25); lamp = L (RGB >= 245, dilate 5 px)
  minus hot; background = the rest. Extra: share of hot pixels where B' is closer to GT than TG.
Objects (eval_adapter, person / vehicle, GT-hot): recall TG, B, union (TG or B) = ceiling, share caught only by TG / only by B.
-> P4/P7/stats/msrs/e0_per_seed.csv, e0_summary.csv"""
import csv, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
for p in (r"W:\RGB2Thermal\P4\P7\tools", r"W:\RGB2Thermal\P4\thera_pid_kit", r"W:\RGB2Thermal\audit\tools"):
    sys.path.insert(0, p)
from struct_eval import load_gray
from diag_eval_v2 import hot_blobs
import eval_adapter as EA
import fusion_rules as F
from cp1_eval import Domain, tg_dir, b_dir
from cp1_common import ROOT

D = Domain("msrs"); rows = []
for k in range(42, 52):
    eT, eB = {"hot": [], "lamp": [], "bg": []}, {"hot": [], "lamp": [], "bg": []}
    closer = [0, 0]; ob = {c: {"TG": 0, "B": 0, "U": 0, "onlyTG": 0, "onlyB": 0, "n": 0} for c in ("person", "vehicle")}
    for s in D.names:
        it = D.item(s); g = it["g"].astype(np.float64)
        tg = load_gray(tg_dir("msrs", k) / f"{s}.png", 256).astype(np.float64)
        b = load_gray(b_dir("msrs", k) / f"{s}.png", 256).astype(np.float64)
        bp = F.tone_match(b, tg)
        hot = np.zeros(g.shape, bool)
        for m in it["blobs"]:
            hot |= m
        rows_o = EA.object_rows(it["ge"], {"TG": EA.load_eval(tg_dir("msrs", k) / f"{s}.png"), "B": EA.load_eval(b_dir("msrs", k) / f"{s}.png")}, it["objs"], s)
        for o in it["objs"]:
            r = [x for x in rows_o if x["obj"] == o["obj"]]
            if r and r[0]["gt_hot"]:
                hot |= o["core"]
                if len(r) == 2:
                    h = {x["model"]: x["pred_hot"] for x in r}; c = ob[o["cls"]] if o["cls"] in ob else None
                    if c is not None:
                        c["n"] += 1; c["TG"] += h["TG"]; c["B"] += h["B"]; c["U"] += h["TG"] or h["B"]
                        c["onlyTG"] += h["TG"] and not h["B"]; c["onlyB"] += h["B"] and not h["TG"]
        lamp = it["L"] & ~hot; bg = ~hot & ~it["L"]
        et, eb = np.abs(tg - g), np.abs(bp - g)
        for name, msk in (("hot", hot), ("lamp", lamp), ("bg", bg)):
            eT[name].append(et[msk]); eB[name].append(eb[msk])
        closer[0] += int((eb[hot] < et[hot]).sum()); closer[1] += int(hot.sum())
    r = {"seed": k}
    for name in ("hot", "lamp", "bg"):
        a, bb = np.concatenate(eT[name]), np.concatenate(eB[name])
        r[f"r_err_{name}"] = float(np.corrcoef(a, bb)[0, 1]) if len(a) > 2 else float("nan"); r[f"npx_{name}"] = int(len(a))
        r[f"mae_TG_{name}"] = float(a.mean()) if len(a) else float("nan"); r[f"mae_Bp_{name}"] = float(bb.mean()) if len(bb) else float("nan")
    r["share_hot_px_Bp_closer"] = closer[0] / max(1, closer[1])
    for c, v in ob.items():
        n = max(1, v["n"])
        r.update({f"{c}_n": v["n"], f"{c}_rec_TG": v["TG"] / n, f"{c}_rec_B": v["B"] / n, f"{c}_ceiling_union": v["U"] / n,
                  f"{c}_only_TG": v["onlyTG"] / n, f"{c}_only_B": v["onlyB"] / n})
    rows.append(r); print(k, {kk: round(vv, 3) if isinstance(vv, float) else vv for kk, vv in r.items()}, flush=True)
od = ROOT / "P4" / "P7" / "stats" / "msrs"; od.mkdir(parents=True, exist_ok=True)
with open(od / "e0_per_seed.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with open(od / "e0_summary.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["metric", "mean", "sd_ddof1", "n_seeds"])
    for kk in rows[0]:
        if kk == "seed":
            continue
        v = [r[kk] for r in rows if r[kk] == r[kk]]
        w.writerow([kk, f"{np.mean(v):.4f}", f"{np.std(v, ddof=1):.4f}" if len(v) > 1 else "", len(v)])
