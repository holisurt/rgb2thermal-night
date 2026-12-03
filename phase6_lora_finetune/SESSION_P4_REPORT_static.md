---
## Phần viết tay (phiên 4, 2026-11-15 02:13 → 10:00)

Nhãn: [M] = đo được, [H] = suy luận. Phần "Tóm tắt 1 trang" ở trên và phần "AUTO" ở dưới do `pack_p6.py` sinh lúc dừng.

### 1. Quyết định áp dụng
D10–D12 của người dùng ghi vào `P6\DECISIONS.md` (bảng "Quyết định sau phiên 3").
- **Hạn chót**: lệnh trong brief là `-Until "2026-11-14T10:00"`, nhưng phiên bắt đầu lúc 2026-11-15 02:03, tức là đã qua hạn này. Tôi chạy với **`-Until "2026-11-15T10:00"`**: cùng giờ, vào buổi sáng kế tiếp.
- Thứ tự stage đúng như brief: `E2,DAY,I1_N152,E7_N152,E4`.

### 2. Thiết kế stage mới
- **E2**: resume từ `ckpt\state.pt` (bước 1500) → 4000. Select chỉ ở 4000 (D2), paired E2@4000 − B0@4000 (vòng lặp D4 chung).
- **DAY** (`runs\DAY`): đúng cấu hình B0 (LR 1e-4, rank 16, alpha mặc định, palette NIGHT, cosine, warmup 100). Chỉ thêm `--train P5\C1\train_day` (536 cặp ngày). Val loss, monitor val12 và select val30 đều trên ảnh **đêm**, cùng protocol (DDIM100, CFG 3.5/1.5, khởi tạo tối, NIGHT).
  - Luật đọc kết quả đặt trước (của người dùng), tự áp dụng trong "Tóm tắt 1 trang":
    - B0 tốt hơn rõ → dữ liệu đêm quan trọng.
    - ns → lợi ích đến từ sensor/tông màu.
  - [H] Với n = 30, "ns" có thể chỉ là thiếu lực thống kê. Cần đọc cả độ rộng CI.
- **I1_N152** (`n152\I1_s6000`):
  - Sinh ảnh: B0 `step_6000.pt` + `--cache-dir P5\vlm_cache\night_night152` (152/152 stem khớp với `rgb_night152`, đã kiểm [M]) + `--init-mean` (khởi tạo tối), DDIM100, CFG 3.5/1.5, seed 42.
  - Eval: `diag_eval_v2` 256 px (tol 2) và 480 px (tol 4), trên night152 và night152-clean, với 5 model: I1, B0_s6000, ThermalGen, NIGHT + dk, VLM night + dk. Paired I1 − mỗi model.
  - D8: ở 480 px không báo metric vật nóng.
  - Theo vật thể (D9/D12), chạy trên CPU, 1 luồng, IDLE: `cpu\objects_v2_I1` → `cpu\objects_paired_I1`. Các cặp: I1 − B0, I1 − VLM night + dk, I1 − ThermalGen.
- **E7_N152** (`n152\E7_s4000`): E7 `step_4000.pt` + NIGHT + `--e7` (khởi tạo chuẩn, guidance rescale 0.7). Eval như trên.
  - Theo vật thể: E7 − B0, E7 − NIGHT + dk, E7 − ThermalGen.
  - D6: không có biến thể "khởi tạo tối" của E7.
- **E4**: rank 32 / alpha 32, LR 1e-4, 4000 bước. Hết giờ thì dừng ở checkpoint.
- Mỗi stage night152 ghi một dòng TEST_LOG (#18, #19) **trước khi** sinh ảnh. Checkpoint đã chốt theo val30 từ trước, nên night152 không ảnh hưởng lựa chọn nào.

### 3. ETA lúc khởi động [H]
s/bước và thời gian sinh ảnh lấy từ log phiên 1–3: E2 1.88 s/bước; B0/DAY khoảng 1.34; night152 B0 4677 s/152 ảnh; E7 33.7 s/ảnh.

| Stage | Kết thúc dự kiến | Ghi chú |
|---|---|---|
| E2 | khoảng 04:35 | 2500 bước + 3 monitor + select DoRA |
| DAY | khoảng 06:40 | |
| I1_N152 | khoảng 08:15 | |
| E7_N152 | gần 09:54, dễ bị cắt | Sinh ảnh dừng sau ảnh đang chạy; phiên sau resume bằng `--skip-existing` |
| E4 | không còn chỗ trong phiên này | |

### 4. Sự cố môi trường: Smart App Control chặn matplotlib [M]
- **Hiện tượng**: lúc 02:08, `import matplotlib.pyplot` trong TherA venv bị chặn. Lỗi: `DLL load failed while importing _path: An Application Control policy has blocked this file`. CodeIntegrity log ghi event 3077/3033/3118 cho `matplotlib\_path.cp311-win_amd64.pyd`.
- **Không phải bit-flip**: quét lại cả 27 053 file trong RECORD của venv thì 0 lệch hash, 0 thiếu file. Đây là lần chặn theo **reputation** của SAC với một file không ký, dù file vẫn nguyên vẹn. Ở phiên 3 (2026-11-13 09:50), file này vẫn nạp được.
- **Không ảnh hưởng tới train/eval**: torch 2.11 + CUDA, numpy, scipy, cv2, PIL đều nạp bình thường.
- **Cách xử lý**: không tắt SAC (theo quy tắc), không cài lại gì.
  - `pack_p6.py` vẫn gọi `plot_runs.py`, nhưng nếu nó lỗi thì pack vẫn chạy tiếp; các PNG cũ giữ nguyên.
  - Hình phiên 4 được vẽ bằng `svg_figs.py`, chỉ dùng thư viện chuẩn:
    - `forest_vs_B0_4000.svg`: Δ so với B0@4000 kèm CI.
    - `sm_val_loss.svg`, `sm_monitor_pearson.svg`, `sm_monitor_hot_frac.svg`: mỗi run một ô, B0 màu xám làm tham chiếu.
- **Người dùng cần làm**: để có lại matplotlib, cho phép file này trong SAC, hoặc cài lại matplotlib từ wheel có reputation. Việc này để người dùng quyết.

### 5. Code đổi ở phiên 4
Các thay đổi đều chỉ thêm vào. Bản phiên 3 giữ ở `*_P3.*`.
- `run_p6.ps1`: thêm run `DAY`, hàm `N152-Model`, các stage `I1_N152` / `E7_N152`. Dòng TEST_LOG được đánh số tự động. Job vật thể trên CPU được khởi chạy sau eval.
- `p6_objects_v2.py`: thêm `--model NAME=DIR` và `--out-name`.
- `p6_objects_paired.py`: thêm `--src-name`, `--pairs`, `--out-name`.
- Kiểm hồi quy [M]: với tham số mặc định, `paired.csv` trùng sha256 với bản phiên 3. Dùng một model sao chép từ B0 thì ra Δ = 0, còn B0 − ThermalGen ra đúng số cũ (+0.095 [+0.022, +0.167]).
- `p6_paired.py`:
  - `n152_new()` → `paired\night152_S4.{md,csv}`.
  - `summary_4000()` → `paired\summary_4000.{md,csv}`: mọi run có select@4000, gồm trung bình và Δ so với B0@4000.
  - CSV header lấy hợp các khoá của mọi dòng.
- `pack_p6.py`: thêm `summary_1page_p4` (bảng tổng hợp, E2/DAY/E4, I1/E7 night152 + theo vật thể), thêm các mục `objects_paired_{I1,E7}`, thêm SVG vào zip. `p6_paired` giờ chạy trước phần vẽ hình.
- `p6_registry.py`: thêm cột night152 cho B0 / I1 / E7.
- File mới: `svg_figs.py`.

### 6. Vận hành
- Trạng thái nằm ở `P6\status.json` (cập nhật 5 phút/lần). Các mốc ghi trong `P6\logs\p6_phases.txt`.
- Trình duyệt (chrome, msedge) đang mở: chỉ cảnh báo, không dừng (quy tắc P6).
- Resume ở phiên sau:
  ```
  powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\run_p6.ps1 -Until "<yyyy-MM-ddTHH:mm>" -Stages "<còn lại>" -Session P5
  ```
- Huỷ hàng đợi: `taskkill /PID <queue_pid.txt> /T /F`.
