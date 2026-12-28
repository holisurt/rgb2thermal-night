"""CP1 D-a step 2 (new file): stratified labelling sample + RGB-only contact sheets.
10 deciles of Y_med (features.csv); seed 0: 288 train + 96 holdout, spread evenly over deciles (largest remainder:
28.8 / 9.6 per decile). Sheet order = random permutation (seed 0) so the labeller sees neither Y_med order nor split.
Sheets: 48 cells, 160 px cells (full-frame RGB thumbnail), index number printed; NO thermal, NO model output.
Outputs: data/<set>_v2/label_sample.csv (idx, file, id, split, decile), P4/P7/figures/label_sheets/<set>_sheet_<k>.png"""
import csv, io, sys, zipfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT, state_update

DL = Path(r"G:\RGB2Thermal_dl")
PER, CW, TH, COLS = 48, 160, 120, 8


def alloc(total, k=10):
    base = [total // k] * k
    for i in range(total - sum(base)):
        base[i] += 1
    return base


def main(ds):
    rows = list(csv.DictReader(open(ROOT / "data" / f"{ds}_v2" / "features.csv", encoding="utf-8")))
    y = np.array([float(r["Y_med"]) for r in rows])
    order = np.argsort(y, kind="stable")
    dec = np.empty(len(rows), int)
    for d, chunk in enumerate(np.array_split(order, 10)):
        dec[chunk] = d + 1
    rng = np.random.default_rng(0)
    ntr, nho = alloc(288), alloc(96)
    pick = []
    for d in range(1, 11):
        ids = rng.permutation(np.nonzero(dec == d)[0])
        pick += [(i, "train", d) for i in ids[:ntr[d - 1]]] + [(i, "holdout", d) for i in ids[ntr[d - 1]:ntr[d - 1] + nho[d - 1]]]
    perm = np.random.default_rng(0).permutation(len(pick))
    pick = [pick[j] for j in perm]
    out = ROOT / "data" / f"{ds}_v2"
    with open(out / "label_sample.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["idx", "file", "id", "split", "decile", "Y_med"])
        for k, (i, sp, d) in enumerate(pick, 1):
            w.writerow([k, rows[i]["rgb_member"], rows[i]["id"], sp, d, rows[i]["Y_med"]])
    zips = ({s: zipfile.ZipFile(DL / "FMB" / f"{s}.zip") for s in ("train", "test")} if ds == "FMB"
            else {"all": zipfile.ZipFile(DL / "M3FD" / "M3FD_Detection.zip")})
    try:
        font = ImageFont.load_default(size=22)
    except TypeError:
        font = ImageFont.load_default()
    fd = ROOT / "P4" / "P7" / "figures" / "label_sheets"; fd.mkdir(parents=True, exist_ok=True)
    for s in range((len(pick) + PER - 1) // PER):
        chunk = pick[s * PER:(s + 1) * PER]
        nrow = (len(chunk) + COLS - 1) // COLS
        sheet = Image.new("RGB", (COLS * CW, nrow * TH), "white")
        d = ImageDraw.Draw(sheet)
        for j, (i, sp, dd) in enumerate(chunk):
            r = rows[i]
            with Image.open(io.BytesIO(zips[r["split"]].read(r["rgb_member"]))) as im:
                im = im.convert("RGB").resize((CW, TH), Image.BICUBIC)
            x, yy = (j % COLS) * CW, (j // COLS) * TH
            sheet.paste(im, (x, yy))
            d.rectangle([x, yy, x + CW - 1, yy + TH - 1], outline="white")
            d.text((x + 3, yy + 1), str(s * PER + j + 1), fill="yellow", font=font, stroke_width=2, stroke_fill="black")
        sheet.save(fd / f"{ds}_sheet_{s + 1}.png", optimize=True)
    print(ds, "sample", len(pick), "sheets", (len(pick) + PER - 1) // PER)
    state_update(phase="D", step=f"D-a2 sample {ds}", done=f"D-a2-sample-{ds}", outputs={f"label_sample_{ds}": f"data/{ds}_v2/label_sample.csv"})


if __name__ == "__main__":
    for ds in sys.argv[1:]:
        main(ds)
