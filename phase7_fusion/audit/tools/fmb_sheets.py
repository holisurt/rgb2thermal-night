#!/usr/bin/env python
"""CP0-finish V20 (new file): FMB day/night visual-labelling preparation. RGB only (no thermal, no model output).
Candidates = every FMB image (train + test) with 46 <= Y_med <= 110 (Y_med from checkpoints/night_list_FMB.csv, D22).
idx = rank by Y_med ascending (ties by split, stem). Writes checkpoints/fmb_candidates.csv (all candidates) and at most
6 numbered contact sheets (48 per sheet, 160 px cells) = the 288 lowest-Y_med candidates, checkpoints/figures/fmb_sheet_*.png.
Images are read straight from the downloaded zips (nothing extracted to disk). No label is assigned here."""
import csv, io, zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

CK = Path(r"W:\RGB2Thermal\checkpoints"); DL = Path(r"G:\RGB2Thermal_dl\FMB")
LO, HI, PER, MAXS, CW, TH, LH, COLS = 46.0, 110.0, 48, 6, 160, 120, 16, 8
rows = [r for r in csv.DictReader(open(CK / "night_list_FMB.csv", encoding="utf-8-sig")) if LO <= float(r["Y_med"]) <= HI]
rows.sort(key=lambda r: (float(r["Y_med"]), r["split"], r["stem"]))
n_sheet_imgs = min(len(rows), PER * MAXS)
with open(CK / "fmb_candidates.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["idx", "file", "split", "Y_med", "sheet"])
    for i, r in enumerate(rows, 1):
        w.writerow([i, r["rgb_member"], r["split"], r["Y_med"], (i - 1) // PER + 1 if i <= n_sheet_imgs else ""])
try:
    font = ImageFont.load_default(size=11)
except TypeError:
    font = ImageFont.load_default()
zips = {s: zipfile.ZipFile(DL / f"{s}.zip") for s in ("train", "test")}
(CK / "figures").mkdir(exist_ok=True)
for s in range((n_sheet_imgs + PER - 1) // PER):
    chunk = rows[s * PER:(s + 1) * PER]
    nrow = (len(chunk) + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * CW, 22 + nrow * (TH + LH)), "white")
    d = ImageDraw.Draw(sheet)
    d.text((4, 4), f"FMB candidates 46<=Y_med<=110, sheet {s + 1}: idx {s * PER + 1}-{s * PER + len(chunk)} of {len(rows)} (RGB only, sorted by Y_med)", fill="black", font=font)
    for j, r in enumerate(chunk):
        i = s * PER + j + 1
        with Image.open(io.BytesIO(zips[r["split"]].read(r["rgb_member"]))) as im:
            im = im.convert("RGB"); im.thumbnail((CW, TH))
            x = (j % COLS) * CW; y = 22 + (j // COLS) * (TH + LH)
            sheet.paste(im, (x + (CW - im.width) // 2, y + (TH - im.height) // 2))
        d.text((x + 3, y + TH + 1), f"{i} {r['split'][:2]}/{r['stem']} Y{float(r['Y_med']):.0f}", fill="black", font=font)
        d.text((x + 3, y + 3), str(i), fill="yellow", font=font, stroke_width=1, stroke_fill="black")
    out = CK / "figures" / f"fmb_sheet_{s + 1}.png"
    sheet.save(out, optimize=True)
    if out.stat().st_size > 1_500_000:   # keep the zip small: palette PNG (visual labelling only)
        sheet.quantize(256, method=Image.Quantize.MEDIANCUT).save(out, optimize=True)
    print(out.name, sheet.size, out.stat().st_size)
print(f"candidates={len(rows)} (train {sum(r['split'] == 'train' for r in rows)}, test {sum(r['split'] == 'test' for r in rows)}); on sheets: {n_sheet_imgs}; "
      f"Y_med range on sheets {float(rows[0]['Y_med']):.1f}-{float(rows[n_sheet_imgs - 1]['Y_med']):.1f}")
