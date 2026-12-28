"""Writes P4/P10/CP6_REPORT.md: fixed text + tables generated from stats/ (cp6_check_pack.tables) + the level check against CP5."""
import contextlib, csv, io, sys
from collections import defaultdict
sys.path.insert(0, r"W:\RGB2Thermal\P4\P10\tools")
import cp6_check_pack as C
import numpy as np

b = io.StringIO()
with contextlib.redirect_stdout(b):
    C.tables()
base, sweep = b.getvalue().split("\n#### stats: J(α)\n")[:2]
sweep = sweep.split("\n#### stats10")[0]
main, src = base.split("\n#### AVG so với ThermalGen")
M = {"PR": "recall_person", "r": "pearson", "DISTS": "dists", "FHR": "false_hot_per_img", "PSNR": "psnr"}
cp5 = defaultdict(dict)
for t in C.TAGS:
    for r in C.rd(C.ROOT / "P4" / "P9" / "stats" / t / "per_seed.csv"):
        cp5[(t, r["config"], r["metric"])][r["seed"]] = float(r["value"])
worst = {m: 0.0 for m in M}
for r in C.rd(C.P10 / "stats" / "levels.csv"):
    if r["config"] in ("TG", "B", "R2-sym"):
        d = cp5[(r["tag"], r["config"], M[r["metric"]])]
        worst[r["metric"]] = max(worst[r["metric"]], abs(float(r["mean"]) - np.mean([d[s] for s in r["seeds"].split()])))
print("max |levels - CP5 per_seed| same seeds:", worst)
SW = "| Metric (TAB-Fuse) | Setting | " + " | ".join(f"α={a / 10}" for a in range(11)) + " |\n" + "|---" * 13 + "|\n"
S = defaultdict(list)
for r in C.rd(C.P10 / "stats" / "sweep.csv"):
    S[(r["metric"], r["tag"])].append(float(r["TAB"]))
SW += "".join(f"| {m} | {C.NAMES[t]} | " + " | ".join(f"{v:.3f}" for v in S[(m, t)]) + " |\n" for m in C.MET for t in C.TAGS)

md = f"""# CP6: baseline AVG và sweep α của TAB-Fuse

Đăng ký D34, TEST_LOG #42 (23/12/2026 02:37, trước khi chạy). Chỉ dùng CPU và ảnh đã sinh. Các tập ảnh này đã được xem nhiều lần, nên đây là phép so sánh bổ sung, không phải kiểm chứng độc lập.

## Tóm tắt

- AVG so với TAB-Fuse, 30 ô (6 setting × 5 metric): AVG hơn 11 ô, kém 11 ô, không khác biệt có ý nghĩa 8 ô.
- AVG hơn ở 4/5 metric trên FMB (style MSRS) và M3FD-N. AVG kém ở 4/5 metric trên KAIST-N và 3/5 metric trên MSRS, LLVIP-N.
- J(α) của TAB-Fuse (seed 42–43) cao nhất tại α = 0.5 (0.834); tiếp theo là α = 0.4 (0.809) và 0.6 (0.794). Bỏ DISTS: vẫn 0.5. Bỏ FMB (style MSRS): α tốt nhất là 0.4. Bỏ từng setting khác: vẫn 0.5.
- α = 0.5 không tốt nhất ở từng setting riêng: có {sum(r['meets_criterion_vs_TAB'] == 'True' for r in C.rd(C.P10 / 'stats' / 'criterion_alpha.csv'))} cặp (setting, α) đạt tiêu chí hơn TAB-Fuse, tất cả nằm ở FMB (style MSRS) với α ≥ 0.7 và M3FD-N với α ≤ 0.4.

## 1. Baseline AVG = (T + B)/2

Mọi seed có đủ hai nguồn: 42–51, riêng LLVIP-N 42–43. PR, r, PSNR cao hơn là tốt; DISTS, FHR thấp hơn là tốt. CI 95 %: bootstrap 2000 theo ảnh (MSRS, FMB) hoặc theo cụm (M3FD-N, KAIST-N, LLVIP-N). "Hơn"/"kém" nghĩa là CI không chứa 0; chưa hiệu chỉnh cho so sánh nhiều lần.
{main}

### So với hai nguồn

#### AVG so với ThermalGen{src}

## 2. Sweep α của TAB-Fuse (seed 42–43)

α = 0 là ThermalGen, α = 1 là TherA, α = 0.5 là TAB-Fuse (F_eq: α = 1 là B′). J là trung bình PR, r, DISTS, FHR sau chuẩn hóa min–max theo từng setting, 1 là tốt nhất. Cột TAB_PR, TAB_r, TAB_DISTS, TAB_FHR là điểm chuẩn hóa của từng metric, trung bình trên 6 setting.

{sweep.strip()}

Lưu ý khi đọc tiêu chí: `cp6_stats.py` dùng mọi seed chung của từng cặp, nên α = 0 và α = 1 dùng 10 seed (LLVIP-N 2), còn các α khác dùng seed 42–43. Cột `seeds` trong `criterion_alpha.csv` ghi rõ. Bảng J dùng seed 42–43 cho mọi α.

### Mức từng setting

{SW}
## 3. Kiểm tra và vận hành

- **Verify:** PASS cả 6 tag. Lệch xám tối đa 0 tại α = 0, 0.5, 1; r, DISTS, FHR của TAB-Fuse tính lại trùng số đã lưu.
- **Số dòng:** AVG 7930/7930, sweep 14224/14224, khớp từng tag. Không có dòng trùng (config, seed, name).
- **SKIP:** chỉ `llvipN` seed 44–51 ở việc 1, đúng như dự kiến.
- **So với bài:** TAB-Fuse trên MSRS khớp ví dụ Table 2 trong prompt (PR 0.654, r 0.599, DISTS 0.195, FHR 3.508). Không tìm thấy file nguồn của bài (.tex) trên máy nên các ô còn lại của Table 2 chưa được so trực tiếp. Thay vào đó đã so TG, B, R2-sym với số theo seed của CP5 trên cùng seed: lệch tối đa {max(worst.values()):.1e}.
- **ThermalGen trên LLVIP-N:** bảng ở đây dùng seed 42–43 (PR 0.649, r 0.135, FHR 6.083). Trung bình 10 seed của CP5 là PR 0.644, r 0.133, FHR 5.983. Nếu bài dùng bản 10 seed thì số sẽ lệch quá 0.001; nguyên nhân là số seed.
- **Thời gian (23/12/2026):** bắt đầu 02:38, AVG xong 03:11, sweep xong 04:26, trước hạn 18:00. Không worker nào lỗi hay phải chạy lại.
- **Khác prompt:** thêm `cp6_extract_register.py`, `cp6_run.py`, `cp6_check_pack.py`, `cp6_report.py` để trích code, điều phối, kiểm và đóng gói. Bốn script gốc giữ nguyên, khớp SHA256. CP6b chỉ bắt đầu sau khi thống kê cuối của CP6 xong, để bản 2 seed không lẫn seed 44–51.
- **Chưa xong:** không còn việc nào của CP6. CP6b (seed 44–51) đang chạy lúc viết báo cáo; zip CP6 không chứa kết quả của CP6b.
"""
(C.P10 / "CP6_REPORT.md").write_text(md, encoding="utf-8", newline="\n"); print("written", len(md))
