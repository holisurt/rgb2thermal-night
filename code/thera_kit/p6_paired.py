#!/usr/bin/env python
"""P6 S2 paired tables (called by pack_p6.py; also standalone). Writes P6/paired/{val30_D4,night152_D5}.md + .csv.
D4: val30 per-image paired deltas from select_per_image_step4000_lora.csv: Ei@4000 - B0@4000, Ei@4000 - base (TherA NIGHT +
    dark init, the reference rows already in each select_per_image file), B0@4000/6000 - base, E7 aux (dark init) - E7.
D5: night152 and night152-clean (n = 98) for B0 step 6000 (P6/n152/B0_s6000/eval_{full,clean}_{256,480}): model means
    (+ KID from summary.json) and paired B0 - ThermalGen / NIGHT+dk / VLM night+dk. Falls back to the session-1 CPU eval
    (P6/cpu/night152_*) without B0 if B0_N152 is not finished.
CI = percentile bootstrap over images (2000x, seed 0). Nothing here selects anything.
S3: D6 = E7 aux (dark init) tables removed; D8 = hot-object metrics (hot_frac, hot_precision, false_hot) only at 256 px
    (480 px tables: PSNR/SSIM/LPIPS/DISTS/KID/pearson); I1 (P6/inf/I1/eval/per_image.csv: I1, B0_s6000, VLM night + dk,
    NIGHT + dk on val30): I1 - B0@6000, I1 - VLM night + dk; E6 additionally - I1 and - VLM night + dk (base model)."""
import csv, json
from pathlib import Path
import numpy as np

P6 = Path(r"W:\RGB2Thermal\P4\P6"); OUT = P6 / "paired"
MET = [("pearson", +1), ("hot_frac", +1), ("hot_precision", +1), ("false_hot_per_img", -1), ("dists", -1), ("lpips", -1),
       ("psnr", +1), ("ssim", +1), ("mean_int", 0)]
BASE = "TherA_NIGHT_darkinit"; VLMB = "TherA_VLM4b_night_darkinit"
HOT = {"hot_frac", "hot_precision", "false_hot_per_img"}
MET480 = [m for m in MET if m[0] not in HOT]   # D8
I1E = P6 / "inf" / "I1" / "eval" / "per_image.csv"

def rd(p): return list(csv.DictReader(open(p, encoding="utf-8"))) if Path(p).exists() else []

def per_model(rows, model):
    out = {}
    for r in rows:
        if r.get("model") == model:
            out[r["name"]] = r
    return out

def fv(r, k):
    try: return float(r[k])
    except Exception: return np.nan

def paired(A, B, k, keep=None, B_=2000):
    names = sorted(set(A) & set(B)); names = [n for n in names if keep is None or n in keep]
    d = np.array([fv(A[n], k) - fv(B[n], k) for n in names]); d = d[np.isfinite(d)]
    if len(d) == 0: return None
    rng = np.random.default_rng(0); bs = [rng.choice(d, len(d)).mean() for _ in range(B_)]
    return {"n": len(d), "mean": float(d.mean()), "lo": float(np.percentile(bs, 2.5)), "hi": float(np.percentile(bs, 97.5)),
            "frac_pos": float((d > 0).mean())}

def verdict(p, sign):
    if p is None or sign == 0: return ""
    if p["lo"] > 0: return "better" if sign > 0 else "worse"
    if p["hi"] < 0: return "worse" if sign > 0 else "better"
    return "CI contains 0"

def table(title, A, B, keep=None, csvrows=None, tag="", mets=MET):
    L = [f"**{title}**", "", "| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |", "|---|---|---|---|---|---|"]
    for k, sgn in mets:
        p = paired(A, B, k, keep)
        if p is None: continue
        L.append(f"| {k} | {p['n']} | {p['mean']:+.4f} | [{p['lo']:+.4f}, {p['hi']:+.4f}] | {p['frac_pos']:.2f} | {verdict(p, sgn)} |")
        if csvrows is not None: csvrows.append({"comparison": tag or title, "metric": k, **p, "verdict": verdict(p, sgn)})
    return L + [""]

def val30_D4():
    runs = P6 / "runs"; B0f = runs / "B0" / "select_per_image_step4000_lora.csv"; B6f = runs / "B0" / "select_per_image_step6000_lora.csv"
    L = ["## D4: val30 paired per-image (n = 30; DDIM100, CFG 3.5/1.5, dark init trừ E7 = protocol E7)", "",
         "Δ = A − B trên từng ảnh; CI bootstrap theo ảnh. 'better/worse' chỉ khi CI không chứa 0. Không dùng để chọn gì ngoài luật đã định.", ""]
    rows = []; b0 = per_model(rd(B0f), "LoRA")
    if b0:
        base = per_model(rd(B0f), BASE)
        L += table("B0@4000 − model gốc (NIGHT + dk)", b0, base, csvrows=rows, tag="B0@4000 - base")
        b6 = per_model(rd(B6f), "LoRA")
        if b6: L += table("B0@6000 (ckpt chọn, D1) − model gốc (NIGHT + dk)", b6, per_model(rd(B6f), BASE), csvrows=rows, tag="B0@6000 - base")
    # ---- I1 (S3, inference only): B0 step 6000 + per-image VLM night cache + dark init
    i1 = per_model(rd(I1E), "I1"); vlmb = per_model(rd(I1E), VLMB)
    if i1:
        L += ["### I1 (chỉ inference): B0 step 6000 + cache VLM night per-image + khởi tạo tối, val30", ""]
        L += table("I1 − B0@6000 (palette NIGHT)", i1, per_model(rd(I1E), "B0_s6000"), csvrows=rows, tag="I1 - B0@6000")
        L += table("I1 − VLM night + dk (model gốc)", i1, vlmb, csvrows=rows, tag="I1 - VLM base")
        L += table("I1 − model gốc (NIGHT + dk)", i1, per_model(rd(I1E), BASE), csvrows=rows, tag="I1 - base")
    else:
        L += ["_I1: chưa có eval._", ""]
    for R in sorted(p for p in runs.iterdir() if p.is_dir() and p.name != "B0"):
        f = R / "select_per_image_step4000_lora.csv"
        if not f.exists():
            L += [f"_{R.name}: chưa có select 4000._", ""]; continue
        e = per_model(rd(f), "LoRA"); base = per_model(rd(f), BASE)
        L += [f"### {R.name}", ""]
        if b0: L += table(f"{R.name}@4000 − B0@4000", e, b0, csvrows=rows, tag=f"{R.name}@4000 - B0@4000")
        L += table(f"{R.name}@4000 − model gốc (NIGHT + dk)", e, base, csvrows=rows, tag=f"{R.name}@4000 - base")
        if R.name == "E6":
            if i1: L += table("E6@4000 − I1", e, i1, csvrows=rows, tag="E6@4000 - I1")
            if vlmb: L += table("E6@4000 − VLM night + dk (model gốc)", e, vlmb, csvrows=rows, tag="E6@4000 - VLM base")
        # D6: E7 aux (dark init) tables are no longer reported (select_aux.csv kept on disk only)
    return L, rows

def n152_D5():
    D = P6 / "n152" / "B0_s6000"; L = ["## D5: night152 và night152-clean (report; KHÔNG chọn gì theo night152)", ""]
    clean = set(json.loads((P6 / "night152_clean" / "night152_clean.json").read_text(encoding="utf-8"))["keep"])
    rows = []; have_b0 = (D / "eval_full_256" / "summary.json").exists()
    if not have_b0:
        L += ["_B0_N152 chưa xong lúc đóng gói: bảng dưới là eval CPU của phiên 1 (không có B0), night152-clean tính lại từ per_image (không có KID)._", ""]
    for sz in (256, 480):
        for setname in ("night152", "night152-clean"):
            if have_b0:
                ed = D / f"eval_{'full' if setname == 'night152' else 'clean'}_{sz}"; keep = None
            else:
                ed = P6 / "cpu" / f"night152_{sz}"; keep = clean if setname == "night152-clean" else None
            if not (ed / "per_image.csv").exists(): continue
            pi = rd(ed / "per_image.csv"); sj = json.loads((ed / "summary.json").read_text(encoding="utf-8")) if (ed / "summary.json").exists() else {}
            models = [m for m in dict.fromkeys(r["model"] for r in pi if r.get("kind") == "model")]
            n = len({r["name"] for r in pi if keep is None or r["name"] in keep}); hot = sz == 256   # D8
            L += [f"### {setname} @ {sz} px (n = {n})" + ("" if hot else " — D8: không báo metric vật nóng ở 480 px"), "",
                  "| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |" + (" hot_frac | hot_precision | false_hot/img |" if hot else ""),
                  "|---|---|---|---|---|---|---|" + ("---|---|---|" if hot else "")]
            for m in models:
                pm = {k: v for k, v in per_model(pi, m).items() if keep is None or k in keep}
                g = lambda k: np.nanmean([fv(r, k) for r in pm.values()])
                kid = "-"
                if keep is None and sj.get("models", {}).get(m, {}).get("kid"): kid = f"{sj['models'][m]['kid'][0]:.4f}"
                L.append(f"| {m} | {g('psnr'):.3f} | {g('ssim'):.4f} | {g('lpips'):.4f} | {g('dists'):.4f} | {kid} | {g('pearson'):.4f} |" +
                         (f" {g('hot_frac'):.4f} | {g('hot_precision'):.4f} | {g('false_hot_per_img'):.2f} |" if hot else ""))
            L.append("")
            if have_b0 and "B0_s6000" in models:
                b0 = per_model(pi, "B0_s6000")
                for ref in ("TherA_NIGHT_darkinit", "TherA_VLM4b_night_darkinit", "ThermalGen"):
                    if ref in models:
                        L += table(f"{setname} @ {sz}: B0 s6000 − {ref}", b0, per_model(pi, ref), csvrows=rows, tag=f"{setname}@{sz}: B0 - {ref}",
                                   mets=MET if hot else MET480)
    return L, rows

# ---------------------------------------------------------------- S4
N152_NEW = [("I1_s6000", "I1 (B0 s6000 + VLM night per-image + dk)", ("B0_s6000", VLMB, "ThermalGen", BASE)),
            ("E7_s4000", "E7 s4000 (inference E7: khởi tạo chuẩn, rescale 0.7)", ("B0_s6000", BASE, "ThermalGen", VLMB)),
            # S5a (D14/D15): F = E3b@4000; F = NIGHT + dk (main), FV = per-image VLM night cache + dk (secondary, pre-registered)
            ("F_s0", "F (= E3b@4000) + NIGHT + dk — biến thể CHÍNH (D15)", ("B0_s6000", "I1_s6000", "ThermalGen", VLMB, BASE)),
            ("FV_s0", "FV = F + cache VLM night per-image + dk — biến thể PHỤ (D15)", ("F_s0", "I1_s6000", "ThermalGen", VLMB))]

def n152_new():
    """S4 (D12): night152 / night152-clean for I1 and E7 (P6/n152/<name>/eval_{full,clean}_{256,480}); means + paired new - each."""
    L = ["## S4: night152 cho I1 và E7 (report; KHÔNG chọn gì theo night152)", ""]; rows = []
    for name, desc, refs in N152_NEW:
        D = P6 / "n152" / name
        if not (D / "eval_full_256" / "per_image.csv").exists():
            L += [f"_{name}: chưa có eval night152._", ""]; continue
        L += [f"### {desc}", ""]
        for sz in (256, 480):
            for setname in ("night152", "night152-clean"):
                ed = D / f"eval_{'full' if setname == 'night152' else 'clean'}_{sz}"
                if not (ed / "per_image.csv").exists(): continue
                pi = rd(ed / "per_image.csv"); sj = json.loads((ed / "summary.json").read_text(encoding="utf-8")) if (ed / "summary.json").exists() else {}
                models = [m for m in dict.fromkeys(r["model"] for r in pi if r.get("kind") == "model")]
                n = len({r["name"] for r in pi}); hot = sz == 256
                L += [f"#### {setname} @ {sz} px (n = {n})" + ("" if hot else " — D8: không báo metric vật nóng ở 480 px"), "",
                      "| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |" + (" hot_frac | hot_precision | false_hot/img |" if hot else ""),
                      "|---|---|---|---|---|---|---|" + ("---|---|---|" if hot else "")]
                for m in models:
                    pm = per_model(pi, m); g = lambda k: np.nanmean([fv(r, k) for r in pm.values()])
                    kid = f"{sj['models'][m]['kid'][0]:.4f}" if sj.get("models", {}).get(m, {}).get("kid") else "-"
                    L.append(f"| {m} | {g('psnr'):.3f} | {g('ssim'):.4f} | {g('lpips'):.4f} | {g('dists'):.4f} | {kid} | {g('pearson'):.4f} |" +
                             (f" {g('hot_frac'):.4f} | {g('hot_precision'):.4f} | {g('false_hot_per_img'):.2f} |" if hot else ""))
                L.append("")
                a = per_model(pi, name)
                for ref in refs:
                    if ref in models:
                        L += table(f"{setname} @ {sz}: {name} − {ref}", a, per_model(pi, ref), csvrows=rows, tag=f"{setname}@{sz}: {name} - {ref}",
                                   mets=MET if hot else MET480)
    return L, rows

ORDER4000 = ["B0", "E1", "E2", "E3a", "E3b", "F_S1", "F_S2", "E6", "E7", "DAY", "E4"]
SUMM = [("pearson", +1), ("hot_frac", +1), ("hot_precision", +1), ("false_hot_per_img", -1), ("dists", -1), ("lpips", -1)]
F_SEEDS = [("F_s0", "E3b"), ("F_s1", "F_S1"), ("F_s2", "F_S2")]   # S5a (D14): F_s0 = runs\E3b
SEED_MET = SUMM + [("psnr", +1), ("ssim", +1), ("mean_int", 0)]

def _sel4000(rid):
    return per_model(rd(P6 / "runs" / rid / "select_per_image_step4000_lora.csv"), "LoRA")

def seed_spread():
    """Per metric: seed means of F (available seeds), sd (ddof 1) and range (max − min). None if < 2 seeds."""
    S = {lab: _sel4000(rid) for lab, rid in F_SEEDS}; S = {k: v for k, v in S.items() if v}
    if len(S) < 2: return None, S
    out = {}
    for k, _ in SEED_MET:
        m = [np.nanmean([fv(r, k) for r in v.values()]) for v in S.values()]
        out[k] = {"means": m, "mean": float(np.mean(m)), "sd": float(np.std(m, ddof=1)), "range": float(max(m) - min(m))}
    return out, S

def seeds_table():
    """S5a: F seed table on val30: per-seed mean, mean ± sd over seeds, paired s1−s0, s2−s0, s2−s1."""
    sp, S = seed_spread(); rows = []
    L = ["## Bảng seed của F (val30, n = 30, select@4000; F_s0 = runs\\E3b, F_s1 = runs\\F_S1, F_s2 = runs\\F_S2)", "",
         "Cùng protocol (DDIM100, CFG 3.5/1.5, khởi tạo tối, NIGHT, seed inference 42); chỉ seed train khác (luồng dữ liệu + khởi tạo LoRA). "
         "sd = độ lệch chuẩn của 3 trung bình seed (ddof 1); range = max − min. Paired: CI bootstrap theo ảnh.", ""]
    if sp is None:
        return L + [f"_Chưa đủ seed (có: {', '.join(S) or 'không'}); cần ≥ 2 seed có select@4000._", ""], rows
    labs = list(S)
    L += ["| metric | " + " | ".join(labs) + " | mean ± sd | range |", "|---|" + "---|" * (len(labs) + 2)]
    for k, _ in SEED_MET:
        d = sp[k]; L.append(f"| {k} | " + " | ".join(f"{x:.4f}" for x in d["means"]) + f" | {d['mean']:.4f} ± {d['sd']:.4f} | {d['range']:.4f} |")
        rows.append({"comparison": "seed_stats", "metric": k, **{f"mean_{l}": x for l, x in zip(labs, d["means"])}, "sd": d["sd"], "range": d["range"]})
    L.append("")
    for a, b in (("F_s1", "F_s0"), ("F_s2", "F_s0"), ("F_s2", "F_s1")):
        if a in S and b in S: L += table(f"{a} − {b} (chỉ khác seed train)", S[a], S[b], csvrows=rows, tag=f"{a} - {b}", mets=SEED_MET)
    return L, rows

def summary_4000():
    """S4: every run with a val30 select at step 4000: mean (n = 30) and paired Δ vs B0@4000 (CI bootstrap over images).
    S5a: column 'vượt dao động seed?' = metrics whose |Δ vs B0@4000| > seed range of F (max − min of the F seed means)."""
    runs = P6 / "runs"; b0 = per_model(rd(runs / "B0" / "select_per_image_step4000_lora.csv"), "LoRA")
    ids = ORDER4000 + sorted(p.name for p in runs.iterdir() if p.is_dir() and p.name not in ORDER4000)
    sp, S = seed_spread(); fseed = {rid for _, rid in F_SEEDS}
    L = ["## Tổng hợp mọi run có select@4000 (val30, n = 30): trung bình và paired Δ so với B0@4000", "",
         "Mỗi ô Δ: trung bình Δ = run − B0@4000 [CI 95%]; ▲ = tốt hơn rõ, ▼ = kém hơn rõ (theo hướng tốt của metric), không dấu = CI chứa 0. "
         "E6 sinh ảnh với cache VLM từng ảnh; E7 dùng protocol E7 (khởi tạo chuẩn, rescale 0.7); còn lại DDIM100, CFG 3.5/1.5, khởi tạo tối, NIGHT. "
         "E3b = F_s0; F_S1/F_S2 = F với seed train 1/2.", "",
         "Cột **vượt dao động seed?**: metric có |Δ so với B0@4000| > range seed của F (max − min trung bình của " +
         (f"{len(S)} seed F: {', '.join(S)}" if sp else "các seed F — chưa đủ ≥ 2 seed") + "); † trong ô Δ = vượt. Đây là thước đo thô "
         "(B0 chỉ có 1 seed; range của 3 seed là ước lượng dao động rất thô); không thay luật R2.", "",
         "| run | " + " | ".join(k for k, _ in SUMM) + " | " + " | ".join(f"Δ {k}" for k, _ in SUMM) + " | vượt dao động seed? |",
         "|---|" + "---|" * (2 * len(SUMM) + 1)]
    rows = []
    for rid in ids:
        f = runs / rid / "select_per_image_step4000_lora.csv"
        if not f.exists():
            if (runs / rid).exists(): L.append(f"| {rid} | " + " | ".join("-" for _ in range(2 * len(SUMM) + 1)) + " |  ← chưa có select 4000")
            continue
        e = per_model(rd(f), "LoRA"); means = []; deltas = []; rec = {"run": rid}; over = []
        for k, sgn in SUMM:
            mu = np.nanmean([fv(r, k) for r in e.values()]); means.append(f"{mu:.3f}" if k == "false_hot_per_img" else f"{mu:.4f}"); rec[k] = mu
            if rid == "B0": deltas.append("—"); continue
            p = paired(e, b0, k); v = verdict(p, sgn)
            mk = " ▲" if v == "better" else " ▼" if v == "worse" else ""
            ex = bool(sp) and abs(p["mean"]) > sp[k]["range"]
            if ex and rid not in fseed: over.append(k)
            deltas.append(f"{p['mean']:+.3f} [{p['lo']:+.3f}, {p['hi']:+.3f}]{mk}{' †' if ex and rid not in fseed else ''}")
            rec.update({f"d_{k}": p["mean"], f"lo_{k}": p["lo"], f"hi_{k}": p["hi"], f"v_{k}": v, f"exceeds_seed_{k}": ex if sp else ""})
        oc = "—" if rid == "B0" or rid in fseed else ("chưa đủ seed" if not sp else (", ".join(over) if over else "không"))
        rec["exceeds_seed"] = oc
        L.append(f"| {rid} | " + " | ".join(means) + " | " + " | ".join(deltas) + f" | {oc} |"); rows.append(rec)
    if sp: L += ["", "Range seed F: " + "; ".join(f"{k} {sp[k]['range']:.4f}" for k, _ in SUMM)]
    return L + [""], rows

def e4_traj():
    """S5b: E4 (rank 32) vs B0 at every 1000-step milestone: val12 monitor (pearson, hot_frac, DISTS) and val30 val loss."""
    runs = P6 / "runs"
    mon = {r: {int(x["step"]): x for x in rd(runs / r / "monitor.csv") if x.get("weights", "lora") == "lora"} for r in ("B0", "E4")}
    vl = {r: {int(x["step"]): x for x in rd(runs / r / "val_loss.csv")} for r in ("B0", "E4")}
    L = ["## Quỹ đạo E4 (rank 32 / α 32) so với B0 (rank 16), cùng LR 1e-4", "",
         "monitor = val12 (DDIM50, UNet fp16; chỉ theo dõi); val loss = val30 nhiễu cố định. B0 có cosine tới 8000, E4 tới 4000 → LR khác nhau sau bước 0.", "",
         "| bước | pearson B0 | pearson E4 | hot_frac B0 | hot_frac E4 | DISTS B0 | DISTS E4 | val loss B0 | val loss E4 | E4/B0 val loss |",
         "|---|---|---|---|---|---|---|---|---|---|"]; rows = []
    for s in (1000, 2000, 3000, 4000):
        b, e = mon["B0"].get(s, {}), mon["E4"].get(s, {}); vb, ve = fv(vl["B0"].get(s, {}), "val_loss"), fv(vl["E4"].get(s, {}), "val_loss")
        g = lambda r, k: f"{fv(r, k):.4f}" if r else "-"
        L.append(f"| {s} | {g(b, 'pearson')} | {g(e, 'pearson')} | {g(b, 'hot_frac')} | {g(e, 'hot_frac')} | {g(b, 'dists')} | {g(e, 'dists')} | "
                 f"{vb:.5f} | {ve:.5f} | {(ve / vb if np.isfinite(ve) and np.isfinite(vb) else float('nan')):.4f} |")
        rows.append({"step": s, "pearson_B0": fv(b, "pearson"), "pearson_E4": fv(e, "pearson"), "val_B0": vb, "val_E4": ve})
    return L + [""], rows

def write(name, L, rows):
    OUT.mkdir(parents=True, exist_ok=True); (OUT / f"{name}.md").write_text("\n".join(L), encoding="utf-8")
    if rows:
        with open(OUT / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(dict.fromkeys(k for r in rows for k in r))); w.writeheader(); w.writerows(rows)

def main():
    L1, r1 = val30_D4(); write("val30_D4", L1, r1)
    L2, r2 = n152_D5(); write("night152_D5", L2, r2)
    L3, r3 = n152_new(); write("night152_S4", L3, r3)
    L0, r0 = summary_4000(); write("summary_4000", L0, r0)
    L4, r4 = seeds_table(); write("seeds_F", L4, r4)
    L5, r5 = e4_traj(); write("e4_vs_B0", L5, r5)
    return L0 + [""] + L4 + [""] + L5 + [""] + L1 + [""] + L2 + [""] + L3

if __name__ == "__main__":
    print("\n".join(main()))
