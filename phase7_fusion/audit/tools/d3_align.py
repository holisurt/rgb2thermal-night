"""CP0+ D3: RGB-thermal alignment report (report only, nothing excluded).
Per pair at 256 px (resize so that the SHORT side = 256, PIL BICUBIC, full frame): Sobel gradient magnitude of gray RGB and of
thermal; cv2.phaseCorrelate (Hanning window) on the two gradient maps -> (dx, dy), response; NCC of the gradient maps.
Reference: MSRS night152 (raw test vi/ir 640x480). Flag: |shift| > 3 px AND response >= MSRS median response.
Border check at native resolution: number of all-zero rows / columns in RGB and in thermal.
Out: checkpoints/alignment_report.csv, alignment_summary.json, figures/alignment_shift.png"""
import csv, json, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw

DATA = Path(r"W:\RGB2Thermal\data"); CK = Path(r"W:\RGB2Thermal\checkpoints")
MS = Path(r"W:\RGB2Thermal\ThermalGen\datasets_raw\MSRS\test")
cv2.setNumThreads(1)


def load(p, rgb):
    im = Image.open(p).convert("RGB" if rgb else "L")
    a_native = np.asarray(im.convert("L"))
    w, h = im.size; s = 256 / min(w, h)
    im = im.resize((round(w * s), round(h * s)), Image.BICUBIC)
    a = np.asarray(im.convert("L"), dtype=np.float32)
    return a, a_native


def grad(a):
    gx = cv2.Sobel(a, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(a, cv2.CV_32F, 0, 1, ksize=3)
    return np.sqrt(gx * gx + gy * gy)


def zero_lines(a):
    return int((a.max(1) == 0).sum()), int((a.max(0) == 0).sum())


def one(rgb_p, ir_p):
    r, rn = load(rgb_p, True); t, tn = load(ir_p, False)
    if r.shape != t.shape:
        t = cv2.resize(t, (r.shape[1], r.shape[0]), interpolation=cv2.INTER_CUBIC)
    gr, gt = grad(r), grad(t)
    win = cv2.createHanningWindow((gr.shape[1], gr.shape[0]), cv2.CV_32F)
    (dx, dy), resp = cv2.phaseCorrelate(gr, gt, win)
    a, b = gr - gr.mean(), gt - gt.mean()
    ncc = float((a * b).sum() / (np.sqrt((a * a).sum() * (b * b).sum()) + 1e-9))
    zr, zc = zero_lines(rn); zr2, zc2 = zero_lines(tn)
    return dict(dx=float(dx), dy=float(dy), shift=float(np.hypot(dx, dy)), response=float(resp), ncc_grad=ncc,
                zero_rows_rgb=zr, zero_cols_rgb=zc, zero_rows_ir=zr2, zero_cols_ir=zc2,
                size_rgb=f"{rn.shape[1]}x{rn.shape[0]}", size_ir=f"{tn.shape[1]}x{tn.shape[0]}")


def main():
    rows = []
    man = json.loads(Path(r"W:\RGB2Thermal\P4\C1\msrs\manifest_night152.json").read_text(encoding="utf-8"))
    for it in man["items"]:
        rows.append({"set": "MSRS_night152", "stem": Path(it["name"]).stem, **one(MS / "vi" / it["name"], MS / "ir" / it["name"])})
    for s in ("FMB", "M3FD"):
        for p in sorted((DATA / s / "night" / "rgb").glob("*.png")):
            rows.append({"set": s, "stem": p.stem, **one(p, DATA / s / "night" / "thermal" / p.name)})
    med = float(np.median([r["response"] for r in rows if r["set"] == "MSRS_night152"]))
    for r in rows:
        r["flag_misaligned"] = r["shift"] > 3 and r["response"] >= med
    with open(CK / "alignment_report.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    summ = {"msrs_median_response": med}
    for s in sorted({r["set"] for r in rows}):
        sub = [r for r in rows if r["set"] == s]
        sh = np.array([r["shift"] for r in sub]); rp = np.array([r["response"] for r in sub]); nc = np.array([r["ncc_grad"] for r in sub])
        summ[s] = {"n": len(sub), "shift_p50": float(np.median(sh)), "shift_p90": float(np.percentile(sh, 90)), "shift_max": float(sh.max()),
                   "n_shift_gt3": int((sh > 3).sum()), "response_p50": float(np.median(rp)), "ncc_grad_p50": float(np.median(nc)),
                   "ncc_grad_p10": float(np.percentile(nc, 10)), "n_flag_misaligned": int(sum(r["flag_misaligned"] for r in sub)),
                   "n_with_zero_border_rgb": int(sum((r["zero_rows_rgb"] + r["zero_cols_rgb"]) > 0 for r in sub)),
                   "n_with_zero_border_ir": int(sum((r["zero_rows_ir"] + r["zero_cols_ir"]) > 0 for r in sub)),
                   "sizes": sorted({r["size_rgb"] + "/" + r["size_ir"] for r in sub})}
    (CK / "alignment_summary.json").write_text(json.dumps(summ, indent=1), encoding="utf-8")
    # figure: shift histograms per set (PIL, no matplotlib)
    sets = sorted({r["set"] for r in rows}); bins = np.arange(0, 21, 1.0)
    W, H = 1200, 160 * len(sets) + 30
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    d.text((5, 5), "Phase-correlation shift |(dx,dy)| (px at 256 short side) per pair; last bin = >=20; red line = 3 px", fill="black")
    for k, s in enumerate(sets):
        sh = np.clip([r["shift"] for r in rows if r["set"] == s], 0, 19.99); h, _ = np.histogram(sh, bins)
        y0 = 30 + k * 160; x0 = 140; bw = (W - x0 - 20) / len(h); mx = max(h.max(), 1)
        d.text((5, y0 + 60), f"{s} (n={len(sh)})", fill="black")
        for i, c in enumerate(h):
            bh = 120 * c / mx
            d.rectangle([x0 + i * bw + 1, y0 + 130 - bh, x0 + (i + 1) * bw - 1, y0 + 130], fill=(70, 110, 180))
            d.text((x0 + i * bw + 2, y0 + 132), str(int(bins[i])), fill="black")
            if c:
                d.text((x0 + i * bw + 2, y0 + 118 - bh), str(int(c)), fill="black")
        xl = x0 + 3 * bw; d.line([xl, y0, xl, y0 + 130], fill="red", width=2)
    im.save(CK / "figures" / "alignment_shift.png")
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
