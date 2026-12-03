# CP3 — Batch chẩn đoán qua đêm (day30 · flir20 · night30_enh)

Ngày 2026-10-27, 00:42–01:29 · RTX 5060 Ti 8 GB (8151 MiB), driver 610.88.
Giữ protocol C1 và hyperparameter như CP2:
- ThermalGen: L/2, Euler20, CFG 2, style MSRS, seed 42+index.
- TherA: DDIM 100, cfg-text 3.5, cfg-image 1.5, seed 42 + per-image-seed.
- PID: FLIR c=M, DDIM 200, eta 0, seed 42.

Run cũ chỉ được đọc, không bị sửa. Cả 6 run mới đều exit 0, không model nào lỗi và không model nào bị bỏ qua.

## 0. Trình duyệt (đọc trước khi đọc timing)

**Lúc 00:41:42, trước khi chạy:** có 25 process trình duyệt.
- `CloseMainWindow` đóng được 7 process.
- 18 process còn lại vẫn chạy nền sau khi cửa sổ đóng, nên tôi **buộc tắt** bằng `Stop-Process -Force`.
- Lúc 00:42:06 còn 0 process. VRAM đang dùng giảm từ 2023 xuống 1764 MiB.

**Tên 18 process bị buộc tắt:** tôi không ghi từng PID hay tên vào log, đây là thiếu sót của tôi. Dù vậy, có hai điều chắc chắn:
- Lệnh chỉ nhắm vào kết quả của `Get-Process chrome, msedge, firefox, brave, opera`. Vì vậy **không có process nào ngoài trình duyệt bị tắt** (không tính `msedgewebview2`, ứng dụng khác hay python).
- Danh sách theo tên ngay trước đó chỉ có `chrome` (chromex26). Vì vậy 18 process đó gần như chắc chắn đều là **`chrome.exe`** (renderer, gpu-process, utility, crashpad của Chrome).

**Chrome được mở lại lúc 00:46:49**, từ `explorer.exe` (mở bằng tay). Từ 00:48 đến hết batch có 19–22 process chrome. Tôi không tắt lần nữa.

| Model / run | Điều kiện trình duyệt |
|---|---|
| ThermalGen day30 (00:42–00:43) | Không có trình duyệt |
| PID day30 (00:43–00:48) | Không có trình duyệt khoảng 3 phút đầu, sau đó có Chrome |
| PID flir20 | Có Chrome (19–22 process) |
| PID night30_enh | Có Chrome (19–22 process) |
| **TherA day30** | **Có Chrome (19 process)** |
| **TherA night30_enh** | **Có Chrome (19 process)** |

Mọi mốc thời gian được ghi trong `results\diag_timing\phases.txt`.

## 1. Dữ liệu

**`C1\msrs\rgb_day30`:** 30/179 ảnh lấy theo uniform-index từ `rgb_day` (00055D..01603D), cùng công thức với night30.
- Manifest phụ: `C1\msrs\manifest_day30.json`.
- `manifest_c1.json` không bị sửa.

**`C1\flir20`:** FLIR ADAS aligned (`ThermalGen\datasets_raw\FLIR\align`).
- Danh sách 361 ảnh lấy từ `ThermalGen\results_sampling_steps\sample_manifests\flir_361.txt`. File này dùng uniform-index trên **tập validation 1013 ảnh**, nên không thuộc tập train 4129 ảnh.
- Lấy 20 ảnh theo uniform-index trên thứ tự của danh sách: `C1\flir20_names.txt`, nguồn ở `C1\flir20_source.tsv`.
- **Deviation:** FLIR đặt tên `*_RGB.jpg` / `*_PreviewData.jpeg`, mà `prep_c1.py` ghép RGB với IR theo stem trùng nhau. Vì vậy tôi copy 40 file vào thư mục tạm `P4\_tmp_flir20_src` và đổi tên về stem chung `FLIR_xxxxx`. Sau đó chạy `prep_c1.py --dataset flir --names-file C1\flir20_names.txt --out C1\flir20` (không sửa `prep_c1.py`) rồi xóa thư mục tạm. SHA trong manifest là của bản copy, giống từng byte với file gốc.
- Ảnh gốc 640×512, crop thành 512×512. `prep_c1` tự tạo thêm `rgb_night30` (20 ảnh) và các thư mục `rgb_day`/`rgb_night` rỗng, vì FLIR không có nhãn D/N. Các thư mục này không được dùng.

**`C1\msrs\rgb_night30_enh`:** tạo bằng `thera_pid_kit\enhance_input.py`.
- Các bước: CLAHE (clip 2.0, tile 8×8) trên kênh L của LAB (OpenCV 8-bit), sau đó auto-gamma **trên kênh L**. Gamma được tìm bằng bisection trên LUT uint8, sao cho mean(L)/255 = 0.40.
- Trung bình 30 ảnh: L = 0.124 → 0.186 (sau CLAHE) → **0.400**, gamma trung bình 0.494. Gray (kiểu PIL L) = 0.120 → 0.371.
- Log từng ảnh: `results\diag_night30_enh\enhance_input_log.csv`.

## 2. Tốc độ

| Run | s/ảnh mean | Ghi chú |
|---|---|---|
| ThermalGen day30 | 1.15 | Peak 3313 MiB |
| PID day30 / flir20 / night30_enh | 7.78 / 8.01 / 8.00 | Peak 4132 MiB |
| **TherA SUNNY day30** | **31.33** | Ảnh 1–2: 40.9 / 39.9; **ảnh 3–30: 30.68** (30.53–30.82) |
| **TherA NIGHT night30_enh** | **30.71** | Cả 30 ảnh trong khoảng 30.66–31.16 |
| *So sánh: smoke CP1* | *30.34* | |
| *So sánh: full CP2 (182 ảnh, có Chrome)* | *39.70* | Ảnh 1–2 ~30, ảnh 3+ 39.81 |

**VRAM, từ log nvidia-smi và perf counter mỗi 2 s (`results\diag_timing\gpu_20261027_004213.csv`), chỉ tính mẫu có util ≥ 90%:**

| | Tổng VRAM (max / avg) | python dedicated max | **python shared** | Công suất avg |
|---|---|---|---|---|
| TherA day30 | 7573 / 7497 MiB | 6240 MiB | **142 MiB chỉ trong ảnh 1–2 (chậm)**, sau đó 78 | 137 W |
| TherA night30_enh | 7519 / 7456 MiB | 6240 MiB | **78 MiB suốt run** | 139 W |
| CP2 E-check (Chrome 29 process) | 7727 / 7532 MiB | 6176 MiB | 142 MiB từ ảnh 3 (chậm) | 120 W |

`torch.max_memory_allocated` bằng nhau ở mọi run TherA (5368–5372 MiB). Clock 2752–2790 MHz, không có clock-event reason nào active.

**Kiểm chứng giả thuyết VRAM tràn sang RAM hệ thống:**
- **Ủng hộ giả thuyết (vẫn là tương quan).** Trạng thái chậm (~39–41 s) luôn đi cùng python shared = 142 MiB và công suất tụt (~110 W). Trạng thái nhanh (~30.6 s) luôn đi cùng shared = 78 MiB và ~139 W. Lần này thấy được cả chiều ngược lại: trong run SUNNY, shared tụt từ 142 về 78 lúc khoảng 00:57:15, **đúng lúc** tốc độ trở về 30.5 s từ ảnh 3.
- **Mới so với CP2:** *tổng* VRAM không quyết định. Lúc nhanh, tổng VRAM còn cao hơn lúc chậm (trung bình 7497 MiB lúc nhanh, so với 7232–7412 MiB trong 2 ảnh chậm). Việc mở Chrome cũng không đủ để gây chậm: cả hai run TherA chạy khi Chrome có 19 process mà vẫn ~30.7 s/ảnh.
- Kết luận: chậm có liên quan đến việc WDDM đặt một phần buffer (~64 MiB) của process vào shared/system memory, chứ không liên quan đến lượng VRAM torch cấp phát. Điều này chưa được chứng minh nhân quả.
- Cách thử nếu cần: NVIDIA Control Panel → "CUDA - Sysmem Fallback Policy = Prefer No Sysmem Fallback" (chưa thử).

## 3. Kết quả chính (256 px, `diag_eval.py`)

**Kiểm chứng evaluator.** Trên 30 ảnh night30, PSNR/SSIM/LPIPS từ diag_eval **khớp đúng** với `results\common\*_per_image.csv` của CP2:
- TherA: 11.070 / 0.2453 / 0.5613
- PID: 6.752 / 0.1236 / 0.7564
- ThermalGen: 25.351 / 0.7214 / 0.2444

**Định nghĩa các baseline:**
- `BL_RGBgray`: dùng ảnh gray của RGB đầu vào làm output.
- `BL_RGBgray_inv`: đảo ngược ảnh gray đó.
- `BL_GTmean`: ảnh hằng bằng mean GT của cả tập. Baseline này dùng GT nên là oracle floor.

`*_hist` là chẩn đoán ORACLE (output được histogram-match với GT). `mean_gap` = mean(pred) − mean(GT), thang 0..255. FID không báo vì n ≤ 30. KID được báo nhưng n nhỏ, và có thể âm vì là estimator unbiased.

### 3a. Ngày vs đêm (MSRS)

| Model | Tập | PSNR | SSIM | LPIPS | DISTS | mEF1 | lost | PCC | mean_gap | SSIM_hist | DISTS_hist |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ThermalGen | day30 | **26.29** | **0.761** | **0.205** | **0.168** | **0.590** | **0.312** | **0.737** | −1.4 | 0.771 | 0.162 |
| ThermalGen | night30 | 25.35 | 0.721 | 0.244 | 0.201 | 0.437 | 0.393 | 0.558 | −3.5 | 0.736 | 0.186 |
| TherA SUNNY | day30 | 8.79 | 0.248 | 0.566 | 0.369 | 0.331 | 0.434 | 0.118 | **+77.8** | 0.578 | 0.274 |
| TherA NIGHT | night30 | 11.07 | 0.245 | 0.561 | 0.357 | 0.276 | 0.440 | 0.082 | +55.4 | 0.623 | 0.275 |
| PID | day30 | 6.85 | 0.146 | 0.659 | 0.383 | 0.250 | 0.666 | 0.260 | **+109.3** | 0.581 | 0.272 |
| PID | night30 | 6.75 | 0.124 | 0.756 | 0.427 | 0.197 | 0.865 | 0.108 | +113.3 | 0.579 | 0.295 |
| BL_RGBgray | day30 | 8.96 | 0.189 | 0.595 | 0.369 | 0.280 | 0.381 | −0.04 | +74.1 | 0.528 | 0.278 |
| BL_RGBgray | night30 | 16.84 | 0.459 | 0.458 | 0.293 | 0.247 | 0.464 | 0.08 | +10.7 | 0.594 | 0.275 |
| BL_GTmean | day30 | 22.07 | 0.648 | 0.663 | 0.643 | 0.015 | 1.000 | – | 0 | – | – |
| BL_GTmean | night30 | 24.05 | 0.674 | 0.625 | 0.633 | 0.000 | 1.000 | – | 0 | – | – |

- **Lỗi của TherA và PID trên MSRS không đặc thù cho ban đêm.** Ở day30, TherA dùng palette SUNNY đúng loại, nhưng raw SSIM vẫn bằng night (0.248 so với 0.245) và PSNR còn thấp hơn. PID ngày và đêm đều kém như nhau.
- **Nguyên nhân chính là tông của GT MSRS:** IR của MSRS rất tối, mean GT chỉ 26/255 (ngày) và 20/255 (đêm). TherA và PID sinh ra thermal sáng, contrast cao kiểu FLIR (trời đen, mặt đường sáng), nên lệch +55 đến +113 mức xám. ThermalGen (đã được train trên MSRS) lệch chỉ khoảng −1 đến −3.
- **Hệ quả về cách đọc metric:**
  - Ảnh hằng `BL_GTmean` đạt PSNR 22–24 và SSIM 0.65–0.67, gần bằng ThermalGen. Vì vậy trên MSRS, **PSNR và SSIM bị tông chi phối**, và để so sánh cấu trúc nên đọc LPIPS, DISTS, mEF1, lost.
  - Trên night30, `BL_RGBgray` (chỉ là gray của RGB) **vượt TherA và PID** ở PSNR, SSIM, LPIPS, DISTS.
- **Sau khi chuẩn hoá tông (hist, oracle):** TherA và PID chỉ ngang baseline gray RGB về cấu trúc (DISTS_hist 0.272–0.295, so với baseline 0.275–0.278), trong khi ThermalGen đạt 0.162–0.186. Phần thua về cấu trúc là có thật, không phải chỉ do tông.

### 3b. PID trên domain gốc FLIR (flir20)

| | PSNR | SSIM | LPIPS | DISTS | mEF1 | lost | PCC | mean_gap | KID |
|---|---|---|---|---|---|---|---|---|---|
| **PID** | **17.63** | **0.455** | **0.376** | **0.247** | 0.463 | 0.754 | **0.846** | +7.1 | **0.025** |
| BL_RGBgray | 9.83 | 0.313 | 0.433 | 0.299 | **0.575** | 0.615 | 0.09 | +33.0 | 0.119 |
| BL_GTmean | 11.77 | 0.372 | 0.835 | 0.708 | 0 | 1.000 | – | 0 | 0.730 |

- **Pipeline PID local chạy đúng:** trên FLIR, PID đạt PSNR 17.6 (so với 6.5–6.9 trên MSRS), PCC 0.85, tông gần GT (+7) và KID 0.025. Nhìn bằng mắt thấy thermal hợp lý, người và xe đúng chỗ.
- Như vậy kết quả kém trên MSRS là do **domain shift**, gồm cả tông GT MSRS lẫn cảnh, chứ không phải lỗi cài đặt.
- **Điểm yếu còn lại:** mEF1 thấp hơn baseline gray và lost = 0.75. PID làm mất nhiều cạnh mảnh mà GT FLIR (ảnh preview đã qua AGC, cạnh sắc) có.

### 3c. Tăng sáng đầu vào (night30, paired delta enh − gốc, 95% CI)

| | PSNR | SSIM | LPIPS↓ | DISTS↓ | mEF1 | leak↓ | lost↓ |
|---|---|---|---|---|---|---|---|
| TherA_enh − TherA | −0.14 [−0.97,+0.51] | **−0.031** [−0.053,−0.011] | **+0.025** [+0.010,+0.042] | **+0.012** [+0.002,+0.023] | **−0.032** [−0.047,−0.019] | **−0.016** [−0.024,−0.008] | −0.027 [−0.059,+0.005] |
| PID_enh − PID | −0.25 [−0.50,+0.00] | **−0.009** [−0.015,−0.003] | **−0.034** [−0.045,−0.023] | **−0.017** [−0.023,−0.012] | +0.002 [−0.009,+0.012] | −0.002 [−0.028,+0.024] | **−0.069** [−0.093,−0.045] |

- **TherA:** tăng sáng **làm kém đi một chút** (SSIM, LPIPS, DISTS, mEF1 đều xấu hơn có ý nghĩa thống kê). Nhìn bằng mắt thấy texture visible như gạch và lá bị đẩy mạnh hơn vào output.
- **PID:** cải thiện nhỏ nhưng có ý nghĩa thống kê (LPIPS −0.034, lost −0.069), vì cấu trúc nhà và cây hiện ra nhiều hơn. Tuy vậy PID vẫn còn rất xa ThermalGen (LPIPS 0.72 so với 0.24).
- **Kết luận:** độ tối của RGB đầu vào **không phải** nguyên nhân chính. Điều này khớp với mục 3a: lỗi chủ yếu nằm ở tông và domain của GT MSRS.

## 4. Thay đổi code và file mới
- **File mới trong `thera_pid_kit\`:**
  - `diag_eval.py`: evaluator chẩn đoán, có baseline, oracle hist, paired delta, `--skip-incomplete`. Các hàm metric được import từ `struct_eval.py`.
  - `enhance_input.py`
  - `make_subsets_cp3.py`: tạo day30 và staging flir20.
  - `run_diag_cp3.ps1 -Block prep|infer|eval|all`: resumable. Sau khi batch bắt đầu, tôi sửa để nếu một model lỗi thì ghi lại và bỏ qua; lần này không model nào lỗi nên phần sửa này chưa được dùng.
- Không sửa `prep_c1.py`, `eval_common.py`, `struct_eval.py`, `tg_infer_dir.py`.
- **Run mới:**
  - `runs\thermalgen_L2e20_msrsD30_s42`
  - `runs\thera_SUNNY_msrsD30_s42`
  - `runs\pid_flirCM_msrsD30_local_s42`
  - `runs\pid_flirCM_flir20_local_s42`
  - `runs\thera_NIGHT_night30enh_s42`
  - `runs\pid_flirCM_night30enh_local_s42`
- **Log:** `logs\thera_cp3.log`, `logs\thermalgen_cp3.log`, `logs\pid_local_{day30,flir20,night30enh}_s42.log`.
- Thư mục tạm `_tmp_flir20_src` đã xóa.

## 5. Đóng gói
`W:\RGB2Thermal\P4\handoff_CP3.zip` gồm:
- `results\diag_day30|diag_flir20|diag_night30_enh|diag_timing\*` (per_image.csv, summary.json/md, enhance log, log GPU, phases.txt);
- `_timing.csv` của 6 run mới, kèm `_seeds.csv` và `_run_config.json` của ThermalGen;
- manifest day30 và flir20, danh sách và nguồn flir20, log, code kit, report này;
- ảnh 256 px trong `img\`, gồm output dạng gray (L) và RGB/GT tương ứng:
  - `day30\{rgb,gt,thermalgen,thera_SUNNY,pid}`
  - `flir20\{rgb,gt,pid}`
  - `night30_enh\{rgb,rgb_enh,gt,thera_NIGHT_enh,pid_enh}`
  - RGB giữ màu, giống quy cách của CP2. Output gốc của night30 đã có trong các zip CP2.

Không có JPEG.
