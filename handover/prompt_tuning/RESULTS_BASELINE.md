# RESULTS_BASELINE: kết quả chuẩn (256 px, tol 2)

> **File này được sinh tự động** bởi `scripts/build_results_baseline.py` từ CSV đã có trong repo. Đừng sửa tay; chạy lại script. Bảng dạng máy đọc: `results/baseline_256.csv` (kèm cận CI và đường dẫn nguồn từng dòng).

**Nguồn:**
- pearson, hot_frac, hot_precision, false_hot/ảnh, DISTS, LPIPS, PSNR, SSIM: `phase6_lora_finetune/final/main_table.csv` (mean [CI 95% bootstrap theo ảnh]).
- recall người / xe: `phase6_lora_finetune/final/objects_final.csv` (`p6_objects_v2.py`: vật ≥ 15 px, "nóng" = z > 0.25 so với vành 15×15).
- hot_z_med, mEF1-stretch: trung bình theo ảnh của các `per_image.csv` ghi ở cột *nguồn* trong `results/baseline_256.csv`.
- FV = trung bình 3 seed LoRA (F_s0/s1/s2); các cột `*_seed_sd` trong CSV là độ lệch chuẩn giữa 3 seed.
- **Tự kiểm tra:** 108 giá trị được tính lại từ `per_image.csv` / `per_object_v2.csv` và so với hai bảng trên: sai khác lớn nhất = 2.1e-14.

**Đọc trước khi so:** mốc TherA ở đây đều sinh với seed 42 (một lần sinh); CI là bootstrap theo ảnh, **không** chứa dao động seed (D17). night152-clean (n = 98) là bảng chính (D5); night152 đầy đủ có 54 ảnh gần trùng train. MSRS nằm trong dữ liệu train của TherA và ThermalGen (xem RULES.md).

## night152-clean (n = 98)

| cấu hình | pearson | hot_frac | hot_z_med | hot_precision | false_hot/ảnh | recall người | recall xe | DISTS | LPIPS | PSNR | SSIM | mEF1-stretch |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ThermalGen (L/2, Euler-20, CFG 2) | 0.546 [0.511, 0.581] | 0.545 [0.496, 0.596] | 0.352 | 0.597 [0.553, 0.641] | 3.53 [3.08, 3.99] | 0.492 | 0.618 | 0.201 [0.193, 0.209] | 0.247 [0.234, 0.259] | 25.87 [25.19, 26.55] | 0.728 [0.710, 0.745] | 0.621 |
| TherA gốc (palette NIGHT, khởi tạo chuẩn) | 0.068 [0.029, 0.106] | 0.379 [0.341, 0.418] | 0.129 | 0.562 [0.447, 0.677] | 1.52 [0.89, 2.26] | 0.265 | 0.441 | 0.365 [0.356, 0.374] | 0.593 [0.578, 0.607] | 10.52 [10.04, 11.05] | 0.226 [0.213, 0.240] | 0.542 |
| TherA + dark init (palette NIGHT) | 0.322 [0.285, 0.360] | 0.428 [0.382, 0.472] | 0.217 | 0.516 [0.476, 0.558] | 6.90 [6.08, 7.69] | 0.354 | 0.588 | 0.259 [0.250, 0.267] | 0.357 [0.341, 0.373] | 21.44 [20.71, 22.12] | 0.555 [0.535, 0.574] | 0.579 |
| TherA + VLM prompt v1 + dark init (= TherA-B v1) | 0.466 [0.437, 0.495] | 0.577 [0.532, 0.618] | 0.327 | 0.576 [0.538, 0.613] | 5.59 [4.94, 6.21] | 0.597 | 0.706 | 0.223 [0.218, 0.229] | 0.293 [0.283, 0.302] | 23.82 [23.25, 24.35] | 0.619 [0.603, 0.635] | 0.628 |
| FV = LoRA F + VLM v1 + dark init (mean of 3 LoRA seeds) | 0.498 [0.469, 0.526] | 0.607 [0.563, 0.648] | 0.361 | 0.634 [0.598, 0.670] | 3.61 [3.15, 4.10] | 0.667 | 0.539 | 0.226 [0.220, 0.232] | 0.298 [0.286, 0.310] | 23.42 [22.86, 24.00] | 0.624 [0.609, 0.641] | 0.606 |

Số vật GT-nóng: người 181, xe 34.

## night152 (n = 152)

| cấu hình | pearson | hot_frac | hot_z_med | hot_precision | false_hot/ảnh | recall người | recall xe | DISTS | LPIPS | PSNR | SSIM | mEF1-stretch |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ThermalGen (L/2, Euler-20, CFG 2) | 0.568 [0.540, 0.595] | 0.585 [0.546, 0.625] | 0.410 | 0.631 [0.593, 0.667] | 3.25 [2.88, 3.63] | 0.505 | 0.634 | 0.195 [0.189, 0.201] | 0.240 [0.230, 0.250] | 25.80 [25.29, 26.34] | 0.734 [0.720, 0.748] | 0.640 |
| TherA gốc (palette NIGHT, khởi tạo chuẩn) | 0.068 [0.034, 0.102] | 0.380 [0.348, 0.413] | 0.133 | 0.536 [0.436, 0.640] | 1.35 [0.85, 1.90] | 0.285 | 0.390 | 0.362 [0.355, 0.370] | 0.588 [0.576, 0.600] | 10.56 [10.18, 10.97] | 0.230 [0.218, 0.242] | 0.552 |
| TherA + dark init (palette NIGHT) | 0.325 [0.297, 0.354] | 0.447 [0.412, 0.482] | 0.220 | 0.521 [0.491, 0.553] | 6.94 [6.28, 7.57] | 0.386 | 0.561 | 0.258 [0.252, 0.264] | 0.355 [0.344, 0.367] | 21.38 [20.84, 21.88] | 0.547 [0.530, 0.562] | 0.590 |
| TherA + VLM prompt v1 + dark init (= TherA-B v1) | 0.450 [0.428, 0.473] | 0.578 [0.543, 0.611] | 0.327 | 0.568 [0.537, 0.600] | 5.83 [5.29, 6.36] | 0.580 | 0.659 | 0.225 [0.221, 0.230] | 0.296 [0.289, 0.304] | 23.57 [23.15, 24.01] | 0.608 [0.595, 0.621] | 0.635 |
| FV = LoRA F + VLM v1 + dark init (mean of 3 LoRA seeds) | 0.481 [0.458, 0.503] | 0.606 [0.573, 0.640] | 0.365 | 0.614 [0.586, 0.645] | 3.83 [3.46, 4.22] | 0.664 | 0.504 | 0.228 [0.224, 0.234] | 0.302 [0.293, 0.312] | 23.20 [22.77, 23.60] | 0.615 [0.601, 0.629] | 0.609 |

Số vật GT-nóng: người 295, xe 41.

## Dev: val30_night (n = 30, MSRS train), đủ 6 biến thể prompt × khởi tạo

Nguồn: `phase5_thera_diagnosis/results/val30_darkinit_ab/summary.json` (P5, 2026-10-29, eval GPU; chưa có hot_precision / false_hot / recall theo vật thể ở bản eval này). Dùng tập này (không phải night152) để dò prompt.

| cấu hình | model trong summary.json | pearson | hot_frac | hot_z_med | DISTS | LPIPS | PSNR | SSIM | mEF1-stretch | độ sáng TB |
|---|---|---|---|---|---|---|---|---|---|---|
| TherA gốc (NIGHT, khởi tạo chuẩn) | TherA_NIGHT | 0.062 [-0.009, 0.129] | 0.383 [0.297, 0.466] | 0.145 | 0.357 [0.341, 0.373] | 0.581 [0.552, 0.609] | 10.84 [9.93, 11.95] | 0.236 [0.208, 0.267] | 0.553 | 75.1 |
| TherA + dark init | TherA_NIGHT_darkinit | 0.340 [0.283, 0.398] | 0.487 [0.406, 0.567] | 0.204 | 0.249 [0.240, 0.257] | 0.333 [0.315, 0.351] | 22.26 [21.16, 23.33] | 0.583 [0.556, 0.608] | 0.593 | 18.7 |
| VLM prompt gốc, khởi tạo chuẩn | TherA_VLM4b_orig | 0.199 [0.119, 0.282] | 0.483 [0.391, 0.576] | 0.232 | 0.342 [0.313, 0.370] | 0.537 [0.483, 0.590] | 12.72 [11.15, 14.44] | 0.306 [0.246, 0.370] | 0.551 | 65.9 |
| VLM prompt gốc + dark init | TherA_VLM4b_orig_darkinit | 0.388 [0.331, 0.444] | 0.566 [0.466, 0.666] | 0.308 | 0.250 [0.237, 0.263] | 0.319 [0.298, 0.341] | 23.04 [21.82, 24.21] | 0.483 [0.438, 0.527] | 0.596 | 10.5 |
| VLM prompt v1, khởi tạo chuẩn | TherA_VLM4b_night | 0.357 [0.272, 0.438] | 0.540 [0.461, 0.616] | 0.337 | 0.294 [0.272, 0.316] | 0.437 [0.395, 0.477] | 17.05 [15.88, 18.16] | 0.399 [0.355, 0.444] | 0.608 | 40.8 |
| VLM prompt v1 + dark init (TherA-B v1) | TherA_VLM4b_night_darkinit | 0.436 [0.377, 0.493] | 0.549 [0.464, 0.635] | 0.321 | 0.223 [0.213, 0.232] | 0.284 [0.267, 0.303] | 23.76 [22.63, 24.79] | 0.615 [0.580, 0.647] | 0.639 | 14.3 |

Độ sáng TB của GT val30: 18.8.

## Ghi chú

- **TherA gốc** có false_hot/ảnh thấp vì ảnh quá sáng nên gần như không có vùng nóng nào vượt ngưỡng; không dùng cột này để so (xem `docs/audit/AUDIT_2026-11-27.md`, lỗi 2).
- Chưa có kết quả night152 cho **TherA + VLM prompt gốc** (có hoặc không dark init): cấu hình này mới chỉ chạy trên val30_night (`phase5_thera_diagnosis/results/val30_darkinit_ab`, `val30_2c`). Xem TASKS.md (T1).
- Mốc ở bảng này được đánh giá trên GPU (P6 final). Đã so per-image với bản đánh giá CPU của cùng ảnh (`phase5_thera_diagnosis/results/night152_hotprec/per_image.csv`, 3 mô hình): pearson, hot_*, false_hot, mEF1-stretch, PSNR, SSIM trùng (≤ 1e-14); DISTS lệch tối đa 5.8e-05 và LPIPS 3.4e-05 mỗi ảnh. Khi tái lập, so DISTS/LPIPS với dung sai này.
