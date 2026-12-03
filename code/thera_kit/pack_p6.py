#!/usr/bin/env python
"""P6 session pack: figures (plot_runs) + R1 numbers + SESSION_<S>_REPORT.md (static part written by hand in
P6/SESSION_<S>_REPORT_static.md + auto sections) + P4/handoff_P6_<S>.zip (<= 30 MB)."""
import argparse, csv, json, subprocess, sys, zipfile
from datetime import datetime
from pathlib import Path

P4 = Path(r"W:\RGB2Thermal\P4"); P6 = P4 / "P6"; P5 = P4 / "P5"; KIT = P4 / "thera_pid_kit"
LIMIT = 30 * 2**20

def rd(p): return list(csv.DictReader(open(p, encoding="utf-8"))) if Path(p).exists() else []

def md_table(rows, keys):
    if not rows: return "_(none)_"
    L = ["| " + " | ".join(keys) + " |", "|" + "---|" * len(keys)]
    for r in rows: L.append("| " + " | ".join(str(r.get(k, ""))[:12] for k in keys) + " |")
    return "\n".join(L)

def gpu_peaks(p):
    rows = rd(p) if p else []
    if not rows: return None
    used = [int(r["mem_used_MiB"]) for r in rows if r.get("mem_used_MiB", "").isdigit()]
    sh = [int(r["py_shared_MiB"]) for r in rows if (r.get("py_shared_MiB") or "").isdigit()]
    return {"samples": len(rows), "total_peak_MiB": max(used) if used else None, "py_shared_peak_MiB": max(sh) if sh else None,
            "n_shared_gt128": sum(1 for x in sh if x > 128)}

def r1(B):
    out = {"select": [], "val_loss_per_1000": [], "converged_at": None}
    for r in rd(B / "select.csv"):
        out["select"].append({"step": int(r["step"]), "weights": r["weights"], "pearson": float(r["pearson"]), "hot_frac": float(r["hot_frac"])})
    vl = {int(r["step"]): float(r["val_loss"]) for r in rd(B / "val_loss.csv")}
    for k in sorted(s for s in vl if s % 1000 == 0 and s > 0):
        if k - 1000 in vl:
            d = (vl[k - 1000] - vl[k]) / vl[k - 1000]
            out["val_loss_per_1000"].append({"step": k, "val_loss": vl[k], "rel_drop": d})
            if out["converged_at"] is None and d < 0.01: out["converged_at"] = k
    return out

# ---------------------------------------------------------------- S3: plain-language 1-page summary (auto, from paired CSVs)
QUESTION = {
    "I1": ("I1 (chỉ inference, không train)", "Lấy model B0 đã fine-tune (bước 6000) và thay palette NIGHT cố định bằng mô tả VLM riêng cho từng ảnh "
           "(cache VLM night) lúc sinh ảnh. Hỏi: mô tả riêng từng ảnh có giúp model đã fine-tune không, dù lúc train nó chỉ thấy palette?"),
    "E6": ("E6 (train với mô tả VLM từng ảnh)", "Train LoRA 4000 bước với mô tả VLM riêng cho từng ảnh train (517 ảnh) thay vì một palette chung. "
           "Hỏi: điều kiện theo từng ảnh lúc train có tốt hơn B0 cùng số bước, và hơn việc chỉ cắm VLM lúc inference (I1)?"),
    "E3a": ("E3a (learning rate thấp 5e-5)", "Giống B0 nhưng learning rate nhỏ hơn 2 lần. Hỏi: B0 có đang học quá nhanh/quá mạnh không?"),
    "E3b": ("E3b (learning rate cao 2e-4)", "Giống B0 nhưng learning rate lớn hơn 2 lần. Hỏi: B0 có đang học quá chậm không?"),
    "E2": ("E2 (DoRA)", "Thay LoRA thường bằng DoRA (tách độ lớn/hướng của trọng số). Hỏi: cách cập nhật này có tốt hơn LoRA ở cùng số bước?"),
}
KEYM = [("pearson", "tương quan nhiệt độ (pearson)"), ("hot_frac", "tỉ lệ vật nóng được tô nóng (hot_frac)"),
        ("hot_precision", "độ chính xác vùng nóng (hot_precision)"), ("false_hot_per_img", "số vùng nóng giả/ảnh"),
        ("dists", "độ giống cấu trúc/texture (DISTS)"), ("lpips", "LPIPS"), ("psnr", "PSNR"), ("ssim", "SSIM")]

def _verd(rows, tag):
    return {r["metric"]: r for r in rows if r["comparison"] == tag}

def _say(v):
    m = v.get("verdict", "")
    return "tốt hơn rõ" if m == "better" else "kém hơn rõ" if m == "worse" else "không khác biệt rõ"

def _line(v, keys=("pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists")):
    out = []
    for k, lab in KEYM:
        if k in keys and k in v:
            r = v[k]; out.append(f"{lab}: {_say(r)} (Δ {float(r['mean']):+.3f} [{float(r['lo']):+.3f}, {float(r['hi']):+.3f}])")
    return "; ".join(out)

def _keep(v):
    """D7-style suggestion (user decides): keep only if pearson or hot_frac is clearly better and no key metric is clearly worse."""
    if not v: return "chưa đủ dữ liệu"
    good = any(v.get(k, {}).get("verdict") == "better" for k in ("pearson", "hot_frac"))
    bad = [k for k in ("pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists", "lpips") if v.get(k, {}).get("verdict") == "worse"]
    if good and not bad: return "**gợi ý: GIỮ** (pearson/hot_frac tốt hơn rõ, không metric chính nào kém hơn rõ)"
    if good and bad: return f"**gợi ý: cân nhắc** (pearson/hot_frac tốt hơn rõ nhưng kém hơn rõ ở {', '.join(bad)})"
    return "**gợi ý: KHÔNG GIỮ** (pearson và hot_frac không tốt hơn rõ" + (f"; kém hơn rõ ở {', '.join(bad)})" if bad else ")")

def summary_1page(S):
    rows = rd(P6 / "paired" / "val30_D4.csv")
    L = [f"# P6 — SESSION {S} REPORT", "", "## Tóm tắt 1 trang (tự sinh lúc đóng gói, ngôn ngữ dễ hiểu)", "",
         "Mọi so sánh dưới đây là **cặp theo từng ảnh** trên val30 (30 ảnh đêm dùng để chọn checkpoint), cùng seed, cùng cách sinh "
         "(DDIM100, CFG 3.5/1.5, khởi tạo tối). \"Tốt hơn rõ / kém hơn rõ\" = khoảng tin cậy 95% không chứa 0; còn lại là "
         "\"không khác biệt rõ\". Cột \"gợi ý\" dùng đúng tiêu chí đã dùng cho E1 ở D7; **quyết định giữ/bỏ là của người dùng**.", ""]
    for rid in ("I1", "E6", "E3a", "E3b", "E2"):
        title, q = QUESTION[rid]; L += [f"**{title}.** {q}", ""]
        if rid == "I1":
            v = _verd(rows, "I1 - B0@6000")
            if not v: L += ["- Kết quả: chưa chạy xong.", ""]; continue
            vb = _verd(rows, "I1 - VLM base")
            L += [f"- So với B0@6000 (palette NIGHT): {_line(v)}.", f"- So với VLM night + khởi tạo tối trên model gốc (chưa fine-tune): {_line(vb)}.",
                  f"- {_keep(v)} (so với B0@6000).", ""]
            continue
        R = P6 / "runs" / rid; tl = rd(R / "train_log.csv"); step = tl[-1]["step"] if tl else 0
        v = _verd(rows, f"{rid}@4000 - B0@4000")
        if not v:
            ext = ""
            if rid == "E6" and not (R / "train_log.csv").exists():
                cf = P6 / "vlm_cache" / "train_night" / "_extract_config.json"
                ext = " Cache VLM: " + ("đã đủ 517 ảnh." if cf.exists() and json.loads(cf.read_text(encoding="utf-8")).get("complete") else "chưa đủ.")
            why = "chưa train (hết giờ trước khi tới lượt)" if str(step) in ("0", "") else f"train dừng ở bước {step}/4000 khi hết giờ"
            L += [f"- Kết quả: chưa có đánh giá ở bước 4000 ({why}).{ext} Không kết luận.", ""]; continue
        L += [f"- So với B0 cùng 4000 bước: {_line(v)}."]
        if rid == "E6":
            L += [f"- So với I1 (chỉ cắm VLM lúc inference): {_line(_verd(rows, 'E6@4000 - I1'))}.",
                  f"- So với VLM night + khởi tạo tối trên model gốc: {_line(_verd(rows, 'E6@4000 - VLM base'))}."]
        L += [f"- {_keep(v)} (so với B0@4000).", ""]
    L += ["**Đã quyết trước (D6, D7, nhắc lại):** E1 (min-SNR) không giữ. E7 (zero-terminal-SNR + v-pred) không giữ như thành phần, "
          "báo như kết quả riêng. E7 + \"khởi tạo tối\" bị loại khỏi mọi bảng.", ""]
    op = rd(P6 / "cpu" / "objects_paired" / "paired.csv")
    if op:
        L += ["**Theo vật thể trên night152 (chỉ báo cáo, không dùng để chọn; B0 = bước 6000):**", ""]
        for setn in ("night152", "night152-clean"):
            for cls in ("person", "car"):
                parts = []
                for r in op:
                    if r["set"] == setn and r["cls"] == cls and r["metric"] == "recall":
                        nm = "ThermalGen" if r["B"] == "ThermalGen" else "VLM night + dk"
                        parts.append(f"vs {nm}: recall {float(r['A_val']):.2f} vs {float(r['B_val']):.2f} ({_say(r)})")
                fp = [r for r in op if r["set"] == setn and r["cls"] == cls and r["metric"] == "FP rate"]
                fps = "; FP rate không khác biệt rõ với cả hai" if all(r["verdict"].startswith("CI contains 0") for r in fp) else \
                      "; FP rate: " + ", ".join(f"vs {r['B']}: {_say(r)}" for r in fp)
                L.append(f"- {setn}, {cls}: B0 " + "; ".join(parts) + fps +
                         (" (person chỉ có 6–8 vật thể không nóng ở GT nên FP rate gần như không đo được)" if cls == "person" else "") + ".")
        L += ["", "Ghi chú: ThermalGen đã thấy MSRS-train (rò rỉ khung kề); night152-clean bỏ 54 ảnh gần trùng với train.", ""]
    return L

# ---------------------------------------------------------------- S4: 1-page summary (D10-D12)
QUESTION.update({
    "DAY": ("DAY (đối chứng: train trên ảnh NGÀY)", "Cấu hình y hệt B0 (LR 1e-4, rank 16, palette NIGHT) nhưng train trên 536 ảnh ban ngày "
            "(P5\\C1\\train_day), 4000 bước, chọn/đánh giá trên val30 (ảnh ĐÊM). Hỏi: lợi ích của fine-tune đến từ dữ liệu đêm, hay chỉ từ "
            "việc làm quen cảm biến/tông màu MSRS (giả thuyết \"TherA mang sẵn thermal-awareness ban ngày\")?"),
    "E4": ("E4 (rank 32 / alpha 32)", "Giống B0 nhưng LoRA rank 32. Hỏi: B0 có bị giới hạn bởi dung lượng adapter không?"),
})
OBJ_NAME = {"B0_s6000": "B0", "ThermalGen": "ThermalGen", "TherA_VLM4b_night_darkinit": "VLM night + dk", "TherA_NIGHT_darkinit": "NIGHT + dk (gốc)"}

def _obj_lines(sub, who):
    """Plain-language recall / FP-rate lines from P6/cpu/<sub>/paired.csv (p6_objects_paired)."""
    op = rd(P6 / "cpu" / sub / "paired.csv")
    if not op: return [f"- Theo vật thể: chưa có (`cpu/{sub}`)."]
    L = []
    for setn in ("night152", "night152-clean"):
        for cls in ("person", "car"):
            rec = [r for r in op if r["set"] == setn and r["cls"] == cls and r["metric"] == "recall"]
            fp = [r for r in op if r["set"] == setn and r["cls"] == cls and r["metric"] == "FP rate"]
            parts = [f"vs {OBJ_NAME.get(r['B'], r['B'])}: recall {float(r['A_val']):.2f} vs {float(r['B_val']):.2f} ({_say(r)}, Δ {float(r['delta']):+.2f} "
                     f"[{float(r['lo']):+.2f}, {float(r['hi']):+.2f}])" for r in rec]
            fps = "; FP rate: " + ", ".join(f"vs {OBJ_NAME.get(r['B'], r['B'])} {float(r['A_val']):.2f} vs {float(r['B_val']):.2f} ({_say(r)})" for r in fp)
            L.append(f"- {setn}, {cls}: {who} " + "; ".join(parts) + fps +
                     (" (person: chỉ 6–8 vật thể không nóng ở GT, FP rate gần như không đo được)" if cls == "person" else f" (car: n không nóng = {fp[0]['n_obj'] if fp else '?'})") + ".")
    return L

def _n152_lines(rows, name, refs):
    out = []
    for setn in ("night152", "night152-clean"):
        for ref, lab in refs:
            v = _verd(rows, f"{setn}@256: {name} - {ref}")
            if v: out.append(f"- {setn} @256, so với {lab}: {_line(v)}.")
        for ref, lab in refs[:1]:
            v = _verd(rows, f"{setn}@480: {name} - {ref}")
            if v: out.append(f"- {setn} @480, so với {lab}: " + _line(v, keys=("pearson", "dists", "lpips", "psnr", "ssim")) + ".")
    return out

def summary_1page_p4(S):
    rows = rd(P6 / "paired" / "val30_D4.csv"); n4 = rd(P6 / "paired" / "night152_S4.csv")
    L = [f"# P6 — SESSION {S} REPORT", "", "## Tóm tắt 1 trang (tự sinh lúc đóng gói, ngôn ngữ dễ hiểu)", "",
         "So sánh val30 là **cặp theo từng ảnh** (30 ảnh đêm dùng để chọn checkpoint), cùng seed, cùng cách sinh (DDIM100, CFG 3.5/1.5, "
         "khởi tạo tối). night152 chỉ để báo cáo. \"Tốt hơn rõ / kém hơn rõ\" = CI 95% không chứa 0; còn lại là \"không khác biệt rõ\". "
         "\"gợi ý\" dùng tiêu chí D7; **quyết định là của người dùng**.", ""]
    s4 = P6 / "paired" / "summary_4000.md"
    if s4.exists():
        L += ["### Bảng tổng hợp mọi run có select@4000 (val30)", ""] + s4.read_text(encoding="utf-8").splitlines()[2:] + \
             ["Hình: `figures/forest_vs_B0_4000.svg`.", ""]
    for rid in ("E2", "DAY", "E4"):
        title, q = QUESTION[rid]; L += [f"**{title}.** {q}", ""]
        R = P6 / "runs" / rid; tl = rd(R / "train_log.csv"); step = tl[-1]["step"] if tl else 0
        v = _verd(rows, f"{rid}@4000 - B0@4000")
        if not v:
            why = "chưa train (hết giờ trước khi tới lượt)" if str(step) in ("0", "") else f"train dừng ở bước {step}/4000 khi hết giờ"
            L += [f"- Kết quả: chưa có đánh giá ở bước 4000 ({why}). Không kết luận.", ""]; continue
        L += [f"- So với B0 cùng 4000 bước: {_line(v)}."]
        if rid == "DAY":
            worse = [k for k in ("pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists") if v.get(k, {}).get("verdict") == "worse"]
            better = [k for k in ("pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists") if v.get(k, {}).get("verdict") == "better"]
            if worse:
                L.append(f"- Đọc theo luật đặt trước: B0 tốt hơn rõ ở {', '.join(worse)} → **dữ liệu đêm quan trọng** (lợi ích không chỉ đến từ sensor/tông)." +
                         (f" Lưu ý: DAY lại tốt hơn rõ ở {', '.join(better)}." if better else ""))
            elif better:
                L.append(f"- Đọc theo luật đặt trước: không metric chính nào B0 tốt hơn rõ; DAY còn tốt hơn rõ ở {', '.join(better)} → lợi ích **không** đến từ \"đêm\".")
            else:
                L.append("- Đọc theo luật đặt trước: không khác biệt rõ ở mọi metric chính → lợi ích đến từ **sensor/tông MSRS**, không phải từ \"đêm\" "
                         "(lưu ý: \"ns\" với n = 30 cũng có thể là thiếu lực thống kê; xem độ rộng CI).")
        else:
            L += [f"- {_keep(v)} (so với B0@4000)."]
        L.append("")
    L += ["**I1 trên night152 (D12; chỉ báo cáo).** B0 bước 6000 + mô tả VLM night riêng từng ảnh + khởi tạo tối. Hỏi: VLM per-image có đổi "
          "đánh đổi người/xe của B0 (B0 tô nóng người tốt, nhưng bỏ sót xe nóng nhiều hơn VLM night + dk trên model gốc)?", ""]
    i1 = _n152_lines(n4, "I1_s6000", [("B0_s6000", "B0 s6000"), ("TherA_VLM4b_night_darkinit", "VLM night + dk (gốc)")])
    L += (i1 or ["- Kết quả: chưa chạy xong."]) + _obj_lines("objects_paired_I1", "I1") + [""]
    L += ["**E7 trên night152 (chỉ báo cáo; E7 là kết quả riêng theo D7).** E7 bước 4000, inference E7 (khởi tạo chuẩn, guidance rescale 0.7).", ""]
    e7 = _n152_lines(n4, "E7_s4000", [("B0_s6000", "B0 s6000"), ("TherA_NIGHT_darkinit", "NIGHT + dk (gốc)")])
    L += (e7 or ["- Kết quả: chưa chạy xong."]) + _obj_lines("objects_paired_E7", "E7") + [""]
    L += ["**Đã quyết trước (D6–D11, nhắc lại):** E1, E6, I1 không giữ như thành phần trên val30. E7 báo như kết quả riêng. "
          "E3b (LR 2e-4) ≈ B0 train lâu hơn (LR/số bước thay thế nhau; trần hiệu năng). Ứng viên F = rank 16, LR 2e-4, 4000 bước (chốt sau phiên 4).", "",
          "Ghi chú: ThermalGen đã thấy MSRS-train (rò rỉ khung kề); night152-clean bỏ 54 ảnh gần trùng với train.", ""]
    return L

# ---------------------------------------------------------------- S5a: 1-page summary (D13-D16)
OBJ_NAME.update({"F_s0": "F", "I1_s6000": "I1"})

def _stage_state():
    """Which S5a stages are finished / where they stopped (for the 5b resume)."""
    out = []
    for st, d, kind in (("F_N152", P6 / "n152" / "F_s0", "n152"), ("F_S1", P6 / "runs" / "F_S1", "run"), ("F_S2", P6 / "runs" / "F_S2", "run"),
                        ("FV_N152", P6 / "n152" / "FV_s0", "n152"), ("E4", P6 / "runs" / "E4", "run")):
        if (d / ".DONE").exists(): out.append((st, "XONG")); continue
        if kind == "n152":
            n = len(list((d / "pred").glob("*.png"))) if (d / "pred").exists() else 0
            ev = [e.name for e in d.glob("eval_*") if (e / "summary.json").exists()]
            out.append((st, f"DỞ: {n}/152 ảnh, eval xong {len(ev)}/4" if (n or ev) else "chưa chạy"))
        else:
            tl = rd(d / "train_log.csv"); ck = sorted(int(p.stem.split("_")[1]) for p in (d / "ckpt").glob("step_????.pt")) if (d / "ckpt").exists() else []
            sel = (d / ".sel_4000.DONE").exists()
            out.append((st, (f"DỞ: train tới bước {tl[-1]['step'] if tl else 0}/4000, checkpoint cuối {ck[-1] if ck else 0}" +
                             (", select 4000 xong" if sel else "")) if tl else "chưa chạy"))
    return out

def summary_1page_p5(S):
    n4 = rd(P6 / "paired" / "night152_S4.csv")
    L = [f"# P6 — SESSION {S} REPORT (phiên 5a)", "", "## Tóm tắt 1 trang (tự sinh lúc đóng gói, ngôn ngữ dễ hiểu)", "",
         "**F đã chốt (D14)** = rank 16, alpha 16, LR 2e-4, cosine warmup 100, 4000 bước, bs1×accum4 (= E3b; F_s0 = runs\\E3b). "
         "val30: so sánh cặp theo ảnh (30 ảnh đêm). night152: chỉ báo cáo, không chọn gì. \"Tốt hơn rõ / kém hơn rõ\" = CI 95% không chứa 0. "
         "Seed inference luôn 42.", "", "**Trạng thái các stage phiên 5a** (để phiên 5b resume):", ""]
    L += [f"- {st}: {s}" for st, s in _stage_state()] + [""]
    sf = P6 / "paired" / "seeds_F.md"
    if sf.exists(): L += ["### Seed của F (val30)", ""] + sf.read_text(encoding="utf-8").splitlines()[2:] + [""]
    s4 = P6 / "paired" / "summary_4000.md"
    if s4.exists(): L += ["### Bảng tổng hợp mọi run có select@4000 (val30)", ""] + s4.read_text(encoding="utf-8").splitlines()[2:] + \
                         ["Hình: `figures/forest_vs_B0_4000.svg`.", ""]
    L += ["**F trên night152 — biến thể CHÍNH (D15): F_s0 + palette NIGHT + khởi tạo tối.**", ""]
    f1 = _n152_lines(n4, "F_s0", [("B0_s6000", "B0 s6000"), ("I1_s6000", "I1"), ("ThermalGen", "ThermalGen"),
                                  ("TherA_VLM4b_night_darkinit", "VLM night + dk (gốc)"), ("TherA_NIGHT_darkinit", "NIGHT + dk (gốc)")])
    L += (f1 or ["- Kết quả: chưa chạy xong."]) + _obj_lines("objects_paired_F", "F") + [""]
    L += ["**FV trên night152 — biến thể PHỤ, đăng ký trước (D15): F_s0 + cache VLM night per-image + khởi tạo tối.** Báo bất kể kết quả.", ""]
    f2 = _n152_lines(n4, "FV_s0", [("F_s0", "F"), ("I1_s6000", "I1"), ("ThermalGen", "ThermalGen"), ("TherA_VLM4b_night_darkinit", "VLM night + dk (gốc)")])
    L += (f2 or ["- Kết quả: chưa chạy xong."]) + _obj_lines("objects_paired_FV", "FV") + [""]
    title, q = QUESTION["E4"]; L += [f"**{title}.** {q}", ""]
    v = _verd(rd(P6 / "paired" / "val30_D4.csv"), "E4@4000 - B0@4000")
    L += ([f"- So với B0 cùng 4000 bước: {_line(v)}.", f"- {_keep(v)} (so với B0@4000).", ""] if v else
          [f"- {dict(_stage_state()).get('E4')}. Không kết luận.", ""])
    L += ["**Đã quyết trước (D13–D16, nhắc lại):** dữ liệu đêm là yếu tố quyết định (DAY). E2 không giữ. F = E3b. I1 báo như kết quả riêng; "
          "F và FV báo cả hai. E7 kéo lên 8000 bước ở phiên 5b (chỉ val30).", "",
          "Ghi chú: ThermalGen đã thấy MSRS-train (rò rỉ khung kề); night152-clean bỏ 54 ảnh gần trùng với train.", ""]
    return L

# ---------------------------------------------------------------- S5b (phiên cuối)
def summary_1page_p5b(S):
    L = [f"# P6 — SESSION {S} REPORT (phiên 5b, phiên cuối)", "", "## Tóm tắt 1 trang", "",
         "Báo cáo tổng hợp toàn P6 nằm ở **`P6/P6_FINAL_REPORT.md`** (bảng chính, paired, vật thể, seed, hình, strip, hyperparameter, "
         "DECISIONS D1–D19, TEST_LOG, hạn chế). Trang này chỉ ghi việc của phiên 5b.", "", "**Trạng thái stage phiên 5b:**", ""]
    for nm in ("F_s1", "F_s2", "FV_s1", "FV_s2"):
        d = P6 / "n152" / nm; n = len(list((d / "pred").glob("*.png"))) if (d / "pred").exists() else 0
        L.append(f"- {nm} (night152): " + ("XONG (152 ảnh + eval 4/4)" if (d / ".DONE").exists() else
                                           (f"DỞ ({n}/152 ảnh) — KHÔNG eval (D19); FV báo với các seed đã xong" if n else "không chạy (MustFit / hết giờ)")))
    e4 = P6 / "runs" / "E4"; tl = rd(e4 / "train_log.csv"); last = tl[-1]["step"] if tl else 0
    L.append("- E4: " + ("XONG (select 4000)" if (e4 / ".DONE").exists() else f"DỞ ở bước {last}"))
    L.append(f"- FINAL: {'P6_FINAL_REPORT.md có' if (P6 / 'P6_FINAL_REPORT.md').exists() else 'chưa có'}")
    L.append("")
    e4m = P6 / "paired" / "e4_vs_B0.md"
    if e4m.exists(): L += ["### E4 so với B0", ""] + e4m.read_text(encoding="utf-8").splitlines()[2:] + [""]
    v = _verd(rd(P6 / "paired" / "val30_D4.csv"), "E4@4000 - B0@4000")
    if v: L += [f"- E4@4000 − B0@4000 (val30): {_line(v)}.", f"- {_keep(v)}.", ""]
    s4 = P6 / "paired" / "summary_4000.md"
    if s4.exists(): L += ["### summary_4000 (val30)", ""] + s4.read_text(encoding="utf-8").splitlines()[2:] + [""]
    return L

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--session", default="P1"); ap.add_argument("--gpu-log", default=None)
    ap.add_argument("--zip-tag", default=None, help="S5a: handoff_P6_<tag>.zip (default = session)")
    a = ap.parse_args(); S = a.session
    subprocess.run([sys.executable, str(KIT / "p6_registry.py")], check=False)
    gp = gpu_peaks(a.gpu_log)
    try:
        sys.path.insert(0, str(KIT)); import p6_paired
        PAIRED = p6_paired.main(); paired_err = None
    except Exception as e:
        PAIRED = []; paired_err = str(e)
    # S4: matplotlib is blocked by Smart App Control (2026-11-15) -> plot_runs may fail (old PNGs stay); SVG figures need only stdlib
    # S5a: try matplotlib with vlm_venv's python first, then this python; SVG figures always (stdlib only)
    plot_err = None
    for py in (r"F:\RGB2Thermal_P5\vlm_venv\Scripts\python.exe", sys.executable):
        if not Path(py).exists(): continue
        pr = subprocess.run([py, str(KIT / "plot_runs.py")], check=False, capture_output=True, text=True)
        if pr.returncode == 0: plot_err = None; break
        plot_err = [f"{Path(py).parents[1].name}: " + ((pr.stderr or "").strip().splitlines()[-1:] or ["?"])[0]] + (plot_err or [])
    subprocess.run([sys.executable, str(KIT / "svg_figs.py")], check=False)
    st = P6 / f"SESSION_{S}_REPORT_static.md"
    L = (summary_1page_p5b(S) if S == "P5b" else summary_1page_p5(S) if S not in ("P1", "P2", "P3", "P4") else summary_1page_p4(S) if S != "P3" and S not in ("P1", "P2")
         else summary_1page(S) if S not in ("P1", "P2") else [])
    if plot_err: L += [f"_plot_runs.py (matplotlib) lỗi: `{' | '.join(plot_err)}` → hình PNG cũ giữ nguyên; hình mới ở dạng SVG (svg_figs.py)._", ""]
    L += [st.read_text(encoding="utf-8") if st.exists() else f"# SESSION {S} REPORT", "",
         f"---\n## AUTO: trạng thái lúc đóng gói ({datetime.now():%Y-%m-%d %H:%M})", ""]
    if (P6 / "status.json").exists():
        L += ["```json", (P6 / "status.json").read_text(encoding="utf-8-sig")[:3000], "```", ""]
    L += ["### Tiến độ từng stage", ""]
    for R in sorted((P6 / "runs").iterdir()) if (P6 / "runs").exists() else []:
        tl = rd(R / "train_log.csv"); sm = json.loads((R / "run_summary.json").read_text(encoding="utf-8")) if (R / "run_summary.json").exists() else {}
        L.append(f"- **{R.name}**: bước {tl[-1]['step'] if tl else 0}/{json.loads((R/'config.json').read_text(encoding='utf-8')).get('steps') if (R/'config.json').exists() else '?'}"
                 f", {'DONE' if (R / '.DONE').exists() else 'chưa xong'}; s/bước (đoạn cuối) {sm.get('s_per_step_mean_excl_first', float('nan')):.3f}; "
                 f"GPU tổng max khi train {sm.get('gpu_used_max_MiB')} MiB; torch reserved {sm.get('reserved_peak_MiB', 0):.0f} MiB; clip_frac {sm.get('clip_frac')}")
        L += ["", f"monitor.csv ({R.name}):", "", md_table(rd(R / "monitor.csv"), ["step", "pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists", "psnr", "ssim", "mean_int"]), "",
              f"select.csv ({R.name}):", "", md_table(rd(R / "select.csv"), ["step", "weights", "pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists", "psnr", "ssim", "mean_int", "kid"]), ""]
        vl = rd(R / "val_loss.csv")
        if vl: L += [f"val_loss.csv ({R.name}, các mốc 1000):", "", md_table([r for r in vl if int(r["step"]) % 1000 == 0], ["step", "val_loss", "val_eps_mse", "band0", "band2", "band5", "band9"]), ""]
    B = P6 / "runs" / "B0"
    if B.exists() and S in ("P1", "P2"):   # R1 decided (D2); not repeated from S3 on
        x = r1(B); (P6 / f"R1_numbers_{S}.json").write_text(json.dumps(x, indent=1), encoding="utf-8")
        L += ["### Số liệu R1 của B0 (đã quyết ở D2: N = 4000, xem DECISIONS.md)", "", "B0, val30 (DDIM100, CFG 3.5/1.5, dark init):", "",
              md_table(x["select"], ["step", "weights", "pearson", "hot_frac"]), "",
              "Val loss (nhiễu cố định) mỗi 1000 bước, giảm tương đối; tiêu chí hội tụ = giảm < 1%/1000 bước:", "",
              md_table([{**r, "rel_drop": f"{100*r['rel_drop']:.2f}%"} for r in x["val_loss_per_1000"]], ["step", "val_loss", "rel_drop"]), "",
              f"Bước đầu tiên đạt tiêu chí: **{x['converged_at']}**", ""]
    # ---- S3: I1 means, paired tables D4/D5 (D6: no E7 aux; D8: no hot metrics at 480), t-band table, objects paired (D9)
    old = S in ("P1", "P2")
    i1s = P6 / "inf" / "I1" / "eval" / "summary.json"
    if i1s.exists():
        s = json.loads(i1s.read_text(encoding="utf-8")); rows = []
        for name, d in s["models"].items():
            g = lambda k: (f"{d[k][0]:.4f}" if isinstance(d.get(k), list) else "-")
            rows.append({"model": name, "pearson": g("pearson"), "hot_frac": g("hot_frac"), "hot_precision": g("hot_precision"),
                         "false_hot/img": g("false_hot_per_img"), "DISTS": g("dists"), "LPIPS": g("lpips"), "PSNR": g("psnr"), "SSIM": g("ssim"),
                         "mean_int": g("mean_int"), "KID": f"{d['kid'][0]:.4f}" if d.get("kid") else "-"})
        L += ["### I1: val30, trung bình (256 px; DDIM100, CFG 3.5/1.5, khởi tạo tối)", "",
              md_table(rows, ["model", "pearson", "hot_frac", "hot_precision", "false_hot/img", "DISTS", "LPIPS", "PSNR", "SSIM", "mean_int", "KID"]), ""]
    if paired_err: L += [f"_p6_paired lỗi: {paired_err}_", ""]
    else: L += ["### Bảng paired tự động (D4, D5)", ""] + [l.replace("## ", "#### ", 1) if l.startswith("## ") else l for l in PAIRED] + [""]
    bc = P6 / "figures" / "compare_bands_B0_E3a_E3b_E6.csv"
    if bc.exists():
        br = rd(bc)
        L += ["### Val loss theo dải t ở bước 4000: B0 / E3a / E3b / E6 (nhiễu cố định, val30)", "",
              "Giá trị tuyệt đối theo dải (band b = t ∈ [100b, 100b+99]) và tỉ số so với B0 cùng bước (< 1 = loss thấp hơn B0). "
              "E6: cùng nhiễu/target nhưng điều kiện là cache VLM từng ảnh. Hình: `figures/compare_bands_B0_E3a_E3b_E6.png`.", "",
              md_table(br, ["run", "step", "val_loss", "band0", "band2", "band5", "band9"]), "",
              md_table([{"run": r["run"], **{f"b{b}": r[f"rel_B0_band{b}"] for b in range(10)}} for r in br], ["run"] + [f"b{b}" for b in range(10)]), ""]
    for sub in ("objects_paired_F", "objects_paired_FV", "objects_paired_I1", "objects_paired_E7", "objects_paired"):   # S4/S5a: newest first
        op = P6 / "cpu" / sub / "summary.md"
        if op.exists(): L += [f"### Theo vật thể, paired (`cpu/{sub}`)", "", op.read_text(encoding="utf-8").replace("# ", "#### ", 1).replace("\n## ", "\n##### "), ""]
    ex = P6 / "vlm_cache" / "train_night" / "_extract_config.json"
    if ex.exists():
        c = json.loads(ex.read_text(encoding="utf-8"))
        L += ["### E6: trích cache VLM train_night", "", f"- ảnh: {c.get('n_images')}, xong: {c.get('complete')}, mới: {c.get('n_new')}, "
              f"dùng lại (sha256 khớp): {c.get('n_reused_hash_ok')}, ghi đè (sha256 lệch): {c.get('n_overwritten_hash_diff')}; L = {c.get('L_values')}; "
              f"peak reserved {c.get('peak_reserved_MiB', 0):.0f} MiB; cos đuôi text vs NIGHT {c.get('cos_text_tail15_vs_NIGHT_mean')}", ""]
    c1 = P6 / "c1_hashes" / "summary.md"
    if old and c1.exists(): L += [c1.read_text(encoding="utf-8").replace("# ", "### ", 1), ""]
    for sub in ("objects_v2", "objects_v2_b0", "objects_v2_I1", "objects_v2_E7", "objects_v2_F", "objects_v2_FV"):
        if not old and sub == "objects_v2": continue
        if sub.endswith(("_I1", "_E7", "_F", "_FV")) and not (P6 / "cpu" / sub / "summary.md").exists(): continue
        sm = P6 / "cpu" / sub / "summary.md"
        if sm.exists(): L += [f"### C2 ({sub})", "", sm.read_text(encoding="utf-8").replace("# ", "#### ", 1).replace("\n## ", "\n##### "), ""]
        elif sub == "objects_v2_b0": L += ["_C2 kèm B0 (objects_v2_b0): chưa có lúc đóng gói (chạy sau B0_N152)._", ""]
    if old and (P6 / "smoke" / "smoke_table.md").exists():
        L += ["### Smoke (6b/6c) — bảng tự động", "", (P6 / "smoke" / "smoke_table.md").read_text(encoding="utf-8"), ""]
    L += ["### VRAM (log 5 s của hàng đợi; trong pha train Get-Counter mỗi 60 s)", "", f"```\n{json.dumps(gp, indent=1)}\n```", ""]
    # ---- §8 CPU results (night152 re-eval, per-object, near-duplicates) -- sessions 1-2 only (S3+: see SESSION_P2_REPORT)
    if old: L += ["### §8 CPU song song (TEST_LOG #14)", ""]
    for sz in ((256, 480) if old else ()):
        sj = P6 / "cpu" / f"night152_{sz}" / "summary.json"
        if sj.exists():
            s = json.loads(sj.read_text(encoding="utf-8"))
            rows = []
            for name, d in s["models"].items():
                g = lambda k: (f"{d[k][0]:.4f}" if isinstance(d.get(k), list) else "-")
                rows.append({"model": name, "PSNR": g("psnr"), "SSIM": g("ssim"), "LPIPS": g("lpips"), "DISTS": g("dists"),
                             "KID": f"{d['kid'][0]:.4f}" if d.get("kid") else "-", "pearson": g("pearson"), "hot_frac": g("hot_frac")})
            L += [f"night152 @ {sz} px (n = {s['set']['n']}):", "", md_table(rows, ["model", "PSNR", "SSIM", "LPIPS", "DISTS", "KID", "pearson", "hot_frac"]), ""]
        else:
            L += [f"night152 @ {sz} px: chưa xong lúc đóng gói (job CPU 1 luồng / IDLE vẫn chạy hoặc chưa tới).", ""]
    for sub in (("objects", "neardup") if old else ()):
        sm = P6 / "cpu" / sub / "summary.md"
        if sm.exists(): L += [sm.read_text(encoding="utf-8").replace("# ", "#### ", 1), ""]
    w = P6 / "logs" / "warnings.txt"
    L += ["### Cảnh báo / sự cố (warnings.txt)", "", "```", w.read_text(encoding="utf-8-sig")[-4000:] if w.exists() else "(none)", "```", ""]
    ph = P6 / "logs" / "p6_phases.txt"
    if ph.exists(): L += ["### p6_phases.txt (60 dòng cuối)", "", "```", "\n".join(ph.read_text(encoding="utf-8-sig").splitlines()[-60:]), "```", ""]
    figs = sorted((P6 / "figures").glob("*.png")) if (P6 / "figures").exists() else []
    svgs = sorted((P6 / "figures").glob("*.svg")) if (P6 / "figures").exists() else []
    L += ["### Hình", ""] + [f"- `figures/{p.name}` (SVG, phiên 4)" for p in svgs] + [f"- `figures/{p.name}` (+ .pdf)" for p in figs]
    figs = figs + svgs
    rep = P6 / f"SESSION_{S}_REPORT.md"; rep.write_text("\n".join(L), encoding="utf-8")
    # ---- zip
    files = [rep, P6 / "RUNS.csv", P6 / "B0_DEFINITION.md", P6 / "TEST_LOG.md", P6 / "status.json", P6 / f"R1_numbers_{S}.json",
             P6 / "DECISIONS.md", P6 / "SESSION_P1_REPORT.md", P6 / "SESSION_P2_REPORT.md", P6 / "SESSION_P3_REPORT.md", P6 / "SESSION_P4_REPORT.md", P6 / f"SESSION_{S}_REPORT_static.md"]
    files += [P6 / "inf" / "I1" / "eval" / n for n in ("summary.json", "summary.md", "per_image.csv")]
    files += [P6 / "vlm_cache" / "train_night" / n for n in ("_extract_config.json", "_extract_config_prev.json")]
    files += list((P6 / "figures").glob("*.csv")) if (P6 / "figures").exists() else []
    files += list((P6 / "paired").glob("*")) + list((P6 / "c1_hashes").glob("*")) + list((P6 / "night152_clean").glob("*.*"))
    for e in (P6 / "n152").rglob("eval_*") if (P6 / "n152").exists() else []:
        files += [e / n for n in ("summary.json", "summary.md", "per_image.csv")]
    files += list((P6 / "cpu").rglob("*.csv")) if (P6 / "cpu").exists() else []
    for n in ("WEEKEND_RESULTS.md", "S8_RESULTS.md", "P2d_REPORT.md"):
        files.append(P5 / n)
    files += [P5 / "logs" / "weekend_dryrun_WEEKEND_RESULTS.md", P5 / "logs" / "s8_dryrun_S8_RESULTS.md"]
    files += list((P6 / "smoke").glob("smoke_*")) + list((P6 / "smoke").glob("*/monitor.csv")) + list((P6 / "smoke").glob("*/config.json"))
    files += list((P6 / "regress").glob("*.json")) + list((P6 / "regress").glob("*.md"))
    files += list((P6 / "cpu").rglob("*.md")) + list((P6 / "cpu").rglob("summary.json")) if (P6 / "cpu").exists() else []
    files += list((P6 / "logs").glob("*.txt")) + list((P6 / "logs").glob("gpu_p6_*.csv"))
    for R in (P6 / "runs").iterdir() if (P6 / "runs").exists() else []:
        files += [R / n for n in ("config.json", "train_log.csv", "train_bands.csv", "val_loss.csv", "val.csv", "lora_norms.csv",
                                  "monitor.csv", "select.csv", "select_aux.csv", "best.json", "run_summary.json")]
        files += list(R.glob("select_per_image_*.csv")) + list((R / "samples").glob("*.png"))
    files += figs + (sorted((P6 / "figures").glob("*.pdf")) if (P6 / "figures").exists() else [])
    if a.zip_tag == "final":   # S5b: final handoff (<= 40 MB): final report + tables + figures + strip + 5a report
        global LIMIT; LIMIT = 40 * 2**20
        files = [P6 / "P6_FINAL_REPORT.md", P6 / "SESSION_P5_REPORT.md"] + files
        files += [f for f in (P6 / "final").rglob("*") if f.is_file() and f.suffix in (".csv", ".md", ".json", ".log")] if (P6 / "final").exists() else []
        files += sorted((P6 / "figures" / "final").glob("*")) if (P6 / "figures" / "final").exists() else []
        files += list((P6 / "paired").glob("*"))
    zp = P4 / f"handoff_P6_{a.zip_tag or S}.zip"
    def write(fl):
        with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
            for f in dict.fromkeys(fl):   # S2: de-duplicate
                if f.exists() and f.is_file():
                    arc = f.relative_to(P4) if str(f).startswith(str(P4)) else f.name
                    z.write(f, str(arc))
    write(files)
    if zp.stat().st_size > LIMIT:   # drop PDFs, then the 5-s GPU logs, then sample grids
        for drop in (lambda f: f.suffix == ".pdf", lambda f: f.name.startswith("gpu_p6_"), lambda f: f.parent.name == "samples"):
            files = [f for f in files if not drop(f)]; write(files)
            if zp.stat().st_size <= LIMIT: break
    print(f"{zp} {zp.stat().st_size / 2**20:.1f} MiB, report {rep}")

if __name__ == "__main__":
    main()
