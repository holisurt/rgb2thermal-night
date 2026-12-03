#!/usr/bin/env python
"""P6 S5b FINAL: P6/P6_FINAL_REPORT.md + P6/final/* + P6/figures/final/* (CPU only; reads existing evals, generates no image).
Inputs (night152 / night152-clean, 256 px tol 2 and 480 px tol 4, all GPU diag_eval_v2; per-image values are identical
across eval dirs, checked in S5b):
  P6/n152/B0_s6000/eval_*   -> B0_s6000, ThermalGen, TherA_NIGHT_darkinit, TherA_VLM4b_night_darkinit, baselines
  P6/n152/<m>/eval_*        -> I1_s6000, E7_s4000, F_s0..2, FV_s0..2 (only complete sets: .DONE)
  P6/final/eval_extra_*     -> TherA_NIGHT (std), BL_GTblur_s4 (fallback: session-1 CPU eval P6/cpu/night152_*, no clean KID)
Objects: p6_objects_v2.py for every model -> P6/cpu/objects_v2_final; p6_objects_paired.py -> P6/cpu/objects_paired_final.
CI = percentile bootstrap over images (2000x, seed 0); groups (F, FV) = mean ± sd over seeds, CI on the per-image seed mean.
Nothing here selects anything.   python p6_final.py [--threads 8] [--session P5b] [--skip-objects]"""
import argparse, os
ap = argparse.ArgumentParser(); ap.add_argument("--threads", type=int, default=8); ap.add_argument("--session", default="P5b")
ap.add_argument("--skip-objects", action="store_true"); ap.add_argument("--B", type=int, default=2000)
A = ap.parse_args()
for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ[k] = str(A.threads)
import csv, json, math, re, subprocess, sys
from datetime import datetime
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

P4 = Path(r"W:\RGB2Thermal\P4"); P6 = P4 / "P6"; KIT = P4 / "thera_pid_kit"; MS = P4 / "C1" / "msrs"
FIN = P6 / "final"; FIG = P6 / "figures" / "final"; FIN.mkdir(parents=True, exist_ok=True); FIG.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(KIT)); import p6_paired as PP, svg_figs as SV
CLEAN = set(json.loads((P6 / "night152_clean" / "night152_clean.json").read_text(encoding="utf-8"))["keep"])
SETS = ("full", "clean"); SETNAME = {"full": "night152", "clean": "night152-clean"}
MET256 = [("psnr", +1), ("ssim", +1), ("lpips", -1), ("dists", -1), ("pearson", +1), ("hot_frac", +1), ("hot_precision", +1), ("false_hot_per_img", -1)]
MET480 = [m for m in MET256 if m[0] not in PP.HOT]
NIGHT, VLM, TG = "TherA_NIGHT_darkinit", "TherA_VLM4b_night_darkinit", "ThermalGen"
LABEL = {"ThermalGen": "ThermalGen", "TherA_NIGHT": "TherA NIGHT std", NIGHT: "NIGHT + dk", VLM: "VLM night + dk", "B0_s6000": "B0_s6000",
         "I1_s6000": "I1 (B0 + VLM)", "E7_s4000": "E7_s4000", "BL_GTmean": "BL hằng (GT mean, oracle)", "BL_RGBgray": "BL RGB xám",
         "BL_GTblur_s4": "BL GT blur σ4 (oracle)"}
OWN = ["I1_s6000", "E7_s4000", "F_s0", "F_s1", "F_s2", "FV_s0", "FV_s1", "FV_s2"]
NOTES = []   # data-source notes for the report

def rd(p): return list(csv.DictReader(open(p, encoding="utf-8"))) if Path(p).exists() else []
def fv(r, k):
    try: return float(r[k])
    except Exception: return math.nan

# ---------------------------------------------------------------- loading
def avail(m): return (P6 / "n152" / m / ".DONE").exists() and (P6 / "n152" / m / "eval_full_256" / "per_image.csv").exists()
F_SEEDS = [m for m in ("F_s0", "F_s1", "F_s2") if avail(m)]; FV_SEEDS = [m for m in ("FV_s0", "FV_s1", "FV_s2") if avail(m)]

def load(st, sz):
    """-> {model: {"pi": {name: row}, "kid": (mean, std) | None, "src": str}}"""
    out = {}
    def take(ed, models, keep=None, src=None):
        pi = rd(ed / "per_image.csv"); sj = json.loads((ed / "summary.json").read_text(encoding="utf-8")) if (ed / "summary.json").exists() else {}
        for m in models:
            rows = {r["name"]: r for r in pi if r["model"] == m and (keep is None or r["name"] in keep)}
            if not rows: continue
            k = sj.get("models", {}).get(m, {}).get("kid") if keep is None else None
            out[m] = {"pi": rows, "kid": tuple(k) if k else None, "src": src or str(ed.relative_to(P6))}
    take(P6 / "n152" / "B0_s6000" / f"eval_{st}_{sz}", ["B0_s6000", TG, NIGHT, VLM, "BL_GTmean", "BL_RGBgray"])
    for m in OWN:
        if avail(m): take(P6 / "n152" / m / f"eval_{st}_{sz}", [m])
    ex = FIN / f"eval_extra_{st}_{sz}"
    if (ex / "summary.json").exists(): take(ex, ["TherA_NIGHT", "BL_GTblur_s4"])
    else:   # fallback: session-1 CPU eval (full set; clean = filtered rows, no KID)
        take(P6 / "cpu" / f"night152_{sz}", ["TherA_NIGHT", "BL_GTblur_s4"], keep=None if st == "full" else CLEAN, src=f"cpu/night152_{sz} (CPU, phiên 1)")
        NOTES.append(f"{SETNAME[st]} @{sz}: TherA NIGHT std / GT blur lấy từ eval CPU phiên 1 (final/eval_extra chưa có); LPIPS lệch ~1e-4 so với GPU" +
                     ("; không có KID clean" if st == "clean" else ""))
    return out

def avg_rows(D, members, mets):
    """per-image mean over members (seeds) -> {name: {metric: value}} on names common to all members."""
    names = set.intersection(*[set(D[m]["pi"]) for m in members])
    return {n: {k: float(np.nanmean([fv(D[m]["pi"][n], k) for m in members])) for k, _ in mets} for n in names}

def boot_ci(vals, B=None):
    v = np.array([x for x in vals if np.isfinite(x)])
    if not len(v): return (math.nan,) * 3
    rng = np.random.default_rng(0); bs = [rng.choice(v, len(v)).mean() for _ in range(B or A.B)]
    return float(v.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))

def fmtv(k, x): return "-" if not np.isfinite(x) else (f"{x:.2f}" if k in ("psnr", "false_hot_per_img") else f"{x:.4f}")

# ---------------------------------------------------------------- 2. main table
ROWS = [("ThermalGen", [TG]), ("TherA NIGHT std", ["TherA_NIGHT"]), ("NIGHT + dk", [NIGHT]), ("VLM night + dk", [VLM]), ("B0_s6000", ["B0_s6000"]),
        ("I1 (B0 + VLM)", ["I1_s6000"]), ("F", F_SEEDS), ("FV", FV_SEEDS), ("E7_s4000", ["E7_s4000"]),
        ("BL hằng (GT mean, oracle)", ["BL_GTmean"]), ("BL RGB xám", ["BL_RGBgray"]), ("BL GT blur σ4 (oracle)", ["BL_GTblur_s4"])]

def main_table(D, sz, csvrows, st):
    mets = MET256 if sz == 256 else MET480
    L = [f"| model | n | " + " | ".join(k for k, _ in mets) + " | KID |", "|---|---|" + "---|" * (len(mets) + 1)]
    for lab, mem in ROWS:
        mem = [m for m in mem if m in D]
        if not mem: continue
        if len(mem) == 1 and lab not in ("F", "FV"):
            pi = D[mem[0]]["pi"]; cells = []; rec = {"set": st, "size": sz, "model": lab}
            for k, _ in mets:
                m_, lo, hi = boot_ci([fv(r, k) for r in pi.values()]); cells.append(f"{fmtv(k, m_)} [{fmtv(k, lo)}, {fmtv(k, hi)}]")
                rec.update({k: m_, f"{k}_lo": lo, f"{k}_hi": hi})
            kd = D[mem[0]]["kid"]; cells.append(f"{kd[0]:.4f} ± {kd[1]:.4f}" if kd else "-"); rec["kid"] = kd[0] if kd else ""
            L.append(f"| {lab} | {len(pi)} | " + " | ".join(cells) + " |"); csvrows.append(rec)
        else:
            av = avg_rows(D, mem, mets); cells = []; rec = {"set": st, "size": sz, "model": f"{lab} ({len(mem)} seed)"}
            for k, _ in mets:
                sm = [np.nanmean([fv(r, k) for r in D[m]["pi"].values()]) for m in mem]
                sd = float(np.std(sm, ddof=1)) if len(sm) > 1 else math.nan
                _, lo, hi = boot_ci([r[k] for r in av.values()])
                cells.append(f"{fmtv(k, float(np.mean(sm)))} ± {fmtv(k, sd)} [{fmtv(k, lo)}, {fmtv(k, hi)}]")
                rec.update({k: float(np.mean(sm)), f"{k}_sd": sd, f"{k}_lo": lo, f"{k}_hi": hi})
            ks = [D[m]["kid"][0] for m in mem if D[m]["kid"]]
            cells.append(f"{np.mean(ks):.4f} ± {np.std(ks, ddof=1):.4f} (sd seed)" if len(ks) > 1 else (f"{ks[0]:.4f}" if ks else "-"))
            rec["kid"] = float(np.mean(ks)) if ks else ""
            L.append(f"| **{lab}** ({', '.join(mem)}) | {len(av)} | " + " | ".join(cells) + " |"); csvrows.append(rec)
    return L

# ---------------------------------------------------------------- 3. paired
def side(D, x, mets):
    """x = model name or ('avg', [members]) -> {name: row-like}"""
    if isinstance(x, tuple): return avg_rows(D, x[1], mets) if all(m in D for m in x[1]) and x[1] else {}
    return D[x]["pi"] if x in D else {}

def comparisons():
    C = []
    Fa, FVa = ("avg", F_SEEDS), ("avg", FV_SEEDS)
    for ref, rl in ((NIGHT, "NIGHT + dk"), (VLM, "VLM night + dk"), (TG, "ThermalGen"), ("B0_s6000", "B0_s6000")):
        C.append((f"F (TB {len(F_SEEDS)} seed) − {rl}", Fa, ref)); C += [(f"{m} − {rl}", m, ref) for m in F_SEEDS]
    C.append((f"FV (TB {len(FV_SEEDS)} seed) − F (TB cùng seed)", FVa, ("avg", [m.replace("FV", "F") for m in FV_SEEDS])))
    C += [(f"{m} − {m.replace('FV', 'F')}", m, m.replace("FV", "F")) for m in FV_SEEDS]
    for ref, rl in ((TG, "ThermalGen"), (NIGHT, "NIGHT + dk")):
        C.append((f"FV (TB {len(FV_SEEDS)} seed) − {rl}", FVa, ref)); C += [(f"{m} − {rl}", m, ref) for m in FV_SEEDS]
    C.append(("I1 − B0_s6000", "I1_s6000", "B0_s6000"))
    for m, ml in (("I1_s6000", "I1"), ("B0_s6000", "B0_s6000")):   # test forest: I1 / B0 vs ThermalGen and vs base
        C += [(f"{ml} − ThermalGen", m, TG), (f"{ml} − NIGHT + dk", m, NIGHT)]
    return C

def paired_table(D, sz, st, store, csvrows):
    mets = MET256 if sz == 256 else MET480
    L = ["| so sánh | n | " + " | ".join(f"Δ {k}" for k, _ in mets) + " |", "|---|---|" + "---|" * len(mets)]
    for lab, a, b in comparisons():
        Aa, Bb = side(D, a, mets), side(D, b, mets)
        if not Aa or not Bb: continue
        cells = []; n = 0
        for k, sgn in mets:
            p = PP.paired(Aa, Bb, k)
            if p is None: cells.append("-"); continue
            v = PP.verdict(p, sgn); mk = " ▲" if v == "better" else " ▼" if v == "worse" else ""; n = p["n"]
            f = (lambda x: f"{x:+.2f}") if k in ("psnr", "false_hot_per_img") else (lambda x: f"{x:+.3f}")
            cells.append(f"{f(p['mean'])} [{f(p['lo'])}, {f(p['hi'])}]{mk}")
            store.setdefault((st, sz, lab), {})[k] = {**p, "verdict": v}
            csvrows.append({"set": st, "size": sz, "comparison": lab, "metric": k, **p, "verdict": v})
        L.append(f"| {lab} | {n} | " + " | ".join(cells) + " |")
    return L

# ---------------------------------------------------------------- seed tables (test)
def seed_table(D, sz, st):
    mets = MET256 if sz == 256 else MET480; L = []
    for grp, mem in (("F", F_SEEDS), ("FV", FV_SEEDS)):
        mem = [m for m in mem if m in D]
        if not mem: continue
        L += [f"**{grp}** — {SETNAME[st]} @{sz}", "", "| metric | " + " | ".join(mem) + " | mean ± sd |", "|---|" + "---|" * (len(mem) + 1)]
        for k, _ in mets + [("kid", 0)]:
            if k == "kid": v = [D[m]["kid"][0] if D[m]["kid"] else math.nan for m in mem]
            else: v = [float(np.nanmean([fv(r, k) for r in D[m]["pi"].values()])) for m in mem]
            sd = float(np.nanstd(v, ddof=1)) if len(v) > 1 else math.nan
            L.append(f"| {k} | " + " | ".join(fmtv(k, x) for x in v) + f" | {fmtv(k, float(np.nanmean(v)))} ± {fmtv(k, sd)} |")
        L.append("")
    return L

# ---------------------------------------------------------------- 4. objects
OBJ_MODELS = [TG, "TherA_NIGHT", NIGHT, VLM, "B0_s6000", "I1_s6000", "E7_s4000"] + ["F_s0", "F_s1", "F_s2", "FV_s0", "FV_s1", "FV_s2"]

def run_objects():
    extra = [m for m in OWN if avail(m)]
    a = [sys.executable, str(KIT / "p6_objects_v2.py"), "--threads", str(A.threads), "--with-b0", "--out-name", "objects_v2_final"]
    for m in extra: a += ["--model", f"{m}={P6 / 'n152' / m / 'pred'}"]
    r1 = subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace")
    pairs = [f"{m}:{ref}" for m in F_SEEDS for ref in (TG, NIGHT, VLM, "B0_s6000")] + [f"{m}:{m.replace('FV', 'F')}" for m in FV_SEEDS] + \
            [f"{m}:{TG}" for m in FV_SEEDS] + (["I1_s6000:B0_s6000"] if avail("I1_s6000") else [])
    r2 = subprocess.run([sys.executable, str(KIT / "p6_objects_paired.py"), "--threads", str(A.threads), "--src-name", "objects_v2_final",
                         "--pairs", ",".join(pairs), "--out-name", "objects_paired_final"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    (FIN / "objects_run.log").write_text((r1.stdout or "")[-3000:] + (r1.stderr or "")[-3000:] + "\n----\n" + (r2.stdout or "")[-2000:] + (r2.stderr or "")[-3000:], encoding="utf-8")
    return r1.returncode == 0 and r2.returncode == 0

def objects_tables():
    src = P6 / "cpu" / "objects_v2_final" / "per_object_v2.csv"
    if not src.exists(): return ["_Chưa có objects_v2_final._"], []
    rows = rd(src); L = []; out = []
    by = {}
    for r in rows: by.setdefault(r["model"], []).append(r)
    def rate(sub, gt):
        S = [r for r in sub if (r["gt_hot"] == "True") == gt]
        return (sum(r["pred_hot"] == "True" for r in S) / len(S)) if S else math.nan, len(S)
    def ci(sub, gt):
        st = {}
        for r in sub: st.setdefault(r["stem"], []).append(r)
        keys = list(st); rng = np.random.default_rng(0); vals = []
        for _ in range(1000):
            pick = rng.choice(len(keys), len(keys)); s = [r for j in pick for r in st[keys[j]]]; v, _ = rate(s, gt)
            if np.isfinite(v): vals.append(v)
        return (np.percentile(vals, 2.5), np.percentile(vals, 97.5)) if vals else (math.nan, math.nan)
    for st in SETS:
        L += [f"#### {SETNAME[st]} (256 px; nóng = z > 0.25 so với vành 15×15; CI = cluster bootstrap theo ảnh 1000×)", "",
              "| model | person recall [CI] (n nóng) | person FP rate (n không nóng) | car recall [CI] (n nóng) | car FP rate [CI] (n không nóng) |", "|---|---|---|---|---|"]
        per = {}
        for m in OBJ_MODELS:
            if m not in by: continue
            cells = []
            for cls in ("person", "car"):
                sub = [r for r in by[m] if r["cls"] == cls and (st == "full" or r["stem"] in CLEAN)]
                rc, npos = rate(sub, True); fp, nneg = rate(sub, False); lo, hi = ci(sub, True)
                per.setdefault(m, {})[cls] = (rc, fp)
                if cls == "person": cells += [f"{rc:.3f} [{lo:.2f}, {hi:.2f}] ({npos})", f"{fp:.3f} ({nneg}; không ổn định)"]
                else:
                    flo, fhi = ci(sub, False); cells += [f"{rc:.3f} [{lo:.2f}, {hi:.2f}] ({npos})", f"{fp:.3f} [{flo:.2f}, {fhi:.2f}] ({nneg})"]
                out.append({"set": st, "model": m, "cls": cls, "recall": rc, "fp_rate": fp, "n_pos": npos, "n_neg": nneg})
            L.append(f"| {LABEL.get(m, m)} | " + " | ".join(cells) + " |")
        for grp, mem in (("F", F_SEEDS), ("FV", FV_SEEDS)):
            mem = [m for m in mem if m in per]
            if len(mem) < 2: continue
            cells = []
            for cls in ("person", "car"):
                rc = [per[m][cls][0] for m in mem]; fp = [per[m][cls][1] for m in mem]
                cells += [f"{np.mean(rc):.3f} ± {np.std(rc, ddof=1):.3f}", f"{np.mean(fp):.3f} ± {np.std(fp, ddof=1):.3f}"]
            L.append(f"| **{grp} mean ± sd ({len(mem)} seed)** | " + " | ".join(cells) + " |")
        L.append("")
    return L, out

# ---------------------------------------------------------------- 6. figures
RUNS_FIG = ["B0", "E1", "E2", "E3a", "E4", "E6", "E7", "DAY"]
F_RUNS = ["E3b", "F_S1", "F_S2"]

def smooth(pts, w=100, every=20):
    if not pts: return []
    x = np.array([p[0] for p in pts]); y = np.array([p[1] for p in pts])
    if len(y) > w: y = np.convolve(y, np.ones(w) / w, mode="valid"); x = x[w - 1:]
    return list(zip(x[::every], y[::every]))

def series(rid, src, xk, yk, sm=False):
    pts = [(fv(r, xk), fv(r, yk)) for r in rd(P6 / "runs" / rid / src)]
    pts = [p for p in pts if np.isfinite(p[0]) and np.isfinite(p[1])]
    return smooth(pts) if sm else pts

def norm_total(rid):
    out = []
    for r in rd(P6 / "runs" / rid / "lora_norms.csv"):
        v = [fv(r, k) for k in r if k != "step"]; v = [x for x in v if np.isfinite(x)]
        if v: out.append((fv(r, "step"), float(np.sqrt(np.sum(np.square(v))))))
    return out

def bands_ratio(rid, at=4000):
    vl = rd(P6 / "runs" / rid / "val_loss.csv"); b0 = {int(r["step"]): r for r in rd(P6 / "runs" / "B0" / "val_loss.csv")}
    ok = [r for r in vl if int(r["step"]) <= at]
    if not ok: return []
    r = ok[-1]; s = int(r["step"])
    if s not in b0: return []
    return [(b, fv(r, f"band{b}") / fv(b0[s], f"band{b}")) for b in range(10)]

def figures():
    made = []
    def panels(fn, ref=True):
        P = [{"title": rid, "series": [fn(rid)], "ref": fn("B0") if ref and rid != "B0" else None} for rid in RUNS_FIG]
        P.append({"title": "F (3 seed: E3b, F_S1, F_S2)", "series": [fn(r) for r in F_RUNS], "ref": fn("B0") if ref else None})
        return P
    sub = "xanh = run (F: 3 seed chồng nhau), xám = B0 (tham chiếu). "
    made.append(SV.grid(panels(lambda r: series(r, "train_log.csv", "step", "loss_raw", sm=True)), "Train loss (raw, trung bình trượt 100 bước)",
                        sub + "E7 dùng mục tiêu v (thang khác).", FIG / "conv_train_loss.svg"))
    made.append(SV.grid(panels(lambda r: series(r, "val_loss.csv", "step", "val_loss")), "Val loss val30 (nhiễu cố định) theo bước",
                        sub + "E7: mục tiêu v, không cùng thang.", FIG / "conv_val_loss.svg"))
    made.append(SV.grid([{"title": rid, "series": [bands_ratio(rid)]} for rid in RUNS_FIG if rid not in ("B0", "E7")] +
                        [{"title": "F (3 seed)", "series": [bands_ratio(r) for r in F_RUNS]}],
                        "Val loss theo dải t ở bước ≤ 4000 / B0 cùng bước", "x = dải t (b = t ∈ [100b, 100b+99]); < 1 = loss thấp hơn B0. E7 bỏ (mục tiêu v).",
                        FIG / "conv_val_bands.svg", yref=1.0))
    for k in ("pearson", "hot_frac"):
        made.append(SV.grid(panels(lambda r, k=k: series(r, "monitor.csv", "step", k)), f"Monitor val12: {k} theo bước (DDIM50, UNet fp16)",
                            sub + "Monitor chỉ để theo dõi, không chọn.", FIG / f"conv_monitor_{k}.svg"))
    made.append(SV.grid(panels(norm_total), "‖ΔW‖ của LoRA theo bước (căn tổng bình phương các khối)", sub + "E4 rank 32, E7 có thêm LoRA conv: thang khác.",
                        FIG / "conv_dW_norm.svg"))
    made.append(SV.grid(panels(lambda r: series(r, "train_log.csv", "step", "grad_norm", sm=True)), "Grad-norm (trước clip 1.0, trung bình trượt 100 bước)",
                        sub, FIG / "conv_grad_norm.svg"))
    return [m for m in made if m]

def forest_test(store):
    mets = [("pearson", "↑"), ("hot_frac", "↑"), ("hot_precision", "↑"), ("false_hot_per_img", "↓"), ("dists", "↓"), ("lpips", "↓")]
    made = []
    for st in SETS:
        rows = []
        for lab in [c[0] for c in comparisons()]:
            if not lab.startswith(("F (TB", "FV (TB", "I1 −", "B0_s6000 −")): continue   # seed-averaged F/FV + I1 + B0 only
            d = store.get((st, 256, lab))
            if d: rows.append((lab, {k: (d[k]["mean"], d[k]["lo"], d[k]["hi"]) for k, _ in mets if k in d}))
        made.append(SV.forest_rows(rows, mets, f"{SETNAME[st]} @256: paired Δ (A − B), 95% bootstrap CI theo ảnh",
                                   "chấm đặc = CI không chứa 0. F/FV = trung bình 3 seed theo ảnh. Mũi tên = hướng tốt.", FIG / f"forest_test_{st}.svg"))
    return [m for m in made if m]

# ---------------------------------------------------------------- 7. strip (PIL)
STRIP_COLS = [("RGB", MS / "rgb_all"), ("GT", MS / "ir_all"), ("ThermalGen", P4 / "runs" / "thermalgen_L2e20_msrsN_s42"),
              ("NIGHT + dk", P4 / "P5" / "runs" / "thera_NIGHT_darkinit_night152_s42"), ("VLM night + dk", P4 / "P5" / "runs" / "thera_vlm4b_night_darkinit_night152_s42"),
              ("B0", P6 / "n152" / "B0_s6000" / "pred"), ("I1", P6 / "n152" / "I1_s6000" / "pred"), ("F_s0", P6 / "n152" / "F_s0" / "pred"),
              ("FV_s0", P6 / "n152" / "FV_s0" / "pred"), ("E7", P6 / "n152" / "E7_s4000" / "pred")]

def strip(cell=176):
    names = sorted(CLEAN)[::16][:6]
    try: font = ImageFont.load_default(size=15)
    except Exception: font = ImageFont.load_default()
    hdr = 26; W = cell * len(STRIP_COLS); H = hdr + cell * len(names) + 4 * len(names)
    im = Image.new("RGB", (W, H), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for j, (lab, _) in enumerate(STRIP_COLS): dr.text((j * cell + 6, 5), lab, fill=(11, 11, 11), font=font)
    for i, n in enumerate(names):
        for j, (lab, d) in enumerate(STRIP_COLS):
            p = d / f"{n}.png"
            if not p.exists(): continue
            t = Image.open(p); t = t.convert("RGB") if lab == "RGB" else t.convert("L").convert("RGB")
            im.paste(t.resize((cell - 2, cell - 2), Image.BICUBIC), (j * cell + 1, hdr + i * (cell + 4)))
        dr.text((3, hdr + i * (cell + 4) + 2), n, fill=(255, 220, 0), font=font)
    out = FIG / "strip_night152clean.jpg"; im.save(out, quality=90)
    return out, names

# ---------------------------------------------------------------- 8. hyperparameters
HP_RUNS = ["B0", "E1", "E2", "E3a", "E3b", "E4", "E6", "E7", "DAY", "F_S1", "F_S2"]

def hparams():
    L = ["| run | ý tưởng | train | rank/α | LR | schedule | warmup | bước (xong/kế hoạch) | batch×accum | crop | loss weighting | prediction | scheduler | DoRA/conv | điều kiện | seed (data/init) | s/bước (median) | VRAM tổng đỉnh (MiB) | torch reserved đỉnh |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for rid in HP_RUNS:
        cp = P6 / "runs" / rid / "config.json"
        if not cp.exists(): continue
        c = json.loads(cp.read_text(encoding="utf-8")); tl = rd(P6 / "runs" / rid / "train_log.csv")
        sps = np.median([fv(r, "s_per_step") for r in tl]) if tl else math.nan
        vram = max(fv(r, "gpu_used_MiB") for r in tl) if tl else math.nan; res = max(fv(r, "reserved_peak_MiB") for r in tl) if tl else math.nan
        sch = c.get("scheduler_config", {})
        schs = ("zt-SNR (rescale_betas_zero_snr), trailing" if c.get("zt_snr") else f"{sch.get('beta_schedule', '?')} {sch.get('num_train_timesteps', '')}")
        lw = f"min-SNR γ={c['min_snr_gamma']}" if c.get("min_snr_gamma") else "đều (MSE)"
        cond = "cache VLM từng ảnh" if c.get("cond_cache_dir") else "palette " + Path(c.get("palette", "")).stem
        L.append(f"| {rid} | {c.get('idea', '')} | {Path(c.get('train', '')).name} | {c.get('rank')}/{c.get('alpha')} | {c.get('lr')} | {c.get('lr_schedule', '')} | "
                 f"{c.get('warmup')} | {tl[-1]['step'] if tl else 0}/{c.get('steps')} | {c.get('batch', 1)}×{c.get('accum')} | {c.get('crop')} | {lw} | {c.get('prediction_type')} | "
                 f"{schs} | {'DoRA' if c.get('use_dora') else '-'}/{'conv' if c.get('lora_conv') else '-'} | {cond} | {c.get('seed')}/{c.get('init_seed') if c.get('init_seed') is not None else 'mặc định torch'} | "
                 f"{sps:.3f} | {vram:.0f} | {res:.0f} |")
    return L

# ---------------------------------------------------------------- 1. timeline
KEYPAT = re.compile(r"P6 queue begin|=== stage|best = step|deadline|not finished|skip |FAILED|ERROR|P6 queue end|SMOKE gate")

def timeline():
    ph = (P6 / "logs" / "p6_phases.txt").read_text(encoding="utf-8-sig").splitlines()
    L = ["| thời điểm | sự kiện |", "|---|---|"]
    for l in ph:
        if not KEYPAT.search(l) or "WARN browser" in l: continue
        t, ev = l[:19], l[20:]
        if "P6 queue begin" in ev:
            m = re.search(r"session (\S+) \| stages (\S+) \| until (\S+)", ev); ev = f"**bắt đầu hàng đợi phiên {m.group(1)}**: {m.group(2)} (hạn {m.group(3)})" if m else ev
        ev = ev.split(" | gpu log")[0]
        L.append(f"| {t} | {ev.replace('|', '/')} |")
    return L

INCIDENTS = [
    ("2026-10-30 → 11-11", "Hàng đợi cuối tuần P5 (run_weekend.ps1, S1–S8) **không bao giờ chạy**: máy khởi động lại trước giờ NotBefore; S8 (run_s8.ps1) mất PID. Không có số S1–S8.",
     "B0 = cấu hình S1, train lại ở P6 với 8000 bước (D1)."),
    ("2026-11-12", "Smart App Control chặn torch (WinError 4551) vì `cufft64_11.dll` trong TherA venv bị **lật 1 bit** (hash lệch RECORD).",
     "Chép DLL khớp RECORD từ vlm_venv (cùng torch 2.11.0+cu128); bản hỏng giữ lại `.bitflip_bak_20261112`; quét 24 878 hash RECORD sạch; 46 file trọng số khớp sha256 HF (C1, `p6_c1_hashes.py`). Khuyên chạy chkdsk/memtest."),
    ("2026-11-12", "E7 + \"khởi tạo tối\": với lịch zt-SNR ᾱ_T = 0 nên công thức cũ trùng khởi tạo chuẩn.", "Biến thể `--e7-dark-init` (ᾱ của lịch gốc), sau đó LOẠI khỏi mọi bảng (D6)."),
    ("2026-11-12", "Bộ nhớ GPU dùng chung (shared) 142 MiB > 128 MiB trong pha select (cảnh báo).", "Chỉ cảnh báo; VRAM tổng luôn dưới cổng 7.7 GB."),
    ("2026-11-13", "E2 (DoRA, ~1.9 s/bước) dừng ở 1500/4000 khi hết giờ phiên 3.", "Resume từ `state.pt` ở phiên 4, đủ 4000."),
    ("2026-11-15 02:0x", "Brief phiên 4 có `-Until` đã qua (2026-11-14T10:00).", "Chạy với 2026-11-15T10:00 (cùng giờ, sáng kế tiếp), ghi trong report P4."),
    ("2026-11-15", "SAC chặn `matplotlib\\_path.pyd` (hash KHỚP RECORD: chặn theo reputation, không phải bit-flip; 27 053 file sạch).",
     "Không tắt SAC; hình mới vẽ SVG bằng thư viện chuẩn (`svg_figs.py`), strip bằng PIL. vlm_venv không có matplotlib."),
    ("2026-11-15", "TEST_LOG #20 / #21 ghi nhãn \"P6 S4\" (mẫu dòng của phiên 4 trong `N152-Model`), đúng ra là phiên 5a.",
     "Không sửa TEST_LOG (quy tắc); mẫu đổi thành `P6 $Session` từ phiên 5b."),
    ("2026-11-13 / 11-15", "E4 (rank 32) bị cắt ở 1000 (P4) và 3000 (P5a) khi hết giờ.", "Resume ở P5b → 4000."),
]

# ---------------------------------------------------------------- report
def limitations():
    return ["- **Rò rỉ khung kề**: night152 có 54 ảnh gần trùng (±3 khung) với MSRS-train; ThermalGen đã train trên MSRS-train → night152-clean (n = 98) là bảng tin cậy hơn.",
            "- **val30 thiếu lực**: 30 ảnh, hiệu ứng ~0.02 pearson không phát hiện được (I1: ns trên val30, rõ trên night152, D15).",
            "- **CI theo ảnh không chứa dao động seed** (D17): hai seed cùng cấu hình vẫn \"khác rõ\" ở DISTS/SSIM/LPIPS; mọi kết luận ablation một seed cần đọc kèm cột \"vượt dao động seed?\".",
            "- **B0 chỉ 1 seed**; F có 3 seed. So sánh F − B0 vẫn chứa dao động seed của B0.",
            "- **Tông lệch**: TherA (kể cả fine-tune) sáng/tối khác GT; PSNR/SSIM phạt nặng tông (E7 sáng hơn → PSNR −3.3). Metric cấu trúc (DISTS/LPIPS) và tương quan (pearson) ít nhạy tông hơn.",
            "- **n car nhỏ**: car có 41 (clean 34) vật thể nóng, 51 (32) không nóng → CI recall/FP rộng.",
            "- **person FP rate không đo được**: chỉ 8 (clean 6) person không nóng ở GT.",
            "- **z̄ cố định**: khởi tạo tối dùng một latent trung bình z̄ của train_night cho mọi ảnh.",
            "- **E7 chưa hội tụ hoàn toàn** ở 4000 bước (D19: không kéo lên 8000); báo như kết quả riêng.",
            "- Metric vật nóng chỉ ở 256 px (D8); KID trên 152/98 ảnh có phương sai lớn (± là std theo subset).",
            "- Ablation chỉ ở 4000 bước (D2); không eval EMA (D3)."]

def one_page(store, objrows):
    def g(st, lab, k):
        d = store.get((st, 256, lab), {}).get(k); return d
    def say(d, k):
        if not d: return "chưa có"
        v = "tốt hơn rõ" if d["verdict"] == "better" else "kém hơn rõ" if d["verdict"] == "worse" else "không khác rõ"
        f = (lambda x: f"{x:+.2f}") if k in ("psnr", "false_hot_per_img") else (lambda x: f"{x:+.3f}")
        return f"{f(d['mean'])} [{f(d['lo'])}, {f(d['hi'])}] ({v})"
    nF = len(F_SEEDS); nFV = len(FV_SEEDS); L = []
    L += ["## Tóm tắt 1 trang", "",
          f"**Câu hỏi.** Fine-tune TherA bằng LoRA trên ảnh đêm MSRS (517 ảnh) có cho ảnh nhiệt đêm tốt hơn model gốc và ThermalGen không? "
          f"Mô hình cuối **F** = LoRA rank 16, LR 2e-4, 4000 bước, palette NIGHT + khởi tạo tối ({nF} seed train). **FV** = F + mô tả VLM riêng từng ảnh lúc sinh ({nFV} seed; đăng ký trước, D15/D19).", "",
          "**Kết quả trên test (night152-clean, 98 ảnh không gần trùng train; @256; Δ [CI 95%], F/FV = trung bình seed theo ảnh):**", ""]
    Fl = f"F (TB {nF} seed)"; FVl = f"FV (TB {nFV} seed)"
    for ref, rl in ((NIGHT, "NIGHT + dk"), (VLM, "VLM night + dk"), (TG, "ThermalGen")):
        lab = f"{Fl} − {rl}"
        L.append(f"- F so với {rl}: pearson {say(g('clean', lab, 'pearson'), 'pearson')}; hot_frac {say(g('clean', lab, 'hot_frac'), 'hot_frac')}; "
                 f"DISTS {say(g('clean', lab, 'dists'), 'dists')}; PSNR {say(g('clean', lab, 'psnr'), 'psnr')}.")
    lab = f"{FVl} − F (TB cùng seed)"
    L.append(f"- FV so với F: pearson {say(g('clean', lab, 'pearson'), 'pearson')}; DISTS {say(g('clean', lab, 'dists'), 'dists')}; hot_frac {say(g('clean', lab, 'hot_frac'), 'hot_frac')}.")
    L.append(f"- I1 (B0 + VLM) so với B0: pearson {say(g('clean', 'I1 − B0_s6000', 'pearson'), 'pearson')}; DISTS {say(g('clean', 'I1 − B0_s6000', 'dists'), 'dists')}.")
    L.append(f"- F so với B0_s6000 (LR 1e-4, 6000 bước): pearson {say(g('clean', f'{Fl} − B0_s6000', 'pearson'), 'pearson')}; PSNR {say(g('clean', f'{Fl} − B0_s6000', 'psnr'), 'psnr')}.")
    # per-seed consistency of FV − F (sign agreement across seeds; data-driven, no fixed wording)
    def seeds_sign(k):
        ds = [store.get(("clean", 256, f"{m} − {m.replace('FV', 'F')}"), {}).get(k) for m in FV_SEEDS]; ds = [d for d in ds if d]
        if not ds: return "chưa có"
        pos = sum(d["mean"] > 0 for d in ds); nb = sum(d["verdict"] in ("better", "worse") for d in ds)
        return f"Δ > 0 ở {pos}/{len(ds)} seed, CI không chứa 0 ở {nb}/{len(ds)}"
    L.append(f"- FV − F theo từng seed (clean): pearson {seeds_sign('pearson')}; DISTS (Δ < 0 là tốt) {seeds_sign('dists')}.")
    ob = {(r["set"], r["model"], r["cls"]): r for r in objrows}
    def orc(m, cls): r = ob.get(("clean", m, cls)); return f"{r['recall']:.2f}" if r else "-"
    def grp(mem, cls):
        v = [ob[("clean", m, cls)]["recall"] for m in mem if ("clean", m, cls) in ob]
        return (f"{np.mean(v):.2f}" + (f" ± {np.std(v, ddof=1):.2f}" if len(v) > 1 else "")) if v else "-"
    nn = lambda cls: (ob.get(("clean", TG, cls)) or {}).get("n_pos", "?")
    L += ["", f"**Theo vật thể (clean; recall = tỉ lệ vật nóng ở GT được tô nóng; n vật thể nóng: person {nn('person')}, car {nn('car')}):** "
          f"person — F {grp(F_SEEDS, 'person')}, FV {grp(FV_SEEDS, 'person')}, B0 {orc('B0_s6000', 'person')}, ThermalGen {orc(TG, 'person')}, "
          f"NIGHT + dk {orc(NIGHT, 'person')}, VLM + dk {orc(VLM, 'person')}, E7 {orc('E7_s4000', 'person')}; "
          f"car — F {grp(F_SEEDS, 'car')}, FV {grp(FV_SEEDS, 'car')}, B0 {orc('B0_s6000', 'car')}, ThermalGen {orc(TG, 'car')}, "
          f"NIGHT + dk {orc(NIGHT, 'car')}, VLM + dk {orc(VLM, 'car')}, E7 {orc('E7_s4000', 'car')}. CI và paired: mục 4.", ""]
    # ablations: user decisions (D-numbers) + E4 read from summary_4000 (auto)
    s4 = {r["run"]: r for r in rd(P6 / "paired" / "summary_4000.csv")}; e4 = s4.get("E4")
    if e4 and e4.get("d_pearson"):
        e4s = ("E4 (rank 32) so với B0@4000: " + "; ".join(f"{k} {float(e4[f'd_{k}']):+.3f} ({'tốt hơn rõ' if e4[f'v_{k}'] == 'better' else 'kém hơn rõ' if e4[f'v_{k}'] == 'worse' else 'ns'})"
               for k in ("pearson", "hot_frac", "dists", "lpips")) + f"; vượt dao động seed: {e4.get('exceeds_seed') or '-'}.")
    else: e4s = "E4 (rank 32): chưa có select 4000."
    L += ["**Điều đã học từ ablation (val30; quyết định của người dùng D10–D17 + số tự động):** dữ liệu ĐÊM là yếu tố quyết định (DAY kém rõ, D13); "
          "LR 2e-4 ≈ train lâu hơn (D11, xác nhận trên test ở D18); E1 (min-SNR), E2 (DoRA), E6 (VLM lúc train), I1 không giữ như thành phần (D7, D10, D14). "
          f"{e4s} CI theo ảnh không chứa dao động seed train (D17) → đọc kèm cột \"vượt dao động seed?\" (mục 5).", ""]
    return L

def main():
    t0 = datetime.now()
    D = {(st, sz): load(st, sz) for st in SETS for sz in (256, 480)}
    store = {}; prow = []; mrow = []
    if not A.skip_objects: run_objects()
    oL, orow = objects_tables()
    figs = figures();
    secs = {}
    T = []
    for sz in (256, 480):
        for st in SETS:
            T += [f"### {SETNAME[st]} @ {sz} px" + ("" if sz == 256 else " (D8: không metric vật nóng)"), "",
                  "Ô: trung bình [CI 95% bootstrap theo ảnh]; F/FV: trung bình ± sd theo seed [CI của trung bình seed theo ảnh]; KID: trung bình ± std theo subset (F/FV: ± sd seed).", ""]
            T += main_table(D[(st, sz)], sz, mrow, st) + [""]
    Pt = []
    for sz in (256, 480):
        for st in SETS:
            Pt += [f"### {SETNAME[st]} @ {sz} px", "", "Ô: Δ = A − B [CI 95%]; ▲ tốt hơn rõ, ▼ kém hơn rõ (theo hướng tốt của metric).", ""]
            Pt += paired_table(D[(st, sz)], sz, st, store, prow) + [""]
    St = []
    for st in SETS:
        for sz in (256, 480): St += seed_table(D[(st, sz)], sz, st)
    figs += forest_test(store)
    sp, s_name = strip()
    for name, rows in (("main_table", mrow), ("paired_main", prow), ("objects_final", orow)):
        if rows:
            with open(FIN / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=list(dict.fromkeys(k for r in rows for k in r))); w.writeheader(); w.writerows(rows)
    PP.main()   # refresh paired/*.md (summary_4000 with seed column, seeds_F, e4)
    s4 = (P6 / "paired" / "summary_4000.md").read_text(encoding="utf-8").splitlines()[2:] if (P6 / "paired" / "summary_4000.md").exists() else []
    sf = (P6 / "paired" / "seeds_F.md").read_text(encoding="utf-8").splitlines()[2:] if (P6 / "paired" / "seeds_F.md").exists() else []
    e4 = (P6 / "paired" / "e4_vs_B0.md").read_text(encoding="utf-8").splitlines()[2:] if (P6 / "paired" / "e4_vs_B0.md").exists() else []
    op = P6 / "cpu" / "objects_paired_final" / "summary.md"
    R = ["# P6 — BÁO CÁO CUỐI (P6_FINAL_REPORT)", "", f"_Tự sinh bởi `thera_pid_kit/p6_final.py` lúc {datetime.now():%Y-%m-%d %H:%M} (phiên {A.session}). "
         "Tiếng Việt, thuật ngữ tiếng Anh. Không chọn gì theo night152._", ""]
    PP.main()   # paired/summary_4000.csv must be fresh before the 1-page summary (E4, seed column)
    R += one_page(store, orow)
    if NOTES: R += ["_Ghi chú nguồn dữ liệu: " + "; ".join(NOTES) + "._", ""]
    R += ["---", "## 1. Dòng thời gian P1–P5b", "", "### Sự cố và cách xử lý", "", "| khi nào | sự cố | xử lý |", "|---|---|---|"] + \
         [f"| {a} | {b} | {c} |" for a, b, c in INCIDENTS] + ["", "### Mốc hàng đợi (lọc từ `P6/logs/p6_phases.txt`)", ""] + timeline() + [""]
    R += ["## 2. Bảng chính: night152 và night152-clean", "",
          "Model: ThermalGen (L2e20, MSRS), TherA NIGHT std (khởi tạo chuẩn), NIGHT + dk (khởi tạo tối), VLM night + dk, B0_s6000 (LoRA LR 1e-4, bước 6000), "
          f"I1 = B0 + VLM per-image, **F** = E3b cấu hình ({', '.join(F_SEEDS)}), **FV** = F + VLM ({', '.join(FV_SEEDS)}), E7_s4000; 3 baseline. "
          "Mọi model dùng seed inference 42, DDIM100, CFG 3.5/1.5 (E7: khởi tạo chuẩn, rescale 0.7).", ""] + T
    R += ["## 3. Paired chính (full và clean)", ""] + Pt
    R += ["### Bảng seed trên test (F và FV)", "", "mean ± sd = trung bình và độ lệch chuẩn (ddof 1) của các trung bình seed.", ""] + St
    R += ["## 4. Theo vật thể (person / car; recall và FP rate)", ""] + oL
    if op.exists(): R += ["### Paired theo vật thể (cùng vật thể; cluster bootstrap theo ảnh 2000×)", "", op.read_text(encoding="utf-8").replace("# ", "#### ", 1).replace("\n## ", "\n##### "), ""]
    R += ["## 5. Ablation val30: tổng hợp select@4000", ""] + s4 + ["",
          "**Giải thích D17.** Khoảng tin cậy ở mọi bảng paired là bootstrap theo **ảnh**: nó đo độ bất định do chọn ảnh test, với model cố định. "
          "Nó **không** chứa dao động do seed train (thứ tự dữ liệu + khởi tạo LoRA). Ba seed của F (cùng cấu hình) cho thấy dao động này: "
          "pearson sd ≈ 0.005 / range ≈ 0.010, hot_frac range ≈ 0.030, DISTS range ≈ 0.005; hai seed vẫn \"khác rõ\" nhau ở DISTS/SSIM/LPIPS. "
          "Vì vậy một ablation một seed chỉ nên coi là vững khi |Δ| vượt range seed (cột \"vượt dao động seed?\"). Kết quả vững: **DAY** (mọi metric chính), "
          "**E3a** (pearson), **E7** (DISTS, LPIPS — theo hướng xấu). Lợi thế pearson của E3b so với B0@4000 phần lớn là seed; nhưng chiều Δ của F so với "
          "B0@4000 nhất quán ở cả 3 seed cho pearson, hot_frac, LPIPS (LPIPS tốt hơn rõ cả 3).", ""]
    if sf: R += ["### Seed của F trên val30", ""] + sf + [""]
    if e4: R += ["### Quỹ đạo E4 so với B0 (monitor val12 và val loss từng mốc)", ""] + e4 + [""]
    R += ["## 6. Hình", "", "Hình hội tụ (SVG, thư viện chuẩn; matplotlib bị SAC chặn):", ""] + \
         [f"- `figures/final/{p.name}`" for p in figs] + ["- `figures/forest_vs_B0_4000.svg` (forest val30 vs B0@4000)", ""]
    R += ["## 7. Strip định tính", "", f"`figures/final/{sp.name}`: 6 ảnh night152-clean theo luật cố định (sắp theo tên, lấy mỗi 16 ảnh: {', '.join(s_name)}). "
          "Cột: " + ", ".join(c for c, _ in STRIP_COLS) + ". Ảnh nhiệt hiển thị xám, không chỉnh tông.", "", f"![strip](figures/final/{sp.name})", ""]
    R += ["## 8. Hyperparameter mọi run (từ config.json; s/bước và VRAM từ train_log.csv)", "",
          "Chung: AdamW (wd 0), clip 1.0, fp16 autocast + GradScaler, base fp16 / LoRA fp32, LoRA trên to_q/k/v/out (E7: + conv), val30 nhiễu cố định, p_drop txt/img/both 0.05.", ""] + hparams() + [""]
    dec = (P6 / "DECISIONS.md").read_text(encoding="utf-8")
    tl = (P6 / "TEST_LOG.md").read_text(encoding="utf-8")
    R += ["## 9. DECISIONS, TEST_LOG, hạn chế", "", "### Hạn chế", ""] + limitations() + ["",
          "### DECISIONS.md (D1–D19, nguyên văn)", "", dec.replace("\n# ", "\n#### ").replace("\n## ", "\n#### "), "",
          "### TEST_LOG.md (nguyên văn)", "",
          "_Ghi chú: dòng #20 (F_N152) và #21 (FV_N152) ghi nhãn \"P6 S4\" do mẫu dòng còn để cứng nhãn phiên 4; đúng là phiên 5a. TEST_LOG không sửa._", "",
          tl.replace("\n# ", "\n#### ", 1) if not tl.startswith("# ") else "#### " + tl[2:], ""]
    R += [f"---\n_p6_final.py chạy {(datetime.now() - t0).total_seconds():.0f} s._"]
    (P6 / "P6_FINAL_REPORT.md").write_text("\n".join(R), encoding="utf-8")
    print(f"P6_FINAL_REPORT.md written; figures {len(figs)}; F seeds {F_SEEDS}; FV seeds {FV_SEEDS}")

if __name__ == "__main__":
    main()
