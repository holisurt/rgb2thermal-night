---
## Phần viết tay (phiên 3, 2026-11-13 02:25 → 10:00)

Nhãn: [M] = đo được, [H] = suy luận. Phần "Tóm tắt 1 trang" ở trên và phần "AUTO" ở dưới do `pack_p6.py` sinh lúc dừng.

### 1. Quyết định áp dụng
D6–D9 của người dùng ghi vào `P6\DECISIONS.md` (bảng "Quyết định sau phiên 2"). Ảnh hưởng tới code:
- **D6**: `p6_paired.py` không còn bảng E7 + khởi tạo tối. `runs\E7\select_aux.csv` vẫn nằm trên đĩa, không báo cáo.
- **D8**: bảng night152 @ 480 px (mean và paired) chỉ còn PSNR/SSIM/LPIPS/DISTS/KID/pearson. val30 (select/monitor) vốn ở 256 px.
- **D9**: phiên này không sinh ảnh night152 nào. Job CPU mới `p6_objects_paired.py` cho Δrecall/ΔFP-rate paired (TEST_LOG #17).
- **D7**: "Tóm tắt 1 trang" dùng cùng tiêu chí với E1 để **gợi ý** giữ/bỏ. Người dùng là người quyết.

### 2. Hàng đợi phiên 3
- **Khởi động** 02:29: `run_p6.ps1 -Until "2026-11-13T10:00" -Stages "I1,E6,E3a,E3b,E2" -Session P3` (process độc lập; PID trong `P6\logs\queue_pid.txt`). GPU dừng nhận việc mới lúc 09:54.
- **ETA lúc 02:35** [H] (s/bước đo ở phiên 1–2: B0 1.34, smoke E6 1.23, E3a 1.33, E3b 1.24, E2 2.00):
  - I1: 30 ảnh × ~30 s + eval → khoảng 02:48.
  - E6: trích cache 517 ảnh (~0.36 s/ảnh + nạp model ~30 s) → khoảng 02:53. Train 4000 bước + monitor + val → khoảng 04:45. Select 4000 → khoảng 05:05.
  - E3a → khoảng 07:15. E3b → khoảng 09:25.
  - E2 (DoRA, ~2 s/bước): chỉ còn chỗ cho khoảng 500 bước trước 09:54. Dừng ở checkpoint, resume ở phiên sau.
- **Chính sách giữ nguyên** (D2/D3): monitor val12 mỗi 1000 bước; select val30 chỉ ở 4000; không eval EMA.

### 3. Thiết kế từng thí nghiệm mới
- **I1** (`P6\inf\I1`): B0 step 6000, `--cache-dir P5\vlm_cache\night` (cache VLM night của val30, 4-bit, prompt night của 2c), `--init-mean` (khởi tạo tối), DDIM100, CFG 3.5/1.5, seed 42, fp32. Đây đúng protocol của `thera_vlm4b_night_darkinit_val30N_s42` (model gốc), chỉ khác là có LoRA B0. Eval chung một lần `diag_eval_v2` với 4 model: I1, B0_s6000 (`runs\B0\gen\select_6000`), VLM night + dk (gốc), NIGHT + dk (gốc).
  - Lưu ý khi đọc [H]: B0 chỉ được train với token palette NIGHT. Ở I1, LoRA gặp điều kiện chưa từng thấy (lệch phân phối điều kiện). Nếu I1 kém B0@6000 thì chưa kết luận được "VLM vô ích". E6 mới là phép thử đúng.
- **E6** (`runs\E6`): `--cond-cache-dir P6\vlm_cache\train_night` (517 ảnh). Val loss dùng cache val30 `P5\vlm_cache\night`. Monitor/select sinh ảnh bằng `--cache-dir P5\vlm_cache\night` + khởi tạo tối.
  - Trích cache: `extract_vlm_cache.py --skip-existing` (mới). Mỗi file cũ được tính lại trong bộ nhớ và so sha256 của tensor fp16. Khớp thì giữ, lệch thì ghi đè. Kết quả ghi trong `_extract_config.json["reuse_check"]`; config smoke gốc giữ ở `_extract_config_prev.json`.
  - Thử trước trên bản sao (3 ảnh, 2 file smoke) [M]: cả 2 file smoke khớp sha256 (max|Δ| = 0). Lần chạy lại resume đúng, không tính lại gì.
  - E6 chỉ train khi cache đủ 517/517 (`complete = true`).
  - Val loss E6 dùng cùng nhiễu/target với B0 nhưng điều kiện khác. So sánh theo dải t chỉ cho biết model khử nhiễu dễ hơn hay khó hơn với điều kiện của chính nó [H].
- **E3a / E3b**: chỉ đổi `--lr` (5e-5 / 2e-4). Cosine schedule và warmup giữ như B0.
- **E2**: `--use-dora`.

### 4. CPU: so sánh paired theo vật thể (D9), xong 02:31 [M]
`P6\cpu\objects_paired\summary.md`. Script chỉ đọc lại `cpu\objects_v2_b0\per_object_v2.csv` (cùng vật thể, 256 px, nóng = z > 0.25 so với vành 15×15), không sinh ảnh. Δ = B0 s6000 − tham chiếu trên **cùng vật thể**. CI dùng cluster bootstrap theo ảnh (2000 lần).
- **person, recall**: B0 cao hơn ThermalGen rõ ở cả night152 (+0.095 [+0.022, +0.167]) và clean (+0.127 [+0.030, +0.222]). So với VLM night + dk thì không khác biệt rõ (+0.02).
- **car, recall**: B0 thấp hơn VLM night + dk rõ (night152 −0.293 [−0.450, −0.140]; clean −0.324 [−0.500, −0.156]). So với ThermalGen: night152 thấp hơn rõ (−0.268), clean có CI chạm 0 (−0.235 [−0.450, +0.000]).
- **FP rate**: không có cặp nào khác biệt rõ. Person chỉ có 8 (clean: 6) vật thể không nóng ở GT, nên FP rate của person gần như không đo được. Chỉ đọc FP rate của car (n = 51 / 32).
- Đọc [H]: lợi thế của B0 về pearson/false_hot trên toàn ảnh không đến từ xe. B0 tô nóng người tốt hơn nhưng bỏ sót xe đang nóng nhiều hơn hẳn VLM night + dk. Đây là điểm cần theo dõi ở E6: E6 có thể lấy lại recall xe nhờ mô tả theo từng ảnh.

### 5. Vận hành
- **Trạng thái**: `P6\status.json` (5 phút). Mốc: `P6\logs\p6_phases.txt`. Cảnh báo: `P6\logs\warnings.txt`. Trình duyệt (msedge) đang mở: chỉ cảnh báo, không dừng (quy tắc P6).
- **Resume phiên sau**: `powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\run_p6.ps1 -Until "<yyyy-MM-ddTHH:mm>" -Stages "<còn lại>" -Session P4`. Stage có `.DONE` sẽ bỏ qua; train resume từ `ckpt\state.pt`; cache E6 resume.
- **Hủy**: `taskkill /PID <queue_pid.txt> /T /F`.
- **Code đổi ở phiên 3** (thay đổi chỉ thêm vào; bản phiên 2 của pack giữ ở `pack_p6_P2.py`):
  - `run_p6.ps1`: thêm stage `I1`, bước `E6-Cache` trước khi train E6.
  - `extract_vlm_cache.py`: thêm `--skip-existing` (kiểm hash, resume, ghi config mỗi 50 ảnh).
  - `p6_paired.py`: thêm I1 và các so sánh phụ của E6 (− I1, − VLM gốc); D6; D8.
  - `plot_runs.py`: thêm `compare_bands_B0_E3a_E3b_E6` (+ .csv).
  - `pack_p6.py`: thêm "Tóm tắt 1 trang", mục I1, bảng dải t, bảng vật thể paired, mục cache E6. Report phiên ≥ 3 bỏ các mục cũ (C1, smoke, §8, R1), xem `SESSION_P2_REPORT.md`.
  - File mới: `p6_objects_paired.py`.
