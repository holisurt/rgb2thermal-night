# P3 REPORT — trainer LoRA + hàng đợi cuối tuần (CP-A lượt 2, bước 2)

Ngày 2026-10-29. Nhãn: [M] = đo được, [H] = suy luận. Trainer đã xong, smoke 3/3 đạt, dry-run toàn chuỗi đạt, **hàng đợi đã hẹn giờ thứ 6 19:00**.

## 1. Thay đổi code
| File | Thay đổi |
|---|---|
| `thera_train_core.py` | `eps_loss(..., noise_offset=0.0)`: noise = ε + offset·N(0,1)[B,C,1,1], và target cũng là noise này. **offset = 0 thì không rút thêm số ngẫu nhiên nào**, nên chuỗi mẫu trùng từng bit với core đã qua gate. Thành phần offset được rút **sau** ε và t, nên S1 và S2 dùng cùng ε và t ở mọi micro-step. Ngoài ra không đổi logic lõi. |
| `train_thera_lora.py` (mới) | Trainer LoRA dựa trên core. Cấu hình: r16/α16 trên to_q/k/v/out.0, LoRA fp32, base fp16, palette NIGHT cố định (token tính 1 lần), AdamW wd 0, lr 1e-4, warmup tuyến tính 100 bước rồi cosine về 0 tại bước 4000, GradScaler, gradient checkpointing, clip 1.0, CFG dropout 5/5/5 (giống overfit của gate), crop 256 + flip ngang. Lưu `step_XXXX.pt/.json` mỗi 500 bước và `state.pt` để resume. Cờ `--stop-at` cho phép chạy theo đoạn. Đo val ε-MSE (nhiễu cố định, val30, 480 px) mỗi 500 bước. |
| `thera_infer_lora.py` | Thêm `--cache-dir` (cache VLM per-image) để chạy được darkinit + 2c. `--reference-cache` không còn bắt buộc (phải có đúng 1 trong 2). Đường cũ không đổi. |
| `latent_mean.py` (mới) | Tính z̄ của tập nhiệt **train** của sensor đích, dùng đúng đường encode của `core_overfit --latent-mean`. Hỗ trợ `--n K` (lấy K ảnh uniform-index) và danh sách FLIR (center-square). |
| `run_weekend.ps1` (mới) | Hàng đợi S1–S7, xem mục 2. |
| `run_p3_smoke.ps1`, `run_p3_prep.ps1` (mới) | Smoke 3 cấu hình, rồi dry-run (chuỗi tự động chạy sau job GPU của bước 1). |
| `pack_weekend.py` (mới) | S7: tạo `WEEKEND_RESULTS.md`, strip night152 và zip. |
| `run_fusion_darkinit152.ps1` (mới) | Fusion F0/F2/F4 với guide tùy chọn. Dùng cho 1d và S5. |

## 2. `run_weekend.ps1`
- **S1 / S2 / S3:** `train_thera_lora.py` 4000 bước (bs 1, accum 4, crop 256, lr 1e-4 cosine, warmup 100, ckpt mỗi 500).
  - S1: train_night, offset 0.
  - S2: train_night, offset 0.1.
  - S3: train_day, offset 0 (đối chứng). Cùng palette NIGHT để chỉ khác dữ liệu [H: lựa chọn của tôi].
  - Chạy theo đoạn: train tới 2000 → sinh val30 bằng darkinit → train tiếp tới 4000 → sinh val30 bằng darkinit, cộng khởi tạo chuẩn ở ckpt cuối → `diag_eval_v2` (`results\val30_lora_<tag>`).
  - **Luật chọn checkpoint (chỉ dùng val30, darkinit):** pearson lớn nhất; nếu |Δpearson| < 0.005 thì chọn hot_frac cao hơn (giống luật "pearson trước, rồi hot_frac" của 2b) → `best.json`.
- **S4 night152:** ckpt tốt nhất của S1, S2, S3 với darkinit (3 run), cộng S1 với khởi tạo chuẩn. Eval cùng ThermalGen, TherA NIGHT (std) và TherA NIGHT darkinit (1a). Paired: mỗi LoRA − base darkinit, S1std − NIGHT, S1dk − S1std, S2 − S1 (hiệu ứng offset), S1 − S3 (dữ liệu đêm so với ngày), mỗi LoRA − ThermalGen.
- **S5:** fusion F0/F2/F4, guide = **best LoRA chọn theo luật val30** (không chọn theo night152), `selected_params.json` giữ nguyên. Có thêm cặp F4 − F4(guide darkinit của 1d).
- **S6:**
  - day30: best LoRA so với TherA gốc, cả hai darkinit với z̄ train_day. Kèm ThermalGen và TherA SUNNY (CP2) để tham chiếu.
  - flir20: z̄ từ `ThermalGen\datasets_raw\FLIR\align\align_train.txt` (4129 ảnh nhiệt `*_PreviewData.jpeg`, center-square như C1; flir20 nằm trong validation nên không bị lẫn). Nếu thiếu file thì cả hai dùng khởi tạo chuẩn và ghi log.
  - Palette NIGHT, vì LoRA được train với palette này.
- **S7:** `pack_weekend.py` → `P5\WEEKEND_RESULTS.md` + `P4\handoff_P5_weekend.zip`.
- **Quy tắc vận hành:**
  - Mỗi lần chạm test (S4–S6), script tự ghi một dòng vào `TEST_LOG.md`.
  - Có trình duyệt thì chỉ ghi `WARN`.
  - Kiểm tra đĩa ≥ 15 GB. LoRA lưu ở `P5\lora` nếu W: còn ≥ 15 GB, nếu không thì ở `F:\RGB2Thermal_P5\lora`.
  - Log GPU 5 giây một mẫu; `weekend_status.json`.
  - Resume được ở bất kỳ điểm nào.
  - `-NotBefore` để hẹn giờ khởi động.

## 3. Smoke (`P5\lora_smoke\*`, 03:49–03:54) [M]
Mỗi cấu hình chạy 50 bước với `--steps 4000 --stop-at 50`, tức đúng 50 bước đầu của run thật (warmup, cùng chuỗi mẫu).

| cấu hình | s/bước (4 ảnh) | dedicated max | torch reserved / alloc | val ε-MSE bước 0 → 50 | gate ≤ 6656 MiB |
|---|---|---|---|---|---|
| S1 night, offset 0 | 1.32 | 4636 MiB* | 3136 / 2675 MiB | 0.15649 → 0.15277 | **PASS** |
| S2 night, offset 0.1 | 1.30 | 3300 MiB | 3136 / 2675 MiB | 0.15649 → 0.15311 | **PASS** |
| S3 day, offset 0 | 1.31 | 3300 MiB | 3136 / 2675 MiB | 0.15649 → 0.15349 | **PASS** |

\* Lần đầu cao hơn là do lúc nạp model, trọng số fp32 nằm trên GPU trước khi cast sang fp16 (giống 2b) [H].
- Val ε-MSE ở bước 0 (0.15649) **trùng** baseline của 2b (palette NIGHT, model gốc). Điều này xác nhận LoRA khởi tạo với B = 0, tức đúng bằng model gốc.
- Sau 50 bước, val ε-MSE giảm 2.4%, nhanh hơn 2b (−3.9% sau 2000 bước). LoRA mạnh hơn palette nhiều.

## 4. Dry-run toàn chuỗi (`run_weekend.ps1 -DryRun`, 03:54–04:30) [M]
- 20 bước (checkpoint và eval ở bước 10 và 20), 3 ảnh mỗi tập, output đặt trong `P5\_dryrun_weekend`.
- **S1–S7 đều chạy hết.** Chỉ có một lỗi, ở S7: `json` của PowerShell có BOM, đã sửa bằng `utf-8-sig` trong `pack_weekend.py` và chạy lại S7 thì đạt.
- **Resume theo đoạn đúng:** sau khi resume ở bước 10, loss bước 20 (0.2099) trùng loss bước 20 của smoke (chạy liền 50 bước), và lr tiếp tục đúng lịch (1.1e-5 ở bước 11).
- **LoRA thật sự được nạp lúc inference:** so với model gốc + darkinit trên cùng ảnh, mean |diff| là 0.2–0.35 ở bước 10 và 0.76–1.26 ở bước 20 (max 39–65 mức xám), tăng theo số bước và khác nhau giữa S1/S2/S3. Metric thì gần như trùng model gốc, đúng như kỳ vọng sau 20 bước ở lr warmup.
- Đã kiểm tra: luật chọn checkpoint, chọn overall best, S5 gọi fusion với `-OutRoot`/`-NamesDir`, S6 với z̄ day/FLIR, flir20 512 px (torch peak 5494 MiB, 36 s/ảnh), và **dry-run không ghi TEST_LOG** (chỉ ghi `(dry-run) test touch not logged`).
- **Output dry-run đã xóa** (203 MB). Giữ lại `logs\weekend_dryrun_phases.txt` và `logs\weekend_dryrun_WEEKEND_RESULTS.md`. Ba ảnh mỗi tập test bị chạm được ghi ở TEST_LOG #11.
- **z̄ cho S6** (đã tính trong job bước 1, `P5\darkinit\*.json`):
  - train_day [−0.583, −1.535, 0.607, 0.702] (536 ảnh)
  - FLIR train [0.040, 0.146, 0.076, −0.337] (4129 ảnh, center-square). FLIR sáng hơn MSRS nhiều, nên S6 dùng đúng z̄ FLIR chứ không phải khởi tạo chuẩn.

## 5. Trạng thái hàng đợi và ETA
- **Đã khởi động có hẹn giờ:** `run_weekend.ps1 -NotBefore 2026-10-30T19:00` (tối thứ 6), PID **956**, khởi động lúc 2026-10-29 04:31.
  - Hiện chỉ ngủ, không giữ GPU. Log: `P5\logs\weekend_phases.txt` (đang ghi "waiting until 10/30/2026 19:00").
  - Muốn hủy: `Stop-Process -Id 956`. Muốn chạy sớm hơn: hủy rồi chạy lại không có `-NotBefore`, hoặc với giờ khác (dạng `2026-10-30T19:00`, **không có dấu cách**).
  - Process nền sẽ mất nếu máy khởi động lại trước giờ hẹn. Khi đó chạy lại cùng lệnh; script resume được.
- **LoRA root:** `P5\lora` (W: còn 22.6 GB ≥ 15; F: còn 130.6 GB).
- **ETA từng stage** [H, ước tính từ số đo: train 1.31 s/bước, TherA 29.3 s/ảnh ở 480 px và khoảng 36 s/ảnh ở 512 px, nạp model khoảng 45 s, fusion 27 phút như 1d]:

| stage | nội dung | thời lượng | xong lúc (nếu bắt đầu thứ 6 19:00) |
|---|---|---|---|
| S1 | train 4000 bước (khoảng 91 phút gồm val ε-MSE) + val30 ×3 (2 lần darkinit + 1 lần chuẩn, mỗi lần khoảng 15.5 phút) + eval | khoảng 2 giờ 20 phút | thứ 6 21:20 |
| S2 | như S1 | khoảng 2 giờ 20 phút | thứ 6 23:40 |
| S3 | như S1 | khoảng 2 giờ 20 phút | thứ 7 02:00 |
| S4 | night152 ×4 (khoảng 75 phút mỗi lần) + eval | khoảng 5 giờ 02 phút | thứ 7 07:02 |
| S5 | fusion F0/F2/F4 trên CPU + eval 480/256 | khoảng 27 phút | thứ 7 07:29 |
| S6 | day30 ×2 (khoảng 15.5 phút mỗi lần) + flir20 ×2 (khoảng 13 phút mỗi lần) + eval | khoảng 58 phút | thứ 7 08:27 |
| S7 | WEEKEND_RESULTS.md + zip | < 1 phút | **thứ 7 khoảng 08:30** |

- **S8** (quyết định P2b §5, thêm ngày 29/10): `run_s8.ps1` chạy riêng, PID 29216, chờ dòng "end   S7 package" rồi tự chạy. Ước tính xong khoảng 08:50 (chỉ val30) hoặc khoảng 10:15 thứ 7 (nếu đạt luật và chạy night152). Xem `P2c_REPORT.md` mục 6.
- **Tổng khoảng 13.5 giờ.** Peak VRAM dự kiến: train khoảng 3.1 GB reserved, inference khoảng 6.2 GB dedicated (đã đo), đều ≤ 6.5 GB.