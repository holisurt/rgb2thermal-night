# CP1 Setup Report — Phase 4 (TherA / PID / ThermalGen anchor)

Ngày: 2026-10-26 · Máy: RTX 5060 Ti 8 GB (8151 MiB), Windows 11, PowerShell 5.1

**Lệnh chạy CP1:**
```
powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\checkpoint1.ps1
```
(Chạy lại đúng lệnh này là resume. Muốn chỉ kiểm tra, thêm `-PreflightOnly`.)

## 1. Kiểm tra TherA
| Mục | Kết quả |
|---|---|
| `W:\RGB2Thermal\P4\TherA\weights\model.pt` | có (4152 MB) |
| `W:\RGB2Thermal\P4\TherA\weights\palettes\NIGHT.pt` | có (4.7 MB); có cả `SUNNY.pt` (Block A cần cho ảnh day) |
| `infer_custom.py` chứa `PATCH_RGB2THERMAL` | có (dòng 20), `.orig` backup còn |

## 2. Dataset
- **MSRS test** (chỉ đọc): `W:\RGB2Thermal\ThermalGen\datasets_raw\MSRS\test\vi` và `...\test\ir`: mỗi thư mục 361 PNG 640×480.
- **C1 MSRS**: `W:\RGB2Thermal\P4\C1\msrs`. Đã chạy prep_c1.py, kết quả: `done: n=361 night=182 day=179 missing=0`.
  Gồm rgb_all 361, ir_all 361, rgb_night **182**, rgb_day 179, rgb_night30 30. Crop vuông giữa ảnh: 480×480.
- **LLVIP: không có → bỏ qua.** Đã tìm trong W:, F:, G:, P: và `C:\Users\hhadu`. Chỉ thấy `W:\RGB2Thermal\ThermalGen\datasets_preprocess\LLVIP\README.md`, không có ảnh.
  Lưu ý: `prep_c1.py` trong kit **không có** `--dataset llvip`, `--uniform-k` hay `--resize` (chỉ có msrs/flir/other). Khi có LLVIP thì phải thêm các option này trước.

## 3. ThermalGen anchor (Phase 1.3)
- Phase 1.3 chạy bằng `W:\RGB2Thermal\ThermalGen\eval_sampling_steps.py --mode sweep --model xjh19972/ThermalGen-L-2 --solver euler --counts 20 ... --cfg 2.0 --seed 42 --warmup 2`
  (nguồn: `run_phase_1_3_stage_b.ps1` và `MOC_1_3_FINAL_REPORT.md`). Script này chỉ đọc manifest dataset, không nhận được một folder ảnh bất kỳ.
- Vì vậy tôi viết **wrapper** `W:\RGB2Thermal\P4\thera_pid_kit\tg_infer_dir.py`. Wrapper chỉ *import* các hàm của Phase 1.3
  (`get_transforms`, `resolve_sampling_request`, `configure_cfg`, `set_reproducible_seed`, `save_prediction`, `ThermalGenSIT`).
  Không sửa file nào của ThermalGen, đặt `sys.dont_write_bytecode` để không ghi `__pycache__` vào cây ThermalGen.
  Protocol: L/2, Euler 20 interval (num_steps=21, có assert NFE thật = 20), resize 256 bilinear+antialias, seed = seed + index theo thứ tự tên file đã sort (cùng quy tắc với Phase 1.3), output PNG L 256×256 đặt tên `<stem>.png`.
- **Style / domain ID** (theo `ThermalGen\configs\datasets\*.yml`): **MSRS=10**, **LLVIP=5**, FLIR=21, Boson_night=0. CFG: MSRS=2.0, FLIR=4.0. Phase 1.x không có CFG riêng cho LLVIP.
- Python env: `W:\RGB2Thermal\ThermalGen\.venv\Scripts\python.exe` (Py 3.10.21, torch 2.11.0+cu128). Weights lấy từ HF cache, revision `a57367b4…` (trùng Phase 3). Không cài thêm gì.
- **`$TG_CMD` đã xác minh:**
  ```
  W:\RGB2Thermal\ThermalGen\.venv\Scripts\python.exe W:\RGB2Thermal\P4\thera_pid_kit\tg_infer_dir.py --input "{IN}" --output "{OUT}" --model xjh19972/ThermalGen-L-2 --solver euler --nfe 20 --cfg {CFG} --style {STYLE} --seed {SEED} --skip-existing
  ```
- Đã test trên 2 ảnh rgb_night30 (`00004N`, `00028N`) trong `P4\_tmp_tg_test`, rồi xóa thư mục này. Kết quả: stem output trùng input, ảnh L 256×256, NFE=20,
  **1.15 s/ảnh, peak 3313 MiB** (Phase 1.3: 1.18 s, 3312.87 MiB). Xem bằng mắt thấy hợp lý: người nóng ở đúng vị trí so với GT.
- Với rgb_all, sample seed trùng Phase 1.3 MSRS (cùng thứ tự tên đã sort). Khác Phase 1.3 duy nhất ở input: đã center-crop C1 trước khi resize 256.

## 4. Google Drive
- **Máy không có Google Drive for desktop**: không có process GoogleDriveFS, không có registry DriveFS. `G:` là ổ "New Volume" chứa game, không phải Drive.
- Đã tạo **`W:\RGB2Thermal\P4\upload_to_drive.zip`** (212 MB, 1123 file, chứa `C1/` và `thera_pid_kit/` ở gốc, đường dẫn dùng `/`). **Bạn phải upload tay.**
- `$PIDRUNS` = `W:\RGB2Thermal\P4\pid_runs`: thư mục local để tải `MyDrive/RGB2Thermal_P4/runs/pid_*` từ Drive về. Hàm `Ev` sẽ tự skip nếu thư mục chưa có.

## 5. Smoke TherA (5 ảnh night, NIGHT palette, 480×480 native)
- `run_local.ps1 -Block smoke`: 5/5 thành công, không OOM, không cần `--target-size`.
  Hyperparameter giữ nguyên: DDIM 100, cfg-text 3.5, cfg-image 1.5, seed 42 + `--per-image-seed`.
- `_timing.csv`: 30.37 / 29.97 / 30.55 / 30.17 / 30.63 s → **trung bình 30.34 s/ảnh**, **peak VRAM 5372 MiB** (allocated; GPU free trước khi chạy ≈ 6650 MiB).
- **ETA night:** 30.34 × 182 ≈ **5522 s ≈ 1 h 32 m**.
  Block A còn chạy thêm 179 ảnh day với SUNNY (≈ 1 h 31 m), nên **tổng Block A ≈ 3 h 05 m** (đã tính load model 2 lần).
- Xem bằng mắt `00681N`: ảnh thermal hợp lý (người sáng, nền/nhà có cấu trúc), không bị đen hay trắng toàn bộ.
  Output là PNG **3 kênh** (các kênh lệch nhau ≤ 33 mức). Evaluator đều `convert("L")` nên không ảnh hưởng.
- Còn giữ lại: `P4\smoke_in`, `P4\runs\_smoke_thera` (bằng chứng timing; không block eval nào đọc tới) và `P4\logs\thera.log`.

## 6. Evaluator (trên 5 ảnh smoke, GT = `C1\msrs\ir_all`)
- `eval_common.py`: chạy OK. PSNR 10.29, SSIM 0.222, LPIPS 0.598. FID/KID **không lỗi** ở N=5 nhưng vô nghĩa → **không sửa code**.
- `struct_eval.py` (nhánh torch, không dùng `--no-torch`): chạy OK. MS-SSIM 0.349, GMSD 0.283, DISTS 0.364, mEF1 0.262, kept/leak/hall/lost = 0.70/0.13/0.18/0.43.
  Lần đầu chạy tự tải `dists_weights.pt` và `vgg16-397923af.pth` vào `C:\Users\hhadu\.cache\torch\hub\checkpoints`.
- Kết quả thử ghi vào scratchpad và đã xóa. `P4\results` vẫn trống.

## 7. Deviation & diff code
Không đổi hyperparameter nào, không dùng `$THERA_EXTRA`.

`W:\RGB2Thermal\P4\thera_pid_kit\run_local.ps1`:
```diff
-$PIDRUNS = "G:\My Drive\RGB2Thermal_P4\runs"
+$PIDRUNS = "$ROOT\pid_runs"        # không có Drive for desktop
-$TG_CMD = "python W:\RGB2Thermal\ThermalGen\<your_infer_script>.py --input {IN} --output {OUT} --model L2 --solver euler --nfe 20 --cfg {CFG} --style {STYLE} --seed {SEED}"
+$TG_CMD = "W:\RGB2Thermal\ThermalGen\.venv\Scripts\python.exe W:\RGB2Thermal\P4\thera_pid_kit\tg_infer_dir.py --input `"{IN}`" --output `"{OUT}`" --model xjh19972/ThermalGen-L-2 --solver euler --nfe 20 --cfg {CFG} --style {STYLE} --seed {SEED} --skip-existing"
-      --reference-cache "weights\reference_caches\$cache.pt"
+      --reference-cache "weights\palettes\$cache.pt"      # BUG FIX: HF repo để cache trong palettes\, reference_caches\ không tồn tại
```
File mới: `thera_pid_kit\tg_infer_dir.py` (wrapper ThermalGen), `P4\checkpoint1.ps1`, `P4\upload_to_drive.zip`, `P4\CP1_SETUP_REPORT.md`.

`checkpoint1.ps1` làm các việc sau:
1. Preflight: kiểm tra model.pt, NIGHT/SUNNY.pt, patch, số ảnh night/day, GPU free ≥ 6000 MiB, util ≤ 30%, và chưa có tiến trình TherA/ThermalGen nào khác đang chạy.
2. Đặt `powercfg` standby/hibernate AC = 0.
3. Chạy `run_local.ps1 -Block A`, ghi transcript vào `P4\logs\checkpoint1_<timestamp>.log`.
4. Tổng kết: số output/input cho night/day, s/ảnh trung bình, VRAM đỉnh.

Hai log `checkpoint1_20261026_1605*.log` là của 2 lần tôi test `-PreflightOnly`.

## 8. Lưu ý cần bạn quyết
- **Block A chạy cả 179 ảnh day (SUNNY)**, đúng như kit thiết kế. Nếu CP1 chỉ cần ảnh đêm, có thể dừng (Ctrl+C) sau khi night xong (~1 h 32 m) mà không mất gì, vì skip-existing.
- Block B/C/D cần `C1\flir`, hiện **chưa được chuẩn bị**: không thuộc CP1, và cần file `flir361.txt` từ Phase 1.2/1.3.

## 9. Phần bạn còn phải làm tay trên Colab (PID)
1. Upload `W:\RGB2Thermal\P4\upload_to_drive.zip` lên `MyDrive/`.
2. Trên Colab T4, mount Drive rồi giải nén:
   `!mkdir -p /content/drive/MyDrive/RGB2Thermal_P4 && unzip -q -o /content/drive/MyDrive/upload_to_drive.zip -d /content/drive/MyDrive/RGB2Thermal_P4`
   Kiểm tra có `RGB2Thermal_P4/C1/msrs/rgb_night` (182 ảnh) và `RGB2Thermal_P4/thera_pid_kit/`.
3. Mở `thera_pid_kit/PID_C1_colab_T4.ipynb` và chạy cell 1→5 (setup + smoke). Xem `_timing.csv` để ước tính ETA, rồi chạy cell 6 (MSRS-C1). Nếu bị ngắt kết nối thì Run all lại để resume.
   Notebook và `patch_pid.py` **chưa được kiểm thử trên GPU thật** (README của kit có ghi chú điều này).
4. Khi xong, tải `MyDrive/RGB2Thermal_P4/runs/pid_flirCM_msrs_s42` về `W:\RGB2Thermal\P4\pid_runs\pid_flirCM_msrs_s42` để `run_local.ps1 -Block B/eval` chấm điểm.
