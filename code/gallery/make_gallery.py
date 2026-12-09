#!/usr/bin/env python
"""Gallery zip of representative results on night152-clean (98 MSRS night test images, 256 px) for the partner.

Reads EXISTING outputs only: no model is run, no image is generated, no metric is recomputed for the report.
  * Per-image numbers under each cell are copied from the per_image.csv files written by diag_eval_v2.py.
  * 05 uses z / hot states from P6/cpu/objects_v2_final/per_object_v2.csv (p6_objects_v2.py); only the object mask is
    rebuilt for drawing (same crop_box + NEAREST resize + ndi.label as p6_objects_v2.py; area is checked against the CSV).
  * 06 calls hot_blobs / hot_z of diag_eval_v2.py (the pred-blob rule of hot_precision / false_hot_per_img).
  * 07 rebuilds the kept/leak/hall/lost masks with auto_canny / dil of struct_eval.py (three_way() only returns
    fractions); every mask set is checked against three_way() and against the c_* columns of the CSV.
  * Verification only: the Pearson of every shown (pred, GT) pair is recomputed with diag_eval_v2.pear and compared to
    the CSV value, to prove that no image is shifted; it is not displayed.
Image choice is rule-based with a fixed seed (SEED); the rules are written into 00_DOC_TRUOC/README.md.

  W:\\RGB2Thermal\\P4\\TherA\\.venv\\Scripts\\python.exe make_gallery.py --out <staging dir> --zip <zip> --meta <meta.json>
"""
import os
for _k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import argparse, csv, datetime, hashlib, html, json, math, re, shutil, sys, zipfile
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

cv2.setNumThreads(1)
SEED = 20261209
TOL = 2                     # edge tolerance of the 256-px evaluation (diag_eval_v2 --tol default)
HOT_Z = 0.25                # hot threshold of diag_eval_v2 / p6_objects_v2
LIGHT_THR, LIGHT_AREA, LIGHT_MIN = 230, 4, 3   # "strong lights" selection heuristic on the RGB (not a metric)
OBJ_MIN_AREA_PREF = 60      # 05: prefer objects >= 60 px (at 256 px) so the crop is readable
RELEASE = "https://github.com/holisurt/rgb2thermal-night/releases/tag/v0.6-night-lora"

# ----------------------------------------------------------------------------------------------------------- paths
def init_paths(root):
    global ROOT, P4, P5, P6, MS, KIT, SEG
    ROOT = Path(root); P4 = ROOT / "P4"; P5 = P4 / "P5"; P6 = P4 / "P6"; MS = P4 / "C1" / "msrs"
    KIT = P4 / "thera_pid_kit"
    SEG = ROOT / "ThermalGen" / "datasets_raw" / "MSRS" / "test" / "Segmentation_labels"

def rel(p):
    """Project-relative POSIX path (no drive letter / user path in the zip)."""
    try:
        return Path(p).relative_to(ROOT).as_posix()
    except ValueError:
        return Path(p).name

def make_cfg():
    n = P6 / "n152"; fu = P5 / "fusion" / "night152_darkinit"
    C = {
        "RGB": ("RGB", MS / "rgb_all", None, "Ảnh đầu vào RGB ban đêm (crop vuông C1)"),
        "GT": ("GT", MS / "ir_all", None, "Ảnh nhiệt thật (MSRS)"),
        "TherA_goc": ("TherA gốc", P4 / "runs" / "thera_matched_msrs_s42", "TherA_NIGHT",
                      "TherA bản phát hành, palette NIGHT, khởi tạo chuẩn"),
        "dk": ("+dk", P5 / "runs" / "thera_NIGHT_darkinit_night152_s42", "TherA_NIGHT_darkinit",
               "TherA gốc + khởi tạo tối (dark init) lúc inference"),
        "dk_VLM": ("+dk+VLM", P5 / "runs" / "thera_vlm4b_night_darkinit_night152_s42", "TherA_VLM4b_night_darkinit",
                   "+dk + đặc trưng VLM (LLaVA 4-bit) với prompt ban đêm, riêng từng ảnh"),
        "F": ("F", n / "F_s0" / "pred", "F_s0", "+dk + LoRA đêm (r16, LR 2e-4, 4000 bước); seed 0 = run E3b"),
        "F_s1": ("F seed 1", n / "F_s1" / "pred", "F_s1", "F, seed train 1"),
        "F_s2": ("F seed 2", n / "F_s2" / "pred", "F_s2", "F, seed train 2"),
        "FV": ("FV", n / "FV_s0" / "pred", "FV_s0", "F + VLM (seed 0): MÔ HÌNH CUỐI"),
        "FV_s1": ("FV seed 1", n / "FV_s1" / "pred", "FV_s1", "FV, seed train 1"),
        "FV_s2": ("FV seed 2", n / "FV_s2" / "pred", "FV_s2", "FV, seed train 2"),
        "ThermalGen": ("ThermalGen", P4 / "runs" / "thermalgen_L2e20_msrsN_s42", "ThermalGen",
                       "ThermalGen (NeurIPS 2025, checkpoint MSRS), mốc so sánh; output gốc 256 px"),
        "B0": ("B0", n / "B0_s6000" / "pred", "B0_s6000", "(phụ) +dk + LoRA LR 1e-4, bước 6000"),
        "I1": ("I1", n / "I1_s6000" / "pred", "I1_s6000", "(phụ) B0 + VLM"),
        "E7": ("E7", n / "E7_s4000" / "pred", "E7_s4000", "(phụ) zero-terminal-SNR + v-prediction, bước 4000"),
        "FU_F0": ("F0: TG phóng to", fu / "F0", "F0", "(fusion vòng 2) ThermalGen phóng bicubic lên 480 px, không fusion"),
        "FU_F1": ("F1: dẫn hướng RGB", None, None, "(fusion) guided filter theo RGB: KHÔNG chạy ở vòng 2"),
        "FU_F2": ("F2: dẫn hướng TherA", fu / "F2", "F2", "(fusion vòng 2) guided filter, guide = TherA + dk"),
        "FU_F3": ("F3: Laplacian", None, None, "(fusion) Laplacian pyramid: không cấu hình nào đạt luật chọn, không có output"),
        "FU_F4": ("F4: Laplacian có cổng", fu / "F4", "F4", "(fusion vòng 2) Laplacian có cổng cạnh, guide = TherA + dk"),
    }
    return {k: dict(label=v[0], dir=v[1], model=v[2], meaning=v[3]) for k, v in C.items()}

# ------------------------------------------------------------------------------------------------------- loading
def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")

def fmt(v, d):
    return "n/a" if v != v else f"{v:.{d}f}"

def load_metrics(stems):
    files = [P6 / "final" / "eval_extra_clean_256" / "per_image.csv"]
    files += [P6 / "n152" / r / "eval_clean_256" / "per_image.csv"
              for r in ("FV_s0", "FV_s1", "FV_s2", "F_s0", "F_s1", "F_s2", "E7_s4000")]
    files += [P5 / "results" / "fusion_night152_darkinit_256" / "per_image.csv"]
    M, dup = {}, 0.0
    for f in files:
        with open(f, encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                if r["name"] not in stems:
                    continue
                k = (r["model"], r["name"])
                if k in M and k[0] in USED_MODELS:   # same shown model scored in several eval runs -> must agree
                    for col in ("pearson", "hot_frac", "false_hot_per_img", "c_lost"):
                        a, b = fnum(M[k].get(col)), fnum(r.get(col))   # fusion CSV predates the P2c columns
                        if (a == a) != (b == b):
                            dup = float("inf")
                        elif a == a:
                            dup = max(dup, abs(a - b))
                elif k not in M:
                    M[k] = r
    return M, dup, [rel(f) for f in files]

def load_objects():
    f = P6 / "cpu" / "objects_v2_final" / "per_object_v2.csv"
    O = {}
    with open(f, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            k = (r["stem"], r["cls"], int(r["obj"]))
            o = O.setdefault(k, dict(stem=r["stem"], cls=r["cls"], obj=int(r["obj"]), area=int(r["area"]),
                                     clean=r["clean"] == "True", z_gt=float(r["z_gt"]),
                                     gt_hot=r["gt_hot"] == "True", z={}, hot={}))
            o["z"][r["model"]] = float(r["z_pred"]); o["hot"][r["model"]] = r["pred_hot"] == "True"
    return O, rel(f)

# ------------------------------------------------------------------------------------------------------- display
_CACHE, MISSING, CHECKS = {}, set(), {"pearson": [], "hot_overlay": [], "edges": [], "obj_area": []}

def src(cfg, s):
    d = CFG[cfg]["dir"]
    if d is None:
        return None
    p = d / f"{s}.png"
    return p if p.exists() else None

def gray(cfg, s, size):
    k = (cfg, s, size)
    if k not in _CACHE:
        p = src(cfg, s)
        if p is None:
            MISSING.add((cfg, s))
        _CACHE[k] = None if p is None else load_gray(p, size)
    return _CACHE[k]

def rgb_disp(s, size):
    return np.asarray(Image.open(src("RGB", s)).convert("RGB").resize((size, size), Image.BICUBIC), dtype=np.uint8)

def stretch_params(s, size):
    g = gray("GT", s, size).astype(np.float64)
    lo, hi = float(np.percentile(g, 1)), float(np.percentile(g, 99.5))
    return lo, max(hi, lo + 1.0)

def show(x, mode, prm):
    if mode == "raw":
        y = x
    else:
        lo, hi = prm
        y = np.clip(np.rint((x.astype(np.float64) - lo) / (hi - lo) * 255), 0, 255).astype(np.uint8)
    if mode == "inferno":
        return np.ascontiguousarray(cv2.applyColorMap(y, cv2.COLORMAP_INFERNO)[..., ::-1])
    return np.ascontiguousarray(np.repeat(y[..., None], 3, 2))

def met(cfg, s, col):
    r = M.get((CFG[cfg]["model"], s))
    return fnum(r.get(col)) if r else float("nan")

def verify_pair(cfg, s):
    """Proof that file <-> GT <-> CSV row match: recompute Pearson at 256 px and compare with the CSV (not shown)."""
    if any(c[0] == cfg and c[1] == s for c in CHECKS["pearson"]):
        return
    p, g = gray(cfg, s, 256), gray("GT", s, 256)
    if p is None:
        return
    r = pear(p.astype(np.float64), g.astype(np.float64))
    CHECKS["pearson"].append((cfg, s, r, met(cfg, s, "pearson")))

def mode_line(mode, prm):
    if mode == "raw":
        return "hiển thị: raw (giá trị gốc 0–255, không chỉnh)"
    t = f"hiển thị: stretch chung cả hàng, tính từ GT: [{prm[0]:.0f}, {prm[1]:.0f}] → [0, 255] (p1–p99.5 của GT); RGB không giãn"
    return t + ("; colormap inferno" if mode == "inferno" else "")

def cell(cfg, s, size, mode, prm, label=None, sub=None):
    lab = label or CFG[cfg]["label"]
    if cfg == "RGB":
        return dict(label=lab, img=rgb_disp(s, size), sub=sub if sub is not None else ["ảnh đầu vào"])
    x = gray(cfg, s, size)
    if x is None:
        return dict(label=lab, img=None, sub=sub if sub is not None else ["không có output"])
    if sub is None:
        sub = ["ảnh nhiệt thật"] if cfg == "GT" else \
              [f"pearson {fmt(met(cfg, s, 'pearson'), 3)}", f"hot_frac {fmt(met(cfg, s, 'hot_frac'), 2)}"]
    if cfg != "GT":
        verify_pair(cfg, s)
    return dict(label=lab, img=show(x, mode, prm), sub=sub)

# ---------------------------------------------------------------------------------------------------- rendering
_FONTS = {}
def font(sz, bold=False):
    k = (sz, bold)
    if k not in _FONTS:
        _FONTS[k] = ImageFont.truetype(str(A.font_bold if bold else A.font), sz)
    return _FONTS[k]

def wrap(draw, text, f, width):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            t = (line + " " + w).strip()
            if line and draw.textlength(t, font=f) > width:
                out.append(line); line = w
            else:
                line = t
        out.append(line)
    return out

BG, FG, SUBC, NA = (22, 22, 22), (240, 240, 240), (185, 185, 185), (70, 70, 70)
GREEN, RED, YELLOW, ORANGE, BLUE, CYAN = (40, 220, 60), (255, 45, 45), (255, 220, 0), (255, 150, 0), (70, 130, 255), (0, 230, 255)

def render(rows, cell_px, out_path, header=None):
    """rows: [{title: [str], cells: [{label, img|None, sub: [str]}]}] -> one JPEG (quality 92, 4:4:4)."""
    gap = 6
    ncol = max(len(r["cells"]) for r in rows)
    W = gap + ncol * (cell_px + gap)
    tmp = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    ft, fl, fs = font(17, True), font(15, True), font(14)
    blocks, H = [], gap
    hdr = []
    if header:
        for h in header:
            hdr += wrap(tmp, h, ft, W - 2 * gap)
        H += 22 * len(hdr) + gap
    for r in rows:
        tl = []
        for t in r["title"]:
            tl += wrap(tmp, t, fs if tl else ft, W - 2 * gap)
        ll = [wrap(tmp, c["label"], fl, cell_px - 4) for c in r["cells"]]
        sl = [sum((wrap(tmp, t, fs, cell_px - 4) for t in c["sub"]), []) for c in r["cells"]]
        nl, ns = max(len(x) for x in ll), max(len(x) for x in sl)
        h = 21 * len(tl) + 4 + 19 * nl + 2 + cell_px + 4 + 17 * ns + gap * 2
        blocks.append((r, tl, ll, sl, nl, ns, H)); H += h
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    y = gap
    for t in hdr:
        d.text((gap, y), t, font=ft, fill=YELLOW); y += 22
    for r, tl, ll, sl, nl, ns, y0 in blocks:
        y = y0
        d.line([(0, y - 3), (W, y - 3)], fill=(60, 60, 60))
        for i, t in enumerate(tl):
            d.text((gap, y), t, font=ft if i == 0 else fs, fill=FG if i == 0 else SUBC); y += 21
        y += 4
        for j, c in enumerate(r["cells"]):
            x = gap + j * (cell_px + gap); yy = y
            for t in ll[j]:
                d.text((x + 2, yy), t, font=fl, fill=FG); yy += 19
            yi = y + 19 * nl + 2
            if c["img"] is None:
                d.rectangle([x, yi, x + cell_px - 1, yi + cell_px - 1], fill=NA)
                d.text((x + cell_px // 2, yi + cell_px // 2), "n/a", font=font(28, True), fill=FG, anchor="mm")
            else:
                im.paste(Image.fromarray(c["img"]), (x, yi))
            yy = yi + cell_px + 4
            for t in sl[j]:
                d.text((x + 2, yy), t, font=fs, fill=SUBC); yy += 17
    out_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(out_path, "JPEG", quality=92, subsampling=0)
    return out_path

SEL = []
def record(folder, path, stem, reason, **kw):
    SEL.append(dict(folder=folder, file=path.relative_to(OUT).as_posix(), stem=stem, reason=reason,
                    **{k: (round(v, 4) if isinstance(v, float) else v) for k, v in kw.items()}))

# ----------------------------------------------------------------------------------------------------- features
def objects_in(s, cls):
    return [o for o in OBJ.values() if o["stem"] == s and o["cls"] == cls]

_LIGHTS = {}
def n_lights(s):
    if s not in _LIGHTS:
        g = gray("RGB", s, 256)
        lab, n = ndi.label(g >= LIGHT_THR)
        sizes = np.bincount(lab.ravel())[1:] if n else np.array([])
        _LIGHTS[s] = int((sizes >= LIGHT_AREA).sum())
    return _LIGHTS[s]

def has(crit, s):
    if crit == "person":
        return len(objects_in(s, "person")) > 0
    if crit == "car":
        return len(objects_in(s, "car")) > 0
    return n_lights(s) >= LIGHT_MIN

CRIT_VI = {"person": "có người", "car": "có xe", "lights": f"có đèn mạnh (≥ {LIGHT_MIN} điểm sáng)", "any": "bất kỳ"}

def dpear(a, b, s):
    return met(a, s, "pearson") - met(b, s, "pearson")

# ---------------------------------------------------------------------------------------------------- selection
def select_01(rng):
    d = {s: dpear("FV", "ThermalGen", s) for s in STEMS}
    order = sorted(STEMS, key=lambda s: (d[s], s))
    groups = np.array_split(np.array(order), 4)
    out = []
    for gi, g in enumerate(groups):
        g = [str(x) for x in g]; chosen = []
        for slot, crit in enumerate(("person", "car", "lights")):
            chain = [c for c in ("person", "car", "lights") if c == crit] + \
                    [c for c in ("person", "car", "lights") if c != crit] + ["any"]
            for c in chain:
                cands = sorted(s for s in g if s not in chosen and (c == "any" or has(c, s)))
                if cands:
                    break
            s = cands[int(rng.integers(len(cands)))]; chosen.append(s)
            why = (f"nhóm Q{gi + 1}/4 theo ΔPearson(FV−TG) [{d[g[0]]:+.3f}, {d[g[-1]]:+.3f}]; "
                   f"ô {slot + 1}: {CRIT_VI[c]}{'' if c == crit else ' (thay cho ' + CRIT_VI[crit] + ': nhóm không còn ảnh)'}; "
                   f"người {len(objects_in(s, 'person'))}, xe {len(objects_in(s, 'car'))}, điểm sáng {n_lights(s)}; "
                   f"ngẫu nhiên (seed {SEED}) trong {len(cands)} ứng viên")
            out.append((s, why, d[s]))
    return out

def pick_rank(stems, key, n_top, n_mid, n_bot, exclude=()):
    """Sorted by key desc: n_top best, n_mid closest to the median of key over all stems, n_bot worst."""
    pool = [s for s in stems if s not in exclude]
    if len(pool) < n_top + n_mid + n_bot:
        pool = list(stems)
    v = {s: key(s) for s in pool}
    order = sorted(pool, key=lambda s: (-v[s], s))
    top, bot = order[:n_top], (order[-n_bot:] if n_bot else [])
    med = float(np.median([key(s) for s in stems]))
    mid = sorted((s for s in order if s not in top and s not in bot), key=lambda s: (abs(v[s] - med), s))[:n_mid]
    return top, mid, bot, med, v

# ------------------------------------------------------------------------------------------------------ folders
MODES2 = ("raw", "stretch")

def panel_rows(s, cols, size, mode, title, labels=None, subs=None):
    prm = stretch_params(s, size)
    cells = [cell(c, s, size, mode, prm, label=(labels or {}).get(c), sub=(subs or {}).get(c)) for c in cols]
    return [dict(title=[title, mode_line(mode, prm)], cells=cells)]

def build_01(sel01):
    cols = ["RGB", "GT", "TherA_goc", "dk", "F", "FV", "ThermalGen"]
    for i, (s, why, dv) in enumerate(sel01):
        for mode in ("raw", "stretch", "inferno"):
            p = render(panel_rows(s, cols, 256, mode, f"{s} · ΔPearson(FV−TG) {dv:+.3f}", ),
                       256, OUT / "01_tong_quan" / mode / f"{i + 1:02d}_{s}.jpg")
            record("01_tong_quan", p, s, why, d_pearson_FV_TG=dv)

def build_02():
    cols = ["RGB", "GT", "TherA_goc", "FV", "ThermalGen"]
    stems = STEMS[:A.n02]
    for k in range(0, len(stems), 10):
        ch = stems[k:k + 10]; rows = []
        for s in ch:
            prm = stretch_params(s, 256)
            rows.append(dict(title=[f"{s} · ΔPearson(FV−TG) {dpear('FV', 'ThermalGen', s):+.3f} · "
                                    f"stretch [{prm[0]:.0f}, {prm[1]:.0f}] theo GT"],
                             cells=[cell(c, s, 256, "stretch", prm) for c in cols]))
        p = render(rows, 256, OUT / "02_toan_bo_night152clean" / f"sheet_{k // 10 + 1:02d}_{ch[0]}-{ch[-1]}.jpg",
                   header=["night152-clean, xếp theo tên ảnh; mọi ô stretch theo GT của hàng; F/FV = seed 0"])
        for s in ch:
            record("02_toan_bo_night152clean", p, s, "toàn bộ night152-clean theo thứ tự tên")

STEPS = [("a_khoi_tao_toi", "TherA_goc", "dk", "khởi tạo tối"), ("b_vlm", "dk", "dk_VLM", "VLM"),
         ("c_lora", "dk", "F", "LoRA đêm"), ("d_fv", "F", "FV", "VLM trên F")]

def build_03():
    for sub, a, b, name in STEPS:
        top, mid, bot, med, v = pick_rank(STEMS, lambda s: dpear(b, a, s), 3, 2, 1)
        items = [(s, "tot_nhat", f"cải thiện lớn nhất #{i + 1}") for i, s in enumerate(top)] + \
                [(s, "trung_vi", f"quanh trung vị (median Δ = {med:+.3f})") for s in mid] + \
                [(s, "xau_nhat", "xấu đi nhiều nhất") for s in bot]
        for i, (s, kind, why) in enumerate(items):
            dv = v[s]
            for mode in MODES2:
                p = render(panel_rows(s, ["RGB", "GT", a, b], 256, mode,
                                      f"{s} · bước {name}: {CFG[a]['label']} → {CFG[b]['label']} · "
                                      f"ΔPearson {dv:+.3f} · {why}"),
                           256, OUT / "03_tung_buoc_cai_thien" / sub / mode / f"{i + 1:02d}_{kind}_{s}.jpg")
                record(f"03_tung_buoc_cai_thien/{sub}", p, s, f"{why}; ΔPearson({CFG[b]['label']}−{CFG[a]['label']}) {dv:+.3f}",
                       delta_pearson=dv)

def build_04(ex01):
    cols = ["RGB", "GT", "FV", "ThermalGen"]
    dh = {s: met("FV", s, "hot_frac") - met("ThermalGen", s, "hot_frac") for s in STEMS}
    dp = {s: dpear("FV", "ThermalGen", s) for s in STEMS}
    pool = [s for s in STEMS if s not in ex01]
    fv = sorted(pool, key=lambda s: (-dh[s], -dp[s], s))[:6]
    tg = sorted([s for s in pool if s not in fv], key=lambda s: (dp[s], s))[:6]
    med = float(np.median(list(dp.values())))
    mid = sorted([s for s in pool if s not in fv and s not in tg], key=lambda s: (abs(dp[s] - med), s))[:6]
    for sub, lst, why in (("FV_tot_hon", fv, "Δhot_frac(FV−TG) lớn nhất (hòa: ΔPearson lớn hơn)"),
                          ("TG_tot_hon", tg, "ΔPearson(FV−TG) nhỏ nhất"),
                          ("trung_vi", mid, f"ΔPearson(FV−TG) gần trung vị {med:+.3f}")):
        for i, s in enumerate(lst):
            for mode in MODES2:
                p = render(panel_rows(s, cols, 256, mode,
                                      f"{s} · {why} · Δhot_frac {dh[s]:+.2f} · ΔPearson {dp[s]:+.3f}"),
                           256, OUT / "04_FV_vs_ThermalGen" / sub / mode / f"{i + 1:02d}_{s}.jpg")
                record(f"04_FV_vs_ThermalGen/{sub}", p, s, why, d_hot_frac=dh[s], d_pearson=dp[s])
    return set(fv) | set(tg) | set(mid)

OBJ_CAT = [("fv_giu_tg_mat", "FV giữ, ThermalGen mất", lambda o: o["hot"]["FV_s0"] and not o["hot"]["ThermalGen"]),
           ("tg_giu_fv_mat", "ThermalGen giữ, FV mất", lambda o: o["hot"]["ThermalGen"] and not o["hot"]["FV_s0"]),
           ("ca_hai_giu", "cả hai giữ", lambda o: o["hot"]["ThermalGen"] and o["hot"]["FV_s0"]),
           ("ca_hai_mat", "cả hai mất", lambda o: not o["hot"]["ThermalGen"] and not o["hot"]["FV_s0"])]
OBJ_QUOTA = {"fv_giu_tg_mat": 3, "tg_giu_fv_mat": 3, "ca_hai_giu": 1, "ca_hai_mat": 1}

def obj_mask(s, cls, obj, size=256):
    """Same object definition as p6_objects_v2.py: Segmentation_labels, C1 crop_box, NEAREST resize, ndi.label."""
    it = MAN[s]; lab = Image.open(SEG / f"{s}.png")
    lab = np.asarray(lab.crop(tuple(it["crop_box"])).resize((size, size), Image.NEAREST))
    if lab.ndim == 3:
        lab = lab[..., 0]
    cc, _ = ndi.label(lab == {"car": 1, "person": 2, "bike": 3}[cls])
    return cc == obj

def build_05(rng):
    stats = {}
    for cls, sub in (("person", "nguoi"), ("car", "xe")):
        objs = [o for o in OBJ.values() if o["clean"] and o["cls"] == cls and o["gt_hot"]
                and "FV_s0" in o["hot"] and "ThermalGen" in o["hot"]]
        cats = {k: sorted((o for o in objs if f(o)), key=lambda o: (o["stem"], o["obj"])) for k, _, f in OBJ_CAT}
        stats[cls] = {k: len(v) for k, v in cats.items()} | {"n_gt_hot": len(objs)}
        chosen, short = [], 0
        for k, _, _ in OBJ_CAT:
            c = cats[k]; big = [o for o in c if o["area"] >= OBJ_MIN_AREA_PREF]
            src_list = big if len(big) >= OBJ_QUOTA[k] else c
            take = min(OBJ_QUOTA[k], len(src_list)); short += OBJ_QUOTA[k] - take
            idx = sorted(rng.choice(len(src_list), take, replace=False).tolist()) if take else []
            chosen += [(o, k) for o in (src_list[i] for i in idx)]
        for k, _, _ in OBJ_CAT:   # fill the quota of 8 from the categories that still have objects
            rest = [o for o in cats[k] if all(o is not c[0] for c in chosen)]
            while short and rest:
                chosen.append((rest.pop(int(rng.integers(len(rest)))), k)); short -= 1
        for i, (o, k) in enumerate(chosen):
            catvi = dict((a, b) for a, b, _ in OBJ_CAT)[k]
            m = obj_mask(o["stem"], cls, o["obj"])
            CHECKS["obj_area"].append((o["stem"], cls, o["obj"], int(m.sum()), o["area"]))
            ys, xs = np.nonzero(m)
            side = int(np.clip(2.5 * max(np.ptp(ys) + 1, np.ptp(xs) + 1), 48, 160))
            cy, cx = (ys.min() + ys.max()) // 2, (xs.min() + xs.max()) // 2
            y0 = int(np.clip(cy - side // 2, 0, 256 - side)); x0 = int(np.clip(cx - side // 2, 0, 256 - side))
            disp = 224
            mc = cv2.resize(m[y0:y0 + side, x0:x0 + side].astype(np.uint8), (disp, disp), interpolation=cv2.INTER_NEAREST)
            cnts, _ = cv2.findContours(mc, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            for mode in MODES2:
                prm = stretch_params(o["stem"], 256)
                cells = []
                for c in ("RGB", "GT", "FV", "ThermalGen"):
                    full = rgb_disp(o["stem"], 256) if c == "RGB" else show(gray(c, o["stem"], 256), mode, prm)
                    crop = cv2.resize(np.ascontiguousarray(full[y0:y0 + side, x0:x0 + side]), (disp, disp),
                                      interpolation=cv2.INTER_NEAREST)
                    crop = np.ascontiguousarray(crop); cv2.drawContours(crop, cnts, -1, CYAN, 1)
                    if c == "RGB":
                        sb = ["viền xanh = mask nhãn MSRS"]
                    elif c == "GT":
                        sb = [f"z_GT = {o['z_gt']:+.2f} (nóng)"]
                    else:
                        mk = CFG[c]["model"]
                        sb = [f"z = {o['z'][mk]:+.2f}", "→ nóng (giữ được)" if o["hot"][mk] else "→ không nóng (mất)"]
                    cells.append(dict(label=CFG[c]["label"], img=crop, sub=sb))
                title = [f"{o['stem']} · {'người' if cls == 'person' else 'xe'} #{o['obj']} · {o['area']} px @256 · {catvi}",
                         f"crop {side}×{side} px quanh vật, phóng nearest lên {disp}; " + mode_line(mode, prm)]
                p = render([dict(title=title, cells=cells)], disp,
                           OUT / "05_vat_the" / sub / mode / f"{i + 1:02d}_{k}_{o['stem']}_obj{o['obj']}.jpg")
                record(f"05_vat_the/{sub}", p, o["stem"], f"{catvi}; vật nóng thật z_GT {o['z_gt']:+.2f}",
                       obj=o["obj"], area=o["area"], z_gt=o["z_gt"], z_FV=o["z"]["FV_s0"], z_TG=o["z"]["ThermalGen"])
    return stats

def hot_cell(cfg, s, mode, prm):
    g = gray("GT", s, 256).astype(np.float64)
    if cfg == "GT":
        blobs = hot_blobs(g); img = show(gray("GT", s, 256), mode, prm)
        for m in blobs:
            cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            cv2.drawContours(img, cs, -1, YELLOW, 1)
        return dict(label="GT", img=img, sub=[f"vùng nóng GT (vàng): {len(blobs)}"])
    p8 = gray(cfg, s, 256); p = p8.astype(np.float64)
    if p.std() < 1e-6:          # flat prediction -> no blobs (prec_cols rule)
        blobs, real = [], []
    else:
        blobs = hot_blobs(p); real = [bool(v > HOT_Z) for v in hot_z(g, blobs)]
    img = show(p8, mode, prm)
    for m, ok in zip(blobs, real):
        cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cv2.drawContours(img, cs, -1, GREEN if ok else RED, 1)
    nf = len(real) - sum(real)
    CHECKS["hot_overlay"].append((cfg, s, len(real), nf, met(cfg, s, "n_hot_pred"), met(cfg, s, "false_hot_per_img")))
    verify_pair(cfg, s)
    return dict(label=CFG[cfg]["label"], img=img, sub=[f"vùng nóng: {len(real)}", f"giả (đỏ): {nf}, đúng (xanh): {len(real) - nf}"])

def build_06():
    fh = lambda c, s: met(c, s, "false_hot_per_img")
    used, items = set(), []
    for key, n, why in ((lambda s: fh("dk", s) - fh("FV", s), 2, "LoRA+VLM bớt điểm nóng giả nhiều nhất (giả +dk − giả FV lớn nhất)"),
                        (lambda s: fh("FV", s), 2, "FV còn nhiều điểm nóng giả nhất")):
        for s in sorted([s for s in STEMS if s not in used], key=lambda s: (-key(s), s))[:n]:
            used.add(s); items.append((s, why, key(s)))
    dv = {s: fh("FV", s) - fh("ThermalGen", s) for s in STEMS}; med = float(np.median(list(dv.values())))
    for s in sorted([s for s in STEMS if s not in used], key=lambda s: (abs(dv[s] - med), s))[:2]:
        used.add(s); items.append((s, f"giả FV − giả TG gần trung vị ({med:+.1f})", dv[s]))
    for i, (s, why, v) in enumerate(items):
        for mode in MODES2:
            prm = stretch_params(s, 256)
            cells = [cell("RGB", s, 256, mode, prm), hot_cell("GT", s, mode, prm)] + \
                    [hot_cell(c, s, mode, prm) for c in ("dk", "F", "FV", "ThermalGen")]
            p = render([dict(title=[f"{s} · {why}", "viền đỏ = vùng nóng giả (GT không nóng tại đó), xanh = đúng; "
                                    "hàm hot_blobs/hot_z của diag_eval_v2.py · " + mode_line(mode, prm)], cells=cells)],
                       256, OUT / "06_diem_nong_gia" / mode / f"{i + 1:02d}_{s}.jpg")
            record("06_diem_nong_gia", p, s, why, value=float(v))

def edge_cell(cfg, s, mode, prm):
    rgb, gt, gen = gray("RGB", s, 256), gray("GT", s, 256), gray(cfg, s, 256)
    e_rgb, e_gt, e_gen = auto_canny(rgb), auto_canny(gt), auto_canny(gen)
    D_gt, D_rgb, D_gen = dil(e_gt, TOL), dil(e_rgb, TOL), dil(e_gen, TOL)
    mk = {"kept": e_gen & D_gt, "leak": e_gen & D_rgb & ~D_gt, "hall": e_gen & ~D_gt & ~D_rgb, "lost": e_gt & ~D_gen}
    ng, nt = int(e_gen.sum()), int(e_gt.sum())
    fr = {k: (v.sum() / (nt if k == "lost" else ng)) for k, v in mk.items()}
    tw = three_way(rgb, gt, gen, TOL)
    CHECKS["edges"].append((cfg, s, max(abs(fr[k] - tw[k]) for k in fr), max(abs(fr[k] - met(cfg, s, f"c_{k}")) for k in fr)))
    img = (show(gen, mode, prm).astype(np.float64) * 0.35).astype(np.uint8)
    for k, col in (("lost", BLUE), ("kept", GREEN), ("leak", ORANGE), ("hall", RED)):
        img[mk[k]] = col
    return dict(label=f"{CFG[cfg]['label']}: cạnh", img=img,
                sub=[f"kept {met(cfg, s, 'c_kept'):.2f} · leak {met(cfg, s, 'c_leak'):.2f}",
                     f"hall {met(cfg, s, 'c_hall'):.2f} · lost {met(cfg, s, 'c_lost'):.2f}"])

def build_07():
    top, mid, bot, med, v = pick_rank(STEMS, lambda s: met("FV", s, "c_lost") - met("ThermalGen", s, "c_lost"), 2, 2, 2)
    items = [(s, "FV mất cạnh GT nhiều hơn TG nhất") for s in top] + \
            [(s, f"Δlost(FV−TG) gần trung vị ({med:+.3f})") for s in mid] + [(s, "FV giữ cạnh GT tốt hơn TG nhất") for s in bot]
    for i, (s, why) in enumerate(items):
        for mode in MODES2:
            prm = stretch_params(s, 256)
            cells = [cell("RGB", s, 256, mode, prm), cell("GT", s, 256, mode, prm),
                     cell("FV", s, 256, mode, prm), edge_cell("FV", s, mode, prm),
                     cell("ThermalGen", s, 256, mode, prm), edge_cell("ThermalGen", s, mode, prm)]
            p = render([dict(title=[f"{s} · {why} · Δlost {v[s]:+.3f}",
                                    "cạnh (auto-Canny, dung sai 2 px, struct_eval.three_way): xanh lá = kept (gần cạnh GT), "
                                    "cam = leak (theo cạnh RGB, GT không có), đỏ = hall (không ở đâu cả), xanh dương = lost "
                                    "(cạnh GT bị mất) · nền = ảnh sinh làm tối 35% · " + mode_line(mode, prm)], cells=cells)],
                       256, OUT / "07_cau_truc_canh" / mode / f"{i + 1:02d}_{s}.jpg")
            record("07_cau_truc_canh", p, s, why, d_lost=v[s])

def build_08(sel01):
    s01 = [s for s, _, _ in sel01]
    sd = {s: float(np.std([met(c, s, "pearson") for c in ("FV", "FV_s1", "FV_s2")])) for s in s01}
    order = sorted(s01, key=lambda s: (-sd[s], s))
    items = [(s, "trong 01; dao động pearson giữa 3 seed lớn nhất") for s in order[:3]] + \
            [(s, "trong 01; dao động pearson giữa 3 seed nhỏ nhất") for s in order[-3:]]
    for i, (s, why) in enumerate(items):
        for mode in MODES2:
            p = render(panel_rows(s, ["RGB", "GT", "FV", "FV_s1", "FV_s2"], 256, mode,
                                  f"{s} · {why} (sd {sd[s]:.3f})", labels={"FV": "FV seed 0"}),
                       256, OUT / "08_do_on_dinh_seed" / mode / f"{i + 1:02d}_{s}.jpg")
            record("08_do_on_dinh_seed", p, s, why, sd_pearson_seeds=sd[s])

def build_09(sel01):
    order = sorted(sel01, key=lambda t: (t[2], t[0]))
    pick = [order[i][0] for i in (0, 2, 4, 7, 9, 11) if i < len(order)]
    cols = ["RGB", "GT", "dk", "FU_F0", "FU_F1", "FU_F2", "FU_F3", "FU_F4"]
    subs = {"FU_F1": ["không chạy ở vòng 2"], "FU_F3": ["không cấu hình nào", "đạt luật chọn (dev)"]}
    for i, s in enumerate(pick):
        for mode in MODES2:
            p = render(panel_rows(s, cols, 480, mode,
                                  f"{s} · FUSION PHASE 5 VÒNG 2 (CP-A lượt 2): 480 px, TherA CHƯA fine-tune (guide = TherA + dk), "
                                  f"hướng này ĐÃ DỪNG · số đo dưới ô tính ở 256 px",
                                  labels={"dk": "+dk (guide)"}, subs=subs),
                       480, OUT / "09_fusion_phase5" / mode / f"{i + 1:02d}_{s}.jpg")
            record("09_fusion_phase5", p, s, "trong 01; hạng 1,3,5,8,10,12 theo ΔPearson(FV−TG) của 12 ảnh 01")

COPY_CFGS = ["RGB", "GT", "TherA_goc", "dk", "dk_VLM", "F", "FV", "ThermalGen"]

def build_10(sel01):
    rows = []
    for s, _, _ in sel01:
        for c in COPY_CFGS:
            p = src(c, s)
            if p is None:
                MISSING.add((c, s)); rows.append(dict(config=c, stem=s, sha256="n/a", source=rel(CFG[c]["dir"] or "")))
                continue
            dst = OUT / "10_anh_le" / c / f"{s}.png"; dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, dst)
            rows.append(dict(config=c, stem=s, sha256=hashlib.sha256(p.read_bytes()).hexdigest(), source=rel(p)))
    with open(OUT / "10_anh_le" / "NGUON.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

# ------------------------------------------------------------------------------------------------------- docs
FOLDER_DESC = {
    "01_tong_quan": "12 ảnh: RGB | GT | TherA gốc | +dk | F | FV | ThermalGen. raw, stretch và inferno.",
    "02_toan_bo_night152clean": "Contact sheet cả 98 ảnh night152-clean: RGB | GT | TherA gốc | FV | ThermalGen, stretch.",
    "03_tung_buoc_cai_thien": "Từng bước cải thiện (a khởi tạo tối, b VLM, c LoRA, d FV): 3 tốt nhất, 2 trung vị, 1 xấu nhất.",
    "04_FV_vs_ThermalGen": "FV so với ThermalGen: FV tốt hơn / TG tốt hơn / quanh trung vị.",
    "05_vat_the": "Crop quanh người và xe nóng thật (nhãn segmentation MSRS), viền mask; z của từng mô hình.",
    "06_diem_nong_gia": "Vùng nóng phát hiện trên ảnh sinh: đỏ = giả, xanh = đúng; vàng trên GT = vùng nóng thật.",
    "07_cau_truc_canh": "Cạnh 3 chiều FV vs ThermalGen: kept / leak / hall / lost.",
    "08_do_on_dinh_seed": "FV seed 0/1/2 cạnh nhau.",
    "09_fusion_phase5": "Fusion Phase 5 vòng 2 (480 px, TherA chưa fine-tune, hướng đã dừng).",
    "10_anh_le": "PNG gốc (không chỉnh, độ phân giải gốc) của từng cấu hình cho 12 ảnh ở 01; NGUON.csv có sha256.",
}

def write_table_csv():
    """Copy the night152-clean @256 rows of P6/final/main_table.csv verbatim (lines, not re-formatted)."""
    lines = (P6 / "final" / "main_table.csv").read_text(encoding="utf-8").splitlines()
    keep = [lines[0]] + [l for l in lines[1:] if l.startswith("clean,256,")]
    (OUT / "00_DOC_TRUOC" / "bang_ket_qua.csv").write_text("\n".join(keep) + "\n", encoding="utf-8")
    return list(csv.DictReader(keep))

TABLE_NAME = {"TherA NIGHT std": "TherA gốc", "NIGHT + dk": "+dk", "VLM night + dk": "+dk+VLM", "B0_s6000": "B0 (phụ)",
              "I1 (B0 + VLM)": "I1 = B0 + VLM (phụ)", "F (3 seed)": "**F** (TB 3 seed)", "FV (3 seed)": "**FV** (TB 3 seed)",
              "E7_s4000": "E7 (phụ)", "BL hằng (GT mean, oracle)": "BL hằng số (oracle)", "BL RGB xám": "BL RGB xám",
              "BL GT blur σ4 (oracle)": "BL GT làm mờ σ4 (oracle)", "ThermalGen": "ThermalGen"}

def write_readme(table, obj_stats, sel01, mid_dk):
    f = lambda r, k, d: fmt(fnum(r[k]), d)
    T = ["| cấu hình | pearson ↑ | hot_frac ↑ | điểm nóng giả/ảnh ↓ | DISTS ↓ | LPIPS ↓ | SSIM ↑ | PSNR ↑ | KID ↓ |",
         "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in table:
        T.append(f"| {TABLE_NAME.get(r['model'], r['model'])} | {f(r, 'pearson', 3)} | {f(r, 'hot_frac', 3)} | "
                 f"{f(r, 'false_hot_per_img', 2)} | {f(r, 'dists', 3)} | {f(r, 'lpips', 3)} | {f(r, 'ssim', 3)} | "
                 f"{f(r, 'psnr', 2)} | {f(r, 'kid', 4)} |")
    C = ["| tên hiển thị | ý nghĩa | thư mục output (tương đối trong dự án) |", "|---|---|---|"]
    for k in ["RGB", "GT", "TherA_goc", "dk", "dk_VLM", "F", "F_s1", "F_s2", "FV", "FV_s1", "FV_s2", "ThermalGen",
              "FU_F0", "FU_F1", "FU_F2", "FU_F3", "FU_F4"]:
        c = CFG[k]; C.append(f"| {c['label']} | {c['meaning']} | {('`' + rel(c['dir']) + '`') if c['dir'] else 'n/a'} |")
    o = obj_stats
    ob = lambda cls: (f"{o[cls]['n_gt_hot']} vật nóng thật; FV giữ/TG mất {o[cls]['fv_giu_tg_mat']}, "
                      f"TG giữ/FV mất {o[cls]['tg_giu_fv_mat']}, cả hai giữ {o[cls]['ca_hai_giu']}, cả hai mất {o[cls]['ca_hai_mat']}")
    L = f"""# RGB2Thermal Night: ảnh kết quả tiêu biểu ({A.date})

> **Chỉ dùng nội bộ.** Ảnh RGB và ảnh nhiệt thật lấy từ bộ dữ liệu MSRS. Không đăng công khai các ảnh trong gói này.
> Mở `00_DOC_TRUOC/index.html` bằng trình duyệt để xem toàn bộ (không cần mạng).

## Tóm tắt

Dự án dịch ảnh RGB ban đêm sang ảnh nhiệt hồng ngoại trên bộ MSRS; TherA (CVPR 2026) cho ảnh quá sáng ở cảnh đêm, nên được sửa bằng **khởi tạo tối** lúc inference rồi fine-tune **LoRA** trên 517 ảnh đêm.
Mô hình cuối **FV** = TherA + khởi tạo tối + LoRA đêm + đặc trưng VLM riêng từng ảnh.
Trên night152-clean, FV là biến thể TherA tốt nhất; so với ThermalGen, FV cao hơn về hot_frac và recall người theo điểm ước lượng, nhưng ThermalGen vẫn tốt hơn về pearson, DISTS, PSNR và xe.

LoRA (F, 3 seed, và B0) phát hành tại: {RELEASE}

## Cấu hình

{chr(10).join(C)}

Trong ảnh, **F và FV là seed 0**; bảng dưới là **trung bình 3 seed**. B0, I1, E7 chỉ có trong bảng (không có thư mục phụ lục ảnh riêng).

## Bảng kết quả chính (night152-clean, 98 ảnh, 256 px)

Chép từ `bang_ket_qua.csv` (= các dòng `clean,256` của bảng chính P6, không tính lại); làm tròn khi hiển thị. CI 95% có trong CSV.

{chr(10).join(T)}

- **pearson**: tương quan tuyến tính theo pixel với GT (không phụ thuộc thang tông).
- **hot_frac**: tỉ lệ vùng nóng của GT mà ảnh sinh cũng nóng tại chỗ (z > 0.25 so với vành 15×15).
- **điểm nóng giả/ảnh**: vùng nóng trên ảnh sinh mà GT không nóng tại đó.
- Số dưới mỗi ô ảnh là số **per-image** (pearson, hot_frac) chép từ `per_image.csv` của evaluator, không tính lại.

## Cách đọc ảnh: raw và stretch

- **raw**: giá trị gốc 0–255, không chỉnh. Ảnh nhiệt đêm rất tối (GT trung bình khoảng 18,5/255), nên raw gần như đen; đó là giá trị thật.
- **stretch**: trong **mỗi hàng**, lấy phân vị 1 và 99,5 của **GT ảnh đó** làm [lo, hi] rồi kéo về [0, 255]; **mọi ô nhiệt trong hàng dùng cùng phép giãn này** (ghi trong tiêu đề hàng). Ô nào sáng hơn GT nhiều (ví dụ TherA gốc) sẽ bị bão hòa trắng: đó là **lỗi tông thật**, không phải lỗi hiển thị. Nếu giãn riêng từng ô thì lỗi tông bị che mất, nên không làm vậy.
- **inferno** (chỉ ở 01): như stretch, thêm bảng màu inferno.
- Ô RGB luôn hiển thị nguyên (không giãn). Ô "n/a" = cấu hình không có output cho ảnh đó (không sinh lại).
- Mọi ô (trừ 09) hiển thị ở 256 px, đúng ảnh mà evaluator chấm (PIL bicubic về 256, ảnh xám).

## Quy tắc chọn ảnh (script `code/gallery/make_gallery.py`, seed {SEED}; không chọn tay)

Danh sách đầy đủ kèm lý do: `danh_sach_anh_chon.csv`.

- **01_tong_quan (12 ảnh).** Xếp 98 ảnh theo ΔPearson = pearson(FV) − pearson(ThermalGen), chia 4 nhóm phân vị. Mỗi nhóm lấy 3 ô: ô 1 ảnh có người, ô 2 ảnh có xe, ô 3 ảnh có đèn mạnh (≥ {LIGHT_MIN} vùng RGB xám ≥ {LIGHT_THR}, mỗi vùng ≥ {LIGHT_AREA} px ở 256 px); nếu nhóm hết ảnh thỏa tiêu chí thì lấy tiêu chí kế tiếp. Trong các ứng viên, chọn ngẫu nhiên với seed cố định. Người/xe = vật ≥ 15 px trong nhãn segmentation MSRS. Nhóm Q1 = FV kém ThermalGen nhất, Q4 = FV hơn nhiều nhất, nên có cả trường hợp tốt lẫn xấu.
- **02:** cả 98 ảnh, xếp theo tên, 10 ảnh mỗi sheet.
- **03 (mỗi thư mục 6 ảnh).** Δ = pearson(sau) − pearson(trước) của bước đó: 3 ảnh Δ lớn nhất, 2 ảnh có Δ gần trung vị nhất, 1 ảnh Δ nhỏ nhất (xấu đi nhiều nhất hoặc cải thiện ít nhất).
- **04 (không trùng 01, không trùng nhau).** FV_tot_hon: 6 ảnh Δhot_frac(FV − TG) lớn nhất (hòa thì ΔPearson lớn hơn). TG_tot_hon: 6 ảnh ΔPearson(FV − TG) nhỏ nhất. trung_vi: 6 ảnh có ΔPearson gần trung vị nhất.
- **05.** Vật nóng thật theo `p6_objects_v2.py`: vật ≥ 15 px có z_GT > 0.25, z = (TB vật − TB vành 15×15) / (sd vành + sd vật). Mỗi lớp 8 crop: 3 "FV giữ, TG mất", 3 "TG giữ, FV mất", 1 "cả hai giữ", 1 "cả hai mất" (thiếu thì bù từ nhóm khác); ưu tiên vật ≥ {OBJ_MIN_AREA_PREF} px để nhìn rõ; chọn ngẫu nhiên seed cố định. Thống kê trên night152-clean: người: {ob('person')}; xe: {ob('car')}.
- **06 (6 ảnh).** 2 ảnh có (giả của +dk − giả của FV) lớn nhất, 2 ảnh FV còn nhiều điểm nóng giả nhất, 2 ảnh có (giả FV − giả TG) gần trung vị.
- **07 (6 ảnh).** Δlost = lost(FV) − lost(TG): 2 lớn nhất (FV mất nhiều cạnh GT hơn), 2 gần trung vị, 2 nhỏ nhất.
- **08 (6 ảnh, lấy trong 01).** 3 ảnh có độ lệch chuẩn pearson giữa 3 seed FV lớn nhất, 3 ảnh nhỏ nhất.
- **09 (6 ảnh, lấy trong 01).** 12 ảnh của 01 xếp theo ΔPearson(FV − TG), lấy hạng 1, 3, 5, 8, 10, 12.
- **10_anh_le:** file PNG gốc, chép nguyên byte (sha256 trong `10_anh_le/NGUON.csv`), độ phân giải gốc (TherA/GT/RGB 480 px, ThermalGen 256 px).

## Giới hạn

- Chỉ 1 bộ dữ liệu (MSRS), góc nhìn mặt đất; chưa kiểm tra trên bộ khác.
- Xe còn yếu: recall xe của FV thấp hơn ThermalGen và +dk+VLM.
- Fusion (09) là thí nghiệm cũ của Phase 5: 480 px, TherA chưa fine-tune; hướng này đã dừng.
- TherA có thể đã thấy một phần MSRS khi train (chưa kiểm tra).
- ThermalGen được train trên MSRS-train; night152-clean đã bỏ ảnh gần trùng train, nhưng vẫn cùng phân bố.
- Mỗi ô là 1 lần sinh (seed inference 42); FV/F trong ảnh là seed train 0.
"""
    (OUT / "00_DOC_TRUOC" / "README.md").write_text(L, encoding="utf-8")
    return L

def write_selection_csv():
    keys = []
    for r in SEL:
        keys += [k for k in r if k not in keys]
    with open(OUT / "00_DOC_TRUOC" / "danh_sach_anh_chon.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(SEL)

def write_index(readme):
    files = sorted(p for p in OUT.rglob("*") if p.suffix.lower() in (".jpg", ".png"))
    by = {}
    for p in files:
        r = p.relative_to(OUT)
        by.setdefault(r.parts[0], {}).setdefault("/".join(r.parts[1:-1]), []).append(r.as_posix())
    nav = "".join(f'<a href="#{k}">{k}</a>' for k in sorted(by))
    sec = []
    for top in sorted(by):
        h = [f'<section id="{top}"><h2>{top}</h2><p>{html.escape(FOLDER_DESC.get(top, ""))}</p>']
        mo = {"raw": 0, "stretch": 1, "inferno": 2}
        # subfolder order: names alphabetically, display modes raw -> stretch -> inferno
        for sub in sorted(by[top], key=lambda x: tuple((mo.get(p, -1), p) for p in x.split("/"))):
            if sub:
                h.append(f"<h3>{html.escape(sub)}</h3>")
            h.append('<div class="grid">')
            for r in by[top][sub]:
                h.append(f'<figure><a href="../{r}" class="th"><img loading="lazy" src="../{r}" alt="{r}"></a>'
                         f"<figcaption>{html.escape(r.split('/')[-1])}</figcaption></figure>")
            h.append("</div>")
        sec.append("".join(h) + "</section>")
    doc = f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><title>RGB2Thermal Night: ảnh kết quả</title>
<style>
body{{margin:0;font-family:Arial,Helvetica,sans-serif;background:#161616;color:#eee}}
nav{{position:sticky;top:0;background:#222;padding:8px;z-index:2;border-bottom:1px solid #444}}
nav a{{color:#ffd54a;margin-right:14px;text-decoration:none;font-size:14px}}
a{{color:#8cf}} main{{padding:12px 18px}} h2{{color:#ffd54a;border-bottom:1px solid #444}} h3{{color:#9cf}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:10px}}
figure{{margin:0;background:#222;padding:4px}} figure img{{width:100%;display:block;cursor:zoom-in}}
figcaption{{font-size:12px;color:#aaa;word-break:break-all}}
pre{{white-space:pre-wrap;background:#1e1e1e;padding:10px;font-size:13px}}
#lb{{position:fixed;inset:0;background:rgba(0,0,0,.94);display:none;z-index:9;overflow:auto}}
#lb.on{{display:block}} #lb img{{display:block;margin:30px auto;max-width:96vw;max-height:88vh;cursor:zoom-in}}
#lb.zoom img{{max-width:none;max-height:none;cursor:zoom-out}}
#lbc{{position:fixed;top:4px;left:10px;font-size:13px;color:#ccc}}
</style></head><body>
<nav><a href="#intro">Giới thiệu</a>{nav}</nav><main>
<section id="intro"><h1>RGB2Thermal Night: ảnh kết quả ({A.date})</h1>
<p><b>Chỉ dùng nội bộ, không đăng công khai (ảnh MSRS).</b> Bấm vào ảnh để mở lớn; bấm lần nữa để xem đúng kích thước gốc (phóng to);
phím ← → để chuyển ảnh, Esc để đóng.</p>
<p>Tài liệu: <a href="README.md">README.md</a> · <a href="bang_ket_qua.csv">bang_ket_qua.csv</a> ·
<a href="danh_sach_anh_chon.csv">danh_sach_anh_chon.csv</a> · <a href="../10_anh_le/NGUON.csv">10_anh_le/NGUON.csv</a></p>
<details><summary>Xem README tại đây</summary><pre>{html.escape(readme)}</pre></details></section>
{''.join(sec)}
</main>
<div id="lb"><div id="lbc"></div><img alt=""></div>
<script>
const th=[...document.querySelectorAll('a.th')],lb=document.getElementById('lb'),li=lb.querySelector('img'),lc=document.getElementById('lbc');let cur=-1;
function op(i){{cur=(i+th.length)%th.length;li.src=th[cur].getAttribute('href');lc.textContent=th[cur].getAttribute('href').replace('../','')+'  ('+(cur+1)+'/'+th.length+')';lb.className='on';}}
th.forEach((a,i)=>a.addEventListener('click',e=>{{e.preventDefault();op(i);}}));
li.addEventListener('click',e=>{{e.stopPropagation();lb.classList.toggle('zoom');}});
lb.addEventListener('click',()=>{{lb.className='';}});
document.addEventListener('keydown',e=>{{if(!lb.classList.contains('on'))return;if(e.key==='Escape')lb.className='';
if(e.key==='ArrowRight')op(cur+1);if(e.key==='ArrowLeft')op(cur-1);}});
</script></body></html>
"""
    (OUT / "00_DOC_TRUOC" / "index.html").write_text(doc, encoding="utf-8")

# ------------------------------------------------------------------------------------------------- verification
def verify(rng):
    v = {}
    pc = CHECKS["pearson"]
    v["pearson_pairs_checked"] = len(pc)
    v["pearson_max_abs_diff_vs_csv"] = max(abs(a - b) for _, _, a, b in pc)
    v["pearson_mismatch"] = [(c, s, a, b) for c, s, a, b in pc if not abs(a - b) < 1e-6]
    ho = CHECKS["hot_overlay"]
    v["hot_overlay_cells"] = len(ho)
    v["hot_overlay_mismatch"] = [h for h in ho if h[2] != h[4] or h[3] != h[5]]
    ed = CHECKS["edges"]
    v["edge_cells"] = len(ed)
    v["edge_max_diff_vs_three_way"] = max(e[2] for e in ed)
    v["edge_max_diff_vs_csv"] = max(e[3] for e in ed)
    v["obj_area_mismatch"] = [o for o in CHECKS["obj_area"] if o[3] != o[4]]
    # 3 random files of 10_anh_le vs their source, by sha256
    rows = list(csv.DictReader(open(OUT / "10_anh_le" / "NGUON.csv", encoding="utf-8")))
    rows = [r for r in rows if r["sha256"] != "n/a"]
    hs = []
    for i in sorted(rng.choice(len(rows), 3, replace=False).tolist()):
        r = rows[i]
        a = hashlib.sha256((OUT / "10_anh_le" / r["config"] / f"{r['stem']}.png").read_bytes()).hexdigest()
        b = hashlib.sha256((ROOT / r["source"]).read_bytes()).hexdigest()
        hs.append(dict(file=f"10_anh_le/{r['config']}/{r['stem']}.png", source=r["source"], equal=a == b, sha256=a))
    v["hash_check_10"] = hs
    # stems: every shown stem must exist in RGB, GT and night152-clean
    v["stem_check"] = all(src("RGB", s) and src("GT", s) for s in {r["stem"] for r in SEL}) and \
        {r["stem"] for r in SEL} <= set(STEMS)
    # index.html: every src/href relative and existing
    doc = (OUT / "00_DOC_TRUOC" / "index.html").read_text(encoding="utf-8")
    refs = re.findall(r'(?:src|href)="([^"#]+)"', doc)
    bad = [r for r in refs if ":" in r or r.startswith("/") or not (OUT / "00_DOC_TRUOC" / r).resolve().exists()]
    v["index_refs"] = len(refs); v["index_bad_refs"] = bad
    # privacy: no drive paths / user dirs / e-mail in text files; no such strings in copied PNG chunks
    pat = re.compile(rb"[A-Za-z]:\\\\|[A-Za-z]:\\|\\Users\\|/Users/|[\w.+-]+@[\w-]+\.[\w.]+")
    hits = []
    for p in OUT.rglob("*"):
        if p.is_file() and p.suffix.lower() in (".md", ".csv", ".html", ".png", ".jpg"):
            m = pat.search(p.read_bytes()) if p.suffix.lower() != ".jpg" else None
            if p.suffix.lower() == ".png":   # only look at text chunks, not at compressed pixel data
                m = None
                with Image.open(p) as im:
                    for val in im.info.values():
                        if isinstance(val, (str, bytes)) and pat.search(val if isinstance(val, bytes) else val.encode()):
                            m = True
            if m:
                hits.append(p.relative_to(OUT).as_posix())
    v["privacy_hits"] = hits
    v["missing_outputs"] = sorted(f"{c}/{s}" for c, s in MISSING)
    return v

def make_zip(zpath):
    files = sorted(p for p in OUT.rglob("*") if p.is_file())
    zpath.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for p in files:
            z.write(p, p.relative_to(OUT).as_posix())
    return len(files), zpath.stat().st_size

# ---------------------------------------------------------------------------------------------------------- main
def main():
    global A, OUT, CFG, M, OBJ, STEMS, MAN, load_gray, three_way, auto_canny, dil, hot_blobs, hot_z, pear
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=r"W:\RGB2Thermal")
    ap.add_argument("--out", required=True, help="staging dir (must not exist or be empty)")
    ap.add_argument("--zip", default=None); ap.add_argument("--meta", default=None)
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    ap.add_argument("--n02", type=int, default=98, help="images in 02 (reduce only if the zip is > 150 MB)")
    ap.add_argument("--font", default=r"C:\Windows\Fonts\arial.ttf")
    ap.add_argument("--font-bold", default=r"C:\Windows\Fonts\arialbd.ttf")
    A = ap.parse_args()
    init_paths(A.root)
    sys.path.insert(0, str(KIT))
    from struct_eval import load_gray, three_way, auto_canny, dil          # noqa: E402
    from diag_eval_v2 import hot_blobs, hot_z, pear                         # noqa: E402
    globals().update(load_gray=load_gray, three_way=three_way, auto_canny=auto_canny, dil=dil,
                     hot_blobs=hot_blobs, hot_z=hot_z, pear=pear)
    OUT = Path(A.out)
    if OUT.exists() and any(OUT.iterdir()):
        raise SystemExit(f"{OUT} is not empty")
    (OUT / "00_DOC_TRUOC").mkdir(parents=True, exist_ok=True)
    CFG = make_cfg()
    global USED_MODELS
    USED_MODELS = {v["model"] for v in CFG.values() if v["model"]}
    STEMS = sorted(json.loads((P6 / "night152_clean" / "night152_clean.json").read_text(encoding="utf-8"))["keep"])
    assert len(STEMS) == 98, len(STEMS)
    MAN = {Path(it["name"]).stem: it for it in
           json.loads((MS / "manifest_night152.json").read_text(encoding="utf-8"))["items"]}
    M, dup, csv_files = load_metrics(set(STEMS))
    OBJ, obj_file = load_objects()
    for c, v in CFG.items():   # every model CSV row must exist for every stem
        if v["model"]:
            miss = [s for s in STEMS if (v["model"], s) not in M]
            assert not miss, (c, miss[:3])
    rng = np.random.default_rng(SEED)

    sel01 = select_01(rng); ex01 = {s for s, _, _ in sel01}
    print("[01]", [s for s, _, _ in sel01], flush=True)
    build_01(sel01); print("[02]", flush=True); build_02()
    print("[03]", flush=True); build_03()
    print("[04]", flush=True); build_04(ex01)
    print("[05]", flush=True); obj_stats = build_05(rng)
    print("[06]", flush=True); build_06()
    print("[07]", flush=True); build_07()
    print("[08]", flush=True); build_08(sel01)
    print("[09]", flush=True); build_09(sel01)
    print("[10]", flush=True); build_10(sel01)
    table = write_table_csv()
    readme = write_readme(table, obj_stats, sel01, None)
    write_selection_csv(); write_index(readme)
    ver = verify(np.random.default_rng(SEED + 1))
    meta = dict(date=A.date, seed=SEED, stems=len(STEMS), csv_files=csv_files, objects_csv=obj_file,
                csv_duplicate_max_diff=dup, sources={k: (rel(v["dir"]) if v["dir"] else None) for k, v in CFG.items()},
                selection=SEL, object_stats=obj_stats, verify=ver)
    if A.zip:
        n, size = make_zip(Path(A.zip)); meta["zip"] = dict(path=Path(A.zip).name, files=n, bytes=size)
        print(f"[zip] {n} files, {size / 2**20:.1f} MiB", flush=True)
    if A.meta:
        Path(A.meta).write_text(json.dumps(meta, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in ver.items() if k != "missing_outputs"}, indent=1, default=str))
    print("missing:", len(ver["missing_outputs"]))

if __name__ == "__main__":
    main()
