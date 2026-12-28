"""CP1 visual outputs (prompt §7), new file -> P4/P7/figures/cp1/*.png (long side <= 1600 px).
  montage DOM | winloss | crops | alpha | ens | forest | errbar | strata | sheets
Fused images are recomputed in memory (fusion_rules) for the montage set only; nothing is saved besides the figures."""
import csv, json, random, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.stdout.reconfigure(encoding="utf-8")
for p in (r"W:\RGB2Thermal\P4\P7\tools", r"W:\RGB2Thermal\P4\thera_pid_kit", r"W:\RGB2Thermal\audit\tools"):
    sys.path.insert(0, p)
from struct_eval import load_gray
import fusion_rules as F
from cp1_eval import Domain, tg_dir, b_dir, CLEAN
from cp1_common import ROOT

FIG = ROOT / "P4" / "P7" / "figures" / "cp1"; FIG.mkdir(parents=True, exist_ok=True)
ST = ROOT / "P4" / "P7" / "stats"
try:
    FONT = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 14)
except (OSError, TypeError):
    FONT = ImageFont.load_default()


def cap(img, path):
    if max(img.size) > 1600:
        s = 1600 / max(img.size); img = img.resize((round(img.width * s), round(img.height * s)), Image.BICUBIC)
    img.save(path, optimize=True)


def stretch(x, lo, hi):
    return np.clip((x.astype(np.float64) - lo) / max(hi - lo, 1) * 255, 0, 255).astype(np.uint8)


def montage(dom):
    D = Domain(dom)
    if dom == "msrs":
        stems = ["00024N", "00838N", "01004N", "01114N"] + random.Random(0).sample([s for s in CLEAN if s not in ("00024N", "00838N", "01004N", "01114N")], 2)
    else:
        stems = [s for s in D.names if (b_dir(dom, 42) / f"{s}.png").exists() and (tg_dir(dom, 42) / f"{s}.png").exists()]
        stems = random.Random(0).sample(stems, min(6, len(stems)))
    if not stems:
        print("montage", dom, "no images yet"); return
    cols = ["RGB", "GT", "TG", "B", "R2", "E2c-R2", "mask E2c"]; T = 200; hdr = 20
    W = Image.new("RGB", (T * len(cols), hdr + T * len(stems)), "white"); d = ImageDraw.Draw(W)
    for j, n in enumerate(cols):
        d.text((j * T + 4, 3), n, fill="black", font=FONT)
    for i, s in enumerate(stems):
        it = D.item(s) if dom != "msrs" or s in CLEAN else None
        if dom == "msrs":
            g = load_gray(ROOT / "P4" / "C1" / "msrs" / "ir_all" / f"{s}.png", 256)
            rgb = np.asarray(Image.open(ROOT / "P4" / "C1" / "msrs" / "rgb_all" / f"{s}.png").convert("RGB").resize((256, 256), Image.BICUBIC))
        else:
            g, rgb = it["g"], it["rgb256"]
        tg, b = load_gray(tg_dir(dom, 42) / f"{s}.png", 256), load_gray(b_dir(dom, 42) / f"{s}.png", 256)
        out, masks, L = F.all_rules(tg, b, rgb)
        lo, hi = np.percentile(g, 1), np.percentile(g, 99)
        tiles = [rgb, g, tg, b, out["R2"], out["E2c-R2"], (masks["E2c"] * 255).astype(np.uint8)]
        for j, t in enumerate(tiles):
            t = t if t.ndim == 3 else (stretch(t, lo, hi) if j < 6 else t)
            W.paste(Image.fromarray(t).convert("RGB").resize((T, T), Image.BICUBIC), (j * T, hdr + i * T))
        d.text((3, hdr + i * T + 3), s, fill="yellow", font=FONT, stroke_width=1, stroke_fill="black")
    cap(W, FIG / f"montage_{dom}.png"); print("montage", dom, stems)


def perimg(dom, seeds=None):
    rows = []
    for dd in (ROOT / "P4" / "P7" / "eval" / dom).glob("s*"):
        if seeds and dd.name[1:] not in seeds:
            continue
        if (dd / "per_image.csv").exists():
            rows += list(csv.DictReader(open(dd / "per_image.csv", encoding="utf-8")))
    return rows


def perobj(dom, seeds=None):
    rows = []
    for dd in (ROOT / "P4" / "P7" / "eval" / dom).glob("s*"):
        if seeds and dd.name[1:] not in seeds:
            continue
        if (dd / "per_object.csv").exists():
            rows += list(csv.DictReader(open(dd / "per_object.csv", encoding="utf-8")))
    return rows


def winloss():
    """MSRS: per-image (seed-averaged) Δ vs TG of R2 and E2c-R2: person recall first, then pearson."""
    ob = perobj("msrs"); im = perimg("msrs")
    rec = defaultdict(lambda: defaultdict(list)); pe = defaultdict(lambda: defaultdict(list))
    for r in ob:
        if r["cls"] == "person" and r["gt_hot"] == "True":
            rec[r["config"]][r["stem"]].append(r["pred_hot"] == "True")
    for r in im:
        if r["pearson"] not in ("", "nan"):
            pe[r["config"]][r["name"]].append(float(r["pearson"]))
    score = {}
    for s in CLEAN:
        dr = np.mean([np.mean(rec["R2"][s]) - np.mean(rec["TG"][s]), np.mean(rec["E2c-R2"][s]) - np.mean(rec["TG"][s])]) if rec["TG"].get(s) else 0.0
        dp = np.mean([np.mean(pe["R2"][s]) - np.mean(pe["TG"][s]), np.mean(pe["E2c-R2"][s]) - np.mean(pe["TG"][s])])
        score[s] = (dr, dp)
    order = sorted(CLEAN, key=lambda s: score[s])
    best, worst = order[::-1][:6], order[:6]
    D = Domain("msrs"); T = 160; cols = ["RGB", "GT", "TG s42", "R2 s42", "E2c-R2 s42"]
    W = Image.new("RGB", (T * len(cols) * 2 + 10, 22 + T * 6), "white"); d = ImageDraw.Draw(W)
    d.text((4, 3), "Trái: 6 ảnh fusion cải thiện nhiều nhất so với TG (Δ recall người, rồi Δ pearson; TB 10 seed). Phải: 6 ảnh tệ nhất.", fill="black", font=FONT)
    for side, lst in ((0, best), (1, worst)):
        for i, s in enumerate(lst):
            it = D.item(s); tg, b = load_gray(tg_dir("msrs", 42) / f"{s}.png", 256), load_gray(b_dir("msrs", 42) / f"{s}.png", 256)
            out, masks, L = F.all_rules(tg, b, it["rgb256"]); g = it["g"]; lo, hi = np.percentile(g, 1), np.percentile(g, 99)
            for j, t in enumerate([it["rgb256"], g, tg, out["R2"], out["E2c-R2"]]):
                t = t if t.ndim == 3 else stretch(t, lo, hi)
                W.paste(Image.fromarray(t).convert("RGB").resize((T, T)), (side * (T * 5 + 10) + j * T, 22 + i * T))
            d.text((side * (T * 5 + 10) + 3, 22 + i * T + 2), f"{s} Δrec {score[s][0]:+.2f} Δr {score[s][1]:+.3f}", fill="yellow", font=FONT, stroke_width=1, stroke_fill="black")
    cap(W, FIG / "winloss_msrs.png"); print("winloss", best, worst)


def crops():
    """12 persons TG missed & R2 caught; 12 TG caught & R2 missed (MSRS seed 42)."""
    ob = [r for r in perobj("msrs", ["42"]) if r["cls"] == "person" and r["gt_hot"] == "True" and r["config"] in ("TG", "R2")]
    h = defaultdict(dict)
    for r in ob:
        h[(r["stem"], r["obj"])][r["config"]] = r["pred_hot"] == "True"
    a = [k for k, v in h.items() if len(v) == 2 and not v["TG"] and v["R2"]]; b = [k for k, v in h.items() if len(v) == 2 and v["TG"] and not v["R2"]]
    rng = random.Random(0); a = rng.sample(a, min(12, len(a))); b = rng.sample(b, min(12, len(b)))
    D = Domain("msrs"); T = 96
    W = Image.new("RGB", (T * 4 * 2 + 12, 40 + T * 12), "white"); d = ImageDraw.Draw(W)
    d.text((4, 3), f"Trái: TG bỏ sót, R2 bắt được ({len(a)}). Phải: TG bắt, R2 bỏ sót ({len(b)}). Cột: RGB | GT | TG | R2 (s42, crop quanh người)", fill="black", font=FONT)
    for side, lst in ((0, a), (1, b)):
        for i, (s, o) in enumerate(lst):
            it = D.item(s); obj = next(x for x in it["objs"] if x["obj"] == o)
            ys, xs = np.nonzero(obj["core"]); cy, cx = int(ys.mean()), int(xs.mean()); hs = max(16, int(max(np.ptp(ys), np.ptp(xs)) * 1.2))
            box = (max(0, cx - hs), max(0, cy - hs), min(256, cx + hs), min(256, cy + hs))
            tg, b2 = load_gray(tg_dir("msrs", 42) / f"{s}.png", 256), load_gray(b_dir("msrs", 42) / f"{s}.png", 256)
            out, _, _ = F.all_rules(tg, b2, it["rgb256"]); g = it["g"]; lo, hi = np.percentile(g, 1), np.percentile(g, 99)
            for j, t in enumerate([it["rgb256"], g, tg, out["R2"]]):
                t = t if t.ndim == 3 else stretch(t, lo, hi)
                W.paste(Image.fromarray(t).convert("RGB").crop(box).resize((T, T)), (side * (T * 4 + 12) + j * T, 40 + i * T))
            d.text((side * (T * 4 + 12) + 2, 40 + i * T + 1), s, fill="yellow", font=FONT, stroke_width=1, stroke_fill="black")
    cap(W, FIG / "crops_msrs.png"); print("crops", len(a), len(b))


def seed_table(tag):
    p = ST / tag / "per_seed.csv"
    if not p.exists():
        return {}
    t = defaultdict(lambda: defaultdict(dict))
    for r in csv.DictReader(open(p, encoding="utf-8")):
        t[r["config"]][r["metric"]][r["seed"]] = float(r["value"])
    return t


def alpha():
    mets = [("pearson", "pearson"), ("recall_person", "recall người"), ("false_hot_per_img", "false_hot/ảnh"), ("dists", "DISTS")]
    fig, ax = plt.subplots(1, 4, figsize=(16, 4), dpi=100)
    for tag, col in (("msrs", "#1f77b4"), ("m3fdN", "#d62728"), ("fmb", "#2ca02c"), ("fmb_ZS", "#98df8a")):
        t = seed_table(tag)
        if not t:
            continue
        names = ["TG"] + [f"E1_a{a:.1f}" for a in np.round(np.arange(0.1, 1.0, 0.1), 1)] + ["Bp"]
        names = ["R2" if n == "E1_a0.5" else n for n in names]
        al = np.round(np.arange(0, 1.01, 0.1), 1)
        for k, (m, lab) in enumerate(mets):
            mu, sd = [], []
            for n in names:
                v = list(t.get(n, {}).get(m, {}).values())
                mu.append(np.mean(v) if v else np.nan); sd.append(np.std(v, ddof=1) if len(v) > 1 else 0)
            ax[k].errorbar(al, mu, yerr=sd, marker="o", ms=3, capsize=2, color=col, label=tag)
            ax[k].set_title(lab); ax[k].set_xlabel("α (0 = TG, 1 = B′)")
    ax[0].legend(fontsize=8); fig.suptitle("E1: đường α (mean ± sd theo seed; MSRS 10 seed, domain mới seed 42)")
    fig.tight_layout(); fig.savefig(FIG / "alpha_curve.png"); plt.close(fig)


def ens():
    t = seed_table("msrs")
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), dpi=100)
    for k, (m, lab) in enumerate((("recall_person", "recall người"), ("pearson", "pearson"))):
        for fam, col in (("TG-ens", "#1f77b4"), ("Bp-ens", "#ff7f0e"), ("R2", "#2ca02c")):
            xs, ys = [], []
            for kk in (1, 2, 4, 10):
                n = f"{fam}-{kk}"; v = t.get(n, {}).get(m, {})
                if kk == 1:
                    v = t.get({"TG-ens": "TG", "Bp-ens": "Bp", "R2": "R2"}[fam], {}).get(m, {}); v = {"42": v["42"]} if "42" in v else {}
                if v:
                    xs.append(kk); ys.append(np.mean(list(v.values())))
            ax[k].plot(xs, ys, marker="o", color=col, label=fam + "-k")
        ax[k].set_xscale("log"); ax[k].set_xticks([1, 2, 4, 10]); ax[k].set_xticklabels(["1", "2", "4", "10"]); ax[k].set_title(lab); ax[k].set_xlabel("k (số seed trung bình)")
    ax[0].legend(); fig.suptitle("E7 (MSRS clean98): ensemble k seed. R2-1 = 1 seed mỗi nguồn (2 mẫu)"); fig.tight_layout(); fig.savefig(FIG / "ens_k_msrs.png"); plt.close(fig)


def forest():
    p = ST / "msrs" / "deltas.csv"
    if not p.exists():
        return
    rows = list(csv.DictReader(open(p, encoding="utf-8")))
    order = ["B", "Bp", "R2"] + [f"E1_a{a:.1f}" for a in (0.1, 0.2, 0.3, 0.4, 0.6, 0.7, 0.8, 0.9)] + [f"E2{v}-{g}" for v in "abc" for g in ("TG", "R2")] + \
            ["E3_p1", "E3_pinf", "E4-TG", "E4-R2", "E6_TG_t200", "E6_TG_t400", "E6_TG_t600", "E6_R2B_t400"]   # E5/E7 have their own registered comparisons (ens plot, tables)
    mets = [("recall_person", "Δ recall người"), ("pearson", "Δ pearson"), ("false_hot_per_img", "Δ false_hot/ảnh")]
    fig, ax = plt.subplots(1, 6, figsize=(20, 7.5), dpi=80, sharey=True)
    for c, ref in enumerate(("TG", "R2")):
        for k, (m, lab) in enumerate(mets):
            a = ax[c * 3 + k]; ys = []
            for i, cfg in enumerate(order):
                r = next((x for x in rows if x["config"] == cfg and x["ref"] == ref and x["metric"] == m), None)
                if r:
                    e, lo, hi = float(r["delta"]), float(r["ci_lo"]), float(r["ci_hi"])
                    a.errorbar([e], [i], xerr=[[e - lo], [hi - e]], fmt="o", ms=3, color="#d62728" if cfg.startswith("E2c-R2") else "#1f77b4")
            a.axvline(0, color="gray", lw=0.8); a.set_title(f"{lab} vs {ref}", fontsize=9)
    ax[0].set_yticks(range(len(order))); ax[0].set_yticklabels(order, fontsize=8); ax[0].invert_yaxis()
    fig.suptitle("Forest plot MSRS clean98: Δ so với TG (3 cột trái) và so với R2 (3 cột phải), CI 95 % bootstrap trên metric theo ảnh/vật đã TB qua seed")
    fig.tight_layout(); fig.savefig(FIG / "forest_msrs.png"); plt.close(fig)


def errbar():
    t = seed_table("msrs")
    mets = [("recall_person", "recall người"), ("recall_vehicle", "recall xe"), ("pearson", "pearson"), ("dists", "DISTS"), ("false_hot_per_img", "false_hot/ảnh"), ("psnr", "PSNR")]
    fig, ax = plt.subplots(1, len(mets), figsize=(18, 3.6), dpi=90)
    cf = ["TG", "B", "R2", "E2c-R2"]
    for k, (m, lab) in enumerate(mets):
        mu = [np.mean(list(t[c][m].values())) if t.get(c, {}).get(m) else np.nan for c in cf]
        sd = [np.std(list(t[c][m].values()), ddof=1) if len(t.get(c, {}).get(m, {})) > 1 else 0 for c in cf]
        n = [len(t.get(c, {}).get(m, {})) for c in cf]
        ax[k].bar(range(4), mu, yerr=sd, capsize=4, color=["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"])
        ax[k].set_xticks(range(4)); ax[k].set_xticklabels([f"{c}\n(n={x})" for c, x in zip(cf, n)], fontsize=8); ax[k].set_title(lab)
        lo = np.nanmin(np.array(mu) - np.array(sd)); hi = np.nanmax(np.array(mu) + np.array(sd)); ax[k].set_ylim(lo - 0.15 * (hi - lo + 1e-9), hi + 0.15 * (hi - lo + 1e-9))
    fig.suptitle("MSRS clean98: mean ± sd theo seed (ddof 1); n = số seed"); fig.tight_layout(); fig.savefig(FIG / "errbar_msrs_10seed.png"); plt.close(fig)


def strata():
    p = ST / "msrs" / "strata.csv"
    if not p.exists():
        return
    rows = [r for r in csv.DictReader(open(p, encoding="utf-8")) if r["stratum"] in ("size_person", "near_lamp", "tg_caught")]
    cf = ["TG", "B", "R2", "E2c-R2"]
    fig, ax = plt.subplots(1, 3, figsize=(15, 4), dpi=90)
    for k, (st, levels) in enumerate((("size_person", ["small", "medium", "large"]), ("near_lamp", ["lt10px", "ge10px"]), ("tg_caught", ["caught", "missed"]))):
        for j, c in enumerate(cf):
            v = []; n = []
            for lv in levels:
                r = next((x for x in rows if x["stratum"] == st and x["level"] == lv and x["config"] == c), None)
                v.append(float(r["recall"]) if r else np.nan); n.append(int(r["n_obj_seed"]) if r else 0)
            ax[k].bar(np.arange(len(levels)) + j * 0.2 - 0.3, v, width=0.2, label=c)
        ax[k].set_xticks(range(len(levels))); ax[k].set_xticklabels([f"{lv}\n(n={x})" for lv, x in zip(levels, n)]); ax[k].set_title(st)
    ax[0].legend(fontsize=8); fig.suptitle("MSRS: recall theo tầng (gộp vật × seed); n = số (vật, seed)"); fig.tight_layout(); fig.savefig(FIG / "strata_msrs.png"); plt.close(fig)


def sheets():
    for src, dst in ((ROOT / "P4" / "P7" / "figures" / "label_sheets" / "FMB_sheet_1.png", "da_sheet_FMB_1.png"),
                     (ROOT / "P4" / "P7" / "figures" / "label_sheets" / "M3FD_sheet_1.png", "da_sheet_M3FD_1.png")):
        cap(Image.open(src).convert("RGB"), FIG / dst)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "montage":
        montage(sys.argv[2])
    else:
        globals()[c]()
