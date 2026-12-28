"""CP4b (copy of v1_contact_cp4a.py + train-day rows, T1 aligned dir; CP4a file unchanged): visual check sheet P4/P8/figs/v1_contact.png.
Rows: 8 KAIST-N frames (seed 0 among frames with >= 1 hot person) + 8 train-night set05 (seed 0 of 11) + 8 train-day set00 (seed 0 of 10).
Columns: RGB, GT, TG14 current, P1, TG10, TG7, B (KAIST-N only). Missing outputs (GPU jobs not run) -> grey cell 'chưa chạy'.
Two panels: display scale = p1-p99 of the row's GT; and each cell scaled by its own p1-p99."""
import csv, json, random, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P8\tools")
from cp4a_common import ROOT, P8, changelog  # noqa: E402
import cp3_eval as C3  # noqa: E402,F401
import cp1_eval as E  # noqa: E402
import cp1_stats as S  # noqa: E402
import cp3_stats as S3  # noqa: E402,F401

K = ROOT / "data" / "KAIST_v2"; TN = P8 / "data" / "train_night"; V1 = P8 / "v1"
C = 150


def p0():
    D = S.Data("kaistN")
    v = [S.fnum(r["pearson"]) for r in D.I["TG"]["42"].values()]
    v = [x for x in v if x is not None]
    out = {"p0_mean_pearson_TG14_s42_kaistN": float(np.mean(v)), "median": float(np.median(v)), "n": len(v),
           "frac_negative": float(np.mean(np.array(v) < 0))}
    V1.mkdir(parents=True, exist_ok=True)
    (V1 / "p0.json").write_text(json.dumps(out, indent=1), encoding="utf-8"); print(out)


def font(sz=12):
    for f in (r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\segoeui.ttf"):
        try:
            return ImageFont.truetype(f, sz)
        except OSError:
            pass
    return ImageFont.load_default()


def g256(p):
    with Image.open(p) as im:
        return np.asarray(im.convert("L").resize((256, 256), Image.BICUBIC), np.float64)


def scale(x, lo, hi):
    return Image.fromarray(np.clip((x - lo) / max(hi - lo, 1e-6) * 255, 0, 255).astype(np.uint8)).resize((C, C), Image.BILINEAR)


def sheet():
    stats = list(csv.DictReader(open(K / "label_stats_per_image.csv", encoding="utf-8")))
    hot = sorted(Path(r["file"]).stem for r in stats if int(r["n_hot_person"]) > 0)
    ks = sorted(random.Random(0).sample(hot, 8))
    tn = sorted(Path(r["file"]).stem for r in csv.DictReader(open(TN / "eval_set.csv", encoding="utf-8")))
    ts = sorted(random.Random(0).sample(tn, 8))
    cols = ["RGB", "GT", "TG14 hiện tại", "P1 (khung đầy đủ)", "TG10", "TG7", "B"]
    kd = {"TG14 hiện tại": C3.C2.tg_dir("kaistN", 42, False), "B": E.b_dir("kaistN", 42),
          "P1 (khung đầy đủ)": V1 / "kaistN_P1_s42", "TG10": V1 / "kaistN_S10_s42", "TG7": V1 / "kaistN_S7_s42"}
    td = {"TG14 hiện tại": V1 / "train_T0_s42", "P1 (khung đầy đủ)": V1 / "train_T1_s42"}
    TD = P8 / "data" / "train_day"; dd = {"TG14 hiện tại": V1 / "train_T0d_s42"}
    ds = sorted(random.Random(0).sample(sorted(Path(r["file"]).stem for r in csv.DictReader(open(TD / "eval_set.csv", encoding="utf-8"))), 8))
    rows = [("KAIST-N", s, K / "rgb_tg" / f"{s}.png", K / "gt256" / f"{s}.png", kd) for s in ks] + \
           [("train-night set05", s, TN / "rgb_tg" / f"{s}.png", TN / "gt256" / f"{s}.png", td) for s in ts] + \
           [("train-day set00", s, TD / "rgb_tg" / f"{s}.png", TD / "gt256" / f"{s}.png", dd) for s in ds]
    f, fs = font(13), font(11); L = 150; H = 22
    W_ = L + len(cols) * (C + 4)
    out = Image.new("RGB", (2 * W_ + 30, H + len(rows) * (C + 4) + 40), "white"); d = ImageDraw.Draw(out)
    for pane, mode in enumerate(("thang = p1–p99 của GT theo hàng", "mỗi ô tự co giãn p1–p99 của chính nó")):
        x0 = pane * (W_ + 30)
        d.text((x0 + 4, 2), mode, fill="black", font=f)
        for j, c in enumerate(cols):
            d.text((x0 + L + j * (C + 4) + 2, H), c, fill="black", font=fs)
        for i, (grp, s, prgb, pgt, dirs) in enumerate(rows):
            y = H + 18 + i * (C + 4)
            d.text((x0 + 2, y + 2), grp, fill="black", font=fs); d.text((x0 + 2, y + 18), s, fill="black", font=fs)
            gt = g256(pgt); glo, ghi = np.percentile(gt, [1, 99])
            for j, c in enumerate(cols):
                xx = x0 + L + j * (C + 4)
                if c == "RGB":
                    with Image.open(prgb) as im:
                        out.paste(im.convert("RGB").resize((C, C), Image.BILINEAR), (xx, y)); continue
                p = pgt if c == "GT" else (dirs.get(c) / f"{s}.png" if dirs.get(c) is not None else None)
                if p is None or not p.exists():
                    d.rectangle([xx, y, xx + C - 1, y + C - 1], fill=(225, 225, 225))
                    d.text((xx + 8, y + C // 2 - 8), "không áp dụng" if dirs.get(c) is None else "chưa có", fill=(90, 90, 90), font=fs)
                    continue
                x = g256(p)
                lo, hi = (glo, ghi) if pane == 0 else np.percentile(x, [1, 99])
                out.paste(scale(x, lo, hi).convert("RGB"), (xx, y))
    (P8 / "figs").mkdir(parents=True, exist_ok=True)
    out.save(P8 / "figs" / "v1_contact.png"); print("sheet", out.size, ks, ts)
    changelog("P4/P8/figs/v1_contact.png", "hình kiểm bằng mắt V1 cập nhật CP4b: 8 KAIST-N + 8 train-night set05 + 8 train-day set00, đủ cột TG14, P1, TG10, TG7, B", "CP4b Pha 6.2", "D30", P8 / "figs" / "v1_contact.png")


if __name__ == "__main__":
    {"p0": p0, "sheet": sheet}[sys.argv[1]]()
