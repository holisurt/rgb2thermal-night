"""CP1 D-c (new file): FMB-night <-> M3FD (all 4200) scene overlap.
Prefilter: top 10 M3FD by cosine of zero-mean unit-norm 32x24 thermal vectors (FMB full frame; M3FD best of centre crops
1.0 / 0.9 / 0.8). Match: SIFT (cv2.SIFT_create, default params) on full-frame thermal at native resolution, Lowe ratio 0.75,
RANSAC homography (cv2.findHomography, reproj 5 px). match: inliers >= MIN_INL (40) and inlier ratio (inliers / ratio-test
matches) >= 0.3. DUP: match and NCC >= 0.85 between M3FD and the FMB image warped by H over the valid overlap (>= 20 % of
the M3FD frame, else NCC = nan -> not DUP). SCENE: match, not DUP. NONE otherwise. best_m3fd = candidate with most inliers.
Positive control FMB 00037 <-> M3FD 00329 is always run (even if FMB 00037 is not night).
Outputs: data/FMB_v2/fmb_m3fd_overlap.csv, overlap_summary.json, P4/P7/figures/cp1/dc_overlap_sheet.png"""
import csv, io, json, sys, zipfile
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT, state_update, now

DL = Path(r"G:\RGB2Thermal_dl")
MIN_INL = int(sys.argv[1]) if len(sys.argv) > 1 else 40
TAG = "" if MIN_INL == 40 else f"_inl{MIN_INL}"
zf = {s: zipfile.ZipFile(DL / "FMB" / f"{s}.zip") for s in ("train", "test")}
zm = zipfile.ZipFile(DL / "M3FD" / "M3FD_Detection.zip")
sift = cv2.SIFT_create()
_cache = {}


def ir(ds, rid):
    k = (ds, rid)
    if k not in _cache:
        if ds == "FMB":
            sp, st = rid.split("/"); b = zf[sp].read(f"{sp}/Infrared/{st}.png")
        else:
            b = zm.read(f"Ir/{rid}.png")
        a = np.asarray(Image.open(io.BytesIO(b)).convert("L"))
        kp, de = sift.detectAndCompute(a, None)
        _cache[k] = (a, kp, de)
        if len(_cache) > 400:
            _cache.pop(next(iter(_cache)))
    return _cache[k]


def match(fid, mid):
    a, ka, da = ir("FMB", fid); b, kb, db = ir("M3FD", mid)
    if da is None or db is None or len(ka) < 4 or len(kb) < 4:
        return 0, 0.0, float("nan"), 0
    m = cv2.BFMatcher(cv2.NORM_L2).knnMatch(da, db, k=2)
    good = [x[0] for x in m if len(x) == 2 and x[0].distance < 0.75 * x[1].distance]
    if len(good) < 4:
        return 0, 0.0, float("nan"), len(good)
    src = np.float32([ka[g.queryIdx].pt for g in good]); dst = np.float32([kb[g.trainIdx].pt for g in good])
    H, mask = cv2.findHomography(src, dst, cv2.RANSAC, 5.0)
    if H is None:
        return 0, 0.0, float("nan"), len(good)
    inl = int(mask.sum()); ratio = inl / len(good)
    warped = cv2.warpPerspective(a.astype(np.float32), H, (b.shape[1], b.shape[0]))
    valid = cv2.warpPerspective(np.ones_like(a, np.float32), H, (b.shape[1], b.shape[0])) > 0.99
    ncc = float("nan")
    if valid.mean() >= 0.2:
        x = warped[valid].astype(np.float64); y = b[valid].astype(np.float64)
        x -= x.mean(); y -= y.mean(); ncc = float((x @ y) / (np.sqrt((x @ x) * (y @ y)) + 1e-9))
    return inl, ratio, ncc, len(good)


def cls(inl, ratio, ncc):
    if inl >= MIN_INL and ratio >= 0.3:
        return "DUP" if (ncc == ncc and ncc >= 0.85) else "SCENE"
    return "NONE"


def main():
    D = ROOT / "data" / "FMB_v2"
    night = [r for r in csv.DictReader(open(D / "night_v2.csv", encoding="utf-8")) if r["night"] == "True"]
    zF = np.load(ROOT / "P4" / "P7" / "data_work" / "features_FMB.npz"); zM = np.load(ROOT / "P4" / "P7" / "data_work" / "features_M3FD.npz")
    fpos = {k: i for i, k in enumerate(zF["ids"])}; mids = list(zM["ids"])
    V = zM["v32"].astype(np.float64)   # (4200, 3, 768)
    fids = [r["id"] for r in night]
    ctrl = next((k for k in fpos if k.endswith("/00037")), None)
    run = fids + ([ctrl] if ctrl and ctrl not in fids else [])
    rows = []
    for n, fid in enumerate(run):
        f = zF["v32"][fpos[fid], 0].astype(np.float64)
        sim = (V @ f).max(1)
        top = list(np.argsort(-sim)[:10])
        if fid == ctrl and mids.index("00329") not in top:
            top.append(mids.index("00329"))
        best = None; cand = []
        for j in top:
            inl, ratio, ncc, ng = match(fid, mids[j])
            c = cls(inl, ratio, ncc)
            cand.append((mids[j], float(sim[j]), inl, ratio, ncc, c))
            key = (inl, ratio)
            if best is None or key > best[0]:
                best = (key, mids[j], float(sim[j]), inl, ratio, ncc, ng)
        rank = {"DUP": 2, "SCENE": 1, "NONE": 0}
        final = max((c[5] for c in cand), key=lambda c: rank[c])
        bm = best[1] if final == "NONE" else max((c for c in cand if c[5] == final), key=lambda c: (c[2], c[3]))[0]
        bc = next(c for c in cand if c[0] == bm)
        rows.append({"fmb": fid, "best_m3fd": bm, "cos32": f"{bc[1]:.4f}", "inliers": bc[2], "ratio": f"{bc[3]:.3f}",
                     "ncc_warp": "" if bc[4] != bc[4] else f"{bc[4]:.3f}", "class": final, "night": fid in fids,
                     "ctrl_pair_00329": next((f"{c[2]}|{c[3]:.3f}|{c[4]:.3f}|{c[5]}" for c in cand if c[0] == "00329"), "") if fid == ctrl else ""})
        if n % 25 == 0:
            print(now(), n, len(run), fid, final, bc[2], flush=True)
    with open(D / f"fmb_m3fd_overlap{TAG}.csv", "w", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    nr = [r for r in rows if r["night"]]
    ctrl_row = next((r for r in rows if r["fmb"] == ctrl), None)
    summ = {"min_inliers": MIN_INL, "n_fmb_night": len(nr), "DUP": sum(r["class"] == "DUP" for r in nr), "SCENE": sum(r["class"] == "SCENE" for r in nr),
            "NONE": sum(r["class"] == "NONE" for r in nr), "control_fmb_id": ctrl, "control_row": ctrl_row,
            "control_pass": bool(ctrl_row and ctrl_row["ctrl_pair_00329"] and ctrl_row["ctrl_pair_00329"].split("|")[3] in ("DUP", "SCENE"))}
    (D / f"overlap_summary{TAG}.json").write_text(json.dumps(summ, indent=1), encoding="utf-8")
    print(json.dumps(summ, indent=1))
    # visual check sheet: 24 highest-scoring pairs + 12 around the match threshold (|inliers - MIN_INL| smallest)
    srt = sorted(nr, key=lambda r: (-int(r["inliers"]), -float(r["ratio"])))
    top = srt[:24]; rest = [r for r in nr if r not in top]
    near = sorted(rest, key=lambda r: abs(int(r["inliers"]) - MIN_INL))[:12]
    try:
        font = ImageFont.load_default(size=13)
    except TypeError:
        font = ImageFont.load_default()
    cw, ch, cols = 200, 150, 3
    pairs = top + near
    sheet = Image.new("RGB", (cols * (2 * cw + 8), ((len(pairs) + cols - 1) // cols) * (ch + 18) + 20), "white")
    d = ImageDraw.Draw(sheet)
    d.text((4, 3), f"D-c: rows 1-8 = top-24 pairs by inliers; rows 9-12 = 12 pairs nearest inliers={MIN_INL}. Left FMB thermal, right M3FD thermal", fill="black", font=font)
    for k, r in enumerate(pairs):
        x = (k % cols) * (2 * cw + 8); y = 20 + (k // cols) * (ch + 18)
        a = Image.fromarray(ir("FMB", r["fmb"])[0]).resize((cw, ch)); b = Image.fromarray(ir("M3FD", r["best_m3fd"])[0]).resize((cw, ch))
        sheet.paste(a.convert("RGB"), (x, y)); sheet.paste(b.convert("RGB"), (x + cw, y))
        d.text((x + 2, y + ch + 1), f"#{k + 1} {r['fmb']}|{r['best_m3fd']} i{r['inliers']} r{r['ratio']} n{r['ncc_warp']} {r['class']}", fill="black", font=font)
    if sheet.width > 1600:
        sheet = sheet.resize((1600, round(sheet.height * 1600 / sheet.width)), Image.BICUBIC)
    sheet.save(ROOT / "P4" / "P7" / "figures" / "cp1" / f"dc_overlap_sheet{TAG}.png", optimize=True)
    state_update(phase="D", step="D-c overlap", done=f"D-c-overlap{TAG}", outputs={"overlap": f"data/FMB_v2/fmb_m3fd_overlap{TAG}.csv"})


if __name__ == "__main__":
    main()
