# P6 — SESSION P2 REPORT (2026-11-12 11:17 → 17:00)

Nhãn: [M] = đo được, [H] = suy luận. Phần "AUTO" ở cuối được `pack_p6.py` sinh tự động lúc dừng (bảng paired D4/D5, monitor/select, C1/C2, hình).

## 0. Quyết định áp dụng
D1–D5 của người dùng ghi trong `P6\DECISIONS.md`. Tóm tắt: B0 = S1 8000 bước, ckpt chọn = step 6000; ablation N = 4000, select chỉ ở 4000, không eval EMA; so sánh Ei@4000 − B0@4000 paired per-image, kèm Ei − model gốc; mọi bảng night152 báo thêm night152-clean (n = 98).

## 1. Phát hiện / sự cố đầu phiên
1. **Hàng đợi phiên 1 kết thúc đúng hạn lúc 08:11** [M]. B0 DONE (best = step 6000, val30 pearson 0.4809). E1 dừng ở bước 2000 vì không còn chỗ cho đoạn 500 bước. GPU rảnh 08:11 → 11:22 (giữa hai phiên).
2. **E7 + "khởi tạo tối" theo nghĩa đen là phép đồng nhất** [M]. Scheduler của E7 (`rescale_betas_zero_snr`, `trailing`) có ᾱ = 0 đúng tuyệt đối tại t = 999, nên `sqrt(ᾱ)·z̄ + sqrt(1−ᾱ)·ε = ε`: trùng hệt khởi tạo chuẩn. Đã dùng biến thể có nghĩa: x_T giống hệt protocol B0 (ᾱ0 của schedule gốc tại t = 991, DDIM100: 0.00513), sau đó chạy sampler E7 (`thera_infer_lora.py --e7-dark-init`, đã thử trên 1 ảnh). Kết quả nằm trong `runs\E7\select_aux.csv`, không dùng cho luật chọn.
3. **Lỗi trong `run_p6.ps1` của phiên 1** [M]: `status.json` phình lên 4.5 MB vì cảnh báo bị serialize thành object PowerShell. Đã sửa (ép sang chuỗi). Bản phiên 1 giữ ở `run_p6_P1.ps1`.
4. **`SESSION_P1_REPORT.md` bị lỗi mã hóa ở §0–§2** (UTF-8 bị mã hóa hai lần trong file static của phiên 1) [M]. Không sửa file cũ. Bản đọc được: `P6\SESSION_P1_REPORT_v2.md`, khôi phục tự động 68 dòng, nội dung không đổi.

## 2. C1: hash weight so với HuggingFace — **ĐẠT, 0 file lệch** [M]
- `p6_c1_hashes.py`: dùng `HfApi.model_info(files_metadata=True)` tại đúng commit đã tải (lấy từ `.cache/huggingface/download/*.metadata` hoặc snapshot của hub cache).
- So sánh: file LFS theo sha256 với `lfs.sha256`; file nhỏ theo git blob sha1 với `blob_id`.
- 4 repo, 46 file có mặt (21 LFS), **0 lệch**:
  - `donkeymouse/TherA` @ f06978ac: model.pt, unet_ema.pt, merged_models (unet, adapter), palettes ×4, VAE ×4, TherA_VLM (adapter, non_lora_trainables), scheduler.pt.
  - `xjh19972/ThermalGen-L-2` @ a57367b4: model.safetensors.
  - `liuhaotian/llava-v1.5-7b` @ 4481d270 (F:\RGB2Thermal_P5\weights): 2 shard + mm_projector + tokenizer.
  - `openai/clip-vit-large-patch14-336` @ ce19dc91 (hub cache): pytorch_model.bin.
- Không tải lại gì. Chi tiết: `P6\c1_hashes\summary.md`, `hashes.csv`.
- Ý nghĩa: lỗi lật bit của phiên 1 (cufft DLL) không lan sang weight nào. Nguy cơ RAM/ổ đĩa vẫn còn, nên vẫn khuyến nghị chkdsk và kiểm tra RAM.

## 3. C2: metric theo vật thể v2 (TP/FP/FN/TN trạng thái nóng), 4 model cũ [M] (TEST_LOG #15)
`P6\cpu\objects_v2\summary.md`. Trích F1 [95% CI, bootstrap theo ảnh]:

| lớp | ThermalGen | TherA NIGHT | NIGHT + dk | VLM night + dk |
|---|---|---|---|---|
| person, night152 | 0.668 [0.613, 0.717] | 0.441 | 0.555 | **0.731** [0.685, 0.778] |
| person, clean | 0.659 | 0.417 | 0.520 | **0.745** |
| car, night152 | 0.667 | 0.500 | 0.582 | **0.701** |
| car, clean | 0.656 | 0.577 | 0.635 | **0.738** |

Đọc kết quả [H]:
- **person:** 295/303 vật thể nóng ở GT, nên precision gần như bằng tỉ lệ nền (~0.98) và không mang thông tin. Recall và F1 mới phân biệt được model.
- **bike:** chỉ 5 vật thể nóng ở GT, nên precision/recall/F1 không ổn định (CI rộng [0, 0.8]); không kết luận.
- B0 sẽ được thêm sau B0_N152: hàng đợi tự chạy `p6_objects_v2.py --with-b0` (1 luồng, IDLE) → `cpu\objects_v2_b0`.

## 4. night152-clean, sơ bộ từ eval CPU phiên 1 (chưa có B0) [M]
Pearson ở 256 px, night152 (n = 152) → night152-clean (n = 98):

| model | night152 | clean |
|---|---|---|
| ThermalGen | 0.568 | 0.546 |
| TherA NIGHT + dk | 0.325 | 0.322 |
| VLM night + dk | 0.450 | 0.466 |

- ThermalGen giảm ở tập clean. Điều này khớp với giả thuyết rò rỉ khung hình kề: ThermalGen đã thấy MSRS-train. Chưa có CI cho phép so sánh không ghép cặp này [H].
- Bảng đầy đủ và paired B0 − mỗi model ở phần AUTO (D5).

## 5. Hàng đợi phiên 2
- **Khởi động:** 11:22, `run_p6.ps1 -Until "2026-11-12T17:00" -Stages "E1,E7,B0_N152,E2" -Session P2`. Process độc lập, PID trong `P6\logs\queue_pid.txt`.
- **ETA ước tính lúc 11:30** [H]:
  - E1: 2000 → 4000, monitor 3000/4000, select 4000. Xong khoảng 12:30.
  - E7: 4000 bước × ~1.50 s, cộng val/monitor. Train xong khoảng 14:40; select 4000 (chuẩn) cùng aux khởi tạo tối khoảng 15:15.
  - B0_N152: 152 ảnh × ~31 s ≈ 80 phút, sau đó 4 lần eval GPU (256/480 × full/clean). Khoảng 16:45. Nếu E7 chậm hơn ước tính thì gen dừng ở ảnh hiện tại và phiên sau resume bằng `--skip-existing`.
  - E2 (DoRA): gần như chắc chắn **không còn chỗ** trước 16:54 (cần ≥ 1 đoạn 500 bước ~12 phút). Sẽ chạy ở phiên 3.
  - Đóng gói 16:54–17:00.
- **Chính sách:** monitor val12 mỗi 1000 bước; select val30 chỉ ở 4000; không eval EMA (D2, D3). Phiên 1 có sẵn select 2000 của E1 thì vẫn giữ.

## 6. Vận hành
- **Trạng thái:** `P4\P6\status.json` (5 phút). Mốc: `P6\logs\p6_phases.txt`. Cảnh báo: `P6\logs\warnings.txt`.
- **Resume:** `powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\run_p6.ps1 -Until "<yyyy-MM-ddTHH:mm>" -Stages "E7,B0_N152,E2" -Session P3`. Stage đã `.DONE` sẽ được bỏ qua; train resume từ `ckpt\state.pt`.
- **Hủy:** `taskkill /PID <queue_pid.txt> /T /F`.
- **Code mới / đổi ở phiên 2** (bản phiên 1 giữ dạng `*_P1.*`):
  - `run_p6.ps1`: thêm stage B0_N152, chính sách D2/D3, select aux cho E7, `-Session`, `-WaitPid`, sửa status.
  - `thera_infer_lora.py`: thêm `--e7-dark-init`.
  - `p6_post.py`: tag darkinit ghi vào `select_aux.csv`.
  - `pack_p6.py`: thêm paired D4/D5, C1, C2, de-dup zip.
  - `plot_runs.py`: thêm hình `compare_bands_B0_E1_E7`.
  - File mới: `p6_paired.py`, `p6_c1_hashes.py`, `p6_objects_v2.py`.
