#!/usr/bin/env python
"""Build handover/prompt_tuning/RESULTS_BASELINE.md and results/baseline_256.csv from result files ALREADY in the repo.
No number is typed by hand: every value is read from a CSV, and the source path is written next to it.

Sources (all 256 px, tol 2, night152 = "full" and night152-clean = "clean", decision D5 / D8):
  phase6_lora_finetune/final/main_table.csv            pearson, hot_frac, hot_precision, false_hot_per_img, dists, lpips,
                                                        psnr, ssim  (mean [95% CI]; P6 final, GPU eval)
  phase6_lora_finetune/final/objects_final.csv         recall person / car (p6_objects_v2, objects >= 15 px, z > 0.25)
  per_image.csv of the same P6 evaluations             hot_z_med, mef1_stretch (not in main_table): mean over images
      n152/FV_s0/eval_<set>_256       ThermalGen, TherA_NIGHT_darkinit, TherA_VLM4b_night_darkinit, FV_s0
      n152/FV_s{1,2}/eval_<set>_256   FV_s1, FV_s2
      final/eval_extra_<set>_256      TherA_NIGHT (standard init)
Self-check (printed and written into the .md): the same per_image.csv files must reproduce the main_table means and
objects_v2_final/per_object_v2.csv must reproduce objects_final.csv.
  python handover/prompt_tuning/scripts/build_results_baseline.py
"""
import csv, math, statistics
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
HO = Path(__file__).resolve().parents[1]
P6 = "phase6_lora_finetune"
MAIN = f"{P6}/final/main_table.csv"; OBJ = f"{P6}/final/objects_final.csv"; OBJ_SRC = f"{P6}/cpu/objects_v2_final/per_object_v2.csv"
CLEAN_JSON = f"{P6}/night152_clean/night152_clean.json"
# key, label, main_table name, per_image source(s) [(dir pattern, model name)], objects_final name(s)
MODELS = [
    ("ThermalGen", "ThermalGen (L/2, Euler-20, CFG 2)", "ThermalGen", [(P6 + "/n152/FV_s0/eval_{set}_256", "ThermalGen")], ["ThermalGen"]),
    ("TherA_NIGHT", "TherA gốc (palette NIGHT, khởi tạo chuẩn)", "TherA NIGHT std", [(P6 + "/final/eval_extra_{set}_256", "TherA_NIGHT")], ["TherA_NIGHT"]),
    ("TherA_NIGHT_darkinit", "TherA + dark init (palette NIGHT)", "NIGHT + dk", [(P6 + "/n152/FV_s0/eval_{set}_256", "TherA_NIGHT_darkinit")], ["TherA_NIGHT_darkinit"]),
    ("TherA_VLM4b_night_darkinit", "TherA + VLM prompt v1 + dark init (= TherA-B v1)", "VLM night + dk",
     [(P6 + "/n152/FV_s0/eval_{set}_256", "TherA_VLM4b_night_darkinit")], ["TherA_VLM4b_night_darkinit"]),
    ("FV", "FV = LoRA F + VLM v1 + dark init (mean of 3 LoRA seeds)", "FV (3 seed)",
     [(P6 + f"/n152/FV_s{k}/eval_{{set}}_256", f"FV_s{k}") for k in range(3)], [f"FV_s{k}" for k in range(3)]),
]
MAIN_METRICS = ["pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists", "lpips", "psnr", "ssim"]
EXTRA = ["hot_z_med", "mef1_stretch"]
SETS = [("full", "night152", 152), ("clean", "night152-clean", 98)]
VAL30 = "phase5_thera_diagnosis/results/val30_darkinit_ab/summary.json"
VAL30_MODELS = [("TherA gốc (NIGHT, khởi tạo chuẩn)", "TherA_NIGHT"), ("TherA + dark init", "TherA_NIGHT_darkinit"),
                ("VLM prompt gốc, khởi tạo chuẩn", "TherA_VLM4b_orig"), ("VLM prompt gốc + dark init", "TherA_VLM4b_orig_darkinit"),
                ("VLM prompt v1, khởi tạo chuẩn", "TherA_VLM4b_night"), ("VLM prompt v1 + dark init (TherA-B v1)", "TherA_VLM4b_night_darkinit")]

def rd(rel): return list(csv.DictReader(open(REPO / rel, encoding="utf-8")))
def f(x):
    try: v = float(x)
    except (TypeError, ValueError): return math.nan
    return v
def nanmean(xs):
    xs = [x for x in xs if not math.isnan(x)]; return sum(xs) / len(xs) if xs else math.nan

def per_image_mean(rel, model, metric):
    rows = [r for r in rd(rel + "/per_image.csv") if r["model"] == model]
    return nanmean([f(r[metric]) for r in rows]), len(rows)

def main():
    main_rows = {(r["set"], r["size"], r["model"]): r for r in rd(MAIN)}
    obj_rows = {(r["set"], r["model"], r["cls"]): r for r in rd(OBJ)}
    out, checks = [], []
    # recall self-check source
    import json
    keep = set(json.loads((REPO / CLEAN_JSON).read_text(encoding="utf-8"))["keep"]); keep = {k.replace(".png", "") for k in keep}
    po = rd(OBJ_SRC)
    for st, stname, n in SETS:
        for key, label, mname, srcs, onames in MODELS:
            mr = main_rows[(st, "256", mname)]
            rec = {"set": stname, "model": key, "label": label}
            for m in MAIN_METRICS:
                rec[m], rec[m + "_lo"], rec[m + "_hi"] = f(mr[m]), f(mr[m + "_lo"]), f(mr[m + "_hi"])
                # self-check: mean over seeds of the per-image means
                vals = [per_image_mean(d.format(set=st), mn, m) for d, mn in srcs]
                assert all(nn == n for _, nn in vals), (key, st, [nn for _, nn in vals])
                checks.append((stname, key, m, abs(statistics.fmean(v for v, _ in vals) - rec[m])))
            for m in EXTRA:
                vals = [per_image_mean(d.format(set=st), mn, m)[0] for d, mn in srcs]
                rec[m] = statistics.fmean(vals); rec[m + "_seed_sd"] = statistics.stdev(vals) if len(vals) > 1 else math.nan
            for cls in ("person", "car"):
                rs = [f(obj_rows[(st, on, cls)]["recall"]) for on in onames]
                rec[f"recall_{cls}"] = statistics.fmean(rs)
                rec[f"recall_{cls}_seed_sd"] = statistics.stdev(rs) if len(rs) > 1 else math.nan
                rec[f"n_gt_hot_{cls}"] = int(obj_rows[(st, onames[0], cls)]["n_pos"])
                for on, r0 in zip(onames, rs):   # recompute recall from per_object_v2.csv
                    sub = [r for r in po if r["model"] == on and r["cls"] == cls and r["gt_hot"] == "True"
                           and (st == "full" or r["stem"] in keep)]
                    checks.append((stname, on, f"recall_{cls}", abs(sum(r["pred_hot"] == "True" for r in sub) / len(sub) - r0)))
            rec["source_main"] = MAIN; rec["source_objects"] = OBJ
            rec["source_per_image"] = "; ".join(d.format(set=st) + "/per_image.csv" for d, _ in srcs)
            out.append(rec)
    cols = list(out[0].keys())
    (HO / "results").mkdir(exist_ok=True)
    with open(HO / "results" / "baseline_256.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n"); w.writeheader()
        for r in out: w.writerow({k: (f"{v:.6g}" if isinstance(v, float) else v) for k, v in r.items()})
    worst = max(c[3] for c in checks)
    print(f"self-check: {len(checks)} values recomputed from per_image.csv / per_object_v2.csv, max |diff| = {worst:.2e}")
    write_md(out, worst, len(checks))

def fmt(v, d=3): return "n/a" if v is None or (isinstance(v, float) and math.isnan(v)) else f"{v:.{d}f}"

def write_md(out, worst, nchk):
    L = ["# RESULTS_BASELINE: kết quả chuẩn (256 px, tol 2)", "",
         "> **File này được sinh tự động** bởi `scripts/build_results_baseline.py` từ CSV đã có trong repo. Đừng sửa tay; "
         "chạy lại script. Bảng dạng máy đọc: `results/baseline_256.csv` (kèm cận CI và đường dẫn nguồn từng dòng).", "",
         "**Nguồn:**",
         f"- pearson, hot_frac, hot_precision, false_hot/ảnh, DISTS, LPIPS, PSNR, SSIM: `{MAIN}` (mean [CI 95% bootstrap theo ảnh]).",
         f"- recall người / xe: `{OBJ}` (`p6_objects_v2.py`: vật ≥ 15 px, \"nóng\" = z > 0.25 so với vành 15×15).",
         "- hot_z_med, mEF1-stretch: trung bình theo ảnh của các `per_image.csv` ghi ở cột *nguồn* trong `results/baseline_256.csv`.",
         "- FV = trung bình 3 seed LoRA (F_s0/s1/s2); các cột `*_seed_sd` trong CSV là độ lệch chuẩn giữa 3 seed.",
         f"- **Tự kiểm tra:** {nchk} giá trị được tính lại từ `per_image.csv` / `per_object_v2.csv` và so với hai bảng trên: "
         f"sai khác lớn nhất = {worst:.1e}.", "",
         "**Đọc trước khi so:** mốc TherA ở đây đều sinh với seed 42 (một lần sinh); CI là bootstrap theo ảnh, **không** chứa "
         "dao động seed (D17). night152-clean (n = 98) là bảng chính (D5); night152 đầy đủ có 54 ảnh gần trùng train. "
         "MSRS nằm trong dữ liệu train của TherA và ThermalGen (xem RULES.md).", ""]
    for st in ("night152-clean", "night152"):
        rows = [r for r in out if r["set"] == st]
        n = 98 if st == "night152-clean" else 152
        L += [f"## {st} (n = {n})", "",
              "| cấu hình | pearson | hot_frac | hot_z_med | hot_precision | false_hot/ảnh | recall người | recall xe | DISTS | LPIPS | PSNR | SSIM | mEF1-stretch |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in rows:
            ci = lambda m, d=3: f"{fmt(r[m], d)} [{fmt(r[m + '_lo'], d)}, {fmt(r[m + '_hi'], d)}]"
            L.append(f"| {r['label']} | {ci('pearson')} | {ci('hot_frac')} | {fmt(r['hot_z_med'])} | {ci('hot_precision')} | "
                     f"{ci('false_hot_per_img', 2)} | {fmt(r['recall_person'])} | {fmt(r['recall_car'])} | {ci('dists')} | "
                     f"{ci('lpips')} | {ci('psnr', 2)} | {ci('ssim')} | {fmt(r['mef1_stretch'])} |")
        r0 = rows[0]
        L += ["", f"Số vật GT-nóng: người {r0['n_gt_hot_person']}, xe {r0['n_gt_hot_car']}.", ""]
    # dev set: val30_night (MSRS TRAIN night, 30 images); the only set where all prompt / init variants exist
    import json
    vj = json.loads((REPO / VAL30).read_text(encoding="utf-8"))
    L += [f"## Dev: val30_night (n = {vj['set']['n']}, MSRS train), đủ 6 biến thể prompt × khởi tạo", "",
          f"Nguồn: `{VAL30}` (P5, 2026-10-29, eval GPU; chưa có hot_precision / false_hot / recall theo vật thể ở bản eval này). "
          "Dùng tập này (không phải night152) để dò prompt.", "",
          "| cấu hình | model trong summary.json | pearson | hot_frac | hot_z_med | DISTS | LPIPS | PSNR | SSIM | mEF1-stretch | độ sáng TB |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for lab, mn in VAL30_MODELS:
        d = vj["models"][mn]
        c = lambda m, dd=3: f"{fmt(d[m][0], dd)} [{fmt(d[m][1], dd)}, {fmt(d[m][2], dd)}]"
        L.append(f"| {lab} | {mn} | {c('pearson')} | {c('hot_frac')} | {fmt(d['hot_z_med'][0])} | {c('dists')} | {c('lpips')} | "
                 f"{c('psnr', 2)} | {c('ssim')} | {fmt(d['mef1_stretch'][0])} | {fmt(d['mean_int'][0], 1)} |")
    L += ["", f"Độ sáng TB của GT val30: {fmt(vj['set']['gt_ref']['mean_int'], 1)}." if "gt_ref" in vj["set"] else "", ""]
    L += ["## Ghi chú", "",
          "- **TherA gốc** có false_hot/ảnh thấp vì ảnh quá sáng nên gần như không có vùng nóng nào vượt ngưỡng; "
          "không dùng cột này để so (xem `docs/audit/AUDIT_2026-11-27.md`, lỗi 2).",
          "- Chưa có kết quả night152 cho **TherA + VLM prompt gốc** (có hoặc không dark init): cấu hình này mới chỉ chạy "
          "trên val30_night (`phase5_thera_diagnosis/results/val30_darkinit_ab`, `val30_2c`). Xem TASKS.md (T1).",
          "- Mốc ở bảng này được đánh giá trên GPU (P6 final). Đã so per-image với bản đánh giá CPU của cùng ảnh "
          "(`phase5_thera_diagnosis/results/night152_hotprec/per_image.csv`, 3 mô hình): pearson, hot_*, false_hot, "
          "mEF1-stretch, PSNR, SSIM trùng (≤ 1e-14); DISTS lệch tối đa 5.8e-05 và LPIPS 3.4e-05 mỗi ảnh. "
          "Khi tái lập, so DISTS/LPIPS với dung sai này.", ""]
    (HO / "RESULTS_BASELINE.md").write_text("\n".join(L), encoding="utf-8", newline="\n")
    print("->", HO / "RESULTS_BASELINE.md")

if __name__ == "__main__":
    main()
