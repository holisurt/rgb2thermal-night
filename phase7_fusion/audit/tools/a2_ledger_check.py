#!/usr/bin/env python
"""CP0+ A2 (V17): parse FROZEN_LEDGER_v1 §3-§4.8 tables and compare every number with the raw source files.
Output: checkpoints\\ledger_check.csv, checkpoints\\ledger_ci_fill.csv. Read-only on sources.
Tolerance: |diff| <= 0.0015 (PSNR, false hot: <= 0.015). Ledger values are rounded; raw values are rounded the same way
only for display, the diff uses raw full precision."""
import csv, json, re
from pathlib import Path
import numpy as np

LED = Path(r"W:\RGB2Thermal\FROZEN\v1\FROZEN_LEDGER_v1_12-12.md")
FR = Path(r"W:\RGB2Thermal\P4\P5\fusion_region"); P5R = Path(r"W:\RGB2Thermal\P4\P5\results"); P6 = Path(r"W:\RGB2Thermal\P4\P6")
CK = Path(r"W:\RGB2Thermal\checkpoints")
AN = json.loads((FR / "analysis.json").read_text(encoding="utf-8"))
PAIRED = list(csv.DictReader(open(FR / "objects_paired" / "paired.csv", encoding="utf-8")))
OBJ = list(csv.DictReader(open(FR / "objects_v2" / "per_object_v2.csv", encoding="utf-8")))
MOD = {"TG": "ThermalGen", "A": "TherA_NIGHT_darkinit", "B": "TherA_VLM4b_night_darkinit"}
COL = {"pearson": "pearson", "mef1-st": "mef1_stretch", "hot_frac": "hot_frac", "hot_z_med": "hot_z_med", "hot_prec": "hot_precision",
       "false hot": "false_hot_per_img", "dists": "dists", "lpips": "lpips", "psnr": "psnr", "psnr (db)": "psnr", "ssim": "ssim",
       "kept": "c_kept", "leak": "c_leak", "hall": "c_hall", "lost": "c_lost", "độ sáng": "mean_int", "người": "rec_person",
       "xe": "rec_car"}
SETS = {"night152": "night152", "night152-clean": "night152-clean", "clean": "night152-clean"}
rows, ci_fill = [], []


def num(s):
    """'+0,129 [+0,074; +0,183]' -> (0.129, 0.074, 0.183); '0,568' -> (0.568, None, None)"""
    s = s.replace("**", "").replace("−", "-").replace("–", "-").replace("(ns)", "").strip()
    vals = re.findall(r"[-+]?\d+(?:,\d+)?", s)
    dec = len(vals[0].split(",")[1]) if vals and "," in vals[0] else 0
    vals = [float(v.replace(",", ".")) for v in vals]
    if not vals:
        return None
    return (vals[0], vals[1] if len(vals) > 2 else None, vals[2] if len(vals) > 2 else None, dec)


def tol(metric):
    return 0.015 if ("psnr" in metric or "false_hot" in metric) else 0.0015


def add(sec, row, metric, led, raw, src, field, dec=None):
    if led is None:
        return
    if raw is None or (isinstance(raw, float) and raw != raw):
        rows.append([sec, row, metric, led, "", "", src, field, "NO_SOURCE"]); return
    d = abs(led - raw)
    st = "MATCH" if d <= tol(metric) + 1e-12 else "MISMATCH"
    if st == "MISMATCH" and dec and d <= 0.5 * 10 ** (-dec) + 1e-9:
        st = "MATCH_ROUNDING"   # exceeds the strict tolerance only because the ledger prints fewer decimals
    rows.append([sec, row, metric, led, f"{raw:.6f}", f"{d:.6f}", src, field, st])


def tables(text, header_start):
    """yield (heading_context, header_cells, row_cells) for every markdown table after a line starting with header_start"""
    lines = text.splitlines(); ctx = ""
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("**") or l.startswith("#"):
            ctx = l
        if l.startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("|---"):
            hdr = [c.strip() for c in l.strip().strip("|").split("|")]
            j = i + 2; body = []
            while j < len(lines) and lines[j].startswith("|"):
                body.append([c.strip() for c in lines[j].strip().strip("|").split("|")]); j += 1
            yield ctx, hdr, body
            i = j; continue
        i += 1


def section(text, a, b):
    s = text.index(a); e = text.index(b, s + 1) if b else len(text)
    return text[s:e]


def obj_rec(setname, model, cls):
    r = AN[setname]["objects"][model][cls]; return r[0]


def paired_obj(setname, cls, A, B):
    for r in PAIRED:
        if r["set"] == setname and r["cls"] == cls and r["metric"] == "recall" and r["A"] == A and r["B"] == B:
            return float(r["delta"]), float(r["lo"]), float(r["hi"])
    return None


def main():
    T = LED.read_text(encoding="utf-8")
    # ---------------- §4.4 absolute
    s44 = section(T, "### 4.4", "### 4.5")
    for ctx, hdr, body in tables(s44, "|"):
        setname = "night152-clean" if "clean" in ctx else "night152"
        for r in body:
            name = r[0].replace("*", "").strip(); model = MOD.get(name, name)
            for h, c in zip(hdr[1:], r[1:]):
                m = COL.get(h.lower()); v = num(c)
                if not m or v is None:
                    continue
                if m.startswith("rec_"):
                    raw = obj_rec(setname, model, m[4:]); src = "fusion_region\\analysis.json"; fld = f"{setname}/objects/{model}/{m[4:]}"
                else:
                    raw = AN[setname]["abs"][model][m][0]; src = "fusion_region\\analysis.json"; fld = f"{setname}/abs/{model}/{m}"
                add(f"4.4 {setname}", name, m, v[0], raw, src, fld, v[3])
    # ---------------- §4.5 paired vs TG
    s45 = section(T, "### 4.5", "### 4.6")
    for ctx, hdr, body in tables(s45, "|"):
        setname = "night152-clean" if "clean" in ctx else "night152"
        for r in body:
            name = r[0].replace("*", "").strip()
            for h, c in zip(hdr[1:], r[1:]):
                m = COL.get(h.lower()); v = num(c)
                if not m or v is None:
                    continue
                if m.startswith("rec_"):
                    raw = paired_obj(setname, m[4:], name, "ThermalGen"); src = "fusion_region\\objects_paired\\paired.csv"; fld = f"{setname}/{m[4:]}/{name}-ThermalGen"
                else:
                    raw = AN[setname]["pairs"][f"{name} − TG"][m]; src = "fusion_region\\analysis.json"; fld = f"{setname}/pairs/{name} − TG/{m}"
                add(f"4.5 {setname}", f"{name} − TG", f"Δ{m}", v[0], raw[0], src, fld, v[3])
                if v[1] is not None:
                    add(f"4.5 {setname}", f"{name} − TG", f"Δ{m} CI_lo", v[1], raw[1], src, fld, v[3])
                    add(f"4.5 {setname}", f"{name} − TG", f"Δ{m} CI_hi", v[2], raw[2], src, fld, v[3])
                else:
                    ci_fill.append([f"4.5 {setname}", f"{name} − TG", f"Δ{m}", f"{raw[0]:+.4f}", f"{raw[1]:+.4f}", f"{raw[2]:+.4f}", src, fld])
    # ---------------- §4.6
    s46 = section(T, "### 4.6", "### 4.7")
    for ctx, hdr, body in tables(s46, "|"):
        for r in body:
            name = r[0].replace("*", "").strip()          # "R2-B − B"
            A, B = [x.strip() for x in name.split("−")]
            for h, c in zip(hdr[1:], r[1:]):
                m = COL.get(h.lower()); v = num(c)
                if not m or v is None:
                    continue
                if m.startswith("rec_"):
                    raw = paired_obj("night152", m[4:], A, MOD.get(B, B)); src = "fusion_region\\objects_paired\\paired.csv"; fld = f"night152/{m[4:]}/{A}-{MOD.get(B, B)}"
                else:
                    raw = AN["night152"]["pairs"][f"{A} − {B}"][m]; src = "fusion_region\\analysis.json"; fld = f"night152/pairs/{A} − {B}/{m}"
                if raw is None:
                    add("4.6 night152", name, f"Δ{m}", v[0], None, src, fld); continue
                add("4.6 night152", name, f"Δ{m}", v[0], raw[0], src, fld, v[3])
                if v[1] is not None:
                    add("4.6 night152", name, f"Δ{m} CI_lo", v[1], raw[1], src, fld, v[3])
                    add("4.6 night152", name, f"Δ{m} CI_hi", v[2], raw[2], src, fld, v[3])
                else:
                    ci_fill.append(["4.6 night152", name, f"Δ{m}", f"{raw[0]:+.4f}", f"{raw[1]:+.4f}", f"{raw[2]:+.4f}", src, fld])
    # ---------------- §4.7 ceiling ratio
    s47 = section(T, "### 4.7", "### 4.8")
    for ctx, hdr, body in tables(s47, "|"):
        for r in body:
            name = r[0].replace("*", "").strip(); a, b = [num(x)[0] for x in r[1].replace("*", "").split("/")]
            for setname, v in (("night152", a), ("night152-clean", b)):
                raw = AN[setname]["ceiling"][name]
                rows.append(["4.7", name, f"ceiling_ratio {setname}", v, f"{raw:.6f}", f"{abs(v - raw):.6f}", "fusion_region\\analysis.json",
                             f"{setname}/ceiling/{name}", "MATCH" if abs(v - raw) <= 0.005 + 1e-12 else "MISMATCH"])
    # ---------------- §4.3 union recall
    s43 = section(T, "### 4.3", "### 4.4")
    cur = None
    for ctx, hdr, body in tables(s43, "|"):
        for r in body:
            if r[0]:
                cur = "night152-clean" if r[0].startswith("clean") else "night152"
            S = r[1]; model = MOD[S]
            for col, cls in ((2, "person"), (4, "car")):
                tg, src_, un = [num(x)[0] for x in r[col].split("/")]
                add(f"4.3 {cur}", f"{S}", f"rec_{cls} TG", tg, obj_rec(cur, "ThermalGen", cls), "fusion_region\\analysis.json", f"{cur}/objects/ThermalGen/{cls}")
                add(f"4.3 {cur}", f"{S}", f"rec_{cls} source", src_, obj_rec(cur, model, cls), "fusion_region\\analysis.json", f"{cur}/objects/{model}/{cls}")
                add(f"4.3 {cur}", f"{S}", f"rec_{cls} union", un, AN[cur]["union"][S][cls][0], "fusion_region\\analysis.json", f"{cur}/union/{S}/{cls}")
            # persons seen only by the source
            by = {}
            for o in OBJ:
                if o["cls"] != "person" or o["gt_hot"] != "True" or (cur == "night152-clean" and o["clean"] != "True"):
                    continue
                by.setdefault((o["stem"], o["obj"]), {})[o["model"]] = o["pred_hot"] == "True"
            only = sum(1 for d in by.values() if d.get(model) and not d.get("ThermalGen"))
            v = num(r[3])[0]
            rows.append([f"4.3 {cur}", S, "n_person_only_source", v, only, abs(v - only), "fusion_region\\objects_v2\\per_object_v2.csv",
                         "count gt_hot & pred_hot(S) & !pred_hot(TG)", "MATCH" if v == only else "MISMATCH"])
    # ---------------- §4.2 Phase 5 (night152 256)
    s42 = section(T, "### 4.2", "### 4.3")
    v1 = json.loads((P5R / "fusion_night152_256" / "summary.json").read_text(encoding="utf-8"))
    v2 = json.loads((P5R / "fusion_night152_darkinit_256" / "summary.json").read_text(encoding="utf-8"))
    RM = {"F0": (v1, "F0", "fusion_night152_256"), "F1": (v1, "F1", "fusion_night152_256"), "F2 v1": (v1, "F2", "fusion_night152_256"),
          "F4 v1": (v1, "F4", "fusion_night152_256"), "F2 v2": (v2, "F2", "fusion_night152_darkinit_256"),
          "F4 v2": (v2, "F4", "fusion_night152_darkinit_256"), "RGB xám": (v1, "BL_RGBgray", "fusion_night152_256")}
    for ctx, hdr, body in tables(s42, "|"):
        if hdr[0] != "":
            continue
        for r in body:
            name = r[0].strip(); sm, key, src = RM[name]
            for h, c in zip(hdr[1:], r[1:]):
                m = COL.get(h.lower()); v = num(c)
                if not m or v is None:
                    continue
                add("4.2 night152", name, m, v[0], sm["models"][key][m][0], f"P5\\results\\{src}\\summary.json", f"models/{key}/{m}[0]", v[3])
    kid = re.search(r"KID: (.*)", s42).group(1)
    for part in kid.split("·"):
        nm, val = part.strip().rsplit(" ", 1); nm = nm.strip()
        if nm == "F2":   # ledger KID line says just "F2" (ambiguous v1/v2: 0.0303 vs 0.0303) -> checked against v1
            nm = "F2 v1"
        sm, key, src = RM[nm]
        add("4.2 KID", nm, "kid", num(val)[0], sm["models"][key]["kid"][0], f"P5\\results\\{src}\\summary.json", f"models/{key}/kid[0]")
    # Δ vs F0 (computed from the absolute means, plus the paired entry if present)
    for name, sm, key, m, led in (("F4 v2", v2, "F4", "mef1_stretch", 0.011), ("F4 v2", v2, "F4", "pearson", 0.006),
                                  ("F4 v2", v2, "F4", "hot_frac", 0.008), ("F4 v2", v2, "F4", "hot_z_med", -0.030),
                                  ("F2 v1", v1, "F2", "hot_frac", 0.014), ("F2 v1", v1, "F2", "mef1_stretch", -0.047),
                                  ("F2 v1", v1, "F2", "dists", 0.059), ("F2 v1", v1, "F2", "c_lost", 0.097)):
        pr = sm.get("pairs", {}).get(f"{key}-F0", {}).get(m)
        raw = pr[0] if isinstance(pr, list) else sm["models"][key][m][0] - sm["models"]["F0"][m][0]
        add("4.2 Δ vs F0", name, f"Δ{m}", led, raw, "P5\\results\\fusion_night152_*256\\summary.json", f"pairs/{key}-F0/{m}" if pr else "abs diff")
        if isinstance(pr, list):
            ci_fill.append(["4.2 Δ vs F0", name, f"Δ{m}", f"{pr[0]:+.4f}", f"{pr[1]:+.4f}", f"{pr[2]:+.4f}", "P5\\results\\fusion_night152_*_256\\summary.json", f"pairs/{key}-F0/{m}"])
    # ---------------- §4.1
    ex = json.loads((P6 / "final" / "eval_extra_clean_256" / "summary.json").read_text(encoding="utf-8"))
    add("4.1 clean", "TherA gốc", "pearson", 0.068, ex["models"]["TherA_NIGHT"]["pearson"][0], "P6\\final\\eval_extra_clean_256\\summary.json", "models/TherA_NIGHT/pearson")
    add("4.1 clean", "TherA gốc", "psnr", 10.5, ex["models"]["TherA_NIGHT"]["psnr"][0], "P6\\final\\eval_extra_clean_256\\summary.json", "models/TherA_NIGHT/psnr", 1)
    add("4.1 clean", "TherA gốc", "mean_int", 78.4, ex["models"]["TherA_NIGHT"]["mean_int"][0], "P6\\final\\eval_extra_clean_256\\summary.json", "models/TherA_NIGHT/mean_int", 1)
    add("4.1 clean", "A", "pearson", 0.322, AN["night152-clean"]["abs"][MOD["A"]]["pearson"][0], "fusion_region\\analysis.json", "night152-clean/abs/A/pearson")
    add("4.1 clean", "A", "psnr", 21.4, AN["night152-clean"]["abs"][MOD["A"]]["psnr"][0], "fusion_region\\analysis.json", "night152-clean/abs/A/psnr", 1)
    add("4.1 clean", "A", "mean_int", 23.3, AN["night152-clean"]["abs"][MOD["A"]]["mean_int"][0], "fusion_region\\analysis.json", "night152-clean/abs/A/mean_int", 1)
    add("4.1 clean", "GT", "mean_int", 18.5, ex["set"]["gt_ref"]["mean_int"], "P6\\final\\eval_extra_clean_256\\summary.json", "set/gt_ref/mean_int", 1)
    # ---------------- §4.8 FV (3 seeds, clean 256) and R2-B
    fv = {}
    for k in range(3):
        sj = json.loads((P6 / "n152" / f"FV_s{k}" / "eval_clean_256" / "summary.json").read_text(encoding="utf-8"))
        name = [m for m in sj["models"] if m.startswith("FV")]
        fv[k] = sj["models"][name[0]] if name else None
    objf = list(csv.DictReader(open(P6 / "cpu" / "objects_v2_final" / "summary_v2.csv", encoding="utf-8")))
    def fv_rec(cls):
        v = [float(r["rec"]) for r in objf if r["set"] == "night152-clean" and r["cls"] == cls and r["model"].startswith("FV_s")]
        return float(np.mean(v)) if len(v) == 3 else None
    for m, led in (("pearson", 0.498), ("hot_frac", 0.607), ("false_hot_per_img", 3.61), ("dists", 0.226), ("psnr", 23.42)):
        raw = float(np.mean([fv[k][m][0] for k in range(3)])) if all(fv.values()) else None
        add("4.8 clean", "FV (mean 3 seeds)", m, led, raw, "P6\\n152\\FV_s{0,1,2}\\eval_clean_256\\summary.json", f"models/FV*/{m} mean")
    add("4.8 clean", "FV (mean 3 seeds)", "rec_person", 0.667, fv_rec("person"), "P6\\cpu\\objects_v2_final\\summary_v2.csv", "rec night152-clean person FV_s0..2 mean")
    add("4.8 clean", "FV (mean 3 seeds)", "rec_car", 0.539, fv_rec("car"), "P6\\cpu\\objects_v2_final\\summary_v2.csv", "rec night152-clean car FV_s0..2 mean")
    for m, led in (("pearson", 0.599), ("hot_frac", 0.677), ("false_hot_per_img", 3.35), ("dists", 0.204), ("psnr", 26.69)):
        add("4.8 clean", "R2-B", m, led, AN["night152-clean"]["abs"]["R2-B"][m][0], "fusion_region\\analysis.json", f"night152-clean/abs/R2-B/{m}")
    add("4.8 clean", "R2-B", "rec_person", 0.652, obj_rec("night152-clean", "R2-B", "person"), "fusion_region\\analysis.json", "objects")
    add("4.8 clean", "R2-B", "rec_car", 0.794, obj_rec("night152-clean", "R2-B", "car"), "fusion_region\\analysis.json", "objects")
    # ---------------- §3 / §2 numeric [F*]
    import torch
    z = torch.load(r"W:\RGB2Thermal\P4\P5\core_sanity\overfit\train_night_latent_mean.pt", map_location="cpu")["channel_mean"].tolist()
    for i, led in enumerate((-0.727, -1.650, 0.633, 0.768)):
        add("3 dark init", "zbar", f"zbar[{i}]", led, z[i], "P5\\core_sanity\\overfit\\train_night_latent_mean.pt", "channel_mean")
    try:
        sch = json.loads(Path(r"W:\RGB2Thermal\P4\TherA\weights\stable-diffusion\scheduler\scheduler_config.json").read_text(encoding="utf-8"))
        from diffusers import DDIMScheduler
        s = DDIMScheduler.from_config(sch); s.set_timesteps(100)
        t0 = int(s.timesteps[0]); ab = float(s.alphas_cumprod[t0])
        add("3 dark init", f"sqrt(abar) at t={t0}", "sqrt_abar", 0.072, ab ** 0.5, "TherA weights\\stable-diffusion\\scheduler\\scheduler_config.json (DDIM100)", f"t0={t0}, abar={ab:.6f}")
    except Exception as e:  # noqa
        rows.append(["3 dark init", "sqrt(abar) t≈991", "sqrt_abar", 0.072, "", "", f"ERR {e!r}"[:120], "", "NO_SOURCE"])
    # GT-hot object counts (§2)
    for setname, keep in (("night152", None), ("night152-clean", True)):
        for cls, led in (("person", 295 if keep is None else 181), ("car", 41 if keep is None else 34)):
            raw = AN[setname]["objects"]["ThermalGen"][cls][1]
            rows.append(["2 EVAL-v1", setname, f"n_gt_hot_{cls}", led, raw, abs(led - raw), "fusion_region\\analysis.json", f"{setname}/objects/ThermalGen/{cls}[1]", "MATCH" if led == raw else "MISMATCH"])
    with open(CK / "ledger_check.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["ledger_section", "row", "metric", "value_ledger", "value_raw", "abs_diff", "source_file", "field", "status"]); w.writerows(rows)
    with open(CK / "ledger_ci_fill.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["ledger_section", "row", "metric", "delta", "ci_lo", "ci_hi", "source_file", "field"]); w.writerows(ci_fill)
    from collections import Counter
    c = Counter(r[-1] for r in rows); print("ledger_check:", dict(c), "ci_fill rows:", len(ci_fill))
    for r in rows:
        if r[-1] != "MATCH":
            print("  ", r)


if __name__ == "__main__":
    main()
