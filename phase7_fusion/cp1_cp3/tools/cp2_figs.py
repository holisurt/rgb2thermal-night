"""CP2 figures (new file). Static PNGs (matplotlib, Arial, light surface; categorical slots from the dataviz reference
palette in fixed order). Output: P4/P7/figures/cp2/.
  mech      -> mech_survival.png, mech_amplitude.png         (C1, stats/msrs/mech_*.csv)
  forest    -> forest_alldomains.png                         (C5, stats_cp2/<tag>/deltas.csv)
  alpha     -> alpha_curve_all.png                           (C5, stats_cp2/<tag>/per_seed.csv)
  when      -> when_fusion_helps.png                         (C5)"""
import csv, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"W:\RGB2Thermal"); P7 = ROOT / "P4" / "P7"; FIG = P7 / "figures" / "cp2"; FIG.mkdir(parents=True, exist_ok=True)
ST = P7 / "stats" / "msrs"; ST2 = P7 / "stats_cp2"
plt.rcParams.update({"font.family": "Arial", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#999999", "axes.labelcolor": "#191919", "xtick.color": "#666666", "ytick.color": "#666666",
                     "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6, "axes.axisbelow": True})
C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2 = "#191919", "#666666"


def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def mech():
    S = rd(ST / "mech_survival.csv"); cnt = {(r["cls"], r["group"]): r for r in rd(ST / "mech_counts.csv")}
    rules = ["R2", "E1_a0.3", "E1_a0.7", "E2c-R2"]; lab = {"R2": "R2 (α 0,5)", "E1_a0.3": "E1 α 0,3", "E1_a0.7": "E1 α 0,7", "E2c-R2": "E2c-R2"}
    groups = ["TG-only", "B-only", "both"]
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True)
    for ax, cls, title in ((axs[0], "false", "Blob nóng GIẢ: tỉ lệ vẫn là blob giả trong ảnh ghép"),
                           (axs[1], "real", "Blob nóng THẬT: tỉ lệ được giữ lại trong ảnh ghép")):
        w = 0.19
        for i, rule in enumerate(rules):
            xs, ys, lo, hi = [], [], [], []
            for gi, gname in enumerate(groups):
                r = next(x for x in S if x["cls"] == cls and x["group"] == gname and x["rule"] == rule)
                xs.append(gi + (i - 1.5) * (w + 0.01)); ys.append(float(r["survival"])); lo.append(float(r["ci_lo"])); hi.append(float(r["ci_hi"]))
            ys = np.array(ys)
            ax.bar(xs, ys, w, color=C[i], label=lab[rule], edgecolor="white", linewidth=1)
            ax.errorbar(xs, ys, yerr=[ys - np.array(lo), np.array(hi) - ys], fmt="none", ecolor=INK, elinewidth=0.9, capsize=2)
            if rule == "R2":
                for x, y in zip(xs, ys):
                    ax.text(x, y + 0.05, f"{y:.2f}".replace(".", ","), ha="center", fontsize=8, color=INK)
        ax.set_xticks(range(3))
        ax.set_xticklabels([f"{g}\n(n = {cnt[(cls, g)]['n_units']} đơn vị)" for g in groups])
        ax.set_title(title, fontsize=10, color=INK, loc="left"); ax.set_ylim(0, 1.08)
    axs[0].set_ylabel("tỉ lệ còn sống (CI 95%, bootstrap theo ảnh)")
    axs[1].legend(frameon=False, fontsize=9, loc="upper left")
    fig.suptitle("C1 — MSRS clean98, 10 seed, 98 ảnh (khám phá, D27a): blob chỉ một nguồn có bị R2 loại nhiều hơn blob cả hai nguồn có",
                 fontsize=10.5, color=INK, x=0.01, ha="left")
    fig.tight_layout(); fig.savefig(FIG / "mech_survival.png", dpi=130); plt.close(fig)

    P = rd(ST / "mech_amplitude_points.csv"); A = {r["subset"]: r for r in rd(ST / "mech_amplitude.csv")}
    zb = np.array([float(p["z_bp"]) for p in P]); zr = np.array([float(p["z_r2"]) for p in P]); bc = np.array([p["b_caught"] == "True" for p in P])
    fig, ax = plt.subplots(figsize=(6.6, 5.6))
    ax.scatter(zb[~bc], zr[~bc], s=10, color=C[1], alpha=0.45, linewidths=0, label=f"B′ không bắt (n = {(~bc).sum()})")
    ax.scatter(zb[bc], zr[bc], s=10, color=C[0], alpha=0.55, linewidths=0, label=f"B′ bắt được (n = {bc.sum()})")
    lim = (-1.0, 2.0); xx = np.linspace(*lim, 10)
    ax.plot(xx, xx, color=INK2, lw=1, ls="--"); ax.text(1.55, 1.68, "y = x", color=INK2, fontsize=8)
    ax.plot(xx, 0.5 * xx, color=INK2, lw=1, ls=":"); ax.text(1.62, 0.70, "y = 0,5x", color=INK2, fontsize=8)
    a = A["TG-missed, B caught"]; sl = float(a["slope_through_0"])
    ax.plot(xx, sl * xx, color=INK, lw=1.6)
    ax.text(0.85, -0.6, f"đường đậm = khớp qua gốc (B′ bắt):\nz_R2 = {sl:.2f}·z_B′, CI [{float(a['slope_through_0_lo']):.2f}; {float(a['slope_through_0_hi']):.2f}]".replace(".", ","),
            color=INK, fontsize=8.5)
    ax.axhline(0.25, color="#bbbbbb", lw=0.8); ax.axvline(0.25, color="#bbbbbb", lw=0.8)
    ax.set_xlim(*lim); ax.set_ylim(*lim)
    ax.set_xlabel("z của vật trong B′"); ax.set_ylabel("z của vật trong R2")
    fr = float(a["frac_r2_gt_0.25"])
    ax.set_title(f"C1b — vật TG bỏ sót (MSRS, 10 seed; mỗi điểm = vật × seed)\nTrong số B′ bắt được, {fr:.0%} vẫn có z_R2 > 0,25".replace(".", ","),
                 fontsize=10, color=INK, loc="left")
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    fig.tight_layout(); fig.savefig(FIG / "mech_amplitude.png", dpi=130); plt.close(fig)
    print("mech figs ok")


DOMS = [("msrs", "MSRS (phát triển)"), ("fmb_ZS", "FMB-ZS, TG10 (mốc D23)"), ("fmb", "FMB-ALL, TG10 (mốc D23)"),
        ("fmb7_ZS", "FMB-ZS, TG7 (D26)"), ("fmb7", "FMB-ALL, TG7 (D26)"), ("m3fdN", "M3FD-N (đối chứng rò rỉ)")]
CFG5 = [("R2", "R2"), ("E2c-R2", "E2c-R2"), ("B", "B (TherA-B)"), ("R2-sym", "R2-sym (khám phá)"), ("E1_a0.4", "E1 α 0,4 (khám phá)")]


def deltas(tag):
    p = ST2 / tag / "deltas.csv"
    return {(r["config"], r["ref"], r["metric"]): r for r in rd(p)} if p.exists() else {}


def seed_table(tag):
    p = ST2 / tag / "per_seed.csv"; t = defaultdict(lambda: defaultdict(dict))
    if p.exists():
        for r in rd(p):
            t[r["config"]][r["metric"]][r["seed"]] = float(r["value"])
    return t


def forest():
    mets = [("recall_person", "Δ recall người so với TG"), ("pearson", "Δ pearson so với TG"), ("false_hot_per_img", "Δ false_hot/ảnh so với TG")]
    doms = [(t, l) for t, l in DOMS if (ST2 / t / "deltas.csv").exists()]
    fig, axs = plt.subplots(1, 3, figsize=(15, 0.5 + 0.34 * len(doms) * (len(CFG5) + 1)), sharey=True)
    ylab, ypos = [], []
    for k, (m, title) in enumerate(mets):
        ax = axs[k]; y = 0
        for t, l in doms:
            d = deltas(t)
            for ci, (c, cl) in enumerate(CFG5):
                r = d.get((c, "TG", m))
                if r:
                    e, lo, hi = float(r["delta"]), float(r["ci_lo"]), float(r["ci_hi"])
                    ax.plot([lo, hi], [y, y], color=C[ci], lw=2, solid_capstyle="round")
                    ax.plot(e, y, "o", color=C[ci], ms=5, mec="white", mew=1, label=cl if (t == doms[0][0]) else None)
                if k == 0:
                    ylab.append(f"{cl}" if ci else f"{l}  ·  {cl}"); ypos.append(y)
                y -= 1
            if k == 0:
                pass
            ax.axhspan(y + 0.5, y + 0.5 + 0.0, color="white")
            y -= 1
        ax.axvline(0, color=INK2, lw=0.9)
        ax.set_title(title, fontsize=10, color=INK, loc="left")
    axs[0].set_yticks(ypos); axs[0].set_yticklabels(ylab, fontsize=8)
    for t_ in axs[0].get_yticklabels():
        if "·" in t_.get_text():
            t_.set_fontweight("bold")
    axs[2].legend(frameon=False, fontsize=8.5, loc="lower right")
    fig.suptitle("C5 — Δ so với TG (CI 95%, bootstrap theo ảnh / cụm; trung bình qua các seed chung). M3FD-N là đối chứng rò rỉ, không phải xác nhận.",
                 fontsize=10.5, color=INK, x=0.01, ha="left")
    fig.tight_layout(); fig.savefig(FIG / "forest_alldomains.png", dpi=120); plt.close(fig)
    print("forest ok")


def alpha():
    mets = [("recall_person", "recall người"), ("pearson", "pearson"), ("false_hot_per_img", "false_hot/ảnh"), ("dists", "DISTS")]
    lines = [("msrs", "MSRS"), ("fmb", "FMB-ALL TG10"), ("fmb7", "FMB-ALL TG7"), ("m3fdN", "M3FD-N (rò rỉ)")]
    fig, axs = plt.subplots(1, 4, figsize=(17, 4.3))
    al = np.round(np.arange(0, 1.01, 0.1), 1)
    for li, (tag, lab) in enumerate(lines):
        t = seed_table(tag)
        if not t:
            continue
        names = ["TG"] + ["R2" if abs(a - 0.5) < 1e-9 else f"E1_a{a:.1f}" for a in al[1:-1]] + ["Bp"]
        seeds = sorted(t["Bp"]["pearson"].keys())   # seeds with B (TG restricted to the same seeds)
        for k, (m, mlab) in enumerate(mets):
            mu, sd = [], []
            for n in names:
                v = [t[n][m][s] for s in seeds if s in t[n][m]]
                mu.append(np.mean(v) if v else np.nan); sd.append(np.std(v, ddof=1) if len(v) > 1 else 0)
            mu, sd = np.array(mu), np.array(sd)
            axs[k].fill_between(al, mu - sd, mu + sd, color=C[li], alpha=0.12, lw=0)
            axs[k].plot(al, mu, color=C[li], lw=2, marker="o", ms=4, label=f"{lab} ({len(seeds)} seed)")
            axs[k].set_title(mlab, fontsize=10, color=INK, loc="left"); axs[k].set_xlabel("α  (0 = TG, 1 = B′)")
    axs[0].legend(frameon=False, fontsize=8.5)
    fig.suptitle("E1 — đường α (mean ± sd theo seed; TG giới hạn vào các seed có B). FMB-TG7 = TG style 7 (D26, độ nhạy).",
                 fontsize=10.5, color=INK, x=0.01, ha="left")
    fig.tight_layout(); fig.savefig(FIG / "alpha_curve_all.png", dpi=120); plt.close(fig)
    print("alpha ok")


def when():
    pts = []
    for tag, lab in DOMS:
        d = deltas(tag); t = seed_table(tag)
        if not d:
            continue
        row = {"tag": tag, "lab": lab}
        for m in ("pearson", "recall_person"):
            bt = d.get(("B", "TG", m))   # B - TG (seed-averaged, common seeds)
            r_tg, r_b = d.get(("R2", "TG", m)), d.get(("R2", "B", m))
            if not (bt and r_tg and r_b):
                continue
            better = r_tg if float(r_tg["delta"]) < float(r_b["delta"]) else r_b   # the better source gives the smaller R2 - source
            row[m] = (float(bt["delta"]), float(better["delta"]), float(better["ci_lo"]), float(better["ci_hi"]), better["ref"])
        pts.append(row)
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
    for k, (m, xl, yl) in enumerate((("pearson", "pearson(B) − pearson(TG)", "Δ pearson: R2 − nguồn tốt hơn"),
                                      ("recall_person", "recall người(B) − recall người(TG)", "Δ recall người: R2 − nguồn tốt hơn"))):
        ax = axs[k]
        for i, p in enumerate(pts):
            if m not in p:
                continue
            x, e, lo, hi, ref = p[m]
            ax.plot([x, x], [lo, hi], color=C[i], lw=2)
            ax.plot(x, e, "s" if ref == "B" else "o", color=C[i], ms=8, mec="white", mew=1.2, label=p["lab"])
        ax.axhline(0, color=INK2, lw=0.9); ax.axvline(0, color="#bbbbbb", lw=0.8)
        ax.set_xlabel(xl); ax.set_ylabel(yl)
    for ax in axs:
        ax.legend(frameon=False, fontsize=7.5, loc="lower left" if ax is axs[0] else "lower right")
    fig.suptitle("C5 — Khi nào fusion có ích: Δ của R2 so với nguồn tốt hơn (CI 95%). Hình tròn: TG là nguồn tốt hơn; hình vuông: B là nguồn tốt hơn",
                 fontsize=10.5, color=INK, x=0.01, ha="left")
    fig.tight_layout(); fig.savefig(FIG / "when_fusion_helps.png", dpi=120); plt.close(fig)
    print("when ok")


def _tile(a, size=160):
    from PIL import Image
    im = Image.fromarray(np.asarray(a).astype(np.uint8))
    return np.asarray(im.resize((size, size), Image.BILINEAR).convert("RGB"))


def montage_fmb():
    """C3 montage: 5 FMB eval images chosen by a fixed rule (sorted names[::35]), seed 42: RGB, GT, TG10, TG7, B, R2(TG10), R2(TG7).
    Downscaled to 160 px; fused images only in memory."""
    sys.path.insert(0, str(P7 / "tools"))
    import fusion_rules as F
    from struct_eval import load_gray
    D = ROOT / "data" / "FMB_v2"
    names = [Path(l).stem for l in (D / "names.txt").read_text(encoding="utf-8").split()][::35][:5]
    cols = ["RGB", "GT", "TG10", "TG7", "B (TherA-B)", "R2 (TG10)", "R2 (TG7)"]
    fig, axs = plt.subplots(len(names), len(cols), figsize=(len(cols) * 1.7, len(names) * 1.75))
    for i, s in enumerate(names):
        rgb = np.asarray(__import__("PIL.Image", fromlist=["Image"]).open(D / "rgb_tg" / f"{s}.png").convert("RGB"))
        g = np.asarray(__import__("PIL.Image", fromlist=["Image"]).open(D / "gt256" / f"{s}.png").convert("L"))
        t10 = load_gray(ROOT / "P4" / "runs" / "thermalgen_L2e20_fmb_s42" / f"{s}.png", 256).astype(float)
        t7 = load_gray(ROOT / "P4" / "runs" / "thermalgen_L2e20_fmb_style7_s42" / f"{s}.png", 256).astype(float)
        b = load_gray(ROOT / "P4" / "P5" / "runs" / "thera_vlm4b_night_darkinit_fmb_s42" / f"{s}.png", 256).astype(float)
        r10 = F.to_u8(0.5 * t10 + 0.5 * F.tone_match(b, t10)); r7 = F.to_u8(0.5 * t7 + 0.5 * F.tone_match(b, t7))
        for j, a in enumerate([rgb, g, t10, t7, b, r10, r7]):
            ax = axs[i, j]; ax.imshow(_tile(a)); ax.set_xticks([]); ax.set_yticks([])
            for sp in ax.spines.values():
                sp.set_visible(False)
            if i == 0:
                ax.set_title(cols[j], fontsize=9, color=INK)
        axs[i, 0].set_ylabel(s, fontsize=8, color=INK2)
    fig.suptitle("C3 — FMB, seed 42, 5 ảnh theo quy tắc cố định (names[::35]); thu nhỏ 160 px", fontsize=10, color=INK, x=0.01, ha="left")
    fig.tight_layout(); fig.savefig(FIG / "montage_fmb_tg7.png", dpi=100); plt.close(fig)
    print("montage ok")


def mech_example():
    """C1 illustration: 3 MSRS images (fixed rule: clean98 sorted names[::33]), seed 42. Contours of false hot blobs:
    TG-only (orange), B-only (blue), both (green) on GT; R2 with its own false blobs (red)."""
    sys.path.insert(0, str(P7 / "tools"))
    import cv2
    import cp1_eval as E
    import cp2_mech as M
    import fusion_rules as F
    from struct_eval import load_gray
    Dm = E.Domain("msrs"); names = Dm.names[::33][:3]
    col = {"TG-only": (244, 114, 48), "B-only": (37, 125, 224), "both": (0, 184, 148)}
    fig, axs = plt.subplots(len(names), 4, figsize=(9.2, len(names) * 2.4))
    for i, s in enumerate(names):
        it = Dm.item(s); g = it["g"]
        tg = load_gray(E.tg_dir("msrs", 42) / f"{s}.png", 256); b = load_gray(E.b_dir("msrs", 42) / f"{s}.png", 256)
        bp = F.to_u8(F.tone_match(b.astype(float), tg.astype(float))); r2 = F.to_u8(0.5 * tg + 0.5 * bp.astype(float))
        ct, cb, cr = M.classify(tg, g), M.classify(bp, g), M.classify(r2, g)
        us = M.units([x for x, r in ct if not r], [x for x, r in cb if not r])
        panels = []
        for base, overlay in ((tg, "TG"), (bp, "Bp"), (g, "units"), (r2, "R2")):
            im = cv2.cvtColor(base.astype(np.uint8), cv2.COLOR_GRAY2RGB)
            if overlay == "units":
                for grp, reg in us:
                    cs, _ = cv2.findContours(reg.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
                    cv2.drawContours(im, cs, -1, col[grp], 2)
            else:
                src = {"TG": ct, "Bp": cb, "R2": cr}[overlay]
                for m_, real in src:
                    if not real:
                        cs, _ = cv2.findContours(m_.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
                        cv2.drawContours(im, cs, -1, (236, 70, 71), 2)
            panels.append(im)
        for j, (im, t) in enumerate(zip(panels, ["TG (blob giả: đỏ)", "B′ (blob giả: đỏ)", "GT + đơn vị: cam TG-only,\nxanh dương B-only, xanh lá both", "R2 (blob giả: đỏ)"])):
            axs[i, j].imshow(im); axs[i, j].set_xticks([]); axs[i, j].set_yticks([])
            for sp in axs[i, j].spines.values():
                sp.set_visible(False)
            if i == 0:
                axs[i, j].set_title(t, fontsize=8.5, color=INK)
        axs[i, 0].set_ylabel(s, fontsize=8, color=INK2)
    fig.suptitle("C1 — ví dụ phân rã blob nóng giả (MSRS seed 42, 3 ảnh theo quy tắc names[::33])", fontsize=10, color=INK, x=0.01, ha="left")
    fig.tight_layout(); fig.savefig(FIG / "mech_example.png", dpi=100); plt.close(fig)
    print("mech example ok")


if __name__ == "__main__":
    for c in sys.argv[1:]:
        {"mech": mech, "forest": forest, "alpha": alpha, "when": when, "montage": montage_fmb, "mechex": mech_example}[c]()
