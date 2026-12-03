# P6 — SESSION P5 REPORT (phiên 5a)

## Tóm tắt 1 trang (tự sinh lúc đóng gói, ngôn ngữ dễ hiểu)

**F đã chốt (D14)** = rank 16, alpha 16, LR 2e-4, cosine warmup 100, 4000 bước, bs1×accum4 (= E3b; F_s0 = runs\E3b). val30: so sánh cặp theo ảnh (30 ảnh đêm). night152: chỉ báo cáo, không chọn gì. "Tốt hơn rõ / kém hơn rõ" = CI 95% không chứa 0. Seed inference luôn 42.

**Trạng thái các stage phiên 5a** (để phiên 5b resume):

- F_N152: XONG
- F_S1: XONG
- F_S2: XONG
- FV_N152: XONG
- E4: DỞ: train tới bước 3000/4000, checkpoint cuối 3000

### Seed của F (val30)

Cùng protocol (DDIM100, CFG 3.5/1.5, khởi tạo tối, NIGHT, seed inference 42); chỉ seed train khác (luồng dữ liệu + khởi tạo LoRA). sd = độ lệch chuẩn của 3 trung bình seed (ddof 1); range = max − min. Paired: CI bootstrap theo ảnh.

| metric | F_s0 | F_s1 | F_s2 | mean ± sd | range |
|---|---|---|---|---|---|
| pearson | 0.4829 | 0.4728 | 0.4746 | 0.4768 ± 0.0054 | 0.0101 |
| hot_frac | 0.5497 | 0.5797 | 0.5493 | 0.5595 ± 0.0175 | 0.0304 |
| hot_precision | 0.6210 | 0.5865 | 0.6168 | 0.6081 ± 0.0188 | 0.0345 |
| false_hot_per_img | 3.6333 | 3.3333 | 3.4000 | 3.4556 ± 0.1575 | 0.3000 |
| dists | 0.2298 | 0.2248 | 0.2270 | 0.2272 ± 0.0025 | 0.0050 |
| lpips | 0.2992 | 0.2964 | 0.2916 | 0.2957 ± 0.0039 | 0.0077 |
| psnr | 23.2425 | 23.4891 | 23.1922 | 23.3080 ± 0.1589 | 0.2969 |
| ssim | 0.6147 | 0.6232 | 0.6144 | 0.6174 ± 0.0050 | 0.0088 |
| mean_int | 18.0793 | 18.3406 | 17.6195 | 18.0131 ± 0.3651 | 0.7211 |

**F_s1 − F_s0 (chỉ khác seed train)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0101 | [-0.0256, +0.0038] | 0.40 | CI contains 0 |
| hot_frac | 30 | +0.0300 | [-0.0104, +0.0720] | 0.30 | CI contains 0 |
| hot_precision | 30 | -0.0345 | [-0.0995, +0.0293] | 0.37 | CI contains 0 |
| false_hot_per_img | 30 | -0.3000 | [-1.0333, +0.3667] | 0.30 | CI contains 0 |
| dists | 30 | -0.0050 | [-0.0094, -0.0007] | 0.37 | better |
| lpips | 30 | -0.0028 | [-0.0108, +0.0051] | 0.43 | CI contains 0 |
| psnr | 30 | +0.2466 | [-0.0484, +0.5711] | 0.60 | CI contains 0 |
| ssim | 30 | +0.0085 | [+0.0002, +0.0175] | 0.67 | better |
| mean_int | 30 | +0.2613 | [-0.3621, +0.8089] | 0.57 |  |

**F_s2 − F_s0 (chỉ khác seed train)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0083 | [-0.0206, +0.0037] | 0.43 | CI contains 0 |
| hot_frac | 30 | -0.0004 | [-0.0451, +0.0432] | 0.30 | CI contains 0 |
| hot_precision | 30 | -0.0042 | [-0.0613, +0.0562] | 0.47 | CI contains 0 |
| false_hot_per_img | 30 | -0.2333 | [-1.0333, +0.5667] | 0.27 | CI contains 0 |
| dists | 30 | -0.0028 | [-0.0077, +0.0019] | 0.40 | CI contains 0 |
| lpips | 30 | -0.0077 | [-0.0153, -0.0009] | 0.33 | better |
| psnr | 30 | -0.0503 | [-0.3695, +0.2660] | 0.43 | CI contains 0 |
| ssim | 30 | -0.0003 | [-0.0111, +0.0111] | 0.40 | CI contains 0 |
| mean_int | 30 | -0.4598 | [-1.2128, +0.3035] | 0.33 |  |

**F_s2 − F_s1 (chỉ khác seed train)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0018 | [-0.0111, +0.0152] | 0.63 | CI contains 0 |
| hot_frac | 30 | -0.0304 | [-0.0797, +0.0208] | 0.20 | CI contains 0 |
| hot_precision | 30 | +0.0303 | [-0.0303, +0.0895] | 0.53 | CI contains 0 |
| false_hot_per_img | 30 | +0.0667 | [-0.5667, +0.7333] | 0.43 | CI contains 0 |
| dists | 30 | +0.0022 | [-0.0028, +0.0072] | 0.53 | CI contains 0 |
| lpips | 30 | -0.0049 | [-0.0143, +0.0037] | 0.47 | CI contains 0 |
| psnr | 30 | -0.2969 | [-0.6409, +0.0331] | 0.37 | CI contains 0 |
| ssim | 30 | -0.0088 | [-0.0189, +0.0008] | 0.40 | CI contains 0 |
| mean_int | 30 | -0.7211 | [-1.4373, +0.0306] | 0.30 |  |

### Bảng tổng hợp mọi run có select@4000 (val30)

Mỗi ô Δ: trung bình Δ = run − B0@4000 [CI 95%]; ▲ = tốt hơn rõ, ▼ = kém hơn rõ (theo hướng tốt của metric), không dấu = CI chứa 0. E6 sinh ảnh với cache VLM từng ảnh; E7 dùng protocol E7 (khởi tạo chuẩn, rescale 0.7); còn lại DDIM100, CFG 3.5/1.5, khởi tạo tối, NIGHT. E3b = F_s0; F_S1/F_S2 = F với seed train 1/2.

Cột **vượt dao động seed?**: metric có |Δ so với B0@4000| > range seed của F (max − min trung bình của 3 seed F: F_s0, F_s1, F_s2); † trong ô Δ = vượt. Đây là thước đo thô (B0 chỉ có 1 seed; range của 3 seed là ước lượng dao động rất thô); không thay luật R2.

| run | pearson | hot_frac | hot_precision | false_hot_per_img | dists | lpips | Δ pearson | Δ hot_frac | Δ hot_precision | Δ false_hot_per_img | Δ dists | Δ lpips | vượt dao động seed? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B0 | 0.4667 | 0.5200 | 0.5785 | 3.700 | 0.2308 | 0.3061 | — | — | — | — | — | — | — |
| E1 | 0.4688 | 0.5385 | 0.6180 | 3.433 | 0.2316 | 0.3011 | +0.002 [-0.013, +0.021] | +0.019 [-0.027, +0.064] | +0.039 [-0.026, +0.103] † | -0.267 [-0.867, +0.400] | +0.001 [-0.005, +0.007] | -0.005 [-0.012, +0.002] | hot_precision |
| E2 | 0.4645 | 0.5100 | 0.6267 | 3.500 | 0.2332 | 0.3050 | -0.002 [-0.018, +0.016] | -0.010 [-0.059, +0.041] | +0.048 [-0.004, +0.103] † | -0.200 [-0.800, +0.400] | +0.002 [-0.003, +0.008] | -0.001 [-0.008, +0.006] | hot_precision |
| E3a | 0.4362 | 0.4975 | 0.5682 | 4.100 | 0.2373 | 0.2986 | -0.030 [-0.053, -0.006] ▼ † | -0.022 [-0.080, +0.034] | -0.010 [-0.075, +0.049] | +0.400 [-0.333, +1.267] † | +0.006 [-0.001, +0.014] † | -0.008 [-0.020, +0.004] | pearson, false_hot_per_img, dists |
| E3b | 0.4829 | 0.5497 | 0.6210 | 3.633 | 0.2298 | 0.2992 | +0.016 [+0.005, +0.028] ▲ | +0.030 [-0.001, +0.064] | +0.042 [-0.013, +0.096] | -0.067 [-0.700, +0.633] | -0.001 [-0.006, +0.004] | -0.007 [-0.013, -0.000] ▲ | — |
| F_S1 | 0.4728 | 0.5797 | 0.5865 | 3.333 | 0.2248 | 0.2964 | +0.006 [-0.007, +0.019] | +0.060 [+0.013, +0.106] ▲ | +0.008 [-0.067, +0.080] | -0.367 [-1.067, +0.433] | -0.006 [-0.013, +0.000] | -0.010 [-0.017, -0.003] ▲ | — |
| F_S2 | 0.4746 | 0.5493 | 0.6168 | 3.400 | 0.2270 | 0.2916 | +0.008 [-0.004, +0.020] | +0.029 [-0.017, +0.077] | +0.038 [-0.025, +0.099] | -0.300 [-1.100, +0.467] | -0.004 [-0.011, +0.003] | -0.015 [-0.024, -0.007] ▲ | — |
| E6 | 0.4813 | 0.5401 | 0.5922 | 3.567 | 0.2307 | 0.2973 | +0.015 [-0.022, +0.061] † | +0.020 [-0.027, +0.069] | +0.014 [-0.054, +0.087] | -0.133 [-1.033, +0.733] | -0.000 [-0.008, +0.007] | -0.009 [-0.017, -0.001] ▲ † | pearson, lpips |
| E7 | 0.4538 | 0.5197 | 0.5511 | 4.067 | 0.2481 | 0.3351 | -0.013 [-0.044, +0.025] † | -0.000 [-0.047, +0.049] | -0.026 [-0.104, +0.056] | +0.367 [-0.700, +1.500] † | +0.017 [+0.005, +0.029] ▼ † | +0.029 [+0.010, +0.047] ▼ † | pearson, false_hot_per_img, dists, lpips |
| DAY | 0.3200 | 0.4328 | 0.5230 | 4.733 | 0.2634 | 0.3393 | -0.147 [-0.189, -0.107] ▼ † | -0.087 [-0.185, -0.001] ▼ † | -0.056 [-0.152, +0.040] † | +1.033 [-0.033, +2.133] † | +0.033 [+0.017, +0.048] ▼ † | +0.033 [+0.014, +0.053] ▼ † | pearson, hot_frac, hot_precision, false_hot_per_img, dists, lpips |
| E4 | - | - | - | - | - | - | - | - | - | - | - | - | - |  ← chưa có select 4000

Range seed F: pearson 0.0101; hot_frac 0.0304; hot_precision 0.0345; false_hot_per_img 0.3000; dists 0.0050; lpips 0.0077
Hình: `figures/forest_vs_B0_4000.svg`.

**F trên night152 — biến thể CHÍNH (D15): F_s0 + palette NIGHT + khởi tạo tối.**

- night152 @256, so với B0 s6000: tương quan nhiệt độ (pearson): không khác biệt rõ (Δ -0.008 [-0.017, +0.002]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.002 [-0.016, +0.021]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ +0.020 [-0.004, +0.046]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ -0.283 [-0.586, +0.026]); độ giống cấu trúc/texture (DISTS): không khác biệt rõ (Δ +0.000 [-0.002, +0.003]).
- night152 @256, so với I1: tương quan nhiệt độ (pearson): kém hơn rõ (Δ -0.026 [-0.039, -0.012]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ -0.017 [-0.044, +0.007]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ +0.014 [-0.016, +0.043]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ -0.072 [-0.447, +0.303]); độ giống cấu trúc/texture (DISTS): kém hơn rõ (Δ +0.007 [+0.003, +0.010]).
- night152 @256, so với ThermalGen: tương quan nhiệt độ (pearson): kém hơn rõ (Δ -0.102 [-0.131, -0.073]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ -0.003 [-0.045, +0.037]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ -0.005 [-0.046, +0.040]); số vùng nóng giả/ảnh: kém hơn rõ (Δ +0.724 [+0.224, +1.224]); độ giống cấu trúc/texture (DISTS): kém hơn rõ (Δ +0.041 [+0.034, +0.049]).
- night152 @256, so với VLM night + dk (gốc): tương quan nhiệt độ (pearson): không khác biệt rõ (Δ +0.016 [-0.004, +0.035]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.004 [-0.030, +0.038]); độ chính xác vùng nóng (hot_precision): tốt hơn rõ (Δ +0.058 [+0.023, +0.093]); số vùng nóng giả/ảnh: tốt hơn rõ (Δ -1.855 [-2.388, -1.289]); độ giống cấu trúc/texture (DISTS): kém hơn rõ (Δ +0.011 [+0.007, +0.016]).
- night152 @256, so với NIGHT + dk (gốc): tương quan nhiệt độ (pearson): tốt hơn rõ (Δ +0.141 [+0.118, +0.166]); tỉ lệ vật nóng được tô nóng (hot_frac): tốt hơn rõ (Δ +0.135 [+0.101, +0.171]); độ chính xác vùng nóng (hot_precision): tốt hơn rõ (Δ +0.100 [+0.065, +0.135]); số vùng nóng giả/ảnh: tốt hơn rõ (Δ -2.967 [-3.619, -2.296]); độ giống cấu trúc/texture (DISTS): tốt hơn rõ (Δ -0.022 [-0.028, -0.016]).
- night152 @480, so với B0 s6000: tương quan nhiệt độ (pearson): không khác biệt rõ (Δ -0.008 [-0.017, +0.001]); độ giống cấu trúc/texture (DISTS): không khác biệt rõ (Δ +0.001 [-0.002, +0.003]); LPIPS: không khác biệt rõ (Δ +0.002 [-0.003, +0.006]); PSNR: tốt hơn rõ (Δ +0.711 [+0.561, +0.882]); SSIM: không khác biệt rõ (Δ -0.000 [-0.005, +0.004]).
- night152-clean @256, so với B0 s6000: tương quan nhiệt độ (pearson): không khác biệt rõ (Δ -0.010 [-0.021, +0.002]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.002 [-0.018, +0.022]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ +0.026 [-0.005, +0.059]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ -0.296 [-0.714, +0.123]); độ giống cấu trúc/texture (DISTS): không khác biệt rõ (Δ -0.002 [-0.004, +0.001]).
- night152-clean @256, so với I1: tương quan nhiệt độ (pearson): kém hơn rõ (Δ -0.030 [-0.050, -0.013]); tỉ lệ vật nóng được tô nóng (hot_frac): kém hơn rõ (Δ -0.037 [-0.070, -0.004]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ +0.016 [-0.021, +0.053]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ -0.163 [-0.653, +0.316]); độ giống cấu trúc/texture (DISTS): kém hơn rõ (Δ +0.006 [+0.002, +0.010]).
- night152-clean @256, so với ThermalGen: tương quan nhiệt độ (pearson): kém hơn rõ (Δ -0.071 [-0.106, -0.037]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.015 [-0.038, +0.069]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ +0.048 [-0.001, +0.095]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ +0.133 [-0.408, +0.684]); độ giống cấu trúc/texture (DISTS): kém hơn rõ (Δ +0.034 [+0.025, +0.043]).
- night152-clean @256, so với VLM night + dk (gốc): tương quan nhiệt độ (pearson): không khác biệt rõ (Δ +0.009 [-0.018, +0.033]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ -0.017 [-0.057, +0.027]); độ chính xác vùng nóng (hot_precision): tốt hơn rõ (Δ +0.069 [+0.026, +0.110]); số vùng nóng giả/ảnh: tốt hơn rõ (Δ -1.929 [-2.622, -1.214]); độ giống cấu trúc/texture (DISTS): kém hơn rõ (Δ +0.011 [+0.006, +0.017]).
- night152-clean @256, so với NIGHT + dk (gốc): tương quan nhiệt độ (pearson): tốt hơn rõ (Δ +0.154 [+0.122, +0.188]); tỉ lệ vật nóng được tô nóng (hot_frac): tốt hơn rõ (Δ +0.132 [+0.088, +0.181]); độ chính xác vùng nóng (hot_precision): tốt hơn rõ (Δ +0.120 [+0.072, +0.166]); số vùng nóng giả/ảnh: tốt hơn rõ (Δ -3.235 [-4.102, -2.398]); độ giống cấu trúc/texture (DISTS): tốt hơn rõ (Δ -0.024 [-0.032, -0.017]).
- night152-clean @480, so với B0 s6000: tương quan nhiệt độ (pearson): không khác biệt rõ (Δ -0.010 [-0.021, +0.001]); độ giống cấu trúc/texture (DISTS): không khác biệt rõ (Δ -0.001 [-0.004, +0.002]); LPIPS: không khác biệt rõ (Δ +0.000 [-0.005, +0.005]); PSNR: tốt hơn rõ (Δ +0.796 [+0.600, +1.001]); SSIM: không khác biệt rõ (Δ -0.001 [-0.006, +0.005]).
- night152, person: F vs B0: recall 0.58 vs 0.60 (không khác biệt rõ, Δ -0.02 [-0.05, +0.01]); vs ThermalGen: recall 0.58 vs 0.51 (không khác biệt rõ, Δ +0.07 [+0.00, +0.15]); vs VLM night + dk: recall 0.58 vs 0.58 (không khác biệt rõ, Δ +0.00 [-0.06, +0.06]); vs NIGHT + dk (gốc): recall 0.58 vs 0.39 (tốt hơn rõ, Δ +0.19 [+0.12, +0.26]); FP rate: vs B0 0.25 vs 0.38 (không khác biệt rõ), vs ThermalGen 0.25 vs 0.25 (không khác biệt rõ), vs VLM night + dk 0.25 vs 0.25 (không khác biệt rõ), vs NIGHT + dk (gốc) 0.25 vs 0.25 (không khác biệt rõ) (person: chỉ 6–8 vật thể không nóng ở GT, FP rate gần như không đo được).
- night152, car: F vs B0: recall 0.49 vs 0.37 (không khác biệt rõ, Δ +0.12 [+0.00, +0.25]); vs ThermalGen: recall 0.49 vs 0.63 (không khác biệt rõ, Δ -0.15 [-0.33, +0.05]); vs VLM night + dk: recall 0.49 vs 0.66 (không khác biệt rõ, Δ -0.17 [-0.36, +0.02]); vs NIGHT + dk (gốc): recall 0.49 vs 0.56 (không khác biệt rõ, Δ -0.07 [-0.29, +0.15]); FP rate: vs B0 0.25 vs 0.24 (không khác biệt rõ), vs ThermalGen 0.25 vs 0.22 (không khác biệt rõ), vs VLM night + dk 0.25 vs 0.18 (không khác biệt rõ), vs NIGHT + dk (gốc) 0.25 vs 0.29 (không khác biệt rõ) (car: n không nóng = 51).
- night152-clean, person: F vs B0: recall 0.57 vs 0.62 (kém hơn rõ, Δ -0.04 [-0.08, -0.01]); vs ThermalGen: recall 0.57 vs 0.49 (không khác biệt rõ, Δ +0.08 [-0.01, +0.18]); vs VLM night + dk: recall 0.57 vs 0.60 (không khác biệt rõ, Δ -0.02 [-0.10, +0.06]); vs NIGHT + dk (gốc): recall 0.57 vs 0.35 (tốt hơn rõ, Δ +0.22 [+0.14, +0.31]); FP rate: vs B0 0.00 vs 0.17 (không khác biệt rõ), vs ThermalGen 0.00 vs 0.00 (không khác biệt rõ), vs VLM night + dk 0.00 vs 0.17 (không khác biệt rõ), vs NIGHT + dk (gốc) 0.00 vs 0.17 (không khác biệt rõ) (person: chỉ 6–8 vật thể không nóng ở GT, FP rate gần như không đo được).
- night152-clean, car: F vs B0: recall 0.50 vs 0.38 (không khác biệt rõ, Δ +0.12 [+0.00, +0.27]); vs ThermalGen: recall 0.50 vs 0.62 (không khác biệt rõ, Δ -0.12 [-0.33, +0.11]); vs VLM night + dk: recall 0.50 vs 0.71 (không khác biệt rõ, Δ -0.21 [-0.41, +0.00]); vs NIGHT + dk (gốc): recall 0.50 vs 0.59 (không khác biệt rõ, Δ -0.09 [-0.34, +0.17]); FP rate: vs B0 0.34 vs 0.31 (không khác biệt rõ), vs ThermalGen 0.34 vs 0.28 (không khác biệt rõ), vs VLM night + dk 0.34 vs 0.22 (không khác biệt rõ), vs NIGHT + dk (gốc) 0.34 vs 0.28 (không khác biệt rõ) (car: n không nóng = 32).

**FV trên night152 — biến thể PHỤ, đăng ký trước (D15): F_s0 + cache VLM night per-image + khởi tạo tối.** Báo bất kể kết quả.

- night152 @256, so với F: tương quan nhiệt độ (pearson): tốt hơn rõ (Δ +0.019 [+0.006, +0.033]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.025 [-0.002, +0.054]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ -0.017 [-0.045, +0.010]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ +0.145 [-0.224, +0.507]); độ giống cấu trúc/texture (DISTS): tốt hơn rõ (Δ -0.008 [-0.011, -0.004]).
- night152 @256, so với I1: tương quan nhiệt độ (pearson): kém hơn rõ (Δ -0.007 [-0.012, -0.002]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.007 [-0.007, +0.022]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ -0.002 [-0.025, +0.019]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ +0.072 [-0.158, +0.316]); độ giống cấu trúc/texture (DISTS): không khác biệt rõ (Δ -0.001 [-0.002, +0.001]).
- night152 @256, so với ThermalGen: tương quan nhiệt độ (pearson): kém hơn rõ (Δ -0.083 [-0.111, -0.055]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.021 [-0.023, +0.067]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ -0.022 [-0.065, +0.023]); số vùng nóng giả/ảnh: kém hơn rõ (Δ +0.868 [+0.362, +1.362]); độ giống cấu trúc/texture (DISTS): kém hơn rõ (Δ +0.034 [+0.026, +0.041]).
- night152 @256, so với VLM night + dk (gốc): tương quan nhiệt độ (pearson): tốt hơn rõ (Δ +0.034 [+0.022, +0.048]); tỉ lệ vật nóng được tô nóng (hot_frac): tốt hơn rõ (Δ +0.029 [+0.000, +0.058]); độ chính xác vùng nóng (hot_precision): tốt hơn rõ (Δ +0.040 [+0.004, +0.078]); số vùng nóng giả/ảnh: tốt hơn rõ (Δ -1.711 [-2.270, -1.145]); độ giống cấu trúc/texture (DISTS): không khác biệt rõ (Δ +0.003 [-0.000, +0.007]).
- night152 @480, so với F: tương quan nhiệt độ (pearson): tốt hơn rõ (Δ +0.019 [+0.005, +0.033]); độ giống cấu trúc/texture (DISTS): tốt hơn rõ (Δ -0.007 [-0.010, -0.004]); LPIPS: không khác biệt rõ (Δ +0.001 [-0.005, +0.006]); PSNR: không khác biệt rõ (Δ +0.074 [-0.134, +0.272]); SSIM: tốt hơn rõ (Δ +0.016 [+0.010, +0.023]).
- night152-clean @256, so với F: tương quan nhiệt độ (pearson): tốt hơn rõ (Δ +0.025 [+0.006, +0.046]); tỉ lệ vật nóng được tô nóng (hot_frac): tốt hơn rõ (Δ +0.045 [+0.012, +0.078]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ -0.025 [-0.062, +0.012]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ +0.255 [-0.204, +0.704]); độ giống cấu trúc/texture (DISTS): tốt hơn rõ (Δ -0.007 [-0.012, -0.003]).
- night152-clean @256, so với I1: tương quan nhiệt độ (pearson): không khác biệt rõ (Δ -0.005 [-0.012, +0.001]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.008 [-0.009, +0.024]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ -0.007 [-0.035, +0.020]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ +0.092 [-0.194, +0.378]); độ giống cấu trúc/texture (DISTS): không khác biệt rõ (Δ -0.001 [-0.004, +0.001]).
- night152-clean @256, so với ThermalGen: tương quan nhiệt độ (pearson): kém hơn rõ (Δ -0.047 [-0.078, -0.014]); tỉ lệ vật nóng được tô nóng (hot_frac): tốt hơn rõ (Δ +0.059 [+0.005, +0.114]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ +0.023 [-0.032, +0.078]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ +0.388 [-0.235, +1.041]); độ giống cấu trúc/texture (DISTS): kém hơn rõ (Δ +0.027 [+0.018, +0.035]).
- night152-clean @256, so với VLM night + dk (gốc): tương quan nhiệt độ (pearson): tốt hơn rõ (Δ +0.034 [+0.019, +0.050]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.028 [-0.005, +0.064]); độ chính xác vùng nóng (hot_precision): tốt hơn rõ (Δ +0.044 [+0.001, +0.085]); số vùng nóng giả/ảnh: tốt hơn rõ (Δ -1.673 [-2.408, -1.000]); độ giống cấu trúc/texture (DISTS): không khác biệt rõ (Δ +0.004 [-0.001, +0.009]).
- night152-clean @480, so với F: tương quan nhiệt độ (pearson): tốt hơn rõ (Δ +0.024 [+0.006, +0.045]); độ giống cấu trúc/texture (DISTS): tốt hơn rõ (Δ -0.007 [-0.011, -0.002]); LPIPS: không khác biệt rõ (Δ +0.001 [-0.006, +0.008]); PSNR: không khác biệt rõ (Δ +0.038 [-0.249, +0.304]); SSIM: tốt hơn rõ (Δ +0.014 [+0.006, +0.022]).
- night152, person: FV vs F: recall 0.65 vs 0.58 (tốt hơn rõ, Δ +0.07 [+0.03, +0.12]); vs I1: recall 0.65 vs 0.66 (không khác biệt rõ, Δ -0.01 [-0.03, +0.01]); vs ThermalGen: recall 0.65 vs 0.51 (tốt hơn rõ, Δ +0.15 [+0.08, +0.22]); vs VLM night + dk: recall 0.65 vs 0.58 (tốt hơn rõ, Δ +0.07 [+0.02, +0.13]); FP rate: vs F 0.38 vs 0.25 (không khác biệt rõ), vs I1 0.38 vs 0.38 (không khác biệt rõ), vs ThermalGen 0.38 vs 0.25 (không khác biệt rõ), vs VLM night + dk 0.38 vs 0.25 (không khác biệt rõ) (person: chỉ 6–8 vật thể không nóng ở GT, FP rate gần như không đo được).
- night152, car: FV vs F: recall 0.56 vs 0.49 (không khác biệt rõ, Δ +0.07 [-0.07, +0.21]); vs I1: recall 0.56 vs 0.46 (tốt hơn rõ, Δ +0.10 [+0.02, +0.21]); vs ThermalGen: recall 0.56 vs 0.63 (không khác biệt rõ, Δ -0.07 [-0.27, +0.12]); vs VLM night + dk: recall 0.56 vs 0.66 (không khác biệt rõ, Δ -0.10 [-0.25, +0.05]); FP rate: vs F 0.27 vs 0.25 (không khác biệt rõ), vs I1 0.27 vs 0.27 (không khác biệt rõ), vs ThermalGen 0.27 vs 0.22 (không khác biệt rõ), vs VLM night + dk 0.27 vs 0.18 (không khác biệt rõ) (car: n không nóng = 51).
- night152-clean, person: FV vs F: recall 0.65 vs 0.57 (tốt hơn rõ, Δ +0.08 [+0.02, +0.14]); vs I1: recall 0.65 vs 0.67 (kém hơn rõ, Δ -0.02 [-0.04, -0.01]); vs ThermalGen: recall 0.65 vs 0.49 (tốt hơn rõ, Δ +0.16 [+0.07, +0.25]); vs VLM night + dk: recall 0.65 vs 0.60 (không khác biệt rõ, Δ +0.06 [-0.02, +0.12]); FP rate: vs F 0.17 vs 0.00 (không khác biệt rõ), vs I1 0.17 vs 0.17 (không khác biệt rõ), vs ThermalGen 0.17 vs 0.00 (không khác biệt rõ), vs VLM night + dk 0.17 vs 0.17 (không khác biệt rõ) (person: chỉ 6–8 vật thể không nóng ở GT, FP rate gần như không đo được).
- night152-clean, car: FV vs F: recall 0.59 vs 0.50 (không khác biệt rõ, Δ +0.09 [-0.09, +0.26]); vs I1: recall 0.59 vs 0.50 (không khác biệt rõ, Δ +0.09 [+0.00, +0.20]); vs ThermalGen: recall 0.59 vs 0.62 (không khác biệt rõ, Δ -0.03 [-0.25, +0.20]); vs VLM night + dk: recall 0.59 vs 0.71 (không khác biệt rõ, Δ -0.12 [-0.28, +0.03]); FP rate: vs F 0.34 vs 0.34 (không khác biệt rõ), vs I1 0.34 vs 0.38 (không khác biệt rõ), vs ThermalGen 0.34 vs 0.28 (không khác biệt rõ), vs VLM night + dk 0.34 vs 0.22 (kém hơn rõ) (car: n không nóng = 32).

**E4 (rank 32 / alpha 32).** Giống B0 nhưng LoRA rank 32. Hỏi: B0 có bị giới hạn bởi dung lượng adapter không?

- DỞ: train tới bước 3000/4000, checkpoint cuối 3000. Không kết luận.

**Đã quyết trước (D13–D16, nhắc lại):** dữ liệu đêm là yếu tố quyết định (DAY). E2 không giữ. F = E3b. I1 báo như kết quả riêng; F và FV báo cả hai. E7 kéo lên 8000 bước ở phiên 5b (chỉ val30).

Ghi chú: ThermalGen đã thấy MSRS-train (rò rỉ khung kề); night152-clean bỏ 54 ảnh gần trùng với train.

---
## Phần viết tay (phiên 5a, 2026-11-15 11:42 → 20:00)

Nhãn: [M] = đo được, [H] = suy luận. Phần "Tóm tắt 1 trang" ở trên và phần "AUTO" ở dưới do `pack_p6.py` sinh lúc dừng.

### 1. Quyết định áp dụng
D13–D16 ghi vào `P6\DECISIONS.md` **trước khi chạy** (bảng "Quyết định sau phiên 4").
- **F_s0 = `runs\E3b\ckpt\step_4000.pt`**, không train lại.
  - Config E3b [M]: `seed 0`, `init_seed null`, nghĩa là LoRA khởi tạo theo seed toàn cục mặc định của torch, không đặt cố định.
- **Seed train mới**: F_S1 = `--seed 1 --init-seed 1`, F_S2 = `--seed 2 --init-seed 2`. Cả luồng dữ liệu lẫn khởi tạo LoRA đều khác E3b. Các tham số còn lại giữ như E3b (LR 2e-4, rank 16, alpha 16, warmup 100, cosine, accum 4).
  - Select val30 chỉ ở 4000 (D2), không eval EMA (D3).
- **Seed inference = 42** cho mọi lần sinh ảnh.

### 2. Lệnh chạy
```
run_p6.ps1 -Until "2026-11-15T20:00" -Stages "F_N152,F_S1,F_S2,FV_N152,E4" -Session P5 -ZipTag P5a -ReserveMin 12
```
- `-ReserveMin 12`: không tiến trình GPU nào được **bắt đầu** sau 19:48. Sinh ảnh dừng sau ảnh đang chạy; train dừng ở checkpoint 500 bước gần nhất. Như vậy eval cuối và pack (khoảng 1 phút, CPU) xong trước 20:00.
- `-ZipTag P5a` → `P4\handoff_P6_P5a.zip`. Report là `SESSION_P5_REPORT.md`.

### 3. Thiết kế stage
- **F_N152** (`n152\F_s0`): E3b@4000 + NIGHT + `--init-mean` (khởi tạo tối), DDIM100, CFG 3.5/1.5, seed 42.
  - Eval 256 (tol 2) và 480 (tol 4), trên full và clean, với 6 model: F_s0, B0_s6000, I1_s6000, ThermalGen, NIGHT + dk, VLM night + dk. Paired F − mỗi model.
  - Theo vật thể trên CPU (1 luồng, IDLE) → `cpu\objects_v2_F`, `cpu\objects_paired_F`. Các cặp: F − B0, ThermalGen, VLM night + dk, NIGHT + dk.
- **F_S1, F_S2** (`runs\F_S1`, `runs\F_S2`): như mọi run (monitor val12 mỗi 1000 bước, val loss, select val30 @4000).
  - Bảng seed `paired\seeds_F.md` gồm:
    - trung bình từng seed;
    - mean ± sd (ddof 1) và range của 3 trung bình seed;
    - paired s1−s0, s2−s0, s2−s1.
  - Cột **"vượt dao động seed?"** trong `summary_4000`: metric có |Δ so với B0@4000| lớn hơn range seed của F. Ô Δ tương ứng có dấu †.
  - [H] Định nghĩa này do tôi chọn vì brief không định nghĩa. Đây là thước đo thô: B0 chỉ có 1 seed, và range của 3 seed là ước lượng dao động rất thô. Người dùng có thể đổi định nghĩa.
- **FV_N152** (`n152\FV_s0`): E3b@4000 + `--cache-dir P5\vlm_cache\night_night152` + khởi tạo tối. Eval như F, thêm tham chiếu F_s0.
  - Paired FV − F, I1, ThermalGen, VLM night + dk (bảng cũng có FV − B0 và − NIGHT + dk vì cùng một lần eval).
  - Theo vật thể: FV − F, I1, ThermalGen, VLM night + dk.
- **E4**: resume 1000 → 4000. Hết giờ thì dừng ở checkpoint.
- TEST_LOG: mỗi stage night152 ghi một dòng (#20 F_N152, #21 FV_N152) **trước khi** sinh ảnh.
  - Lỗi nhãn: hai dòng này ghi "P6 S4" vì mẫu dòng TEST_LOG trong hàm `N152-Model` còn để cứng nhãn phiên 4. Đúng ra là phiên 5a.
  - Tôi không sửa TEST_LOG. Mẫu đã đổi thành `P6 $Session` cho các phiên sau; tiến trình đang chạy đã nạp script từ trước nên vẫn dùng mẫu cũ. F đã chốt ở D14 từ val30, FV đã đăng ký trước ở D15, nên không lựa chọn nào dựa vào night152.

### 4. ETA lúc khởi động [H]
Số liệu tham chiếu: night152 với B0 mất 78 phút; I1 mất 79 phút. E3b mất khoảng 2 giờ cho 4000 bước + 4 monitor + select. E4 chạy 1.21 s/bước.

| Stage | Kết thúc dự kiến | Ghi chú |
|---|---|---|
| F_N152 | khoảng 13:40 | |
| F_S1 | khoảng 15:40 | |
| F_S2 | khoảng 17:40 | |
| FV_N152 | khoảng 19:20 | |
| E4 | khoảng 19:48 | Chỉ còn chỗ cho khoảng 500 bước; phiên 5b chạy tiếp |

### 5. Hình
- Theo brief, tôi đã thử matplotlib bằng `F:\RGB2Thermal_P5\vlm_venv\Scripts\python.exe` [M]: lỗi `ModuleNotFoundError: No module named 'matplotlib'`, tức venv này không cài matplotlib. Python của TherA venv vẫn bị SAC chặn `_path.pyd`. SAC giữ nguyên.
- Pack thử lần lượt cả hai python. Nếu đều lỗi thì dùng `svg_figs.py`: forest plot gồm cả F_S1/F_S2, cùng các small multiples val loss và monitor.

### 6. Code đổi ở phiên 5a
Bản phiên 4 giữ ở `*_P4.*`.
- `run_p6.ps1`:
  - thêm run F_S1, F_S2;
  - `N152-Model` nhận thêm tham chiếu eval (`$extraRefs`), model phụ cho job vật thể (`$objModels`) và ghi chú cột cuối của TEST_LOG;
  - thêm stage F_N152, FV_N152 và tham số `-ZipTag`.
- `p6_paired.py`: thêm F_s0/FV_s0 vào `N152_NEW`, thêm `seed_spread()`, `seeds_table()` (→ `paired\seeds_F.{md,csv}`), và cột "vượt dao động seed?" trong `summary_4000`.
  - Đã thử với 3 run thay thế, chỉ trong bộ nhớ, không ghi gì ra đĩa.
- `pack_p6.py`: thêm `summary_1page_p5` (gồm trạng thái từng stage cho phiên 5b, bảng seed, F/FV night152 và theo vật thể), `--zip-tag`, thử plot bằng vlm_venv rồi mới tới python của TherA.
- `p6_registry.py`: thêm cột night152 cho F_s0/FV_s0 vào hàng E3b.


---
## AUTO: trạng thái lúc đóng gói (2026-11-15 19:40)

```json
{
    "updated":  "2026-11-15T19:39:18",
    "until":  "2026-11-15T20:00",
    "stages":  "F_N152,F_S1,F_S2,FV_N152,E4",
    "stage":  "E4",
    "phase":  "monitor",
    "phase_info":  {
                       "phase":  "monitor",
                       "until":  "2026-11-15T20:00",
                       "since":  "2026-11-15T19:37:25",
                       "step":  3000,
                       "stage":  "E4"
                   },
    "train_step":  3000,
    "train_loss_raw":  "0.121103",
    "s_per_step":  "1.176",
    "vram_total_now_MiB":  1696,
    "vram_total_peak_MiB":  7574,
    "py_shared_now_MiB":  78,
    "py_shared_peak_MiB":  78,
    "warnings":  [
                     "2026-11-12T04:15:44 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T04:17:46 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:17:18 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:19:20 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:21:21 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:23:23 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:25:25 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:27:26 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:29:28 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:31:30 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)"
                 ],
    "done":  [
                 "B0",
                 "DAY",
                 "E1",
                 "E2",
                 "E3a",
                 "E3b",
                 "E6",
                 "E7",
                 "F_S1",
                 "F_S2",
                 "smoke"
             ]
}

```

### Tiến độ từng stage

- **B0**: bước 8000/8000, DONE; s/bước (đoạn cuối) 1.343; GPU tổng max khi train 4337.0 MiB; torch reserved 3148 MiB; clip_frac 0.0

monitor.csv (B0):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.485931 | 0.584303 | 0.492559 | 4.916667 | 0.230021 | 21.359199 | 0.581757 | 18.855419 |
| 2000 | 0.524567 | 0.685937 | 0.634537 | 3.666667 | 0.231785 | 22.298685 | 0.563721 | 18.435178 |
| 3000 | 0.506092 | 0.610074 | 0.587144 | 4.416667 | 0.232210 | 20.744828 | 0.563973 | 22.933370 |
| 4000 | 0.508747 | 0.614922 | 0.612521 | 3.500000 | 0.228857 | 21.351972 | 0.612183 | 22.410280 |
| 5000 | 0.508994 | 0.647660 | 0.607669 | 3.833333 | 0.227581 | 21.534626 | 0.615582 | 19.928686 |
| 6000 | 0.521338 | 0.671965 | 0.682250 | 3.333333 | 0.230952 | 21.307532 | 0.599504 | 21.153965 |
| 7000 | 0.522516 | 0.628810 | 0.678526 | 3.166667 | 0.226708 | 21.595314 | 0.604716 | 21.236560 |
| 8000 | 0.520986 | 0.646668 | 0.674050 | 3.250000 | 0.227468 | 21.466107 | 0.602745 | 21.424361 |

select.csv (B0):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000 | lora | 0.470724 | 0.549462 | 0.615139 | 3.833333 | 0.238728 | 23.325057 | 0.571727 | 16.092222 | 0.034945 |
| 4000 | lora | 0.466697 | 0.519960 | 0.578516 | 3.700000 | 0.230812 | 22.704822 | 0.621388 | 19.908058 | 0.015447 |
| 6000 | lora | 0.480856 | 0.571481 | 0.640065 | 3.433333 | 0.233313 | 22.544392 | 0.609129 | 18.989611 | 0.017074 |
| 8000 | lora | 0.480930 | 0.550886 | 0.651899 | 3.166667 | 0.232751 | 22.661479 | 0.613551 | 19.276354 | 0.018248 |
| 8000 | ema | 0.482114 | 0.554934 | 0.651503 | 3.100000 | 0.232219 | 22.709980 | 0.614731 | 19.150179 | 0.018185 |

val_loss.csv (B0, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656086 | 0.258483 | 0.060519 | 0.002670 |
| 1000 | 0.158654 | 0.158654 | 0.637382 | 0.239779 | 0.055512 | 0.002405 |
| 2000 | 0.158005 | 0.158005 | 0.635523 | 0.238547 | 0.055281 | 0.002406 |
| 3000 | 0.157711 | 0.157711 | 0.634674 | 0.238123 | 0.055091 | 0.002383 |
| 4000 | 0.157556 | 0.157556 | 0.634210 | 0.237891 | 0.055002 | 0.002394 |
| 5000 | 0.157308 | 0.157308 | 0.633754 | 0.237331 | 0.054873 | 0.002381 |
| 6000 | 0.157220 | 0.157220 | 0.633429 | 0.237232 | 0.054833 | 0.002372 |
| 7000 | 0.157189 | 0.157189 | 0.633290 | 0.237166 | 0.054829 | 0.002373 |
| 8000 | 0.157144 | 0.157144 | 0.633228 | 0.237072 | 0.054796 | 0.002370 |

- **DAY**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.208; GPU tổng max khi train 4337.0 MiB; torch reserved 3150 MiB; clip_frac 0.0

monitor.csv (DAY):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.288932 | 0.397908 | 0.517923 | 5.000000 | 0.267557 | 21.208166 | 0.583722 | 23.484849 |
| 2000 | 0.361419 | 0.474545 | 0.493007 | 4.500000 | 0.253106 | 21.475220 | 0.592443 | 20.091095 |
| 3000 | 0.357147 | 0.438086 | 0.585573 | 4.583333 | 0.259296 | 21.644196 | 0.606386 | 20.718800 |
| 4000 | 0.360881 | 0.438086 | 0.589073 | 4.333333 | 0.254453 | 21.668259 | 0.599882 | 19.060930 |

select.csv (DAY):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora | 0.320023 | 0.432795 | 0.522977 | 4.733333 | 0.263376 | 22.726005 | 0.604435 | 17.556605 | 0.022748 |

val_loss.csv (DAY, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656086 | 0.258483 | 0.060519 | 0.002670 |
| 1000 | 0.160547 | 0.160547 | 0.640747 | 0.243330 | 0.056635 | 0.002581 |
| 2000 | 0.160561 | 0.160561 | 0.640623 | 0.243496 | 0.056603 | 0.002576 |
| 3000 | 0.160566 | 0.160566 | 0.639970 | 0.243501 | 0.056765 | 0.002594 |
| 4000 | 0.160554 | 0.160554 | 0.639906 | 0.243476 | 0.056797 | 0.002584 |

- **E1**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.291; GPU tổng max khi train 4337.0 MiB; torch reserved 3148 MiB; clip_frac 0.0

monitor.csv (E1):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.493791 | 0.595464 | 0.459527 | 5.333333 | 0.228559 | 21.604797 | 0.573272 | 17.717598 |
| 2000 | 0.527309 | 0.657528 | 0.690940 | 2.500000 | 0.227687 | 22.315334 | 0.581797 | 18.868919 |
| 3000 | 0.511433 | 0.562455 | 0.625845 | 3.750000 | 0.231007 | 21.370073 | 0.583442 | 21.836182 |
| 4000 | 0.511014 | 0.614125 | 0.695271 | 2.750000 | 0.230263 | 21.888501 | 0.584960 | 19.551414 |

select.csv (E1):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000 | lora | 0.473067 | 0.559527 | 0.625207 | 3.166667 | 0.234448 | 23.520389 | 0.591834 | 16.489102 | 0.030519 |
| 4000 | lora | 0.468846 | 0.538462 | 0.618001 | 3.433333 | 0.231621 | 23.375333 | 0.597765 | 16.894967 | 0.021971 |

val_loss.csv (E1, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656086 | 0.258483 | 0.060519 | 0.002670 |
| 1000 | 0.158731 | 0.158731 | 0.638401 | 0.239707 | 0.055448 | 0.002404 |
| 2000 | 0.158236 | 0.158236 | 0.637024 | 0.238773 | 0.055301 | 0.002401 |
| 3000 | 0.157924 | 0.157924 | 0.636318 | 0.238222 | 0.055096 | 0.002388 |
| 4000 | 0.157855 | 0.157855 | 0.636181 | 0.238110 | 0.055042 | 0.002383 |

- **E2**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.883; GPU tổng max khi train 4347.0 MiB; torch reserved 3160 MiB; clip_frac 0.0

monitor.csv (E2):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.476411 | 0.547100 | 0.446170 | 6.083333 | 0.231980 | 21.383151 | 0.577510 | 18.121847 |
| 1500 | 0.507886 | 0.632117 | 0.605300 | 3.583333 | 0.227635 | 21.550481 | 0.588998 | 19.455803 |
| 2000 | 0.518746 | 0.621949 | 0.647879 | 3.166667 | 0.230129 | 22.269920 | 0.570110 | 18.545657 |
| 3000 | 0.501322 | 0.558983 | 0.597866 | 3.833333 | 0.233601 | 21.368153 | 0.574244 | 21.715637 |
| 4000 | 0.502719 | 0.588331 | 0.649656 | 2.916667 | 0.232394 | 21.820599 | 0.572005 | 19.598255 |

select.csv (E2):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora | 0.464463 | 0.510025 | 0.626738 | 3.500000 | 0.233180 | 23.309444 | 0.590078 | 17.174925 | 0.024424 |

val_loss.csv (E2, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656087 | 0.258484 | 0.060519 | 0.002670 |
| 1000 | 0.158644 | 0.158644 | 0.637304 | 0.239758 | 0.055522 | 0.002410 |
| 2000 | 0.158030 | 0.158030 | 0.635605 | 0.238604 | 0.055293 | 0.002406 |
| 3000 | 0.157734 | 0.157734 | 0.634800 | 0.238107 | 0.055129 | 0.002397 |
| 4000 | 0.157660 | 0.157660 | 0.634690 | 0.237978 | 0.055070 | 0.002391 |

- **E3a**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.208; GPU tổng max khi train 4337.0 MiB; torch reserved 3150 MiB; clip_frac 0.0

monitor.csv (E3a):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.449749 | 0.522051 | 0.464214 | 5.583333 | 0.244886 | 21.190342 | 0.557892 | 16.925814 |
| 2000 | 0.497521 | 0.562425 | 0.536111 | 4.916667 | 0.233516 | 22.309414 | 0.591633 | 17.152917 |
| 3000 | 0.484505 | 0.629141 | 0.572239 | 4.666667 | 0.233005 | 21.819540 | 0.583855 | 19.300262 |
| 4000 | 0.479624 | 0.612772 | 0.576463 | 4.416667 | 0.235266 | 21.983232 | 0.570495 | 17.763079 |

select.csv (E3a):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora | 0.436246 | 0.497476 | 0.568177 | 4.100000 | 0.237306 | 23.243089 | 0.580696 | 15.360766 | 0.023378 |

val_loss.csv (E3a, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656086 | 0.258483 | 0.060519 | 0.002670 |
| 1000 | 0.158945 | 0.158945 | 0.638247 | 0.240289 | 0.055633 | 0.002417 |
| 2000 | 0.158474 | 0.158474 | 0.636912 | 0.239424 | 0.055477 | 0.002409 |
| 3000 | 0.158187 | 0.158187 | 0.636072 | 0.238904 | 0.055361 | 0.002406 |
| 4000 | 0.158145 | 0.158145 | 0.636006 | 0.238829 | 0.055327 | 0.002403 |

- **E3b**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.206; GPU tổng max khi train 4337.0 MiB; torch reserved 3150 MiB; clip_frac 0.0

monitor.csv (E3b):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.480843 | 0.568678 | 0.546414 | 4.500000 | 0.229163 | 21.508106 | 0.589608 | 18.364173 |
| 2000 | 0.521253 | 0.695609 | 0.624415 | 2.666667 | 0.233702 | 22.203505 | 0.575750 | 19.500910 |
| 3000 | 0.514030 | 0.606602 | 0.633082 | 3.833333 | 0.229373 | 21.271664 | 0.594644 | 22.123136 |
| 4000 | 0.518843 | 0.633853 | 0.630722 | 3.833333 | 0.228429 | 21.879877 | 0.602392 | 20.186911 |

select.csv (E3b):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora | 0.482906 | 0.549669 | 0.620991 | 3.633333 | 0.229783 | 23.242545 | 0.614694 | 18.079338 | 0.021343 |

val_loss.csv (E3b, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656086 | 0.258483 | 0.060519 | 0.002670 |
| 1000 | 0.158356 | 0.158356 | 0.636379 | 0.239305 | 0.055374 | 0.002402 |
| 2000 | 0.157633 | 0.157633 | 0.634537 | 0.237893 | 0.055058 | 0.002393 |
| 3000 | 0.157357 | 0.157357 | 0.633668 | 0.237520 | 0.054889 | 0.002375 |
| 4000 | 0.157226 | 0.157226 | 0.633501 | 0.237253 | 0.054793 | 0.002369 |

- **E4**: bước 3000/4000, chưa xong; s/bước (đoạn cuối) 1.208; GPU tổng max khi train 4403.0 MiB; torch reserved 3216 MiB; clip_frac 0.0

monitor.csv (E4):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.485646 | 0.558261 | 0.511733 | 4.833333 | 0.229349 | 21.427232 | 0.581347 | 18.314836 |
| 2000 | 0.523659 | 0.706026 | 0.670714 | 2.833333 | 0.230396 | 22.357304 | 0.568285 | 18.440276 |
| 3000 | 0.510291 | 0.612554 | 0.595941 | 3.750000 | 0.232388 | 21.351456 | 0.578418 | 21.776059 |

select.csv (E4):

_(none)_

val_loss.csv (E4, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656086 | 0.258483 | 0.060519 | 0.002670 |
| 1000 | 0.158571 | 0.158571 | 0.637081 | 0.239648 | 0.055479 | 0.002406 |
| 2000 | 0.157918 | 0.157918 | 0.635339 | 0.238413 | 0.055210 | 0.002401 |
| 3000 | 0.157633 | 0.157633 | 0.634471 | 0.237968 | 0.055058 | 0.002389 |

- **E6**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.214; GPU tổng max khi train 4867.0 MiB; torch reserved 3678 MiB; clip_frac 0.0

monitor.csv (E6):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.505621 | 0.562951 | 0.503000 | 5.250000 | 0.231862 | 20.470666 | 0.574317 | 20.279491 |
| 2000 | 0.559939 | 0.630163 | 0.640476 | 3.250000 | 0.228706 | 21.987380 | 0.567902 | 19.623536 |
| 3000 | 0.556558 | 0.615147 | 0.625302 | 3.666667 | 0.228371 | 21.275157 | 0.572923 | 21.731453 |
| 4000 | 0.558054 | 0.615147 | 0.633260 | 3.583333 | 0.225919 | 21.746205 | 0.567070 | 20.155005 |

select.csv (E6):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora | 0.481338 | 0.540090 | 0.592172 | 3.566667 | 0.230729 | 22.912403 | 0.600193 | 17.485005 | 0.018899 |

val_loss.csv (E6, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167388 | 0.167388 | 0.656086 | 0.257334 | 0.059961 | 0.002596 |
| 1000 | 0.158452 | 0.158452 | 0.637208 | 0.239361 | 0.055324 | 0.002378 |
| 2000 | 0.157845 | 0.157845 | 0.635556 | 0.238277 | 0.055078 | 0.002372 |
| 3000 | 0.157587 | 0.157587 | 0.634763 | 0.237841 | 0.054946 | 0.002363 |
| 4000 | 0.157534 | 0.157534 | 0.634708 | 0.237742 | 0.054900 | 0.002356 |

- **E7**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.535; GPU tổng max khi train 4575.0 MiB; torch reserved 3316 MiB; clip_frac 0.098

monitor.csv (E7):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.335791 | 0.580921 | 0.352542 | 4.333333 | 0.332162 | 11.213154 | 0.273377 | 72.751198 |
| 2000 | 0.478910 | 0.642564 | 0.557484 | 4.333333 | 0.250801 | 17.685663 | 0.557680 | 34.474651 |
| 3000 | 0.522070 | 0.660060 | 0.578608 | 3.250000 | 0.254518 | 17.844584 | 0.528309 | 37.270107 |
| 4000 | 0.524028 | 0.619386 | 0.546501 | 3.750000 | 0.244555 | 18.856584 | 0.555192 | 34.706468 |

select.csv (E7):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora | 0.453848 | 0.519682 | 0.551144 | 4.066667 | 0.248138 | 20.057105 | 0.554154 | 30.748257 | 0.015037 |

val_loss.csv (E7, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 1.503191 | 0.340752 | 0.742276 | 0.889737 | 1.648077 | 2.300368 |
| 1000 | 0.344722 | 0.154411 | 0.662284 | 0.359792 | 0.267222 | 0.301593 |
| 2000 | 0.334905 | 0.151887 | 0.659703 | 0.350367 | 0.257822 | 0.291346 |
| 3000 | 0.331392 | 0.151088 | 0.657424 | 0.348058 | 0.255665 | 0.280754 |
| 4000 | 0.330588 | 0.151014 | 0.657328 | 0.348003 | 0.254858 | 0.278533 |

- **F_S1**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.209; GPU tổng max khi train 4337.0 MiB; torch reserved 3148 MiB; clip_frac 0.0

monitor.csv (F_S1):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.506764 | 0.636221 | 0.574802 | 3.166667 | 0.226896 | 21.813974 | 0.587872 | 17.468678 |
| 2000 | 0.533692 | 0.606820 | 0.629104 | 4.166667 | 0.219530 | 21.361308 | 0.602158 | 22.287683 |
| 3000 | 0.513633 | 0.674776 | 0.635563 | 2.166667 | 0.220519 | 21.948126 | 0.612326 | 21.374238 |
| 4000 | 0.520891 | 0.688665 | 0.598437 | 3.083333 | 0.219997 | 22.133783 | 0.612161 | 20.717191 |

select.csv (F_S1):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora | 0.472835 | 0.579689 | 0.586512 | 3.333333 | 0.224771 | 23.489140 | 0.623164 | 18.340590 | 0.020036 |

val_loss.csv (F_S1, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656086 | 0.258483 | 0.060519 | 0.002670 |
| 1000 | 0.158292 | 0.158292 | 0.635887 | 0.239157 | 0.055432 | 0.002434 |
| 2000 | 0.157599 | 0.157599 | 0.634418 | 0.237882 | 0.055008 | 0.002398 |
| 3000 | 0.157416 | 0.157416 | 0.633815 | 0.237654 | 0.054895 | 0.002379 |
| 4000 | 0.157287 | 0.157287 | 0.633472 | 0.237384 | 0.054855 | 0.002374 |

- **F_S2**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.208; GPU tổng max khi train 4335.0 MiB; torch reserved 3148 MiB; clip_frac 0.0

monitor.csv (F_S2):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.444103 | 0.509101 | 0.526145 | 4.166667 | 0.239412 | 20.080101 | 0.578801 | 24.329220 |
| 2000 | 0.477680 | 0.545590 | 0.599539 | 4.000000 | 0.235107 | 21.764480 | 0.577883 | 19.762517 |
| 3000 | 0.505190 | 0.599657 | 0.652104 | 3.416667 | 0.225199 | 21.501590 | 0.606700 | 21.266710 |
| 4000 | 0.515373 | 0.588497 | 0.646018 | 3.500000 | 0.222108 | 21.824142 | 0.602001 | 20.115421 |

select.csv (F_S2):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora | 0.474588 | 0.549258 | 0.616781 | 3.400000 | 0.226971 | 23.192205 | 0.614412 | 17.619517 | 0.015165 |

val_loss.csv (F_S2, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656085 | 0.258482 | 0.060519 | 0.002670 |
| 1000 | 0.158095 | 0.158095 | 0.636139 | 0.238624 | 0.055275 | 0.002401 |
| 2000 | 0.157458 | 0.157458 | 0.633896 | 0.237564 | 0.055080 | 0.002374 |
| 3000 | 0.157285 | 0.157285 | 0.633475 | 0.237386 | 0.054860 | 0.002364 |
| 4000 | 0.157276 | 0.157276 | 0.633460 | 0.237371 | 0.054860 | 0.002363 |

### I1: val30, trung bình (256 px; DDIM100, CFG 3.5/1.5, khởi tạo tối)

| model | pearson | hot_frac | hot_precision | false_hot/img | DISTS | LPIPS | PSNR | SSIM | mean_int | KID |
|---|---|---|---|---|---|---|---|---|---|---|
| I1 | 0.5007 | 0.5925 | 0.6321 | 3.4667 | 0.2240 | 0.2993 | 22.8064 | 0.6302 | 20.9376 | 0.0109 |
| B0_s6000 | 0.4809 | 0.5715 | 0.6401 | 3.4333 | 0.2333 | 0.3065 | 22.5444 | 0.6091 | 18.9896 | 0.0171 |
| TherA_VLM4b_ | 0.4357 | 0.5492 | 0.5417 | 5.9333 | 0.2225 | 0.2842 | 23.7579 | 0.6149 | 14.2939 | 0.0102 |
| TherA_NIGHT_ | 0.3401 | 0.4869 | 0.4829 | 7.5333 | 0.2487 | 0.3329 | 22.2629 | 0.5826 | 18.7428 | 0.0502 |
| BL_RGBgray | 0.0858 | 0.3571 | 0.4415 | 6.1000 | 0.2833 | 0.4464 | 17.4704 | 0.4728 | 27.7161 | 0.0581 |
| BL_RGBgray_i | -0.0858 | 0.3005 | nan | 0.0000 | 0.4440 | 0.8259 | 1.6119 | 0.0845 | 227.2839 | 0.1739 |
| BL_GTmean | nan | 0.0000 | nan | 0.0000 | 0.6297 | 0.6078 | 24.2789 | 0.6820 | 19.0000 | 0.6499 |

### Bảng paired tự động (D4, D5)

#### Tổng hợp mọi run có select@4000 (val30, n = 30): trung bình và paired Δ so với B0@4000

Mỗi ô Δ: trung bình Δ = run − B0@4000 [CI 95%]; ▲ = tốt hơn rõ, ▼ = kém hơn rõ (theo hướng tốt của metric), không dấu = CI chứa 0. E6 sinh ảnh với cache VLM từng ảnh; E7 dùng protocol E7 (khởi tạo chuẩn, rescale 0.7); còn lại DDIM100, CFG 3.5/1.5, khởi tạo tối, NIGHT. E3b = F_s0; F_S1/F_S2 = F với seed train 1/2.

Cột **vượt dao động seed?**: metric có |Δ so với B0@4000| > range seed của F (max − min trung bình của 3 seed F: F_s0, F_s1, F_s2); † trong ô Δ = vượt. Đây là thước đo thô (B0 chỉ có 1 seed; range của 3 seed là ước lượng dao động rất thô); không thay luật R2.

| run | pearson | hot_frac | hot_precision | false_hot_per_img | dists | lpips | Δ pearson | Δ hot_frac | Δ hot_precision | Δ false_hot_per_img | Δ dists | Δ lpips | vượt dao động seed? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B0 | 0.4667 | 0.5200 | 0.5785 | 3.700 | 0.2308 | 0.3061 | — | — | — | — | — | — | — |
| E1 | 0.4688 | 0.5385 | 0.6180 | 3.433 | 0.2316 | 0.3011 | +0.002 [-0.013, +0.021] | +0.019 [-0.027, +0.064] | +0.039 [-0.026, +0.103] † | -0.267 [-0.867, +0.400] | +0.001 [-0.005, +0.007] | -0.005 [-0.012, +0.002] | hot_precision |
| E2 | 0.4645 | 0.5100 | 0.6267 | 3.500 | 0.2332 | 0.3050 | -0.002 [-0.018, +0.016] | -0.010 [-0.059, +0.041] | +0.048 [-0.004, +0.103] † | -0.200 [-0.800, +0.400] | +0.002 [-0.003, +0.008] | -0.001 [-0.008, +0.006] | hot_precision |
| E3a | 0.4362 | 0.4975 | 0.5682 | 4.100 | 0.2373 | 0.2986 | -0.030 [-0.053, -0.006] ▼ † | -0.022 [-0.080, +0.034] | -0.010 [-0.075, +0.049] | +0.400 [-0.333, +1.267] † | +0.006 [-0.001, +0.014] † | -0.008 [-0.020, +0.004] | pearson, false_hot_per_img, dists |
| E3b | 0.4829 | 0.5497 | 0.6210 | 3.633 | 0.2298 | 0.2992 | +0.016 [+0.005, +0.028] ▲ | +0.030 [-0.001, +0.064] | +0.042 [-0.013, +0.096] | -0.067 [-0.700, +0.633] | -0.001 [-0.006, +0.004] | -0.007 [-0.013, -0.000] ▲ | — |
| F_S1 | 0.4728 | 0.5797 | 0.5865 | 3.333 | 0.2248 | 0.2964 | +0.006 [-0.007, +0.019] | +0.060 [+0.013, +0.106] ▲ | +0.008 [-0.067, +0.080] | -0.367 [-1.067, +0.433] | -0.006 [-0.013, +0.000] | -0.010 [-0.017, -0.003] ▲ | — |
| F_S2 | 0.4746 | 0.5493 | 0.6168 | 3.400 | 0.2270 | 0.2916 | +0.008 [-0.004, +0.020] | +0.029 [-0.017, +0.077] | +0.038 [-0.025, +0.099] | -0.300 [-1.100, +0.467] | -0.004 [-0.011, +0.003] | -0.015 [-0.024, -0.007] ▲ | — |
| E6 | 0.4813 | 0.5401 | 0.5922 | 3.567 | 0.2307 | 0.2973 | +0.015 [-0.022, +0.061] † | +0.020 [-0.027, +0.069] | +0.014 [-0.054, +0.087] | -0.133 [-1.033, +0.733] | -0.000 [-0.008, +0.007] | -0.009 [-0.017, -0.001] ▲ † | pearson, lpips |
| E7 | 0.4538 | 0.5197 | 0.5511 | 4.067 | 0.2481 | 0.3351 | -0.013 [-0.044, +0.025] † | -0.000 [-0.047, +0.049] | -0.026 [-0.104, +0.056] | +0.367 [-0.700, +1.500] † | +0.017 [+0.005, +0.029] ▼ † | +0.029 [+0.010, +0.047] ▼ † | pearson, false_hot_per_img, dists, lpips |
| DAY | 0.3200 | 0.4328 | 0.5230 | 4.733 | 0.2634 | 0.3393 | -0.147 [-0.189, -0.107] ▼ † | -0.087 [-0.185, -0.001] ▼ † | -0.056 [-0.152, +0.040] † | +1.033 [-0.033, +2.133] † | +0.033 [+0.017, +0.048] ▼ † | +0.033 [+0.014, +0.053] ▼ † | pearson, hot_frac, hot_precision, false_hot_per_img, dists, lpips |
| E4 | - | - | - | - | - | - | - | - | - | - | - | - | - |  ← chưa có select 4000

Range seed F: pearson 0.0101; hot_frac 0.0304; hot_precision 0.0345; false_hot_per_img 0.3000; dists 0.0050; lpips 0.0077


#### Bảng seed của F (val30, n = 30, select@4000; F_s0 = runs\E3b, F_s1 = runs\F_S1, F_s2 = runs\F_S2)

Cùng protocol (DDIM100, CFG 3.5/1.5, khởi tạo tối, NIGHT, seed inference 42); chỉ seed train khác (luồng dữ liệu + khởi tạo LoRA). sd = độ lệch chuẩn của 3 trung bình seed (ddof 1); range = max − min. Paired: CI bootstrap theo ảnh.

| metric | F_s0 | F_s1 | F_s2 | mean ± sd | range |
|---|---|---|---|---|---|
| pearson | 0.4829 | 0.4728 | 0.4746 | 0.4768 ± 0.0054 | 0.0101 |
| hot_frac | 0.5497 | 0.5797 | 0.5493 | 0.5595 ± 0.0175 | 0.0304 |
| hot_precision | 0.6210 | 0.5865 | 0.6168 | 0.6081 ± 0.0188 | 0.0345 |
| false_hot_per_img | 3.6333 | 3.3333 | 3.4000 | 3.4556 ± 0.1575 | 0.3000 |
| dists | 0.2298 | 0.2248 | 0.2270 | 0.2272 ± 0.0025 | 0.0050 |
| lpips | 0.2992 | 0.2964 | 0.2916 | 0.2957 ± 0.0039 | 0.0077 |
| psnr | 23.2425 | 23.4891 | 23.1922 | 23.3080 ± 0.1589 | 0.2969 |
| ssim | 0.6147 | 0.6232 | 0.6144 | 0.6174 ± 0.0050 | 0.0088 |
| mean_int | 18.0793 | 18.3406 | 17.6195 | 18.0131 ± 0.3651 | 0.7211 |

**F_s1 − F_s0 (chỉ khác seed train)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0101 | [-0.0256, +0.0038] | 0.40 | CI contains 0 |
| hot_frac | 30 | +0.0300 | [-0.0104, +0.0720] | 0.30 | CI contains 0 |
| hot_precision | 30 | -0.0345 | [-0.0995, +0.0293] | 0.37 | CI contains 0 |
| false_hot_per_img | 30 | -0.3000 | [-1.0333, +0.3667] | 0.30 | CI contains 0 |
| dists | 30 | -0.0050 | [-0.0094, -0.0007] | 0.37 | better |
| lpips | 30 | -0.0028 | [-0.0108, +0.0051] | 0.43 | CI contains 0 |
| psnr | 30 | +0.2466 | [-0.0484, +0.5711] | 0.60 | CI contains 0 |
| ssim | 30 | +0.0085 | [+0.0002, +0.0175] | 0.67 | better |
| mean_int | 30 | +0.2613 | [-0.3621, +0.8089] | 0.57 |  |

**F_s2 − F_s0 (chỉ khác seed train)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0083 | [-0.0206, +0.0037] | 0.43 | CI contains 0 |
| hot_frac | 30 | -0.0004 | [-0.0451, +0.0432] | 0.30 | CI contains 0 |
| hot_precision | 30 | -0.0042 | [-0.0613, +0.0562] | 0.47 | CI contains 0 |
| false_hot_per_img | 30 | -0.2333 | [-1.0333, +0.5667] | 0.27 | CI contains 0 |
| dists | 30 | -0.0028 | [-0.0077, +0.0019] | 0.40 | CI contains 0 |
| lpips | 30 | -0.0077 | [-0.0153, -0.0009] | 0.33 | better |
| psnr | 30 | -0.0503 | [-0.3695, +0.2660] | 0.43 | CI contains 0 |
| ssim | 30 | -0.0003 | [-0.0111, +0.0111] | 0.40 | CI contains 0 |
| mean_int | 30 | -0.4598 | [-1.2128, +0.3035] | 0.33 |  |

**F_s2 − F_s1 (chỉ khác seed train)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0018 | [-0.0111, +0.0152] | 0.63 | CI contains 0 |
| hot_frac | 30 | -0.0304 | [-0.0797, +0.0208] | 0.20 | CI contains 0 |
| hot_precision | 30 | +0.0303 | [-0.0303, +0.0895] | 0.53 | CI contains 0 |
| false_hot_per_img | 30 | +0.0667 | [-0.5667, +0.7333] | 0.43 | CI contains 0 |
| dists | 30 | +0.0022 | [-0.0028, +0.0072] | 0.53 | CI contains 0 |
| lpips | 30 | -0.0049 | [-0.0143, +0.0037] | 0.47 | CI contains 0 |
| psnr | 30 | -0.2969 | [-0.6409, +0.0331] | 0.37 | CI contains 0 |
| ssim | 30 | -0.0088 | [-0.0189, +0.0008] | 0.40 | CI contains 0 |
| mean_int | 30 | -0.7211 | [-1.4373, +0.0306] | 0.30 |  |


#### D4: val30 paired per-image (n = 30; DDIM100, CFG 3.5/1.5, dark init trừ E7 = protocol E7)

Δ = A − B trên từng ảnh; CI bootstrap theo ảnh. 'better/worse' chỉ khi CI không chứa 0. Không dùng để chọn gì ngoài luật đã định.

**B0@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1266 | [+0.0824, +0.1664] | 0.93 | better |
| hot_frac | 30 | +0.0331 | [-0.0397, +0.1095] | 0.37 | CI contains 0 |
| hot_precision | 30 | +0.0956 | [-0.0028, +0.1894] | 0.63 | CI contains 0 |
| false_hot_per_img | 30 | -3.8333 | [-5.6333, -2.0333] | 0.20 | better |
| dists | 30 | -0.0179 | [-0.0285, -0.0059] | 0.23 | better |
| lpips | 30 | -0.0268 | [-0.0430, -0.0080] | 0.17 | better |
| psnr | 30 | +0.4420 | [-0.2257, +1.1009] | 0.60 | CI contains 0 |
| ssim | 30 | +0.0388 | [+0.0181, +0.0599] | 0.77 | better |
| mean_int | 30 | +1.1652 | [-0.0607, +2.3992] | 0.57 |  |

**B0@6000 (ckpt chọn, D1) − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1408 | [+0.1041, +0.1757] | 0.93 | better |
| hot_frac | 30 | +0.0846 | [+0.0168, +0.1576] | 0.47 | better |
| hot_precision | 30 | +0.1571 | [+0.0768, +0.2387] | 0.73 | better |
| false_hot_per_img | 30 | -4.1000 | [-5.7008, -2.5000] | 0.20 | better |
| dists | 30 | -0.0154 | [-0.0242, -0.0054] | 0.23 | better |
| lpips | 30 | -0.0264 | [-0.0412, -0.0109] | 0.20 | better |
| psnr | 30 | +0.2815 | [-0.3797, +0.9221] | 0.53 | CI contains 0 |
| ssim | 30 | +0.0265 | [+0.0048, +0.0481] | 0.70 | better |
| mean_int | 30 | +0.2468 | [-0.9769, +1.4973] | 0.43 |  |

### I1 (chỉ inference): B0 step 6000 + cache VLM night per-image + khởi tạo tối, val30

**I1 − B0@6000 (palette NIGHT)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0198 | [-0.0095, +0.0585] | 0.60 | CI contains 0 |
| hot_frac | 30 | +0.0210 | [-0.0221, +0.0623] | 0.33 | CI contains 0 |
| hot_precision | 30 | -0.0080 | [-0.0691, +0.0551] | 0.40 | CI contains 0 |
| false_hot_per_img | 30 | +0.0333 | [-0.7667, +0.7667] | 0.37 | CI contains 0 |
| dists | 30 | -0.0093 | [-0.0169, -0.0026] | 0.23 | better |
| lpips | 30 | -0.0072 | [-0.0166, +0.0015] | 0.40 | CI contains 0 |
| psnr | 30 | +0.2620 | [-0.1999, +0.7527] | 0.63 | CI contains 0 |
| ssim | 30 | +0.0210 | [+0.0046, +0.0364] | 0.77 | better |
| mean_int | 30 | +1.9479 | [+0.9370, +2.9277] | 0.73 |  |

**I1 − VLM night + dk (model gốc)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0650 | [+0.0309, +0.0978] | 0.87 | better |
| hot_frac | 30 | +0.0433 | [-0.0134, +0.1061] | 0.40 | CI contains 0 |
| hot_precision | 30 | +0.0904 | [+0.0127, +0.1682] | 0.70 | better |
| false_hot_per_img | 30 | -2.4667 | [-3.6667, -1.3000] | 0.20 | better |
| dists | 30 | +0.0015 | [-0.0078, +0.0108] | 0.53 | CI contains 0 |
| lpips | 30 | +0.0151 | [+0.0023, +0.0285] | 0.60 | worse |
| psnr | 30 | -0.9515 | [-1.6955, -0.2322] | 0.37 | worse |
| ssim | 30 | +0.0153 | [-0.0091, +0.0384] | 0.67 | CI contains 0 |
| mean_int | 30 | +6.6436 | [+5.1797, +8.0412] | 0.93 |  |

**I1 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1606 | [+0.1195, +0.2040] | 0.93 | better |
| hot_frac | 30 | +0.1056 | [+0.0448, +0.1653] | 0.57 | better |
| hot_precision | 30 | +0.1492 | [+0.0655, +0.2308] | 0.70 | better |
| false_hot_per_img | 30 | -4.0667 | [-5.6342, -2.4333] | 0.17 | better |
| dists | 30 | -0.0247 | [-0.0341, -0.0153] | 0.20 | better |
| lpips | 30 | -0.0336 | [-0.0486, -0.0162] | 0.23 | better |
| psnr | 30 | +0.5436 | [+0.0271, +1.0552] | 0.63 | better |
| ssim | 30 | +0.0476 | [+0.0276, +0.0664] | 0.83 | better |
| mean_int | 30 | +2.1947 | [+0.7836, +3.6401] | 0.60 |  |

### DAY

**DAY@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.1467 | [-0.1890, -0.1069] | 0.03 | worse |
| hot_frac | 30 | -0.0872 | [-0.1852, -0.0006] | 0.27 | worse |
| hot_precision | 30 | -0.0555 | [-0.1523, +0.0399] | 0.33 | CI contains 0 |
| false_hot_per_img | 30 | +1.0333 | [-0.0333, +2.1333] | 0.60 | CI contains 0 |
| dists | 30 | +0.0326 | [+0.0174, +0.0479] | 0.83 | worse |
| lpips | 30 | +0.0332 | [+0.0140, +0.0525] | 0.70 | worse |
| psnr | 30 | +0.0212 | [-0.6382, +0.7563] | 0.40 | CI contains 0 |
| ssim | 30 | -0.0170 | [-0.0338, +0.0008] | 0.37 | CI contains 0 |
| mean_int | 30 | -2.3515 | [-3.7554, -0.9306] | 0.27 |  |

**DAY@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0201 | [-0.0707, +0.0275] | 0.50 | CI contains 0 |
| hot_frac | 30 | -0.0541 | [-0.1494, +0.0314] | 0.33 | CI contains 0 |
| hot_precision | 30 | +0.0400 | [-0.0393, +0.1165] | 0.63 | CI contains 0 |
| false_hot_per_img | 30 | -2.8000 | [-4.3000, -1.2667] | 0.23 | better |
| dists | 30 | +0.0147 | [-0.0021, +0.0362] | 0.60 | CI contains 0 |
| lpips | 30 | +0.0064 | [-0.0158, +0.0307] | 0.50 | CI contains 0 |
| psnr | 30 | +0.4631 | [+0.0155, +0.9476] | 0.57 | better |
| ssim | 30 | +0.0218 | [-0.0035, +0.0471] | 0.60 | CI contains 0 |
| mean_int | 30 | -1.1862 | [-2.5443, +0.1463] | 0.30 |  |

### E1

**E1@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0021 | [-0.0133, +0.0206] | 0.33 | CI contains 0 |
| hot_frac | 30 | +0.0185 | [-0.0268, +0.0643] | 0.33 | CI contains 0 |
| hot_precision | 30 | +0.0395 | [-0.0257, +0.1034] | 0.43 | CI contains 0 |
| false_hot_per_img | 30 | -0.2667 | [-0.8675, +0.4000] | 0.20 | CI contains 0 |
| dists | 30 | +0.0008 | [-0.0054, +0.0067] | 0.57 | CI contains 0 |
| lpips | 30 | -0.0050 | [-0.0122, +0.0025] | 0.37 | CI contains 0 |
| psnr | 30 | +0.6705 | [+0.2825, +1.0809] | 0.67 | better |
| ssim | 30 | -0.0236 | [-0.0392, -0.0086] | 0.33 | worse |
| mean_int | 30 | -3.0131 | [-3.6184, -2.3729] | 0.03 |  |

**E1@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1288 | [+0.0926, +0.1631] | 0.90 | better |
| hot_frac | 30 | +0.0516 | [-0.0141, +0.1230] | 0.47 | CI contains 0 |
| hot_precision | 30 | +0.1351 | [+0.0420, +0.2238] | 0.67 | better |
| false_hot_per_img | 30 | -4.1000 | [-5.9000, -2.3000] | 0.20 | better |
| dists | 30 | -0.0171 | [-0.0270, -0.0057] | 0.27 | better |
| lpips | 30 | -0.0317 | [-0.0475, -0.0141] | 0.17 | better |
| psnr | 30 | +1.1125 | [+0.5386, +1.7304] | 0.73 | better |
| ssim | 30 | +0.0152 | [-0.0105, +0.0417] | 0.63 | CI contains 0 |
| mean_int | 30 | -1.8479 | [-2.9773, -0.7556] | 0.30 |  |

### E2

**E2@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0022 | [-0.0178, +0.0159] | 0.50 | CI contains 0 |
| hot_frac | 30 | -0.0099 | [-0.0588, +0.0407] | 0.30 | CI contains 0 |
| hot_precision | 30 | +0.0482 | [-0.0040, +0.1030] | 0.50 | CI contains 0 |
| false_hot_per_img | 30 | -0.2000 | [-0.8000, +0.4000] | 0.30 | CI contains 0 |
| dists | 30 | +0.0024 | [-0.0034, +0.0079] | 0.60 | CI contains 0 |
| lpips | 30 | -0.0011 | [-0.0079, +0.0058] | 0.60 | CI contains 0 |
| psnr | 30 | +0.6046 | [+0.2229, +1.0299] | 0.63 | better |
| ssim | 30 | -0.0313 | [-0.0483, -0.0153] | 0.30 | worse |
| mean_int | 30 | -2.7331 | [-3.4493, -2.0541] | 0.03 |  |

**E2@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1244 | [+0.0854, +0.1615] | 0.90 | better |
| hot_frac | 30 | +0.0231 | [-0.0440, +0.0898] | 0.40 | CI contains 0 |
| hot_precision | 30 | +0.1438 | [+0.0592, +0.2263] | 0.67 | better |
| false_hot_per_img | 30 | -4.0333 | [-5.7667, -2.3333] | 0.20 | better |
| dists | 30 | -0.0155 | [-0.0254, -0.0043] | 0.23 | better |
| lpips | 30 | -0.0279 | [-0.0431, -0.0099] | 0.17 | better |
| psnr | 30 | +1.0466 | [+0.5346, +1.5637] | 0.70 | better |
| ssim | 30 | +0.0075 | [-0.0184, +0.0341] | 0.60 | CI contains 0 |
| mean_int | 30 | -1.5679 | [-2.6285, -0.5586] | 0.33 |  |

### E3a

**E3a@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0305 | [-0.0527, -0.0062] | 0.30 | worse |
| hot_frac | 30 | -0.0225 | [-0.0796, +0.0337] | 0.30 | CI contains 0 |
| hot_precision | 30 | -0.0103 | [-0.0754, +0.0487] | 0.53 | CI contains 0 |
| false_hot_per_img | 30 | +0.4000 | [-0.3333, +1.2667] | 0.37 | CI contains 0 |
| dists | 30 | +0.0065 | [-0.0012, +0.0138] | 0.60 | CI contains 0 |
| lpips | 30 | -0.0075 | [-0.0202, +0.0041] | 0.47 | CI contains 0 |
| psnr | 30 | +0.5383 | [+0.0453, +1.0964] | 0.60 | better |
| ssim | 30 | -0.0407 | [-0.0595, -0.0207] | 0.23 | worse |
| mean_int | 30 | -4.5473 | [-5.3035, -3.7496] | 0.03 |  |

**E3a@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0962 | [+0.0635, +0.1285] | 0.90 | better |
| hot_frac | 30 | +0.0106 | [-0.0591, +0.0805] | 0.33 | CI contains 0 |
| hot_precision | 30 | +0.0852 | [-0.0105, +0.1762] | 0.57 | CI contains 0 |
| false_hot_per_img | 30 | -3.4333 | [-5.1667, -1.7000] | 0.23 | better |
| dists | 30 | -0.0114 | [-0.0209, -0.0004] | 0.33 | better |
| lpips | 30 | -0.0343 | [-0.0498, -0.0178] | 0.17 | better |
| psnr | 30 | +0.9802 | [+0.3367, +1.6480] | 0.63 | better |
| ssim | 30 | -0.0019 | [-0.0302, +0.0277] | 0.57 | CI contains 0 |
| mean_int | 30 | -3.3821 | [-4.4433, -2.3529] | 0.13 |  |

### E3b

**E3b@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0162 | [+0.0048, +0.0283] | 0.67 | better |
| hot_frac | 30 | +0.0297 | [-0.0008, +0.0639] | 0.27 | CI contains 0 |
| hot_precision | 30 | +0.0425 | [-0.0125, +0.0955] | 0.53 | CI contains 0 |
| false_hot_per_img | 30 | -0.0667 | [-0.7000, +0.6333] | 0.37 | CI contains 0 |
| dists | 30 | -0.0010 | [-0.0057, +0.0037] | 0.50 | CI contains 0 |
| lpips | 30 | -0.0069 | [-0.0133, -0.0005] | 0.33 | better |
| psnr | 30 | +0.5377 | [+0.2709, +0.8083] | 0.80 | better |
| ssim | 30 | -0.0067 | [-0.0185, +0.0047] | 0.50 | CI contains 0 |
| mean_int | 30 | -1.8287 | [-2.5379, -1.1344] | 0.10 |  |

**E3b@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1428 | [+0.1045, +0.1795] | 0.90 | better |
| hot_frac | 30 | +0.0628 | [-0.0006, +0.1277] | 0.47 | CI contains 0 |
| hot_precision | 30 | +0.1380 | [+0.0457, +0.2212] | 0.70 | better |
| false_hot_per_img | 30 | -3.9000 | [-5.6333, -2.1000] | 0.23 | better |
| dists | 30 | -0.0189 | [-0.0280, -0.0089] | 0.23 | better |
| lpips | 30 | -0.0336 | [-0.0489, -0.0170] | 0.17 | better |
| psnr | 30 | +0.9797 | [+0.4171, +1.5103] | 0.73 | better |
| ssim | 30 | +0.0321 | [+0.0108, +0.0552] | 0.70 | better |
| mean_int | 30 | -0.6635 | [-1.6630, +0.3785] | 0.43 |  |

_E4: chưa có select 4000._

### E6

**E6@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0146 | [-0.0224, +0.0607] | 0.47 | CI contains 0 |
| hot_frac | 30 | +0.0201 | [-0.0268, +0.0685] | 0.30 | CI contains 0 |
| hot_precision | 30 | +0.0137 | [-0.0544, +0.0874] | 0.47 | CI contains 0 |
| false_hot_per_img | 30 | -0.1333 | [-1.0333, +0.7333] | 0.43 | CI contains 0 |
| dists | 30 | -0.0001 | [-0.0077, +0.0072] | 0.53 | CI contains 0 |
| lpips | 30 | -0.0088 | [-0.0173, -0.0011] | 0.47 | better |
| psnr | 30 | +0.2076 | [-0.4408, +0.8178] | 0.53 | CI contains 0 |
| ssim | 30 | -0.0212 | [-0.0386, -0.0043] | 0.33 | worse |
| mean_int | 30 | -2.4231 | [-3.5182, -1.2335] | 0.27 |  |

**E6@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1412 | [+0.1031, +0.1827] | 0.93 | better |
| hot_frac | 30 | +0.0532 | [-0.0161, +0.1216] | 0.40 | CI contains 0 |
| hot_precision | 30 | +0.1092 | [+0.0309, +0.1836] | 0.67 | better |
| false_hot_per_img | 30 | -3.9667 | [-5.5000, -2.4333] | 0.20 | better |
| dists | 30 | -0.0180 | [-0.0250, -0.0101] | 0.27 | better |
| lpips | 30 | -0.0355 | [-0.0515, -0.0173] | 0.17 | better |
| psnr | 30 | +0.6495 | [+0.0673, +1.2139] | 0.70 | better |
| ssim | 30 | +0.0176 | [-0.0091, +0.0434] | 0.63 | CI contains 0 |
| mean_int | 30 | -1.2578 | [-2.5393, +0.0843] | 0.30 |  |

**E6@4000 − I1**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0193 | [-0.0370, +0.0005] | 0.23 | CI contains 0 |
| hot_frac | 30 | -0.0524 | [-0.1077, -0.0004] | 0.10 | worse |
| hot_precision | 30 | -0.0399 | [-0.1105, +0.0293] | 0.40 | CI contains 0 |
| false_hot_per_img | 30 | +0.1000 | [-0.5333, +0.7333] | 0.40 | CI contains 0 |
| dists | 30 | +0.0068 | [+0.0009, +0.0125] | 0.63 | worse |
| lpips | 30 | -0.0019 | [-0.0129, +0.0081] | 0.50 | CI contains 0 |
| psnr | 30 | +0.1060 | [-0.3387, +0.5940] | 0.47 | CI contains 0 |
| ssim | 30 | -0.0300 | [-0.0527, -0.0066] | 0.33 | worse |
| mean_int | 30 | -3.4525 | [-4.3899, -2.4517] | 0.10 |  |

**E6@4000 − VLM night + dk (model gốc)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0457 | [+0.0151, +0.0772] | 0.80 | better |
| hot_frac | 30 | -0.0091 | [-0.0708, +0.0504] | 0.30 | CI contains 0 |
| hot_precision | 30 | +0.0505 | [-0.0115, +0.1142] | 0.57 | CI contains 0 |
| false_hot_per_img | 30 | -2.3667 | [-3.6667, -1.1000] | 0.20 | better |
| dists | 30 | +0.0082 | [+0.0007, +0.0156] | 0.60 | worse |
| lpips | 30 | +0.0132 | [+0.0026, +0.0250] | 0.70 | worse |
| psnr | 30 | -0.8455 | [-1.4167, -0.3065] | 0.30 | worse |
| ssim | 30 | -0.0147 | [-0.0310, +0.0019] | 0.37 | CI contains 0 |
| mean_int | 30 | +3.1911 | [+1.8258, +4.6065] | 0.77 |  |

### E7

**E7@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0128 | [-0.0444, +0.0249] | 0.37 | CI contains 0 |
| hot_frac | 30 | -0.0003 | [-0.0467, +0.0487] | 0.20 | CI contains 0 |
| hot_precision | 28 | -0.0261 | [-0.1035, +0.0561] | 0.36 | CI contains 0 |
| false_hot_per_img | 30 | +0.3667 | [-0.7000, +1.5000] | 0.40 | CI contains 0 |
| dists | 30 | +0.0173 | [+0.0050, +0.0295] | 0.77 | worse |
| lpips | 30 | +0.0290 | [+0.0101, +0.0472] | 0.73 | worse |
| psnr | 30 | -2.6477 | [-3.6268, -1.7549] | 0.17 | worse |
| ssim | 30 | -0.0672 | [-0.1010, -0.0344] | 0.23 | worse |
| mean_int | 30 | +10.8402 | [+7.0697, +15.6288] | 0.97 |  |

**E7@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1138 | [+0.0709, +0.1568] | 0.87 | better |
| hot_frac | 30 | +0.0328 | [-0.0384, +0.1020] | 0.43 | CI contains 0 |
| hot_precision | 28 | +0.0694 | [-0.0170, +0.1561] | 0.61 | CI contains 0 |
| false_hot_per_img | 30 | -3.4667 | [-5.1333, -1.7667] | 0.30 | better |
| dists | 30 | -0.0005 | [-0.0103, +0.0097] | 0.43 | CI contains 0 |
| lpips | 30 | +0.0022 | [-0.0186, +0.0246] | 0.53 | CI contains 0 |
| psnr | 30 | -2.2058 | [-3.2156, -1.2441] | 0.30 | worse |
| ssim | 30 | -0.0284 | [-0.0647, +0.0073] | 0.43 | CI contains 0 |
| mean_int | 30 | +12.0054 | [+7.8239, +17.3133] | 0.93 |  |

### F_S1

**F_S1@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0061 | [-0.0068, +0.0186] | 0.57 | CI contains 0 |
| hot_frac | 30 | +0.0597 | [+0.0135, +0.1057] | 0.43 | better |
| hot_precision | 30 | +0.0080 | [-0.0675, +0.0802] | 0.47 | CI contains 0 |
| false_hot_per_img | 30 | -0.3667 | [-1.0667, +0.4333] | 0.30 | CI contains 0 |
| dists | 30 | -0.0060 | [-0.0129, +0.0002] | 0.47 | CI contains 0 |
| lpips | 30 | -0.0096 | [-0.0175, -0.0026] | 0.33 | better |
| psnr | 30 | +0.7843 | [+0.4379, +1.1878] | 0.70 | better |
| ssim | 30 | +0.0018 | [-0.0112, +0.0155] | 0.60 | CI contains 0 |
| mean_int | 30 | -1.5675 | [-2.4231, -0.7848] | 0.40 |  |

**F_S1@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1327 | [+0.0901, +0.1730] | 0.93 | better |
| hot_frac | 30 | +0.0928 | [+0.0218, +0.1669] | 0.53 | better |
| hot_precision | 30 | +0.1036 | [+0.0079, +0.1990] | 0.60 | better |
| false_hot_per_img | 30 | -4.2000 | [-5.9333, -2.5333] | 0.20 | better |
| dists | 30 | -0.0239 | [-0.0326, -0.0139] | 0.23 | better |
| lpips | 30 | -0.0364 | [-0.0520, -0.0182] | 0.13 | better |
| psnr | 30 | +1.2263 | [+0.6915, +1.7758] | 0.80 | better |
| ssim | 30 | +0.0406 | [+0.0177, +0.0641] | 0.70 | better |
| mean_int | 30 | -0.4022 | [-1.3990, +0.5594] | 0.50 |  |

### F_S2

**F_S2@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0079 | [-0.0037, +0.0195] | 0.53 | CI contains 0 |
| hot_frac | 30 | +0.0293 | [-0.0170, +0.0774] | 0.33 | CI contains 0 |
| hot_precision | 30 | +0.0383 | [-0.0246, +0.0993] | 0.57 | CI contains 0 |
| false_hot_per_img | 30 | -0.3000 | [-1.1000, +0.4667] | 0.30 | CI contains 0 |
| dists | 30 | -0.0038 | [-0.0110, +0.0029] | 0.40 | CI contains 0 |
| lpips | 30 | -0.0145 | [-0.0237, -0.0067] | 0.23 | better |
| psnr | 30 | +0.4874 | [+0.1217, +0.9180] | 0.70 | better |
| ssim | 30 | -0.0070 | [-0.0218, +0.0082] | 0.60 | CI contains 0 |
| mean_int | 30 | -2.2885 | [-3.1080, -1.4590] | 0.13 |  |

**F_S2@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1345 | [+0.0911, +0.1746] | 0.90 | better |
| hot_frac | 30 | +0.0624 | [+0.0030, +0.1211] | 0.47 | better |
| hot_precision | 30 | +0.1338 | [+0.0487, +0.2225] | 0.60 | better |
| false_hot_per_img | 30 | -4.1333 | [-5.7667, -2.5658] | 0.20 | better |
| dists | 30 | -0.0217 | [-0.0324, -0.0095] | 0.30 | better |
| lpips | 30 | -0.0413 | [-0.0578, -0.0237] | 0.23 | better |
| psnr | 30 | +0.9293 | [+0.2584, +1.6161] | 0.63 | better |
| ssim | 30 | +0.0318 | [+0.0058, +0.0584] | 0.77 | better |
| mean_int | 30 | -1.1233 | [-2.2386, -0.0135] | 0.37 |  |


#### D5: night152 và night152-clean (report; KHÔNG chọn gì theo night152)

### night152 @ 256 px (n = 152)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| B0_s6000 | 22.262 | 0.6035 | 0.3096 | 0.2360 | 0.0217 | 0.4734 | 0.5801 | 0.6055 | 4.26 |
| ThermalGen | 25.801 | 0.7345 | 0.2401 | 0.1948 | 0.0107 | 0.5681 | 0.5852 | 0.6305 | 3.25 |
| TherA_NIGHT_darkinit | 21.378 | 0.5465 | 0.3550 | 0.2578 | 0.0480 | 0.3246 | 0.4471 | 0.5214 | 6.94 |
| TherA_VLM4b_night_darkinit | 23.572 | 0.6076 | 0.2963 | 0.2250 | 0.0171 | 0.4502 | 0.5778 | 0.5681 | 5.83 |

**night152 @ 256: B0 s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.1489 | [+0.1263, +0.1734] | 0.91 | better |
| hot_frac | 152 | +0.1330 | [+0.1006, +0.1662] | 0.64 | better |
| hot_precision | 147 | +0.0855 | [+0.0489, +0.1230] | 0.71 | better |
| false_hot_per_img | 152 | -2.6842 | [-3.3686, -2.0395] | 0.24 | better |
| dists | 152 | -0.0218 | [-0.0275, -0.0165] | 0.25 | better |
| lpips | 152 | -0.0454 | [-0.0569, -0.0353] | 0.18 | better |
| psnr | 152 | +0.8843 | [+0.3932, +1.4064] | 0.61 | better |
| ssim | 152 | +0.0569 | [+0.0428, +0.0722] | 0.75 | better |
| mean_int | 152 | -3.3003 | [-5.3366, -1.5342] | 0.44 |  |

**night152 @ 256: B0 s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0233 | [+0.0061, +0.0397] | 0.66 | better |
| hot_frac | 152 | +0.0022 | [-0.0308, +0.0359] | 0.38 | CI contains 0 |
| hot_precision | 152 | +0.0374 | [-0.0024, +0.0772] | 0.57 | CI contains 0 |
| false_hot_per_img | 152 | -1.5724 | [-2.1451, -0.9998] | 0.29 | better |
| dists | 152 | +0.0110 | [+0.0068, +0.0155] | 0.65 | worse |
| lpips | 152 | +0.0133 | [+0.0064, +0.0200] | 0.61 | worse |
| psnr | 152 | -1.3103 | [-1.6555, -0.9987] | 0.28 | worse |
| ssim | 152 | -0.0041 | [-0.0139, +0.0056] | 0.51 | CI contains 0 |
| mean_int | 152 | +3.5119 | [+2.7235, +4.3253] | 0.75 |  |

**night152 @ 256: B0 s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0947 | [-0.1224, -0.0659] | 0.29 | worse |
| hot_frac | 152 | -0.0051 | [-0.0511, +0.0367] | 0.40 | CI contains 0 |
| hot_precision | 152 | -0.0250 | [-0.0661, +0.0177] | 0.42 | CI contains 0 |
| false_hot_per_img | 152 | +1.0066 | [+0.5132, +1.4804] | 0.59 | worse |
| dists | 152 | +0.0412 | [+0.0341, +0.0485] | 0.79 | worse |
| lpips | 152 | +0.0695 | [+0.0596, +0.0797] | 0.85 | worse |
| psnr | 152 | -3.5391 | [-3.9862, -3.1185] | 0.07 | worse |
| ssim | 152 | -0.1310 | [-0.1438, -0.1186] | 0.03 | worse |
| mean_int | 152 | +2.3310 | [+1.3140, +3.3609] | 0.68 |  |

### night152-clean @ 256 px (n = 98)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| B0_s6000 | 22.386 | 0.6134 | 0.3087 | 0.2362 | 0.0220 | 0.4846 | 0.5581 | 0.6185 | 3.96 |
| ThermalGen | 25.869 | 0.7280 | 0.2470 | 0.2007 | 0.0101 | 0.5463 | 0.5454 | 0.5970 | 3.53 |
| TherA_NIGHT_darkinit | 21.439 | 0.5551 | 0.3570 | 0.2586 | 0.0480 | 0.3215 | 0.4275 | 0.5163 | 6.90 |
| TherA_VLM4b_night_darkinit | 23.823 | 0.6186 | 0.2926 | 0.2233 | 0.0170 | 0.4661 | 0.5768 | 0.5759 | 5.59 |

**night152-clean @ 256: B0 s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.1630 | [+0.1314, +0.1982] | 0.91 | better |
| hot_frac | 98 | +0.1305 | [+0.0874, +0.1763] | 0.61 | better |
| hot_precision | 94 | +0.1011 | [+0.0487, +0.1492] | 0.76 | better |
| false_hot_per_img | 98 | -2.9388 | [-3.7962, -2.1122] | 0.24 | better |
| dists | 98 | -0.0223 | [-0.0301, -0.0154] | 0.30 | better |
| lpips | 98 | -0.0483 | [-0.0639, -0.0352] | 0.20 | better |
| psnr | 98 | +0.9472 | [+0.2783, +1.6738] | 0.60 | better |
| ssim | 98 | +0.0582 | [+0.0397, +0.0784] | 0.73 | better |
| mean_int | 98 | -4.0053 | [-6.5875, -1.6156] | 0.40 |  |

**night152-clean @ 256: B0 s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0185 | [-0.0047, +0.0408] | 0.66 | CI contains 0 |
| hot_frac | 98 | -0.0187 | [-0.0620, +0.0243] | 0.34 | CI contains 0 |
| hot_precision | 98 | +0.0426 | [-0.0033, +0.0885] | 0.58 | CI contains 0 |
| false_hot_per_img | 98 | -1.6327 | [-2.3367, -0.9184] | 0.30 | better |
| dists | 98 | +0.0129 | [+0.0071, +0.0185] | 0.66 | worse |
| lpips | 98 | +0.0161 | [+0.0072, +0.0251] | 0.65 | worse |
| psnr | 98 | -1.4367 | [-1.8633, -1.0237] | 0.24 | worse |
| ssim | 98 | -0.0053 | [-0.0174, +0.0076] | 0.50 | CI contains 0 |
| mean_int | 98 | +3.4978 | [+2.5302, +4.4732] | 0.74 |  |

**night152-clean @ 256: B0 s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0618 | [-0.0943, -0.0279] | 0.37 | worse |
| hot_frac | 98 | +0.0127 | [-0.0424, +0.0665] | 0.41 | CI contains 0 |
| hot_precision | 98 | +0.0215 | [-0.0267, +0.0704] | 0.46 | CI contains 0 |
| false_hot_per_img | 98 | +0.4286 | [-0.1329, +1.0306] | 0.50 | CI contains 0 |
| dists | 98 | +0.0355 | [+0.0266, +0.0444] | 0.77 | worse |
| lpips | 98 | +0.0617 | [+0.0491, +0.0741] | 0.83 | worse |
| psnr | 98 | -3.4825 | [-4.0509, -2.9152] | 0.09 | worse |
| ssim | 98 | -0.1147 | [-0.1295, -0.0999] | 0.04 | worse |
| mean_int | 98 | +3.0407 | [+1.9026, +4.2023] | 0.67 |  |

### night152 @ 480 px (n = 152) — D8: không báo metric vật nóng ở 480 px

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |
|---|---|---|---|---|---|---|
| B0_s6000 | 22.162 | 0.6210 | 0.3542 | 0.2398 | 0.0224 | 0.4668 |
| ThermalGen | 25.720 | 0.7491 | 0.3402 | 0.2147 | 0.0190 | 0.5640 |
| TherA_NIGHT_darkinit | 21.243 | 0.5634 | 0.4191 | 0.2607 | 0.0475 | 0.3174 |
| TherA_VLM4b_night_darkinit | 23.426 | 0.6233 | 0.3487 | 0.2298 | 0.0174 | 0.4412 |

**night152 @ 480: B0 s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.1494 | [+0.1272, +0.1735] | 0.91 | better |
| dists | 152 | -0.0209 | [-0.0266, -0.0156] | 0.27 | better |
| lpips | 152 | -0.0649 | [-0.0768, -0.0536] | 0.12 | better |
| psnr | 152 | +0.9193 | [+0.4359, +1.4333] | 0.64 | better |
| ssim | 152 | +0.0576 | [+0.0438, +0.0724] | 0.76 | better |
| mean_int | 152 | -3.3027 | [-5.3393, -1.5367] | 0.44 |  |

**night152 @ 480: B0 s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0256 | [+0.0084, +0.0419] | 0.67 | better |
| dists | 152 | +0.0100 | [+0.0056, +0.0145] | 0.61 | worse |
| lpips | 152 | +0.0055 | [-0.0023, +0.0133] | 0.53 | CI contains 0 |
| psnr | 152 | -1.2639 | [-1.6050, -0.9585] | 0.29 | worse |
| ssim | 152 | -0.0024 | [-0.0116, +0.0068] | 0.51 | CI contains 0 |
| mean_int | 152 | +3.5103 | [+2.7216, +4.3236] | 0.75 |  |

**night152 @ 480: B0 s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0971 | [-0.1245, -0.0687] | 0.28 | worse |
| dists | 152 | +0.0251 | [+0.0182, +0.0320] | 0.70 | worse |
| lpips | 152 | +0.0139 | [+0.0029, +0.0253] | 0.55 | worse |
| psnr | 152 | -3.5581 | [-4.0033, -3.1402] | 0.07 | worse |
| ssim | 152 | -0.1281 | [-0.1398, -0.1170] | 0.03 | worse |
| mean_int | 152 | +2.3209 | [+1.3041, +3.3505] | 0.68 |  |

### night152-clean @ 480 px (n = 98) — D8: không báo metric vật nóng ở 480 px

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |
|---|---|---|---|---|---|---|
| B0_s6000 | 22.291 | 0.6322 | 0.3508 | 0.2396 | 0.0226 | 0.4781 |
| ThermalGen | 25.794 | 0.7471 | 0.3422 | 0.2195 | 0.0182 | 0.5425 |
| TherA_NIGHT_darkinit | 21.307 | 0.5735 | 0.4186 | 0.2617 | 0.0468 | 0.3147 |
| TherA_VLM4b_night_darkinit | 23.680 | 0.6356 | 0.3433 | 0.2279 | 0.0172 | 0.4575 |

**night152-clean @ 480: B0 s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.1634 | [+0.1323, +0.1980] | 0.91 | better |
| dists | 98 | -0.0220 | [-0.0297, -0.0150] | 0.29 | better |
| lpips | 98 | -0.0678 | [-0.0841, -0.0535] | 0.12 | better |
| psnr | 98 | +0.9832 | [+0.3206, +1.7037] | 0.61 | better |
| ssim | 98 | +0.0587 | [+0.0411, +0.0778] | 0.74 | better |
| mean_int | 98 | -4.0079 | [-6.5901, -1.6191] | 0.40 |  |

**night152-clean @ 480: B0 s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0207 | [-0.0023, +0.0428] | 0.66 | CI contains 0 |
| dists | 98 | +0.0118 | [+0.0057, +0.0174] | 0.63 | worse |
| lpips | 98 | +0.0075 | [-0.0023, +0.0170] | 0.54 | CI contains 0 |
| psnr | 98 | -1.3889 | [-1.8099, -0.9815] | 0.24 | worse |
| ssim | 98 | -0.0034 | [-0.0145, +0.0078] | 0.49 | CI contains 0 |
| mean_int | 98 | +3.4962 | [+2.5284, +4.4715] | 0.74 |  |

**night152-clean @ 480: B0 s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0643 | [-0.0967, -0.0307] | 0.35 | worse |
| dists | 98 | +0.0201 | [+0.0111, +0.0287] | 0.65 | worse |
| lpips | 98 | +0.0086 | [-0.0051, +0.0228] | 0.50 | CI contains 0 |
| psnr | 98 | -3.5031 | [-4.0758, -2.9415] | 0.09 | worse |
| ssim | 98 | -0.1149 | [-0.1286, -0.1007] | 0.04 | worse |
| mean_int | 98 | +3.0304 | [+1.8918, +4.1923] | 0.67 |  |


#### S4: night152 cho I1 và E7 (report; KHÔNG chọn gì theo night152)

### I1 (B0 s6000 + VLM night per-image + dk)

#### night152 @ 256 px (n = 152)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| I1_s6000 | 22.632 | 0.6129 | 0.3062 | 0.2293 | 0.0166 | 0.4914 | 0.5992 | 0.6119 | 4.05 |
| B0_s6000 | 22.262 | 0.6035 | 0.3096 | 0.2360 | 0.0217 | 0.4734 | 0.5801 | 0.6055 | 4.26 |
| ThermalGen | 25.801 | 0.7345 | 0.2401 | 0.1948 | 0.0107 | 0.5681 | 0.5852 | 0.6305 | 3.25 |
| TherA_NIGHT_darkinit | 21.378 | 0.5465 | 0.3550 | 0.2578 | 0.0480 | 0.3246 | 0.4471 | 0.5214 | 6.94 |
| TherA_VLM4b_night_darkinit | 23.572 | 0.6076 | 0.2963 | 0.2250 | 0.0171 | 0.4502 | 0.5778 | 0.5681 | 5.83 |

**night152 @ 256: I1_s6000 − B0_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0179 | [+0.0062, +0.0299] | 0.59 | better |
| hot_frac | 152 | +0.0191 | [-0.0052, +0.0467] | 0.31 | CI contains 0 |
| hot_precision | 150 | +0.0032 | [-0.0338, +0.0384] | 0.45 | CI contains 0 |
| false_hot_per_img | 152 | -0.2105 | [-0.6513, +0.2632] | 0.39 | CI contains 0 |
| dists | 152 | -0.0067 | [-0.0100, -0.0033] | 0.36 | better |
| lpips | 152 | -0.0035 | [-0.0083, +0.0016] | 0.44 | CI contains 0 |
| psnr | 152 | +0.3703 | [+0.1301, +0.5924] | 0.71 | better |
| ssim | 152 | +0.0094 | [+0.0013, +0.0169] | 0.62 | better |
| mean_int | 152 | +2.2385 | [+1.6887, +2.7873] | 0.72 |  |

**night152 @ 256: I1_s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0412 | [+0.0290, +0.0543] | 0.72 | better |
| hot_frac | 152 | +0.0214 | [-0.0059, +0.0488] | 0.42 | CI contains 0 |
| hot_precision | 150 | +0.0414 | [+0.0047, +0.0767] | 0.53 | better |
| false_hot_per_img | 152 | -1.7829 | [-2.3224, -1.2368] | 0.30 | better |
| dists | 152 | +0.0043 | [+0.0007, +0.0081] | 0.53 | worse |
| lpips | 152 | +0.0099 | [+0.0032, +0.0168] | 0.59 | worse |
| psnr | 152 | -0.9401 | [-1.2198, -0.6591] | 0.39 | worse |
| ssim | 152 | +0.0053 | [-0.0048, +0.0150] | 0.56 | CI contains 0 |
| mean_int | 152 | +5.7503 | [+5.0862, +6.4190] | 0.92 |  |

**night152 @ 256: I1_s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0768 | [-0.1038, -0.0484] | 0.30 | worse |
| hot_frac | 152 | +0.0140 | [-0.0300, +0.0582] | 0.44 | CI contains 0 |
| hot_precision | 150 | -0.0228 | [-0.0662, +0.0210] | 0.44 | CI contains 0 |
| false_hot_per_img | 152 | +0.7961 | [+0.2895, +1.2763] | 0.52 | worse |
| dists | 152 | +0.0345 | [+0.0273, +0.0418] | 0.80 | worse |
| lpips | 152 | +0.0661 | [+0.0551, +0.0771] | 0.84 | worse |
| psnr | 152 | -3.1688 | [-3.5874, -2.7721] | 0.11 | worse |
| ssim | 152 | -0.1216 | [-0.1347, -0.1094] | 0.07 | worse |
| mean_int | 152 | +4.5695 | [+3.5596, +5.5942] | 0.78 |  |

**night152 @ 256: I1_s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.1668 | [+0.1436, +0.1926] | 0.92 | better |
| hot_frac | 152 | +0.1521 | [+0.1165, +0.1909] | 0.59 | better |
| hot_precision | 146 | +0.0872 | [+0.0502, +0.1254] | 0.63 | better |
| false_hot_per_img | 152 | -2.8947 | [-3.6186, -2.1709] | 0.27 | better |
| dists | 152 | -0.0285 | [-0.0343, -0.0233] | 0.20 | better |
| lpips | 152 | -0.0489 | [-0.0604, -0.0384] | 0.19 | better |
| psnr | 152 | +1.2546 | [+0.7966, +1.7597] | 0.72 | better |
| ssim | 152 | +0.0663 | [+0.0532, +0.0811] | 0.82 | better |
| mean_int | 152 | -1.0618 | [-3.0905, +0.6779] | 0.58 |  |

#### night152-clean @ 256 px (n = 98)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| I1_s6000 | 22.741 | 0.6188 | 0.3051 | 0.2287 | 0.0172 | 0.5052 | 0.5965 | 0.6293 | 3.83 |
| B0_s6000 | 22.386 | 0.6134 | 0.3087 | 0.2362 | 0.0220 | 0.4846 | 0.5581 | 0.6185 | 3.96 |
| ThermalGen | 25.869 | 0.7280 | 0.2470 | 0.2007 | 0.0101 | 0.5463 | 0.5454 | 0.5970 | 3.53 |
| TherA_NIGHT_darkinit | 21.439 | 0.5551 | 0.3570 | 0.2586 | 0.0480 | 0.3215 | 0.4275 | 0.5163 | 6.90 |
| TherA_VLM4b_night_darkinit | 23.823 | 0.6186 | 0.2926 | 0.2233 | 0.0170 | 0.4661 | 0.5768 | 0.5759 | 5.59 |

**night152-clean @ 256: I1_s6000 − B0_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0206 | [+0.0050, +0.0371] | 0.61 | better |
| hot_frac | 98 | +0.0384 | [+0.0064, +0.0733] | 0.36 | better |
| hot_precision | 96 | +0.0055 | [-0.0426, +0.0519] | 0.47 | CI contains 0 |
| false_hot_per_img | 98 | -0.1327 | [-0.6939, +0.5003] | 0.41 | CI contains 0 |
| dists | 98 | -0.0076 | [-0.0121, -0.0030] | 0.38 | better |
| lpips | 98 | -0.0036 | [-0.0102, +0.0029] | 0.46 | CI contains 0 |
| psnr | 98 | +0.3547 | [+0.0583, +0.6616] | 0.72 | better |
| ssim | 98 | +0.0055 | [-0.0049, +0.0154] | 0.58 | CI contains 0 |
| mean_int | 98 | +2.4330 | [+1.7468, +3.1182] | 0.73 |  |

**night152-clean @ 256: I1_s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0391 | [+0.0243, +0.0540] | 0.73 | better |
| hot_frac | 98 | +0.0197 | [-0.0132, +0.0553] | 0.43 | CI contains 0 |
| hot_precision | 96 | +0.0494 | [+0.0055, +0.0909] | 0.54 | better |
| false_hot_per_img | 98 | -1.7653 | [-2.4592, -1.0916] | 0.24 | better |
| dists | 98 | +0.0053 | [+0.0009, +0.0098] | 0.55 | worse |
| lpips | 98 | +0.0125 | [+0.0042, +0.0210] | 0.62 | worse |
| psnr | 98 | -1.0820 | [-1.4643, -0.7227] | 0.36 | worse |
| ssim | 98 | +0.0002 | [-0.0125, +0.0128] | 0.51 | CI contains 0 |
| mean_int | 98 | +5.9308 | [+5.0422, +6.7775] | 0.93 |  |

**night152-clean @ 256: I1_s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0411 | [-0.0732, -0.0091] | 0.39 | worse |
| hot_frac | 98 | +0.0511 | [-0.0034, +0.1062] | 0.52 | CI contains 0 |
| hot_precision | 96 | +0.0264 | [-0.0238, +0.0789] | 0.53 | CI contains 0 |
| false_hot_per_img | 98 | +0.2959 | [-0.3061, +0.9084] | 0.44 | CI contains 0 |
| dists | 98 | +0.0279 | [+0.0186, +0.0368] | 0.76 | worse |
| lpips | 98 | +0.0581 | [+0.0443, +0.0714] | 0.82 | worse |
| psnr | 98 | -3.1278 | [-3.6639, -2.6083] | 0.12 | worse |
| ssim | 98 | -0.1092 | [-0.1251, -0.0937] | 0.07 | worse |
| mean_int | 98 | +5.4737 | [+4.3716, +6.5342] | 0.82 |  |

**night152-clean @ 256: I1_s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.1837 | [+0.1517, +0.2181] | 0.94 | better |
| hot_frac | 98 | +0.1689 | [+0.1251, +0.2216] | 0.63 | better |
| hot_precision | 93 | +0.1031 | [+0.0531, +0.1518] | 0.65 | better |
| false_hot_per_img | 98 | -3.0714 | [-3.9388, -2.2143] | 0.26 | better |
| dists | 98 | -0.0299 | [-0.0371, -0.0227] | 0.22 | better |
| lpips | 98 | -0.0519 | [-0.0666, -0.0385] | 0.22 | better |
| psnr | 98 | +1.3019 | [+0.6497, +1.9749] | 0.67 | better |
| ssim | 98 | +0.0637 | [+0.0459, +0.0815] | 0.78 | better |
| mean_int | 98 | -1.5723 | [-4.0939, +0.7797] | 0.56 |  |

#### night152 @ 480 px (n = 152) — D8: không báo metric vật nóng ở 480 px

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |
|---|---|---|---|---|---|---|
| I1_s6000 | 22.524 | 0.6332 | 0.3594 | 0.2341 | 0.0178 | 0.4842 |
| B0_s6000 | 22.162 | 0.6210 | 0.3542 | 0.2398 | 0.0224 | 0.4668 |
| ThermalGen | 25.720 | 0.7491 | 0.3402 | 0.2147 | 0.0190 | 0.5640 |
| TherA_NIGHT_darkinit | 21.243 | 0.5634 | 0.4191 | 0.2607 | 0.0475 | 0.3174 |
| TherA_VLM4b_night_darkinit | 23.426 | 0.6233 | 0.3487 | 0.2298 | 0.0174 | 0.4412 |

**night152 @ 480: I1_s6000 − B0_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0174 | [+0.0059, +0.0292] | 0.59 | better |
| dists | 152 | -0.0056 | [-0.0093, -0.0019] | 0.38 | better |
| lpips | 152 | +0.0053 | [-0.0012, +0.0121] | 0.47 | CI contains 0 |
| psnr | 152 | +0.3622 | [+0.1250, +0.5822] | 0.70 | better |
| ssim | 152 | +0.0122 | [+0.0046, +0.0193] | 0.64 | better |
| mean_int | 152 | +2.2388 | [+1.6890, +2.7874] | 0.72 |  |

**night152 @ 480: I1_s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0430 | [+0.0309, +0.0559] | 0.74 | better |
| dists | 152 | +0.0044 | [+0.0006, +0.0082] | 0.51 | worse |
| lpips | 152 | +0.0107 | [+0.0027, +0.0191] | 0.57 | worse |
| psnr | 152 | -0.9016 | [-1.1755, -0.6272] | 0.40 | worse |
| ssim | 152 | +0.0098 | [+0.0008, +0.0190] | 0.61 | better |
| mean_int | 152 | +5.7491 | [+5.0846, +6.4177] | 0.92 |  |

**night152 @ 480: I1_s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0797 | [-0.1065, -0.0517] | 0.30 | worse |
| dists | 152 | +0.0194 | [+0.0126, +0.0264] | 0.70 | worse |
| lpips | 152 | +0.0192 | [+0.0072, +0.0315] | 0.56 | worse |
| psnr | 152 | -3.1959 | [-3.6086, -2.8062] | 0.09 | worse |
| ssim | 152 | -0.1160 | [-0.1278, -0.1051] | 0.07 | worse |
| mean_int | 152 | +4.5596 | [+3.5498, +5.5839] | 0.78 |  |

**night152 @ 480: I1_s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.1668 | [+0.1440, +0.1923] | 0.94 | better |
| dists | 152 | -0.0265 | [-0.0324, -0.0211] | 0.23 | better |
| lpips | 152 | -0.0597 | [-0.0730, -0.0467] | 0.17 | better |
| psnr | 152 | +1.2815 | [+0.8276, +1.7805] | 0.73 | better |
| ssim | 152 | +0.0698 | [+0.0578, +0.0838] | 0.84 | better |
| mean_int | 152 | -1.0639 | [-3.0929, +0.6753] | 0.58 |  |

#### night152-clean @ 480 px (n = 98) — D8: không báo metric vật nóng ở 480 px

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |
|---|---|---|---|---|---|---|
| I1_s6000 | 22.638 | 0.6404 | 0.3558 | 0.2329 | 0.0179 | 0.4983 |
| B0_s6000 | 22.291 | 0.6322 | 0.3508 | 0.2396 | 0.0226 | 0.4781 |
| ThermalGen | 25.794 | 0.7471 | 0.3422 | 0.2195 | 0.0182 | 0.5425 |
| TherA_NIGHT_darkinit | 21.307 | 0.5735 | 0.4186 | 0.2617 | 0.0468 | 0.3147 |
| TherA_VLM4b_night_darkinit | 23.680 | 0.6356 | 0.3433 | 0.2279 | 0.0172 | 0.4575 |

**night152-clean @ 480: I1_s6000 − B0_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0202 | [+0.0047, +0.0364] | 0.62 | better |
| dists | 98 | -0.0068 | [-0.0116, -0.0019] | 0.38 | better |
| lpips | 98 | +0.0050 | [-0.0034, +0.0135] | 0.46 | CI contains 0 |
| psnr | 98 | +0.3472 | [+0.0550, +0.6492] | 0.71 | better |
| ssim | 98 | +0.0082 | [-0.0015, +0.0175] | 0.57 | CI contains 0 |
| mean_int | 98 | +2.4335 | [+1.7467, +3.1187] | 0.73 |  |

**night152-clean @ 480: I1_s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0409 | [+0.0261, +0.0554] | 0.76 | better |
| dists | 98 | +0.0050 | [+0.0005, +0.0095] | 0.54 | worse |
| lpips | 98 | +0.0125 | [+0.0029, +0.0225] | 0.60 | worse |
| psnr | 98 | -1.0416 | [-1.4183, -0.6895] | 0.37 | worse |
| ssim | 98 | +0.0048 | [-0.0064, +0.0160] | 0.57 | CI contains 0 |
| mean_int | 98 | +5.9297 | [+5.0409, +6.7761] | 0.93 |  |

**night152-clean @ 480: I1_s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0442 | [-0.0760, -0.0125] | 0.39 | worse |
| dists | 98 | +0.0134 | [+0.0040, +0.0220] | 0.61 | worse |
| lpips | 98 | +0.0136 | [-0.0016, +0.0294] | 0.50 | CI contains 0 |
| psnr | 98 | -3.1559 | [-3.6904, -2.6378] | 0.10 | worse |
| ssim | 98 | -0.1067 | [-0.1209, -0.0926] | 0.07 | worse |
| mean_int | 98 | +5.4638 | [+4.3617, +6.5237] | 0.82 |  |

**night152-clean @ 480: I1_s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.1836 | [+0.1520, +0.2173] | 0.95 | better |
| dists | 98 | -0.0288 | [-0.0363, -0.0213] | 0.21 | better |
| lpips | 98 | -0.0628 | [-0.0805, -0.0457] | 0.18 | better |
| psnr | 98 | +1.3304 | [+0.6877, +2.0015] | 0.68 | better |
| ssim | 98 | +0.0668 | [+0.0503, +0.0837] | 0.81 | better |
| mean_int | 98 | -1.5744 | [-4.0957, +0.7773] | 0.56 |  |

### E7 s4000 (inference E7: khởi tạo chuẩn, rescale 0.7)

#### night152 @ 256 px (n = 152)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| E7_s4000 | 18.992 | 0.5191 | 0.3552 | 0.2537 | 0.0161 | 0.4487 | 0.5730 | 0.5716 | 4.26 |
| B0_s6000 | 22.262 | 0.6035 | 0.3096 | 0.2360 | 0.0217 | 0.4734 | 0.5801 | 0.6055 | 4.26 |
| ThermalGen | 25.801 | 0.7345 | 0.2401 | 0.1948 | 0.0107 | 0.5681 | 0.5852 | 0.6305 | 3.25 |
| TherA_NIGHT_darkinit | 21.378 | 0.5465 | 0.3550 | 0.2578 | 0.0480 | 0.3246 | 0.4471 | 0.5214 | 6.94 |
| TherA_VLM4b_night_darkinit | 23.572 | 0.6076 | 0.2963 | 0.2250 | 0.0171 | 0.4502 | 0.5778 | 0.5681 | 5.83 |

**night152 @ 256: E7_s4000 − B0_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0248 | [-0.0412, -0.0084] | 0.34 | worse |
| hot_frac | 152 | -0.0071 | [-0.0351, +0.0209] | 0.30 | CI contains 0 |
| hot_precision | 151 | -0.0331 | [-0.0674, +0.0024] | 0.41 | CI contains 0 |
| false_hot_per_img | 152 | +0.0000 | [-0.4803, +0.4934] | 0.45 | CI contains 0 |
| dists | 152 | +0.0177 | [+0.0116, +0.0242] | 0.67 | worse |
| lpips | 152 | +0.0456 | [+0.0349, +0.0568] | 0.71 | worse |
| psnr | 152 | -3.2701 | [-3.7369, -2.8019] | 0.13 | worse |
| ssim | 152 | -0.0843 | [-0.1022, -0.0659] | 0.28 | worse |
| mean_int | 152 | +13.6901 | [+12.3046, +15.1079] | 0.99 |  |

**night152 @ 256: E7_s4000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.1241 | [+0.1001, +0.1504] | 0.82 | better |
| hot_frac | 152 | +0.1259 | [+0.0906, +0.1630] | 0.57 | better |
| hot_precision | 146 | +0.0507 | [+0.0109, +0.0886] | 0.57 | better |
| false_hot_per_img | 152 | -2.6842 | [-3.4212, -1.9472] | 0.27 | better |
| dists | 152 | -0.0042 | [-0.0108, +0.0029] | 0.43 | CI contains 0 |
| lpips | 152 | +0.0002 | [-0.0137, +0.0144] | 0.49 | CI contains 0 |
| psnr | 152 | -2.3858 | [-3.0193, -1.7578] | 0.22 | worse |
| ssim | 152 | -0.0274 | [-0.0466, -0.0082] | 0.49 | worse |
| mean_int | 152 | +10.3899 | [+8.1639, +12.5525] | 0.88 |  |

**night152 @ 256: E7_s4000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.1195 | [-0.1469, -0.0926] | 0.25 | worse |
| hot_frac | 152 | -0.0122 | [-0.0562, +0.0303] | 0.38 | CI contains 0 |
| hot_precision | 151 | -0.0591 | [-0.1067, -0.0100] | 0.42 | worse |
| false_hot_per_img | 152 | +1.0066 | [+0.4474, +1.5329] | 0.54 | worse |
| dists | 152 | +0.0589 | [+0.0500, +0.0681] | 0.86 | worse |
| lpips | 152 | +0.1151 | [+0.0990, +0.1325] | 0.89 | worse |
| psnr | 152 | -6.8092 | [-7.4526, -6.1906] | 0.02 | worse |
| ssim | 152 | -0.2153 | [-0.2360, -0.1946] | 0.02 | worse |
| mean_int | 152 | +16.0212 | [+14.3340, +17.7993] | 0.95 |  |

**night152 @ 256: E7_s4000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0015 | [-0.0184, +0.0153] | 0.51 | CI contains 0 |
| hot_frac | 152 | -0.0048 | [-0.0333, +0.0223] | 0.30 | CI contains 0 |
| hot_precision | 151 | +0.0036 | [-0.0336, +0.0413] | 0.50 | CI contains 0 |
| false_hot_per_img | 152 | -1.5724 | [-2.1776, -1.0132] | 0.26 | better |
| dists | 152 | +0.0287 | [+0.0216, +0.0365] | 0.69 | worse |
| lpips | 152 | +0.0589 | [+0.0456, +0.0731] | 0.73 | worse |
| psnr | 152 | -4.5804 | [-5.1454, -4.0032] | 0.11 | worse |
| ssim | 152 | -0.0885 | [-0.1091, -0.0680] | 0.28 | worse |
| mean_int | 152 | +17.2020 | [+15.5258, +18.9135] | 0.99 |  |

#### night152-clean @ 256 px (n = 98)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| E7_s4000 | 19.300 | 0.5274 | 0.3532 | 0.2530 | 0.0154 | 0.4654 | 0.5650 | 0.5854 | 4.15 |
| B0_s6000 | 22.386 | 0.6134 | 0.3087 | 0.2362 | 0.0220 | 0.4846 | 0.5581 | 0.6185 | 3.96 |
| ThermalGen | 25.869 | 0.7280 | 0.2470 | 0.2007 | 0.0101 | 0.5463 | 0.5454 | 0.5970 | 3.53 |
| TherA_NIGHT_darkinit | 21.439 | 0.5551 | 0.3570 | 0.2586 | 0.0480 | 0.3215 | 0.4275 | 0.5163 | 6.90 |
| TherA_VLM4b_night_darkinit | 23.823 | 0.6186 | 0.2926 | 0.2233 | 0.0170 | 0.4661 | 0.5768 | 0.5759 | 5.59 |

**night152-clean @ 256: E7_s4000 − B0_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0191 | [-0.0369, -0.0002] | 0.33 | worse |
| hot_frac | 98 | +0.0069 | [-0.0308, +0.0455] | 0.32 | CI contains 0 |
| hot_precision | 97 | -0.0319 | [-0.0781, +0.0165] | 0.39 | CI contains 0 |
| false_hot_per_img | 98 | +0.1939 | [-0.4082, +0.7959] | 0.47 | CI contains 0 |
| dists | 98 | +0.0168 | [+0.0105, +0.0234] | 0.68 | worse |
| lpips | 98 | +0.0445 | [+0.0334, +0.0562] | 0.72 | worse |
| psnr | 98 | -3.0864 | [-3.6192, -2.5738] | 0.09 | worse |
| ssim | 98 | -0.0860 | [-0.1064, -0.0653] | 0.27 | worse |
| mean_int | 98 | +12.5391 | [+10.9246, +14.1484] | 0.98 |  |

**night152-clean @ 256: E7_s4000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.1439 | [+0.1123, +0.1770] | 0.84 | better |
| hot_frac | 98 | +0.1375 | [+0.0945, +0.1886] | 0.60 | better |
| hot_precision | 93 | +0.0689 | [+0.0156, +0.1210] | 0.58 | better |
| false_hot_per_img | 98 | -2.7449 | [-3.6635, -1.8265] | 0.27 | better |
| dists | 98 | -0.0055 | [-0.0135, +0.0025] | 0.42 | CI contains 0 |
| lpips | 98 | -0.0038 | [-0.0211, +0.0122] | 0.49 | CI contains 0 |
| psnr | 98 | -2.1392 | [-2.8878, -1.3787] | 0.22 | worse |
| ssim | 98 | -0.0277 | [-0.0502, -0.0042] | 0.47 | worse |
| mean_int | 98 | +8.5338 | [+5.8493, +11.0884] | 0.86 |  |

**night152-clean @ 256: E7_s4000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0809 | [-0.1103, -0.0526] | 0.32 | worse |
| hot_frac | 98 | +0.0196 | [-0.0378, +0.0733] | 0.42 | CI contains 0 |
| hot_precision | 97 | -0.0116 | [-0.0708, +0.0492] | 0.44 | CI contains 0 |
| false_hot_per_img | 98 | +0.6224 | [-0.0408, +1.3061] | 0.50 | CI contains 0 |
| dists | 98 | +0.0523 | [+0.0415, +0.0629] | 0.86 | worse |
| lpips | 98 | +0.1062 | [+0.0873, +0.1261] | 0.89 | worse |
| psnr | 98 | -6.5689 | [-7.3235, -5.8457] | 0.03 | worse |
| ssim | 98 | -0.2006 | [-0.2262, -0.1759] | 0.02 | worse |
| mean_int | 98 | +15.5798 | [+13.8495, +17.4435] | 0.98 |  |

**night152-clean @ 256: E7_s4000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0006 | [-0.0199, +0.0171] | 0.51 | CI contains 0 |
| hot_frac | 98 | -0.0118 | [-0.0418, +0.0211] | 0.27 | CI contains 0 |
| hot_precision | 97 | +0.0095 | [-0.0381, +0.0562] | 0.55 | CI contains 0 |
| false_hot_per_img | 98 | -1.4388 | [-2.1224, -0.7446] | 0.28 | better |
| dists | 98 | +0.0297 | [+0.0219, +0.0379] | 0.69 | worse |
| lpips | 98 | +0.0606 | [+0.0459, +0.0757] | 0.77 | worse |
| psnr | 98 | -4.5231 | [-5.1897, -3.8747] | 0.08 | worse |
| ssim | 98 | -0.0912 | [-0.1143, -0.0679] | 0.21 | worse |
| mean_int | 98 | +16.0369 | [+14.1031, +18.0116] | 0.99 |  |

#### night152 @ 480 px (n = 152) — D8: không báo metric vật nóng ở 480 px

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |
|---|---|---|---|---|---|---|
| E7_s4000 | 18.903 | 0.5365 | 0.4041 | 0.2568 | 0.0172 | 0.4420 |
| B0_s6000 | 22.162 | 0.6210 | 0.3542 | 0.2398 | 0.0224 | 0.4668 |
| ThermalGen | 25.720 | 0.7491 | 0.3402 | 0.2147 | 0.0190 | 0.5640 |
| TherA_NIGHT_darkinit | 21.243 | 0.5634 | 0.4191 | 0.2607 | 0.0475 | 0.3174 |
| TherA_VLM4b_night_darkinit | 23.426 | 0.6233 | 0.3487 | 0.2298 | 0.0174 | 0.4412 |

**night152 @ 480: E7_s4000 − B0_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0248 | [-0.0409, -0.0085] | 0.34 | worse |
| dists | 152 | +0.0171 | [+0.0109, +0.0239] | 0.64 | worse |
| lpips | 152 | +0.0499 | [+0.0377, +0.0623] | 0.72 | worse |
| psnr | 152 | -3.2592 | [-3.7219, -2.7950] | 0.12 | worse |
| ssim | 152 | -0.0844 | [-0.1025, -0.0667] | 0.24 | worse |
| mean_int | 152 | +13.6962 | [+12.3102, +15.1144] | 0.99 |  |

**night152 @ 480: E7_s4000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.1246 | [+0.1008, +0.1505] | 0.83 | better |
| dists | 152 | -0.0038 | [-0.0105, +0.0031] | 0.42 | CI contains 0 |
| lpips | 152 | -0.0150 | [-0.0297, -0.0002] | 0.40 | better |
| psnr | 152 | -2.3399 | [-2.9610, -1.7216] | 0.24 | worse |
| ssim | 152 | -0.0268 | [-0.0450, -0.0084] | 0.47 | worse |
| mean_int | 152 | +10.3935 | [+8.1675, +12.5565] | 0.88 |  |

**night152 @ 480: E7_s4000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.1220 | [-0.1491, -0.0953] | 0.24 | worse |
| dists | 152 | +0.0422 | [+0.0331, +0.0515] | 0.76 | worse |
| lpips | 152 | +0.0638 | [+0.0450, +0.0835] | 0.67 | worse |
| psnr | 152 | -6.8173 | [-7.4567, -6.2025] | 0.02 | worse |
| ssim | 152 | -0.2126 | [-0.2325, -0.1927] | 0.01 | worse |
| mean_int | 152 | +16.0170 | [+14.3294, +17.7960] | 0.95 |  |

**night152 @ 480: E7_s4000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0008 | [-0.0157, +0.0172] | 0.52 | CI contains 0 |
| dists | 152 | +0.0271 | [+0.0198, +0.0350] | 0.68 | worse |
| lpips | 152 | +0.0554 | [+0.0411, +0.0705] | 0.68 | worse |
| psnr | 152 | -4.5230 | [-5.0825, -3.9571] | 0.11 | worse |
| ssim | 152 | -0.0868 | [-0.1064, -0.0672] | 0.28 | worse |
| mean_int | 152 | +17.2065 | [+15.5299, +18.9183] | 0.99 |  |

#### night152-clean @ 480 px (n = 98) — D8: không báo metric vật nóng ở 480 px

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |
|---|---|---|---|---|---|---|
| E7_s4000 | 19.216 | 0.5472 | 0.4001 | 0.2560 | 0.0164 | 0.4589 |
| B0_s6000 | 22.291 | 0.6322 | 0.3508 | 0.2396 | 0.0226 | 0.4781 |
| ThermalGen | 25.794 | 0.7471 | 0.3422 | 0.2195 | 0.0182 | 0.5425 |
| TherA_NIGHT_darkinit | 21.307 | 0.5735 | 0.4186 | 0.2617 | 0.0468 | 0.3147 |
| TherA_VLM4b_night_darkinit | 23.680 | 0.6356 | 0.3433 | 0.2279 | 0.0172 | 0.4575 |

**night152-clean @ 480: E7_s4000 − B0_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0192 | [-0.0368, -0.0004] | 0.33 | worse |
| dists | 98 | +0.0164 | [+0.0098, +0.0233] | 0.67 | worse |
| lpips | 98 | +0.0493 | [+0.0373, +0.0620] | 0.74 | worse |
| psnr | 98 | -3.0748 | [-3.6010, -2.5659] | 0.09 | worse |
| ssim | 98 | -0.0850 | [-0.1054, -0.0644] | 0.24 | worse |
| mean_int | 98 | +12.5450 | [+10.9305, +14.1545] | 0.98 |  |

**night152-clean @ 480: E7_s4000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.1442 | [+0.1128, +0.1768] | 0.86 | better |
| dists | 98 | -0.0056 | [-0.0138, +0.0023] | 0.40 | CI contains 0 |
| lpips | 98 | -0.0185 | [-0.0361, -0.0022] | 0.42 | better |
| psnr | 98 | -2.0916 | [-2.8310, -1.3410] | 0.23 | worse |
| ssim | 98 | -0.0263 | [-0.0479, -0.0036] | 0.46 | worse |
| mean_int | 98 | +8.5371 | [+5.8517, +11.0921] | 0.86 |  |

**night152-clean @ 480: E7_s4000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0836 | [-0.1128, -0.0555] | 0.31 | worse |
| dists | 98 | +0.0365 | [+0.0258, +0.0475] | 0.77 | worse |
| lpips | 98 | +0.0579 | [+0.0367, +0.0802] | 0.68 | worse |
| psnr | 98 | -6.5779 | [-7.3271, -5.8566] | 0.03 | worse |
| ssim | 98 | -0.1999 | [-0.2245, -0.1753] | 0.01 | worse |
| mean_int | 98 | +15.5754 | [+13.8452, +17.4400] | 0.98 |  |

**night152-clean @ 480: E7_s4000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0015 | [-0.0176, +0.0189] | 0.53 | CI contains 0 |
| dists | 98 | +0.0282 | [+0.0201, +0.0367] | 0.69 | worse |
| lpips | 98 | +0.0568 | [+0.0413, +0.0734] | 0.69 | worse |
| psnr | 98 | -4.4636 | [-5.1235, -3.8179] | 0.08 | worse |
| ssim | 98 | -0.0884 | [-0.1111, -0.0654] | 0.24 | worse |
| mean_int | 98 | +16.0412 | [+14.1075, +18.0164] | 0.99 |  |

### F (= E3b@4000) + NIGHT + dk — biến thể CHÍNH (D15)

#### night152 @ 256 px (n = 152)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| F_s0 | 22.979 | 0.6009 | 0.3085 | 0.2362 | 0.0231 | 0.4658 | 0.5818 | 0.6257 | 3.97 |
| B0_s6000 | 22.262 | 0.6035 | 0.3096 | 0.2360 | 0.0217 | 0.4734 | 0.5801 | 0.6055 | 4.26 |
| I1_s6000 | 22.632 | 0.6129 | 0.3062 | 0.2293 | 0.0166 | 0.4914 | 0.5992 | 0.6119 | 4.05 |
| ThermalGen | 25.801 | 0.7345 | 0.2401 | 0.1948 | 0.0107 | 0.5681 | 0.5852 | 0.6305 | 3.25 |
| TherA_NIGHT_darkinit | 21.378 | 0.5465 | 0.3550 | 0.2578 | 0.0480 | 0.3246 | 0.4471 | 0.5214 | 6.94 |
| TherA_VLM4b_night_darkinit | 23.572 | 0.6076 | 0.2963 | 0.2250 | 0.0171 | 0.4502 | 0.5778 | 0.5681 | 5.83 |

**night152 @ 256: F_s0 − B0_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0077 | [-0.0172, +0.0016] | 0.43 | CI contains 0 |
| hot_frac | 152 | +0.0017 | [-0.0157, +0.0209] | 0.24 | CI contains 0 |
| hot_precision | 152 | +0.0202 | [-0.0045, +0.0464] | 0.43 | CI contains 0 |
| false_hot_per_img | 152 | -0.2829 | [-0.5855, +0.0263] | 0.30 | CI contains 0 |
| dists | 152 | +0.0002 | [-0.0022, +0.0027] | 0.53 | CI contains 0 |
| lpips | 152 | -0.0012 | [-0.0049, +0.0024] | 0.47 | CI contains 0 |
| psnr | 152 | +0.7169 | [+0.5660, +0.8883] | 0.70 | better |
| ssim | 152 | -0.0026 | [-0.0073, +0.0020] | 0.51 | CI contains 0 |
| mean_int | 152 | -1.1042 | [-1.4291, -0.7965] | 0.33 |  |

**night152 @ 256: F_s0 − I1_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0256 | [-0.0395, -0.0125] | 0.39 | worse |
| hot_frac | 152 | -0.0174 | [-0.0436, +0.0071] | 0.25 | CI contains 0 |
| hot_precision | 150 | +0.0138 | [-0.0158, +0.0431] | 0.50 | CI contains 0 |
| false_hot_per_img | 152 | -0.0724 | [-0.4474, +0.3026] | 0.40 | CI contains 0 |
| dists | 152 | +0.0069 | [+0.0035, +0.0100] | 0.72 | worse |
| lpips | 152 | +0.0023 | [-0.0027, +0.0071] | 0.58 | CI contains 0 |
| psnr | 152 | +0.3466 | [+0.1240, +0.5823] | 0.51 | better |
| ssim | 152 | -0.0120 | [-0.0199, -0.0040] | 0.41 | worse |
| mean_int | 152 | -3.3426 | [-3.8507, -2.8313] | 0.13 |  |

**night152 @ 256: F_s0 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.1024 | [-0.1305, -0.0732] | 0.27 | worse |
| hot_frac | 152 | -0.0034 | [-0.0451, +0.0365] | 0.38 | CI contains 0 |
| hot_precision | 152 | -0.0048 | [-0.0462, +0.0399] | 0.47 | CI contains 0 |
| false_hot_per_img | 152 | +0.7237 | [+0.2235, +1.2237] | 0.53 | worse |
| dists | 152 | +0.0414 | [+0.0344, +0.0489] | 0.81 | worse |
| lpips | 152 | +0.0683 | [+0.0576, +0.0790] | 0.84 | worse |
| psnr | 152 | -2.8222 | [-3.2008, -2.4428] | 0.08 | worse |
| ssim | 152 | -0.1336 | [-0.1461, -0.1214] | 0.03 | worse |
| mean_int | 152 | +1.2269 | [+0.2048, +2.2471] | 0.64 |  |

**night152 @ 256: F_s0 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0156 | [-0.0041, +0.0345] | 0.62 | CI contains 0 |
| hot_frac | 152 | +0.0040 | [-0.0304, +0.0383] | 0.32 | CI contains 0 |
| hot_precision | 152 | +0.0576 | [+0.0233, +0.0935] | 0.57 | better |
| false_hot_per_img | 152 | -1.8553 | [-2.3883, -1.2895] | 0.26 | better |
| dists | 152 | +0.0112 | [+0.0067, +0.0159] | 0.66 | worse |
| lpips | 152 | +0.0121 | [+0.0050, +0.0190] | 0.62 | worse |
| psnr | 152 | -0.5935 | [-0.8664, -0.3278] | 0.38 | worse |
| ssim | 152 | -0.0067 | [-0.0162, +0.0025] | 0.47 | CI contains 0 |
| mean_int | 152 | +2.4077 | [+1.6152, +3.1811] | 0.68 |  |

**night152 @ 256: F_s0 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.1412 | [+0.1179, +0.1661] | 0.86 | better |
| hot_frac | 152 | +0.1347 | [+0.1010, +0.1706] | 0.61 | better |
| hot_precision | 147 | +0.1004 | [+0.0651, +0.1349] | 0.67 | better |
| false_hot_per_img | 152 | -2.9671 | [-3.6186, -2.2961] | 0.23 | better |
| dists | 152 | -0.0216 | [-0.0276, -0.0158] | 0.26 | better |
| lpips | 152 | -0.0466 | [-0.0587, -0.0359] | 0.20 | better |
| psnr | 152 | +1.6012 | [+1.1369, +2.1398] | 0.76 | better |
| ssim | 152 | +0.0544 | [+0.0404, +0.0699] | 0.74 | better |
| mean_int | 152 | -4.4044 | [-6.5292, -2.6384] | 0.30 |  |

#### night152-clean @ 256 px (n = 98)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| F_s0 | 23.190 | 0.6106 | 0.3067 | 0.2347 | 0.0234 | 0.4750 | 0.5599 | 0.6449 | 3.66 |
| B0_s6000 | 22.386 | 0.6134 | 0.3087 | 0.2362 | 0.0220 | 0.4846 | 0.5581 | 0.6185 | 3.96 |
| I1_s6000 | 22.741 | 0.6188 | 0.3051 | 0.2287 | 0.0172 | 0.5052 | 0.5965 | 0.6293 | 3.83 |
| ThermalGen | 25.869 | 0.7280 | 0.2470 | 0.2007 | 0.0101 | 0.5463 | 0.5454 | 0.5970 | 3.53 |
| TherA_NIGHT_darkinit | 21.439 | 0.5551 | 0.3570 | 0.2586 | 0.0480 | 0.3215 | 0.4275 | 0.5163 | 6.90 |
| TherA_VLM4b_night_darkinit | 23.823 | 0.6186 | 0.2926 | 0.2233 | 0.0170 | 0.4661 | 0.5768 | 0.5759 | 5.59 |

**night152-clean @ 256: F_s0 − B0_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0095 | [-0.0213, +0.0018] | 0.43 | CI contains 0 |
| hot_frac | 98 | +0.0019 | [-0.0180, +0.0223] | 0.22 | CI contains 0 |
| hot_precision | 98 | +0.0264 | [-0.0049, +0.0589] | 0.43 | CI contains 0 |
| false_hot_per_img | 98 | -0.2959 | [-0.7143, +0.1227] | 0.31 | CI contains 0 |
| dists | 98 | -0.0016 | [-0.0042, +0.0012] | 0.51 | CI contains 0 |
| lpips | 98 | -0.0019 | [-0.0062, +0.0026] | 0.45 | CI contains 0 |
| psnr | 98 | +0.8033 | [+0.6060, +1.0096] | 0.77 | better |
| ssim | 98 | -0.0028 | [-0.0087, +0.0029] | 0.51 | CI contains 0 |
| mean_int | 98 | -0.8527 | [-1.2597, -0.4577] | 0.39 |  |

**night152-clean @ 256: F_s0 − I1_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0302 | [-0.0504, -0.0128] | 0.39 | worse |
| hot_frac | 98 | -0.0365 | [-0.0698, -0.0043] | 0.18 | worse |
| hot_precision | 96 | +0.0160 | [-0.0214, +0.0529] | 0.54 | CI contains 0 |
| false_hot_per_img | 98 | -0.1633 | [-0.6531, +0.3163] | 0.41 | CI contains 0 |
| dists | 98 | +0.0060 | [+0.0016, +0.0105] | 0.70 | worse |
| lpips | 98 | +0.0017 | [-0.0044, +0.0075] | 0.57 | CI contains 0 |
| psnr | 98 | +0.4486 | [+0.1454, +0.7680] | 0.55 | better |
| ssim | 98 | -0.0083 | [-0.0176, +0.0016] | 0.44 | CI contains 0 |
| mean_int | 98 | -3.2857 | [-3.9181, -2.6314] | 0.15 |  |

**night152-clean @ 256: F_s0 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0713 | [-0.1063, -0.0370] | 0.34 | worse |
| hot_frac | 98 | +0.0145 | [-0.0380, +0.0687] | 0.39 | CI contains 0 |
| hot_precision | 98 | +0.0478 | [-0.0006, +0.0951] | 0.55 | CI contains 0 |
| false_hot_per_img | 98 | +0.1327 | [-0.4084, +0.6837] | 0.47 | CI contains 0 |
| dists | 98 | +0.0340 | [+0.0251, +0.0428] | 0.77 | worse |
| lpips | 98 | +0.0598 | [+0.0466, +0.0727] | 0.82 | worse |
| psnr | 98 | -2.6792 | [-3.1893, -2.1765] | 0.10 | worse |
| ssim | 98 | -0.1175 | [-0.1319, -0.1034] | 0.04 | worse |
| mean_int | 98 | +2.1880 | [+1.0991, +3.2797] | 0.65 |  |

**night152-clean @ 256: F_s0 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0090 | [-0.0177, +0.0335] | 0.67 | CI contains 0 |
| hot_frac | 98 | -0.0168 | [-0.0572, +0.0266] | 0.28 | CI contains 0 |
| hot_precision | 98 | +0.0690 | [+0.0263, +0.1098] | 0.60 | better |
| false_hot_per_img | 98 | -1.9286 | [-2.6224, -1.2143] | 0.21 | better |
| dists | 98 | +0.0113 | [+0.0058, +0.0169] | 0.65 | worse |
| lpips | 98 | +0.0141 | [+0.0044, +0.0235] | 0.61 | worse |
| psnr | 98 | -0.6334 | [-1.0125, -0.2457] | 0.37 | worse |
| ssim | 98 | -0.0081 | [-0.0212, +0.0045] | 0.46 | CI contains 0 |
| mean_int | 98 | +2.6451 | [+1.6578, +3.5723] | 0.71 |  |

**night152-clean @ 256: F_s0 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.1535 | [+0.1222, +0.1880] | 0.90 | better |
| hot_frac | 98 | +0.1324 | [+0.0880, +0.1811] | 0.61 | better |
| hot_precision | 94 | +0.1204 | [+0.0719, +0.1655] | 0.71 | better |
| false_hot_per_img | 98 | -3.2347 | [-4.1020, -2.3977] | 0.21 | better |
| dists | 98 | -0.0239 | [-0.0316, -0.0167] | 0.24 | better |
| lpips | 98 | -0.0502 | [-0.0657, -0.0367] | 0.17 | better |
| psnr | 98 | +1.7505 | [+1.1048, +2.4744] | 0.74 | better |
| ssim | 98 | +0.0555 | [+0.0376, +0.0744] | 0.74 | better |
| mean_int | 98 | -4.8580 | [-7.5194, -2.4781] | 0.29 |  |

#### night152 @ 480 px (n = 152) — D8: không báo metric vật nóng ở 480 px

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |
|---|---|---|---|---|---|---|
| F_s0 | 22.873 | 0.6210 | 0.3559 | 0.2404 | 0.0233 | 0.4590 |
| B0_s6000 | 22.162 | 0.6210 | 0.3542 | 0.2398 | 0.0224 | 0.4668 |
| I1_s6000 | 22.524 | 0.6332 | 0.3594 | 0.2341 | 0.0178 | 0.4842 |
| ThermalGen | 25.720 | 0.7491 | 0.3402 | 0.2147 | 0.0190 | 0.5640 |
| TherA_NIGHT_darkinit | 21.243 | 0.5634 | 0.4191 | 0.2607 | 0.0475 | 0.3174 |
| TherA_VLM4b_night_darkinit | 23.426 | 0.6233 | 0.3487 | 0.2298 | 0.0174 | 0.4412 |

**night152 @ 480: F_s0 − B0_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0078 | [-0.0172, +0.0012] | 0.43 | CI contains 0 |
| dists | 152 | +0.0006 | [-0.0019, +0.0034] | 0.52 | CI contains 0 |
| lpips | 152 | +0.0017 | [-0.0025, +0.0063] | 0.52 | CI contains 0 |
| psnr | 152 | +0.7114 | [+0.5611, +0.8815] | 0.71 | better |
| ssim | 152 | -0.0000 | [-0.0046, +0.0045] | 0.53 | CI contains 0 |
| mean_int | 152 | -1.1050 | [-1.4298, -0.7976] | 0.33 |  |

**night152 @ 480: F_s0 − I1_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0252 | [-0.0390, -0.0123] | 0.41 | worse |
| dists | 152 | +0.0063 | [+0.0026, +0.0095] | 0.66 | worse |
| lpips | 152 | -0.0036 | [-0.0095, +0.0022] | 0.55 | CI contains 0 |
| psnr | 152 | +0.3492 | [+0.1283, +0.5814] | 0.52 | better |
| ssim | 152 | -0.0122 | [-0.0196, -0.0048] | 0.39 | worse |
| mean_int | 152 | -3.3438 | [-3.8517, -2.8326] | 0.13 |  |

**night152 @ 480: F_s0 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.1049 | [-0.1329, -0.0760] | 0.27 | worse |
| dists | 152 | +0.0257 | [+0.0189, +0.0329] | 0.74 | worse |
| lpips | 152 | +0.0156 | [+0.0045, +0.0266] | 0.61 | worse |
| psnr | 152 | -2.8467 | [-3.2217, -2.4700] | 0.08 | worse |
| ssim | 152 | -0.1282 | [-0.1392, -0.1171] | 0.03 | worse |
| mean_int | 152 | +1.2158 | [+0.1944, +2.2356] | 0.63 |  |

**night152 @ 480: F_s0 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0178 | [-0.0018, +0.0365] | 0.62 | CI contains 0 |
| dists | 152 | +0.0106 | [+0.0062, +0.0152] | 0.65 | worse |
| lpips | 152 | +0.0072 | [-0.0008, +0.0153] | 0.56 | CI contains 0 |
| psnr | 152 | -0.5524 | [-0.8225, -0.2900] | 0.39 | worse |
| ssim | 152 | -0.0024 | [-0.0112, +0.0063] | 0.52 | CI contains 0 |
| mean_int | 152 | +2.4053 | [+1.6127, +3.1784] | 0.68 |  |

**night152 @ 480: F_s0 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.1416 | [+0.1187, +0.1660] | 0.86 | better |
| dists | 152 | -0.0203 | [-0.0265, -0.0143] | 0.30 | better |
| lpips | 152 | -0.0632 | [-0.0769, -0.0505] | 0.14 | better |
| psnr | 152 | +1.6307 | [+1.1687, +2.1614] | 0.76 | better |
| ssim | 152 | +0.0576 | [+0.0446, +0.0723] | 0.76 | better |
| mean_int | 152 | -4.4077 | [-6.5318, -2.6418] | 0.30 |  |

#### night152-clean @ 480 px (n = 98) — D8: không báo metric vật nóng ở 480 px

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |
|---|---|---|---|---|---|---|
| F_s0 | 23.087 | 0.6315 | 0.3511 | 0.2384 | 0.0237 | 0.4683 |
| B0_s6000 | 22.291 | 0.6322 | 0.3508 | 0.2396 | 0.0226 | 0.4781 |
| I1_s6000 | 22.638 | 0.6404 | 0.3558 | 0.2329 | 0.0179 | 0.4983 |
| ThermalGen | 25.794 | 0.7471 | 0.3422 | 0.2195 | 0.0182 | 0.5425 |
| TherA_NIGHT_darkinit | 21.307 | 0.5735 | 0.4186 | 0.2617 | 0.0468 | 0.3147 |
| TherA_VLM4b_night_darkinit | 23.680 | 0.6356 | 0.3433 | 0.2279 | 0.0172 | 0.4575 |

**night152-clean @ 480: F_s0 − B0_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0098 | [-0.0214, +0.0014] | 0.42 | CI contains 0 |
| dists | 98 | -0.0012 | [-0.0041, +0.0018] | 0.49 | CI contains 0 |
| lpips | 98 | +0.0003 | [-0.0046, +0.0053] | 0.49 | CI contains 0 |
| psnr | 98 | +0.7959 | [+0.5996, +1.0007] | 0.78 | better |
| ssim | 98 | -0.0007 | [-0.0065, +0.0050] | 0.52 | CI contains 0 |
| mean_int | 98 | -0.8534 | [-1.2608, -0.4587] | 0.39 |  |

**night152-clean @ 480: F_s0 − I1_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0300 | [-0.0500, -0.0127] | 0.40 | worse |
| dists | 98 | +0.0056 | [+0.0009, +0.0102] | 0.64 | worse |
| lpips | 98 | -0.0046 | [-0.0117, +0.0027] | 0.55 | CI contains 0 |
| psnr | 98 | +0.4487 | [+0.1488, +0.7641] | 0.55 | better |
| ssim | 98 | -0.0089 | [-0.0175, +0.0002] | 0.45 | CI contains 0 |
| mean_int | 98 | -3.2869 | [-3.9194, -2.6327] | 0.15 |  |

**night152-clean @ 480: F_s0 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0741 | [-0.1092, -0.0402] | 0.34 | worse |
| dists | 98 | +0.0189 | [+0.0101, +0.0275] | 0.67 | worse |
| lpips | 98 | +0.0089 | [-0.0048, +0.0235] | 0.54 | CI contains 0 |
| psnr | 98 | -2.7072 | [-3.2135, -2.2091] | 0.10 | worse |
| ssim | 98 | -0.1156 | [-0.1287, -0.1028] | 0.04 | worse |
| mean_int | 98 | +2.1770 | [+1.0888, +3.2677] | 0.64 |  |

**night152-clean @ 480: F_s0 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0109 | [-0.0155, +0.0353] | 0.67 | CI contains 0 |
| dists | 98 | +0.0106 | [+0.0048, +0.0162] | 0.65 | worse |
| lpips | 98 | +0.0078 | [-0.0026, +0.0185] | 0.55 | CI contains 0 |
| psnr | 98 | -0.5930 | [-0.9688, -0.2096] | 0.38 | worse |
| ssim | 98 | -0.0041 | [-0.0155, +0.0073] | 0.51 | CI contains 0 |
| mean_int | 98 | +2.6428 | [+1.6551, +3.5697] | 0.71 |  |

**night152-clean @ 480: F_s0 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.1536 | [+0.1228, +0.1877] | 0.90 | better |
| dists | 98 | -0.0232 | [-0.0311, -0.0155] | 0.28 | better |
| lpips | 98 | -0.0674 | [-0.0845, -0.0511] | 0.15 | better |
| psnr | 98 | +1.7791 | [+1.1405, +2.4898] | 0.76 | better |
| ssim | 98 | +0.0580 | [+0.0410, +0.0761] | 0.77 | better |
| mean_int | 98 | -4.8613 | [-7.5233, -2.4815] | 0.29 |  |

### FV = F + cache VLM night per-image + dk — biến thể PHỤ (D15)

#### night152 @ 256 px (n = 152)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| FV_s0 | 23.058 | 0.6165 | 0.3040 | 0.2284 | 0.0144 | 0.4846 | 0.6066 | 0.6084 | 4.12 |
| B0_s6000 | 22.262 | 0.6035 | 0.3096 | 0.2360 | 0.0217 | 0.4734 | 0.5801 | 0.6055 | 4.26 |
| F_s0 | 22.979 | 0.6009 | 0.3085 | 0.2362 | 0.0231 | 0.4658 | 0.5818 | 0.6257 | 3.97 |
| I1_s6000 | 22.632 | 0.6129 | 0.3062 | 0.2293 | 0.0166 | 0.4914 | 0.5992 | 0.6119 | 4.05 |
| ThermalGen | 25.801 | 0.7345 | 0.2401 | 0.1948 | 0.0107 | 0.5681 | 0.5852 | 0.6305 | 3.25 |
| TherA_NIGHT_darkinit | 21.378 | 0.5465 | 0.3550 | 0.2578 | 0.0480 | 0.3246 | 0.4471 | 0.5214 | 6.94 |
| TherA_VLM4b_night_darkinit | 23.572 | 0.6076 | 0.2963 | 0.2250 | 0.0171 | 0.4502 | 0.5778 | 0.5681 | 5.83 |

**night152 @ 256: FV_s0 − F_s0**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0189 | [+0.0056, +0.0330] | 0.55 | better |
| hot_frac | 152 | +0.0248 | [-0.0018, +0.0536] | 0.36 | CI contains 0 |
| hot_precision | 152 | -0.0174 | [-0.0450, +0.0105] | 0.42 | CI contains 0 |
| false_hot_per_img | 152 | +0.1447 | [-0.2237, +0.5066] | 0.42 | CI contains 0 |
| dists | 152 | -0.0078 | [-0.0110, -0.0045] | 0.26 | better |
| lpips | 152 | -0.0044 | [-0.0091, +0.0003] | 0.41 | CI contains 0 |
| psnr | 152 | +0.0796 | [-0.1306, +0.2787] | 0.64 | CI contains 0 |
| ssim | 152 | +0.0156 | [+0.0082, +0.0225] | 0.68 | better |
| mean_int | 152 | +2.0393 | [+1.5784, +2.5029] | 0.76 |  |

**night152 @ 256: FV_s0 − I1_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0067 | [-0.0119, -0.0017] | 0.46 | worse |
| hot_frac | 152 | +0.0074 | [-0.0071, +0.0221] | 0.20 | CI contains 0 |
| hot_precision | 150 | -0.0021 | [-0.0249, +0.0194] | 0.45 | CI contains 0 |
| false_hot_per_img | 152 | +0.0724 | [-0.1579, +0.3158] | 0.38 | CI contains 0 |
| dists | 152 | -0.0009 | [-0.0025, +0.0007] | 0.47 | CI contains 0 |
| lpips | 152 | -0.0022 | [-0.0051, +0.0007] | 0.45 | CI contains 0 |
| psnr | 152 | +0.4262 | [+0.3164, +0.5476] | 0.66 | better |
| ssim | 152 | +0.0036 | [-0.0002, +0.0078] | 0.59 | CI contains 0 |
| mean_int | 152 | -1.3033 | [-1.5326, -1.0755] | 0.18 |  |

**night152 @ 256: FV_s0 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0835 | [-0.1113, -0.0551] | 0.30 | worse |
| hot_frac | 152 | +0.0214 | [-0.0227, +0.0668] | 0.45 | CI contains 0 |
| hot_precision | 152 | -0.0222 | [-0.0652, +0.0232] | 0.43 | CI contains 0 |
| false_hot_per_img | 152 | +0.8684 | [+0.3618, +1.3618] | 0.59 | worse |
| dists | 152 | +0.0336 | [+0.0263, +0.0407] | 0.80 | worse |
| lpips | 152 | +0.0639 | [+0.0525, +0.0750] | 0.82 | worse |
| psnr | 152 | -2.7426 | [-3.1325, -2.3685] | 0.12 | worse |
| ssim | 152 | -0.1180 | [-0.1310, -0.1053] | 0.07 | worse |
| mean_int | 152 | +3.2662 | [+2.2774, +4.3034] | 0.74 |  |

**night152 @ 256: FV_s0 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0345 | [+0.0217, +0.0482] | 0.65 | better |
| hot_frac | 152 | +0.0287 | [+0.0001, +0.0578] | 0.43 | better |
| hot_precision | 152 | +0.0403 | [+0.0044, +0.0778] | 0.52 | better |
| false_hot_per_img | 152 | -1.7105 | [-2.2699, -1.1447] | 0.28 | better |
| dists | 152 | +0.0034 | [-0.0003, +0.0071] | 0.52 | CI contains 0 |
| lpips | 152 | +0.0077 | [+0.0010, +0.0146] | 0.57 | worse |
| psnr | 152 | -0.5138 | [-0.7668, -0.2553] | 0.44 | worse |
| ssim | 152 | +0.0089 | [-0.0004, +0.0179] | 0.63 | CI contains 0 |
| mean_int | 152 | +4.4471 | [+3.7586, +5.1213] | 0.84 |  |

#### night152-clean @ 256 px (n = 98)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| FV_s0 | 23.232 | 0.6242 | 0.3018 | 0.2273 | 0.0152 | 0.4998 | 0.6047 | 0.6198 | 3.92 |
| B0_s6000 | 22.386 | 0.6134 | 0.3087 | 0.2362 | 0.0220 | 0.4846 | 0.5581 | 0.6185 | 3.96 |
| F_s0 | 23.190 | 0.6106 | 0.3067 | 0.2347 | 0.0234 | 0.4750 | 0.5599 | 0.6449 | 3.66 |
| I1_s6000 | 22.741 | 0.6188 | 0.3051 | 0.2287 | 0.0172 | 0.5052 | 0.5965 | 0.6293 | 3.83 |
| ThermalGen | 25.869 | 0.7280 | 0.2470 | 0.2007 | 0.0101 | 0.5463 | 0.5454 | 0.5970 | 3.53 |
| TherA_NIGHT_darkinit | 21.439 | 0.5551 | 0.3570 | 0.2586 | 0.0480 | 0.3215 | 0.4275 | 0.5163 | 6.90 |
| TherA_VLM4b_night_darkinit | 23.823 | 0.6186 | 0.2926 | 0.2233 | 0.0170 | 0.4661 | 0.5768 | 0.5759 | 5.59 |

**night152-clean @ 256: FV_s0 − F_s0**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0247 | [+0.0061, +0.0458] | 0.60 | better |
| hot_frac | 98 | +0.0448 | [+0.0123, +0.0781] | 0.36 | better |
| hot_precision | 98 | -0.0250 | [-0.0616, +0.0116] | 0.38 | CI contains 0 |
| false_hot_per_img | 98 | +0.2551 | [-0.2043, +0.7043] | 0.44 | CI contains 0 |
| dists | 98 | -0.0074 | [-0.0120, -0.0030] | 0.27 | better |
| lpips | 98 | -0.0049 | [-0.0113, +0.0012] | 0.42 | CI contains 0 |
| psnr | 98 | +0.0421 | [-0.2482, +0.3110] | 0.65 | CI contains 0 |
| ssim | 98 | +0.0136 | [+0.0045, +0.0226] | 0.65 | better |
| mean_int | 98 | +1.9681 | [+1.3599, +2.5395] | 0.74 |  |

**night152-clean @ 256: FV_s0 − I1_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0054 | [-0.0123, +0.0005] | 0.50 | CI contains 0 |
| hot_frac | 98 | +0.0082 | [-0.0089, +0.0241] | 0.18 | CI contains 0 |
| hot_precision | 96 | -0.0070 | [-0.0354, +0.0200] | 0.43 | CI contains 0 |
| false_hot_per_img | 98 | +0.0918 | [-0.1939, +0.3776] | 0.38 | CI contains 0 |
| dists | 98 | -0.0014 | [-0.0035, +0.0007] | 0.46 | CI contains 0 |
| lpips | 98 | -0.0032 | [-0.0071, +0.0007] | 0.41 | CI contains 0 |
| psnr | 98 | +0.4907 | [+0.3381, +0.6618] | 0.66 | better |
| ssim | 98 | +0.0053 | [+0.0002, +0.0106] | 0.62 | better |
| mean_int | 98 | -1.3176 | [-1.6329, -0.9916] | 0.21 |  |

**night152-clean @ 256: FV_s0 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0466 | [-0.0779, -0.0145] | 0.39 | worse |
| hot_frac | 98 | +0.0593 | [+0.0053, +0.1140] | 0.53 | better |
| hot_precision | 98 | +0.0228 | [-0.0315, +0.0782] | 0.49 | CI contains 0 |
| false_hot_per_img | 98 | +0.3878 | [-0.2347, +1.0411] | 0.52 | CI contains 0 |
| dists | 98 | +0.0265 | [+0.0179, +0.0350] | 0.76 | worse |
| lpips | 98 | +0.0549 | [+0.0410, +0.0689] | 0.79 | worse |
| psnr | 98 | -2.6371 | [-3.1367, -2.1466] | 0.15 | worse |
| ssim | 98 | -0.1039 | [-0.1204, -0.0883] | 0.08 | worse |
| mean_int | 98 | +4.1561 | [+3.0500, +5.1741] | 0.77 |  |

**night152-clean @ 256: FV_s0 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0337 | [+0.0193, +0.0495] | 0.66 | better |
| hot_frac | 98 | +0.0279 | [-0.0049, +0.0638] | 0.43 | CI contains 0 |
| hot_precision | 98 | +0.0440 | [+0.0010, +0.0854] | 0.53 | better |
| false_hot_per_img | 98 | -1.6735 | [-2.4082, -0.9997] | 0.30 | better |
| dists | 98 | +0.0039 | [-0.0006, +0.0086] | 0.55 | CI contains 0 |
| lpips | 98 | +0.0092 | [+0.0006, +0.0186] | 0.59 | worse |
| psnr | 98 | -0.5913 | [-0.9506, -0.2409] | 0.41 | worse |
| ssim | 98 | +0.0055 | [-0.0070, +0.0174] | 0.62 | CI contains 0 |
| mean_int | 98 | +4.6132 | [+3.7118, +5.5468] | 0.86 |  |

#### night152 @ 480 px (n = 152) — D8: không báo metric vật nóng ở 480 px

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |
|---|---|---|---|---|---|---|
| FV_s0 | 22.948 | 0.6373 | 0.3565 | 0.2333 | 0.0151 | 0.4776 |
| B0_s6000 | 22.162 | 0.6210 | 0.3542 | 0.2398 | 0.0224 | 0.4668 |
| F_s0 | 22.873 | 0.6210 | 0.3559 | 0.2404 | 0.0233 | 0.4590 |
| I1_s6000 | 22.524 | 0.6332 | 0.3594 | 0.2341 | 0.0178 | 0.4842 |
| ThermalGen | 25.720 | 0.7491 | 0.3402 | 0.2147 | 0.0190 | 0.5640 |
| TherA_NIGHT_darkinit | 21.243 | 0.5634 | 0.4191 | 0.2607 | 0.0475 | 0.3174 |
| TherA_VLM4b_night_darkinit | 23.426 | 0.6233 | 0.3487 | 0.2298 | 0.0174 | 0.4412 |

**night152 @ 480: FV_s0 − F_s0**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0186 | [+0.0054, +0.0326] | 0.55 | better |
| dists | 152 | -0.0071 | [-0.0104, -0.0035] | 0.30 | better |
| lpips | 152 | +0.0007 | [-0.0046, +0.0060] | 0.40 | CI contains 0 |
| psnr | 152 | +0.0742 | [-0.1339, +0.2718] | 0.65 | CI contains 0 |
| ssim | 152 | +0.0163 | [+0.0097, +0.0227] | 0.68 | better |
| mean_int | 152 | +2.0401 | [+1.5793, +2.5035] | 0.76 |  |

**night152 @ 480: FV_s0 − I1_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0067 | [-0.0117, -0.0017] | 0.46 | worse |
| dists | 152 | -0.0008 | [-0.0024, +0.0009] | 0.45 | CI contains 0 |
| lpips | 152 | -0.0029 | [-0.0061, +0.0001] | 0.45 | CI contains 0 |
| psnr | 152 | +0.4234 | [+0.3143, +0.5435] | 0.65 | better |
| ssim | 152 | +0.0041 | [+0.0004, +0.0080] | 0.59 | better |
| mean_int | 152 | -1.3037 | [-1.5328, -1.0762] | 0.18 |  |

**night152 @ 480: FV_s0 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0864 | [-0.1139, -0.0582] | 0.30 | worse |
| dists | 152 | +0.0186 | [+0.0116, +0.0256] | 0.70 | worse |
| lpips | 152 | +0.0163 | [+0.0044, +0.0286] | 0.59 | worse |
| psnr | 152 | -2.7724 | [-3.1595, -2.3996] | 0.12 | worse |
| ssim | 152 | -0.1119 | [-0.1233, -0.1005] | 0.07 | worse |
| mean_int | 152 | +3.2559 | [+2.2670, +4.2927] | 0.74 |  |

**night152 @ 480: FV_s0 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0364 | [+0.0237, +0.0499] | 0.66 | better |
| dists | 152 | +0.0036 | [-0.0003, +0.0073] | 0.52 | CI contains 0 |
| lpips | 152 | +0.0078 | [-0.0003, +0.0159] | 0.51 | CI contains 0 |
| psnr | 152 | -0.4782 | [-0.7254, -0.2247] | 0.45 | worse |
| ssim | 152 | +0.0139 | [+0.0053, +0.0222] | 0.66 | better |
| mean_int | 152 | +4.4454 | [+3.7571, +5.1195] | 0.84 |  |

#### night152-clean @ 480 px (n = 98) — D8: không báo metric vật nóng ở 480 px

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |
|---|---|---|---|---|---|---|
| FV_s0 | 23.125 | 0.6459 | 0.3517 | 0.2319 | 0.0158 | 0.4928 |
| B0_s6000 | 22.291 | 0.6322 | 0.3508 | 0.2396 | 0.0226 | 0.4781 |
| F_s0 | 23.087 | 0.6315 | 0.3511 | 0.2384 | 0.0237 | 0.4683 |
| I1_s6000 | 22.638 | 0.6404 | 0.3558 | 0.2329 | 0.0179 | 0.4983 |
| ThermalGen | 25.794 | 0.7471 | 0.3422 | 0.2195 | 0.0182 | 0.5425 |
| TherA_NIGHT_darkinit | 21.307 | 0.5735 | 0.4186 | 0.2617 | 0.0468 | 0.3147 |
| TherA_VLM4b_night_darkinit | 23.680 | 0.6356 | 0.3433 | 0.2279 | 0.0172 | 0.4575 |

**night152-clean @ 480: FV_s0 − F_s0**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0245 | [+0.0059, +0.0454] | 0.59 | better |
| dists | 98 | -0.0065 | [-0.0113, -0.0021] | 0.32 | better |
| lpips | 98 | +0.0006 | [-0.0064, +0.0075] | 0.42 | CI contains 0 |
| psnr | 98 | +0.0380 | [-0.2495, +0.3038] | 0.65 | CI contains 0 |
| ssim | 98 | +0.0144 | [+0.0062, +0.0224] | 0.65 | better |
| mean_int | 98 | +1.9689 | [+1.3604, +2.5404] | 0.74 |  |

**night152-clean @ 480: FV_s0 − I1_s6000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0055 | [-0.0122, +0.0004] | 0.50 | CI contains 0 |
| dists | 98 | -0.0010 | [-0.0030, +0.0012] | 0.44 | CI contains 0 |
| lpips | 98 | -0.0040 | [-0.0082, +0.0000] | 0.39 | CI contains 0 |
| psnr | 98 | +0.4866 | [+0.3356, +0.6559] | 0.65 | better |
| ssim | 98 | +0.0055 | [+0.0005, +0.0106] | 0.61 | better |
| mean_int | 98 | -1.3180 | [-1.6333, -0.9921] | 0.21 |  |

**night152-clean @ 480: FV_s0 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0497 | [-0.0808, -0.0180] | 0.39 | worse |
| dists | 98 | +0.0124 | [+0.0036, +0.0208] | 0.63 | worse |
| lpips | 98 | +0.0095 | [-0.0054, +0.0254] | 0.54 | CI contains 0 |
| psnr | 98 | -2.6692 | [-3.1657, -2.1801] | 0.14 | worse |
| ssim | 98 | -0.1012 | [-0.1160, -0.0869] | 0.07 | worse |
| mean_int | 98 | +4.1459 | [+3.0397, +5.1632] | 0.77 |  |

**night152-clean @ 480: FV_s0 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0354 | [+0.0211, +0.0509] | 0.66 | better |
| dists | 98 | +0.0040 | [-0.0005, +0.0088] | 0.54 | CI contains 0 |
| lpips | 98 | +0.0084 | [-0.0019, +0.0191] | 0.52 | CI contains 0 |
| psnr | 98 | -0.5550 | [-0.9111, -0.2113] | 0.42 | worse |
| ssim | 98 | +0.0103 | [-0.0006, +0.0209] | 0.66 | CI contains 0 |
| mean_int | 98 | +4.6117 | [+3.7103, +5.5447] | 0.86 |  |


### Val loss theo dải t ở bước 4000: B0 / E3a / E3b / E6 (nhiễu cố định, val30)

Giá trị tuyệt đối theo dải (band b = t ∈ [100b, 100b+99]) và tỉ số so với B0 cùng bước (< 1 = loss thấp hơn B0). E6: cùng nhiễu/target nhưng điều kiện là cache VLM từng ảnh. Hình: `figures/compare_bands_B0_E3a_E3b_E6.png`.

| run | step | val_loss | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| B0 | 4000 | 0.157556 | 0.634210 | 0.237891 | 0.055002 | 0.002394 |
| E3a | 4000 | 0.158145 | 0.636006 | 0.238829 | 0.055327 | 0.002403 |
| E3b | 4000 | 0.157226 | 0.633501 | 0.237253 | 0.054793 | 0.002369 |
| E6 | 4000 | 0.157534 | 0.634708 | 0.237742 | 0.054900 | 0.002356 |

| run | b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7 | b8 | b9 |
|---|---|---|---|---|---|---|---|---|---|---|
| B0 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| E3a | 1.0028 | 1.0038 | 1.0039 | 1.0045 | 1.0048 | 1.0059 | 1.0072 | 1.0077 | 1.0061 | 1.0038 |
| E3b | 0.9989 | 0.9977 | 0.9973 | 0.9974 | 0.9969 | 0.9962 | 0.9960 | 0.9950 | 0.9938 | 0.9896 |
| E6 | 1.0008 | 1.0001 | 0.9994 | 0.9991 | 0.9979 | 0.9981 | 0.9991 | 0.9953 | 0.9926 | 0.9841 |

### Theo vật thể, paired (`cpu/objects_paired_F`)

#### D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_F/per_object_v2.csv`.

##### night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | F_s0 − B0_s6000 | recall | 295 | 0.580 | 0.600 | -0.020 | [-0.052, +0.012] | 12/18 | CI contains 0 |
| person | F_s0 − B0_s6000 | FP rate | 8 | 0.250 | 0.375 | -0.125 | [-0.444, +0.000] | 0/1 | CI contains 0 (n = 8: không ổn định) |
| person | F_s0 − ThermalGen | recall | 295 | 0.580 | 0.505 | +0.075 | [+0.000, +0.149] | 64/42 | CI contains 0 |
| person | F_s0 − ThermalGen | FP rate | 8 | 0.250 | 0.250 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s0 − TherA_VLM4b_night_darkinit | recall | 295 | 0.580 | 0.580 | +0.000 | [-0.061, +0.064] | 38/38 | CI contains 0 |
| person | F_s0 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.250 | 0.250 | +0.000 | [-0.286, +0.400] | 1/1 | CI contains 0 (n = 8: không ổn định) |
| person | F_s0 − TherA_NIGHT_darkinit | recall | 295 | 0.580 | 0.386 | +0.193 | [+0.125, +0.264] | 78/21 | better |
| person | F_s0 − TherA_NIGHT_darkinit | FP rate | 8 | 0.250 | 0.250 | +0.000 | [-0.400, +0.375] | 1/1 | CI contains 0 (n = 8: không ổn định) |
| car | F_s0 − B0_s6000 | recall | 41 | 0.488 | 0.366 | +0.122 | [+0.000, +0.250] | 6/1 | CI contains 0 |
| car | F_s0 − B0_s6000 | FP rate | 51 | 0.255 | 0.235 | +0.020 | [-0.044, +0.085] | 2/1 | CI contains 0 |
| car | F_s0 − ThermalGen | recall | 41 | 0.488 | 0.634 | -0.146 | [-0.333, +0.045] | 9/15 | CI contains 0 |
| car | F_s0 − ThermalGen | FP rate | 51 | 0.255 | 0.216 | +0.039 | [-0.096, +0.164] | 7/5 | CI contains 0 |
| car | F_s0 − TherA_VLM4b_night_darkinit | recall | 41 | 0.488 | 0.659 | -0.171 | [-0.357, +0.024] | 5/12 | CI contains 0 |
| car | F_s0 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.255 | 0.176 | +0.078 | [-0.020, +0.188] | 6/2 | CI contains 0 |
| car | F_s0 − TherA_NIGHT_darkinit | recall | 41 | 0.488 | 0.561 | -0.073 | [-0.286, +0.152] | 9/12 | CI contains 0 |
| car | F_s0 − TherA_NIGHT_darkinit | FP rate | 51 | 0.255 | 0.294 | -0.039 | [-0.174, +0.071] | 5/7 | CI contains 0 |

##### night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | F_s0 − B0_s6000 | recall | 181 | 0.575 | 0.619 | -0.044 | [-0.084, -0.005] | 5/13 | worse |
| person | F_s0 − B0_s6000 | FP rate | 6 | 0.000 | 0.167 | -0.167 | [-0.667, +0.000] | 0/1 | CI contains 0 (n = 6: không ổn định) |
| person | F_s0 − ThermalGen | recall | 181 | 0.575 | 0.492 | +0.083 | [-0.013, +0.181] | 44/29 | CI contains 0 |
| person | F_s0 − ThermalGen | FP rate | 6 | 0.000 | 0.000 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s0 − TherA_VLM4b_night_darkinit | recall | 181 | 0.575 | 0.597 | -0.022 | [-0.104, +0.059] | 23/27 | CI contains 0 |
| person | F_s0 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.000 | 0.167 | -0.167 | [-0.400, +0.000] | 0/1 | CI contains 0 (n = 6: không ổn định) |
| person | F_s0 − TherA_NIGHT_darkinit | recall | 181 | 0.575 | 0.354 | +0.221 | [+0.135, +0.310] | 51/11 | better |
| person | F_s0 − TherA_NIGHT_darkinit | FP rate | 6 | 0.000 | 0.167 | -0.167 | [-0.667, +0.000] | 0/1 | CI contains 0 (n = 6: không ổn định) |
| car | F_s0 − B0_s6000 | recall | 34 | 0.500 | 0.382 | +0.118 | [+0.000, +0.269] | 5/1 | CI contains 0 |
| car | F_s0 − B0_s6000 | FP rate | 32 | 0.344 | 0.312 | +0.031 | [-0.077, +0.138] | 2/1 | CI contains 0 |
| car | F_s0 − ThermalGen | recall | 34 | 0.500 | 0.618 | -0.118 | [-0.333, +0.111] | 9/13 | CI contains 0 |
| car | F_s0 − ThermalGen | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.125, +0.212] | 5/3 | CI contains 0 |
| car | F_s0 − TherA_VLM4b_night_darkinit | recall | 34 | 0.500 | 0.706 | -0.206 | [-0.414, +0.000] | 4/11 | CI contains 0 |
| car | F_s0 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.344 | 0.219 | +0.125 | [+0.000, +0.286] | 5/1 | CI contains 0 |
| car | F_s0 − TherA_NIGHT_darkinit | recall | 34 | 0.500 | 0.588 | -0.088 | [-0.344, +0.167] | 8/11 | CI contains 0 |
| car | F_s0 − TherA_NIGHT_darkinit | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.105, +0.191] | 5/3 | CI contains 0 |


### Theo vật thể, paired (`cpu/objects_paired_FV`)

#### D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_FV/per_object_v2.csv`.

##### night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | FV_s0 − F_s0 | recall | 295 | 0.654 | 0.580 | +0.075 | [+0.032, +0.116] | 35/13 | better |
| person | FV_s0 − F_s0 | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s0 − I1_s6000 | recall | 295 | 0.654 | 0.664 | -0.010 | [-0.027, +0.007] | 3/6 | CI contains 0 |
| person | FV_s0 − I1_s6000 | FP rate | 8 | 0.375 | 0.375 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s0 − ThermalGen | recall | 295 | 0.654 | 0.505 | +0.149 | [+0.078, +0.217] | 73/29 | better |
| person | FV_s0 − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s0 − TherA_VLM4b_night_darkinit | recall | 295 | 0.654 | 0.580 | +0.075 | [+0.024, +0.126] | 44/22 | better |
| person | FV_s0 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.375 | 0.250 | +0.125 | [-0.250, +0.625] | 2/1 | CI contains 0 (n = 8: không ổn định) |
| car | FV_s0 − F_s0 | recall | 41 | 0.561 | 0.488 | +0.073 | [-0.071, +0.205] | 6/3 | CI contains 0 |
| car | FV_s0 − F_s0 | FP rate | 51 | 0.275 | 0.255 | +0.020 | [-0.086, +0.120] | 5/4 | CI contains 0 |
| car | FV_s0 − I1_s6000 | recall | 41 | 0.561 | 0.463 | +0.098 | [+0.020, +0.205] | 4/0 | better |
| car | FV_s0 − I1_s6000 | FP rate | 51 | 0.275 | 0.275 | +0.000 | [-0.059, +0.055] | 2/2 | CI contains 0 |
| car | FV_s0 − ThermalGen | recall | 41 | 0.561 | 0.634 | -0.073 | [-0.273, +0.118] | 10/13 | CI contains 0 |
| car | FV_s0 − ThermalGen | FP rate | 51 | 0.275 | 0.216 | +0.059 | [-0.083, +0.182] | 7/4 | CI contains 0 |
| car | FV_s0 − TherA_VLM4b_night_darkinit | recall | 41 | 0.561 | 0.659 | -0.098 | [-0.250, +0.051] | 4/8 | CI contains 0 |
| car | FV_s0 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.275 | 0.176 | +0.098 | [-0.016, +0.214] | 9/4 | CI contains 0 |

##### night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | FV_s0 − F_s0 | recall | 181 | 0.652 | 0.575 | +0.077 | [+0.019, +0.136] | 23/9 | better |
| person | FV_s0 − F_s0 | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s0 − I1_s6000 | recall | 181 | 0.652 | 0.674 | -0.022 | [-0.044, -0.005] | 0/4 | worse |
| person | FV_s0 − I1_s6000 | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s0 − ThermalGen | recall | 181 | 0.652 | 0.492 | +0.160 | [+0.072, +0.250] | 48/19 | better |
| person | FV_s0 − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s0 − TherA_VLM4b_night_darkinit | recall | 181 | 0.652 | 0.597 | +0.055 | [-0.016, +0.123] | 25/15 | CI contains 0 |
| person | FV_s0 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [-0.385, +0.667] | 1/1 | CI contains 0 (n = 6: không ổn định) |
| car | FV_s0 − F_s0 | recall | 34 | 0.588 | 0.500 | +0.088 | [-0.086, +0.263] | 6/3 | CI contains 0 |
| car | FV_s0 − F_s0 | FP rate | 32 | 0.344 | 0.344 | +0.000 | [-0.128, +0.120] | 3/3 | CI contains 0 |
| car | FV_s0 − I1_s6000 | recall | 34 | 0.588 | 0.500 | +0.088 | [+0.000, +0.200] | 3/0 | CI contains 0 |
| car | FV_s0 − I1_s6000 | FP rate | 32 | 0.344 | 0.375 | -0.031 | [-0.111, +0.000] | 1/2 | CI contains 0 |
| car | FV_s0 − ThermalGen | recall | 34 | 0.588 | 0.618 | -0.029 | [-0.250, +0.200] | 10/11 | CI contains 0 |
| car | FV_s0 − ThermalGen | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.176, +0.250] | 6/4 | CI contains 0 |
| car | FV_s0 − TherA_VLM4b_night_darkinit | recall | 34 | 0.588 | 0.706 | -0.118 | [-0.281, +0.030] | 3/7 | CI contains 0 |
| car | FV_s0 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.344 | 0.219 | +0.125 | [+0.025, +0.259] | 6/2 | worse |


### Theo vật thể, paired (`cpu/objects_paired_I1`)

#### D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_I1/per_object_v2.csv`.

##### night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | I1_s6000 − B0_s6000 | recall | 295 | 0.664 | 0.600 | +0.064 | [+0.018, +0.109] | 34/15 | better |
| person | I1_s6000 − B0_s6000 | FP rate | 8 | 0.375 | 0.375 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | I1_s6000 − TherA_VLM4b_night_darkinit | recall | 295 | 0.664 | 0.580 | +0.085 | [+0.037, +0.134] | 44/19 | better |
| person | I1_s6000 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.375 | 0.250 | +0.125 | [-0.250, +0.625] | 2/1 | CI contains 0 (n = 8: không ổn định) |
| person | I1_s6000 − ThermalGen | recall | 295 | 0.664 | 0.505 | +0.159 | [+0.088, +0.227] | 77/30 | better |
| person | I1_s6000 − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| car | I1_s6000 − B0_s6000 | recall | 41 | 0.463 | 0.366 | +0.098 | [+0.000, +0.211] | 5/1 | CI contains 0 |
| car | I1_s6000 − B0_s6000 | FP rate | 51 | 0.275 | 0.235 | +0.039 | [-0.083, +0.167] | 5/3 | CI contains 0 |
| car | I1_s6000 − TherA_VLM4b_night_darkinit | recall | 41 | 0.463 | 0.659 | -0.195 | [-0.343, -0.053] | 2/10 | worse |
| car | I1_s6000 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.275 | 0.176 | +0.098 | [-0.000, +0.209] | 9/4 | CI contains 0 |
| car | I1_s6000 − ThermalGen | recall | 41 | 0.463 | 0.634 | -0.171 | [-0.375, +0.027] | 9/16 | CI contains 0 |
| car | I1_s6000 − ThermalGen | FP rate | 51 | 0.275 | 0.216 | +0.059 | [-0.091, +0.187] | 8/5 | CI contains 0 |

##### night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | I1_s6000 − B0_s6000 | recall | 181 | 0.674 | 0.619 | +0.055 | [+0.000, +0.114] | 20/10 | CI contains 0 |
| person | I1_s6000 − B0_s6000 | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | I1_s6000 − TherA_VLM4b_night_darkinit | recall | 181 | 0.674 | 0.597 | +0.077 | [+0.011, +0.141] | 25/11 | better |
| person | I1_s6000 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [-0.385, +0.667] | 1/1 | CI contains 0 (n = 6: không ổn định) |
| person | I1_s6000 − ThermalGen | recall | 181 | 0.674 | 0.492 | +0.182 | [+0.094, +0.269] | 51/18 | better |
| person | I1_s6000 − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| car | I1_s6000 − B0_s6000 | recall | 34 | 0.500 | 0.382 | +0.118 | [+0.000, +0.250] | 5/1 | CI contains 0 |
| car | I1_s6000 − B0_s6000 | FP rate | 32 | 0.375 | 0.312 | +0.062 | [-0.107, +0.235] | 4/2 | CI contains 0 |
| car | I1_s6000 − TherA_VLM4b_night_darkinit | recall | 34 | 0.500 | 0.706 | -0.206 | [-0.382, -0.057] | 2/9 | worse |
| car | I1_s6000 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.375 | 0.219 | +0.156 | [+0.033, +0.310] | 7/2 | worse |
| car | I1_s6000 − ThermalGen | recall | 34 | 0.500 | 0.618 | -0.118 | [-0.344, +0.114] | 9/13 | CI contains 0 |
| car | I1_s6000 − ThermalGen | FP rate | 32 | 0.375 | 0.281 | +0.094 | [-0.143, +0.289] | 7/4 | CI contains 0 |


### Theo vật thể, paired (`cpu/objects_paired_E7`)

#### D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_E7/per_object_v2.csv`.

##### night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | E7_s4000 − B0_s6000 | recall | 295 | 0.624 | 0.600 | +0.024 | [-0.021, +0.072] | 29/22 | CI contains 0 |
| person | E7_s4000 − B0_s6000 | FP rate | 8 | 0.250 | 0.375 | -0.125 | [-0.400, +0.000] | 0/1 | CI contains 0 (n = 8: không ổn định) |
| person | E7_s4000 − TherA_NIGHT_darkinit | recall | 295 | 0.624 | 0.386 | +0.237 | [+0.168, +0.308] | 93/23 | better |
| person | E7_s4000 − TherA_NIGHT_darkinit | FP rate | 8 | 0.250 | 0.250 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | E7_s4000 − ThermalGen | recall | 295 | 0.624 | 0.505 | +0.119 | [+0.054, +0.189] | 66/31 | better |
| person | E7_s4000 − ThermalGen | FP rate | 8 | 0.250 | 0.250 | +0.000 | [-0.375, +0.400] | 1/1 | CI contains 0 (n = 8: không ổn định) |
| car | E7_s4000 − B0_s6000 | recall | 41 | 0.610 | 0.366 | +0.244 | [+0.125, +0.375] | 10/0 | better |
| car | E7_s4000 − B0_s6000 | FP rate | 51 | 0.333 | 0.235 | +0.098 | [-0.036, +0.239] | 8/3 | CI contains 0 |
| car | E7_s4000 − TherA_NIGHT_darkinit | recall | 41 | 0.610 | 0.561 | +0.049 | [-0.180, +0.267] | 11/9 | CI contains 0 |
| car | E7_s4000 − TherA_NIGHT_darkinit | FP rate | 51 | 0.333 | 0.294 | +0.039 | [-0.118, +0.196] | 8/6 | CI contains 0 |
| car | E7_s4000 − ThermalGen | recall | 41 | 0.610 | 0.634 | -0.024 | [-0.206, +0.161] | 10/11 | CI contains 0 |
| car | E7_s4000 − ThermalGen | FP rate | 51 | 0.333 | 0.216 | +0.118 | [-0.038, +0.268] | 11/5 | CI contains 0 |

##### night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | E7_s4000 − B0_s6000 | recall | 181 | 0.608 | 0.619 | -0.011 | [-0.073, +0.054] | 17/19 | CI contains 0 |
| person | E7_s4000 − B0_s6000 | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | E7_s4000 − TherA_NIGHT_darkinit | recall | 181 | 0.608 | 0.354 | +0.254 | [+0.162, +0.346] | 60/14 | better |
| person | E7_s4000 − TherA_NIGHT_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | E7_s4000 − ThermalGen | recall | 181 | 0.608 | 0.492 | +0.116 | [+0.024, +0.211] | 44/23 | better |
| person | E7_s4000 − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| car | E7_s4000 − B0_s6000 | recall | 34 | 0.618 | 0.382 | +0.235 | [+0.108, +0.364] | 8/0 | better |
| car | E7_s4000 − B0_s6000 | FP rate | 32 | 0.344 | 0.312 | +0.031 | [-0.107, +0.167] | 3/2 | CI contains 0 |
| car | E7_s4000 − TherA_NIGHT_darkinit | recall | 34 | 0.618 | 0.588 | +0.029 | [-0.226, +0.273] | 9/8 | CI contains 0 |
| car | E7_s4000 − TherA_NIGHT_darkinit | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.103, +0.194] | 4/2 | CI contains 0 |
| car | E7_s4000 − ThermalGen | recall | 34 | 0.618 | 0.618 | +0.000 | [-0.229, +0.211] | 10/10 | CI contains 0 |
| car | E7_s4000 − ThermalGen | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.120, +0.222] | 5/3 | CI contains 0 |


### Theo vật thể, paired (`cpu/objects_paired`)

#### D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_b0/per_object_v2.csv`.

##### night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | B0_s6000 − ThermalGen | recall | 295 | 0.600 | 0.505 | +0.095 | [+0.022, +0.167] | 68/40 | better |
| person | B0_s6000 − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | B0_s6000 − TherA_VLM4b_night_darkinit | recall | 295 | 0.600 | 0.580 | +0.020 | [-0.035, +0.080] | 38/32 | CI contains 0 |
| person | B0_s6000 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.375 | 0.250 | +0.125 | [-0.250, +0.625] | 2/1 | CI contains 0 (n = 8: không ổn định) |
| car | B0_s6000 − ThermalGen | recall | 41 | 0.366 | 0.634 | -0.268 | [-0.452, -0.073] | 8/19 | worse |
| car | B0_s6000 − ThermalGen | FP rate | 51 | 0.235 | 0.216 | +0.020 | [-0.119, +0.156] | 7/6 | CI contains 0 |
| car | B0_s6000 − TherA_VLM4b_night_darkinit | recall | 41 | 0.366 | 0.659 | -0.293 | [-0.450, -0.140] | 2/14 | worse |
| car | B0_s6000 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.235 | 0.176 | +0.059 | [-0.065, +0.184] | 6/3 | CI contains 0 |

##### night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | B0_s6000 − ThermalGen | recall | 181 | 0.619 | 0.492 | +0.127 | [+0.030, +0.222] | 49/26 | better |
| person | B0_s6000 − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | B0_s6000 − TherA_VLM4b_night_darkinit | recall | 181 | 0.619 | 0.597 | +0.022 | [-0.054, +0.094] | 24/20 | CI contains 0 |
| person | B0_s6000 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [-0.385, +0.667] | 1/1 | CI contains 0 (n = 6: không ổn định) |
| car | B0_s6000 − ThermalGen | recall | 34 | 0.382 | 0.618 | -0.235 | [-0.450, +0.000] | 8/16 | CI contains 0 |
| car | B0_s6000 − ThermalGen | FP rate | 32 | 0.312 | 0.281 | +0.031 | [-0.172, +0.207] | 5/4 | CI contains 0 |
| car | B0_s6000 − TherA_VLM4b_night_darkinit | recall | 34 | 0.382 | 0.706 | -0.324 | [-0.500, -0.156] | 2/13 | worse |
| car | B0_s6000 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.312 | 0.219 | +0.094 | [-0.095, +0.276] | 5/2 | CI contains 0 |


### E6: trích cache VLM train_night

- ảnh: 517, xong: True, mới: 509, dùng lại (sha256 khớp): 8, ghi đè (sha256 lệch): 0; L = [627]; peak reserved 6096 MiB; cos đuôi text vs NIGHT 0.2915568938568897

### C2 (objects_v2_b0)

#### Per-object v2 (TP/FP/FN/TN of the hot state) night152 (256 px, objects >= 15 px, hot = z > 0.25)

GT hot = object hotter than its 15x15 ring in GT (z_GT > 0.25); pred hot likewise in the prediction. Positive = GT hot.
acc = (TP+TN)/n; precision = TP/(TP+FP); recall = TP/(TP+FN) (= old hit rate restricted to GT-hot objects); F1.
95% CI = cluster bootstrap over images (1000x). bike has very few GT-hot objects -> precision/recall/F1 unstable.

##### night152 (n img = 152)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 92 | 41 | 26 | 11 | 15 | 40 | 0.717 | 0.703 | 0.634 | 0.667 [0.535, 0.782] |
| car | TherA_NIGHT | 92 | 41 | 16 | 7 | 25 | 44 | 0.652 | 0.696 | 0.390 | 0.500 [0.321, 0.659] |
| car | TherA_NIGHT_darkinit | 92 | 41 | 23 | 15 | 18 | 36 | 0.641 | 0.605 | 0.561 | 0.582 [0.451, 0.690] |
| car | TherA_VLM4b_night_darkinit | 92 | 41 | 27 | 9 | 14 | 42 | 0.750 | 0.750 | 0.659 | 0.701 [0.585, 0.800] |
| car | B0_s6000 | 92 | 41 | 15 | 12 | 26 | 39 | 0.587 | 0.556 | 0.366 | 0.441 [0.328, 0.551] |
| person | ThermalGen | 303 | 295 | 149 | 2 | 146 | 6 | 0.512 | 0.987 | 0.505 | 0.668 [0.617, 0.716] |
| person | TherA_NIGHT | 303 | 295 | 84 | 2 | 211 | 6 | 0.297 | 0.977 | 0.285 | 0.441 [0.367, 0.507] |
| person | TherA_NIGHT_darkinit | 303 | 295 | 114 | 2 | 181 | 6 | 0.396 | 0.983 | 0.386 | 0.555 [0.487, 0.616] |
| person | TherA_VLM4b_night_darkinit | 303 | 295 | 171 | 2 | 124 | 6 | 0.584 | 0.988 | 0.580 | 0.731 [0.683, 0.776] |
| person | B0_s6000 | 303 | 295 | 177 | 3 | 118 | 5 | 0.601 | 0.983 | 0.600 | 0.745 [0.693, 0.797] |
| bike | ThermalGen | 67 | 5 | 2 | 9 | 3 | 53 | 0.821 | 0.182 | 0.400 | 0.250 [0.000, 0.534] |
| bike | TherA_NIGHT | 67 | 5 | 3 | 4 | 2 | 58 | 0.910 | 0.429 | 0.600 | 0.500 [0.000, 0.834] |
| bike | TherA_NIGHT_darkinit | 67 | 5 | 3 | 9 | 2 | 53 | 0.836 | 0.250 | 0.600 | 0.353 [0.000, 0.667] |
| bike | TherA_VLM4b_night_darkinit | 67 | 5 | 3 | 12 | 2 | 50 | 0.791 | 0.200 | 0.600 | 0.300 [0.000, 0.522] |
| bike | B0_s6000 | 67 | 5 | 3 | 16 | 2 | 46 | 0.731 | 0.158 | 0.600 | 0.250 [0.000, 0.534] |

##### night152-clean (n img = 98)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 66 | 34 | 21 | 9 | 13 | 23 | 0.667 | 0.700 | 0.618 | 0.656 [0.500, 0.791] |
| car | TherA_NIGHT | 66 | 34 | 15 | 3 | 19 | 29 | 0.667 | 0.833 | 0.441 | 0.577 [0.383, 0.733] |
| car | TherA_NIGHT_darkinit | 66 | 34 | 20 | 9 | 14 | 23 | 0.652 | 0.690 | 0.588 | 0.635 [0.492, 0.764] |
| car | TherA_VLM4b_night_darkinit | 66 | 34 | 24 | 7 | 10 | 25 | 0.742 | 0.774 | 0.706 | 0.738 [0.621, 0.842] |
| car | B0_s6000 | 66 | 34 | 13 | 10 | 21 | 22 | 0.530 | 0.565 | 0.382 | 0.456 [0.320, 0.577] |
| person | ThermalGen | 187 | 181 | 89 | 0 | 92 | 6 | 0.508 | 1.000 | 0.492 | 0.659 [0.589, 0.720] |
| person | TherA_NIGHT | 187 | 181 | 48 | 1 | 133 | 5 | 0.283 | 0.980 | 0.265 | 0.417 [0.328, 0.498] |
| person | TherA_NIGHT_darkinit | 187 | 181 | 64 | 1 | 117 | 5 | 0.369 | 0.985 | 0.354 | 0.520 [0.437, 0.601] |
| person | TherA_VLM4b_night_darkinit | 187 | 181 | 108 | 1 | 73 | 5 | 0.604 | 0.991 | 0.597 | 0.745 [0.694, 0.791] |
| person | B0_s6000 | 187 | 181 | 112 | 1 | 69 | 5 | 0.626 | 0.991 | 0.619 | 0.762 [0.699, 0.816] |
| bike | ThermalGen | 39 | 3 | 1 | 5 | 2 | 31 | 0.821 | 0.167 | 0.333 | 0.222 [0.000, 0.571] |
| bike | TherA_NIGHT | 39 | 3 | 2 | 2 | 1 | 34 | 0.923 | 0.500 | 0.667 | 0.571 [0.000, 1.000] |
| bike | TherA_NIGHT_darkinit | 39 | 3 | 2 | 5 | 1 | 31 | 0.846 | 0.286 | 0.667 | 0.400 [0.000, 0.750] |
| bike | TherA_VLM4b_night_darkinit | 39 | 3 | 2 | 7 | 1 | 29 | 0.795 | 0.222 | 0.667 | 0.333 [0.000, 0.667] |
| bike | B0_s6000 | 39 | 3 | 1 | 8 | 2 | 28 | 0.744 | 0.111 | 0.333 | 0.167 [0.000, 0.462] |


### C2 (objects_v2_I1)

#### Per-object v2 (TP/FP/FN/TN of the hot state) night152 (256 px, objects >= 15 px, hot = z > 0.25)

GT hot = object hotter than its 15x15 ring in GT (z_GT > 0.25); pred hot likewise in the prediction. Positive = GT hot.
acc = (TP+TN)/n; precision = TP/(TP+FP); recall = TP/(TP+FN) (= old hit rate restricted to GT-hot objects); F1.
95% CI = cluster bootstrap over images (1000x). bike has very few GT-hot objects -> precision/recall/F1 unstable.

##### night152 (n img = 152)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 92 | 41 | 26 | 11 | 15 | 40 | 0.717 | 0.703 | 0.634 | 0.667 [0.535, 0.782] |
| car | TherA_NIGHT | 92 | 41 | 16 | 7 | 25 | 44 | 0.652 | 0.696 | 0.390 | 0.500 [0.321, 0.659] |
| car | TherA_NIGHT_darkinit | 92 | 41 | 23 | 15 | 18 | 36 | 0.641 | 0.605 | 0.561 | 0.582 [0.451, 0.690] |
| car | TherA_VLM4b_night_darkinit | 92 | 41 | 27 | 9 | 14 | 42 | 0.750 | 0.750 | 0.659 | 0.701 [0.585, 0.800] |
| car | B0_s6000 | 92 | 41 | 15 | 12 | 26 | 39 | 0.587 | 0.556 | 0.366 | 0.441 [0.328, 0.551] |
| car | I1_s6000 | 92 | 41 | 19 | 14 | 22 | 37 | 0.609 | 0.576 | 0.463 | 0.514 [0.369, 0.634] |
| person | ThermalGen | 303 | 295 | 149 | 2 | 146 | 6 | 0.512 | 0.987 | 0.505 | 0.668 [0.619, 0.718] |
| person | TherA_NIGHT | 303 | 295 | 84 | 2 | 211 | 6 | 0.297 | 0.977 | 0.285 | 0.441 [0.363, 0.509] |
| person | TherA_NIGHT_darkinit | 303 | 295 | 114 | 2 | 181 | 6 | 0.396 | 0.983 | 0.386 | 0.555 [0.490, 0.619] |
| person | TherA_VLM4b_night_darkinit | 303 | 295 | 171 | 2 | 124 | 6 | 0.584 | 0.988 | 0.580 | 0.731 [0.683, 0.778] |
| person | B0_s6000 | 303 | 295 | 177 | 3 | 118 | 5 | 0.601 | 0.983 | 0.600 | 0.745 [0.696, 0.794] |
| person | I1_s6000 | 303 | 295 | 196 | 3 | 99 | 5 | 0.663 | 0.985 | 0.664 | 0.794 [0.749, 0.832] |
| bike | ThermalGen | 67 | 5 | 2 | 9 | 3 | 53 | 0.821 | 0.182 | 0.400 | 0.250 [0.000, 0.522] |
| bike | TherA_NIGHT | 67 | 5 | 3 | 4 | 2 | 58 | 0.910 | 0.429 | 0.600 | 0.500 [0.000, 0.834] |
| bike | TherA_NIGHT_darkinit | 67 | 5 | 3 | 9 | 2 | 53 | 0.836 | 0.250 | 0.600 | 0.353 [0.000, 0.667] |
| bike | TherA_VLM4b_night_darkinit | 67 | 5 | 3 | 12 | 2 | 50 | 0.791 | 0.200 | 0.600 | 0.300 [0.000, 0.533] |
| bike | B0_s6000 | 67 | 5 | 3 | 16 | 2 | 46 | 0.731 | 0.158 | 0.600 | 0.250 [0.000, 0.560] |
| bike | I1_s6000 | 67 | 5 | 2 | 8 | 3 | 54 | 0.836 | 0.200 | 0.400 | 0.267 [0.000, 0.556] |

##### night152-clean (n img = 98)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 66 | 34 | 21 | 9 | 13 | 23 | 0.667 | 0.700 | 0.618 | 0.656 [0.512, 0.779] |
| car | TherA_NIGHT | 66 | 34 | 15 | 3 | 19 | 29 | 0.667 | 0.833 | 0.441 | 0.577 [0.377, 0.727] |
| car | TherA_NIGHT_darkinit | 66 | 34 | 20 | 9 | 14 | 23 | 0.652 | 0.690 | 0.588 | 0.635 [0.492, 0.765] |
| car | TherA_VLM4b_night_darkinit | 66 | 34 | 24 | 7 | 10 | 25 | 0.742 | 0.774 | 0.706 | 0.738 [0.625, 0.839] |
| car | B0_s6000 | 66 | 34 | 13 | 10 | 21 | 22 | 0.530 | 0.565 | 0.382 | 0.456 [0.316, 0.581] |
| car | I1_s6000 | 66 | 34 | 17 | 12 | 17 | 20 | 0.561 | 0.586 | 0.500 | 0.540 [0.393, 0.679] |
| person | ThermalGen | 187 | 181 | 89 | 0 | 92 | 6 | 0.508 | 1.000 | 0.492 | 0.659 [0.590, 0.719] |
| person | TherA_NIGHT | 187 | 181 | 48 | 1 | 133 | 5 | 0.283 | 0.980 | 0.265 | 0.417 [0.322, 0.498] |
| person | TherA_NIGHT_darkinit | 187 | 181 | 64 | 1 | 117 | 5 | 0.369 | 0.985 | 0.354 | 0.520 [0.431, 0.607] |
| person | TherA_VLM4b_night_darkinit | 187 | 181 | 108 | 1 | 73 | 5 | 0.604 | 0.991 | 0.597 | 0.745 [0.692, 0.792] |
| person | B0_s6000 | 187 | 181 | 112 | 1 | 69 | 5 | 0.626 | 0.991 | 0.619 | 0.762 [0.703, 0.817] |
| person | I1_s6000 | 187 | 181 | 122 | 1 | 59 | 5 | 0.679 | 0.992 | 0.674 | 0.803 [0.745, 0.852] |
| bike | ThermalGen | 39 | 3 | 1 | 5 | 2 | 31 | 0.821 | 0.167 | 0.333 | 0.222 [0.000, 0.600] |
| bike | TherA_NIGHT | 39 | 3 | 2 | 2 | 1 | 34 | 0.923 | 0.500 | 0.667 | 0.571 [0.000, 1.000] |
| bike | TherA_NIGHT_darkinit | 39 | 3 | 2 | 5 | 1 | 31 | 0.846 | 0.286 | 0.667 | 0.400 [0.000, 0.769] |
| bike | TherA_VLM4b_night_darkinit | 39 | 3 | 2 | 7 | 1 | 29 | 0.795 | 0.222 | 0.667 | 0.333 [0.000, 0.667] |
| bike | B0_s6000 | 39 | 3 | 1 | 8 | 2 | 28 | 0.744 | 0.111 | 0.333 | 0.167 [0.000, 0.500] |
| bike | I1_s6000 | 39 | 3 | 1 | 6 | 2 | 30 | 0.795 | 0.143 | 0.333 | 0.200 [0.000, 0.534] |


### C2 (objects_v2_E7)

#### Per-object v2 (TP/FP/FN/TN of the hot state) night152 (256 px, objects >= 15 px, hot = z > 0.25)

GT hot = object hotter than its 15x15 ring in GT (z_GT > 0.25); pred hot likewise in the prediction. Positive = GT hot.
acc = (TP+TN)/n; precision = TP/(TP+FP); recall = TP/(TP+FN) (= old hit rate restricted to GT-hot objects); F1.
95% CI = cluster bootstrap over images (1000x). bike has very few GT-hot objects -> precision/recall/F1 unstable.

##### night152 (n img = 152)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 92 | 41 | 26 | 11 | 15 | 40 | 0.717 | 0.703 | 0.634 | 0.667 [0.535, 0.782] |
| car | TherA_NIGHT | 92 | 41 | 16 | 7 | 25 | 44 | 0.652 | 0.696 | 0.390 | 0.500 [0.321, 0.659] |
| car | TherA_NIGHT_darkinit | 92 | 41 | 23 | 15 | 18 | 36 | 0.641 | 0.605 | 0.561 | 0.582 [0.451, 0.690] |
| car | TherA_VLM4b_night_darkinit | 92 | 41 | 27 | 9 | 14 | 42 | 0.750 | 0.750 | 0.659 | 0.701 [0.585, 0.800] |
| car | B0_s6000 | 92 | 41 | 15 | 12 | 26 | 39 | 0.587 | 0.556 | 0.366 | 0.441 [0.328, 0.551] |
| car | E7_s4000 | 92 | 41 | 25 | 17 | 16 | 34 | 0.641 | 0.595 | 0.610 | 0.602 [0.479, 0.714] |
| person | ThermalGen | 303 | 295 | 149 | 2 | 146 | 6 | 0.512 | 0.987 | 0.505 | 0.668 [0.619, 0.718] |
| person | TherA_NIGHT | 303 | 295 | 84 | 2 | 211 | 6 | 0.297 | 0.977 | 0.285 | 0.441 [0.363, 0.509] |
| person | TherA_NIGHT_darkinit | 303 | 295 | 114 | 2 | 181 | 6 | 0.396 | 0.983 | 0.386 | 0.555 [0.490, 0.619] |
| person | TherA_VLM4b_night_darkinit | 303 | 295 | 171 | 2 | 124 | 6 | 0.584 | 0.988 | 0.580 | 0.731 [0.683, 0.778] |
| person | B0_s6000 | 303 | 295 | 177 | 3 | 118 | 5 | 0.601 | 0.983 | 0.600 | 0.745 [0.696, 0.794] |
| person | E7_s4000 | 303 | 295 | 184 | 2 | 111 | 6 | 0.627 | 0.989 | 0.624 | 0.765 [0.718, 0.807] |
| bike | ThermalGen | 67 | 5 | 2 | 9 | 3 | 53 | 0.821 | 0.182 | 0.400 | 0.250 [0.000, 0.522] |
| bike | TherA_NIGHT | 67 | 5 | 3 | 4 | 2 | 58 | 0.910 | 0.429 | 0.600 | 0.500 [0.000, 0.834] |
| bike | TherA_NIGHT_darkinit | 67 | 5 | 3 | 9 | 2 | 53 | 0.836 | 0.250 | 0.600 | 0.353 [0.000, 0.667] |
| bike | TherA_VLM4b_night_darkinit | 67 | 5 | 3 | 12 | 2 | 50 | 0.791 | 0.200 | 0.600 | 0.300 [0.000, 0.533] |
| bike | B0_s6000 | 67 | 5 | 3 | 16 | 2 | 46 | 0.731 | 0.158 | 0.600 | 0.250 [0.000, 0.560] |
| bike | E7_s4000 | 67 | 5 | 1 | 18 | 4 | 44 | 0.672 | 0.053 | 0.200 | 0.083 [0.000, 0.286] |

##### night152-clean (n img = 98)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 66 | 34 | 21 | 9 | 13 | 23 | 0.667 | 0.700 | 0.618 | 0.656 [0.512, 0.779] |
| car | TherA_NIGHT | 66 | 34 | 15 | 3 | 19 | 29 | 0.667 | 0.833 | 0.441 | 0.577 [0.377, 0.727] |
| car | TherA_NIGHT_darkinit | 66 | 34 | 20 | 9 | 14 | 23 | 0.652 | 0.690 | 0.588 | 0.635 [0.492, 0.765] |
| car | TherA_VLM4b_night_darkinit | 66 | 34 | 24 | 7 | 10 | 25 | 0.742 | 0.774 | 0.706 | 0.738 [0.625, 0.839] |
| car | B0_s6000 | 66 | 34 | 13 | 10 | 21 | 22 | 0.530 | 0.565 | 0.382 | 0.456 [0.316, 0.581] |
| car | E7_s4000 | 66 | 34 | 21 | 11 | 13 | 21 | 0.636 | 0.656 | 0.618 | 0.636 [0.500, 0.757] |
| person | ThermalGen | 187 | 181 | 89 | 0 | 92 | 6 | 0.508 | 1.000 | 0.492 | 0.659 [0.590, 0.719] |
| person | TherA_NIGHT | 187 | 181 | 48 | 1 | 133 | 5 | 0.283 | 0.980 | 0.265 | 0.417 [0.322, 0.498] |
| person | TherA_NIGHT_darkinit | 187 | 181 | 64 | 1 | 117 | 5 | 0.369 | 0.985 | 0.354 | 0.520 [0.431, 0.607] |
| person | TherA_VLM4b_night_darkinit | 187 | 181 | 108 | 1 | 73 | 5 | 0.604 | 0.991 | 0.597 | 0.745 [0.692, 0.792] |
| person | B0_s6000 | 187 | 181 | 112 | 1 | 69 | 5 | 0.626 | 0.991 | 0.619 | 0.762 [0.703, 0.817] |
| person | E7_s4000 | 187 | 181 | 110 | 1 | 71 | 5 | 0.615 | 0.991 | 0.608 | 0.753 [0.695, 0.809] |
| bike | ThermalGen | 39 | 3 | 1 | 5 | 2 | 31 | 0.821 | 0.167 | 0.333 | 0.222 [0.000, 0.600] |
| bike | TherA_NIGHT | 39 | 3 | 2 | 2 | 1 | 34 | 0.923 | 0.500 | 0.667 | 0.571 [0.000, 1.000] |
| bike | TherA_NIGHT_darkinit | 39 | 3 | 2 | 5 | 1 | 31 | 0.846 | 0.286 | 0.667 | 0.400 [0.000, 0.769] |
| bike | TherA_VLM4b_night_darkinit | 39 | 3 | 2 | 7 | 1 | 29 | 0.795 | 0.222 | 0.667 | 0.333 [0.000, 0.667] |
| bike | B0_s6000 | 39 | 3 | 1 | 8 | 2 | 28 | 0.744 | 0.111 | 0.333 | 0.167 [0.000, 0.500] |
| bike | E7_s4000 | 39 | 3 | 0 | 10 | 3 | 26 | 0.667 | 0.000 | 0.000 | 0.000 [0.000, 0.000] |


### C2 (objects_v2_F)

#### Per-object v2 (TP/FP/FN/TN of the hot state) night152 (256 px, objects >= 15 px, hot = z > 0.25)

GT hot = object hotter than its 15x15 ring in GT (z_GT > 0.25); pred hot likewise in the prediction. Positive = GT hot.
acc = (TP+TN)/n; precision = TP/(TP+FP); recall = TP/(TP+FN) (= old hit rate restricted to GT-hot objects); F1.
95% CI = cluster bootstrap over images (1000x). bike has very few GT-hot objects -> precision/recall/F1 unstable.

##### night152 (n img = 152)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 92 | 41 | 26 | 11 | 15 | 40 | 0.717 | 0.703 | 0.634 | 0.667 [0.535, 0.782] |
| car | TherA_NIGHT | 92 | 41 | 16 | 7 | 25 | 44 | 0.652 | 0.696 | 0.390 | 0.500 [0.321, 0.659] |
| car | TherA_NIGHT_darkinit | 92 | 41 | 23 | 15 | 18 | 36 | 0.641 | 0.605 | 0.561 | 0.582 [0.451, 0.690] |
| car | TherA_VLM4b_night_darkinit | 92 | 41 | 27 | 9 | 14 | 42 | 0.750 | 0.750 | 0.659 | 0.701 [0.585, 0.800] |
| car | B0_s6000 | 92 | 41 | 15 | 12 | 26 | 39 | 0.587 | 0.556 | 0.366 | 0.441 [0.328, 0.551] |
| car | F_s0 | 92 | 41 | 20 | 13 | 21 | 38 | 0.630 | 0.606 | 0.488 | 0.541 [0.414, 0.656] |
| person | ThermalGen | 303 | 295 | 149 | 2 | 146 | 6 | 0.512 | 0.987 | 0.505 | 0.668 [0.619, 0.718] |
| person | TherA_NIGHT | 303 | 295 | 84 | 2 | 211 | 6 | 0.297 | 0.977 | 0.285 | 0.441 [0.363, 0.509] |
| person | TherA_NIGHT_darkinit | 303 | 295 | 114 | 2 | 181 | 6 | 0.396 | 0.983 | 0.386 | 0.555 [0.490, 0.619] |
| person | TherA_VLM4b_night_darkinit | 303 | 295 | 171 | 2 | 124 | 6 | 0.584 | 0.988 | 0.580 | 0.731 [0.683, 0.778] |
| person | B0_s6000 | 303 | 295 | 177 | 3 | 118 | 5 | 0.601 | 0.983 | 0.600 | 0.745 [0.696, 0.794] |
| person | F_s0 | 303 | 295 | 171 | 2 | 124 | 6 | 0.584 | 0.988 | 0.580 | 0.731 [0.681, 0.779] |
| bike | ThermalGen | 67 | 5 | 2 | 9 | 3 | 53 | 0.821 | 0.182 | 0.400 | 0.250 [0.000, 0.522] |
| bike | TherA_NIGHT | 67 | 5 | 3 | 4 | 2 | 58 | 0.910 | 0.429 | 0.600 | 0.500 [0.000, 0.834] |
| bike | TherA_NIGHT_darkinit | 67 | 5 | 3 | 9 | 2 | 53 | 0.836 | 0.250 | 0.600 | 0.353 [0.000, 0.667] |
| bike | TherA_VLM4b_night_darkinit | 67 | 5 | 3 | 12 | 2 | 50 | 0.791 | 0.200 | 0.600 | 0.300 [0.000, 0.533] |
| bike | B0_s6000 | 67 | 5 | 3 | 16 | 2 | 46 | 0.731 | 0.158 | 0.600 | 0.250 [0.000, 0.560] |
| bike | F_s0 | 67 | 5 | 2 | 13 | 3 | 49 | 0.761 | 0.133 | 0.400 | 0.200 [0.000, 0.519] |

##### night152-clean (n img = 98)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 66 | 34 | 21 | 9 | 13 | 23 | 0.667 | 0.700 | 0.618 | 0.656 [0.512, 0.779] |
| car | TherA_NIGHT | 66 | 34 | 15 | 3 | 19 | 29 | 0.667 | 0.833 | 0.441 | 0.577 [0.377, 0.727] |
| car | TherA_NIGHT_darkinit | 66 | 34 | 20 | 9 | 14 | 23 | 0.652 | 0.690 | 0.588 | 0.635 [0.492, 0.765] |
| car | TherA_VLM4b_night_darkinit | 66 | 34 | 24 | 7 | 10 | 25 | 0.742 | 0.774 | 0.706 | 0.738 [0.625, 0.839] |
| car | B0_s6000 | 66 | 34 | 13 | 10 | 21 | 22 | 0.530 | 0.565 | 0.382 | 0.456 [0.316, 0.581] |
| car | F_s0 | 66 | 34 | 17 | 11 | 17 | 21 | 0.576 | 0.607 | 0.500 | 0.548 [0.407, 0.677] |
| person | ThermalGen | 187 | 181 | 89 | 0 | 92 | 6 | 0.508 | 1.000 | 0.492 | 0.659 [0.590, 0.719] |
| person | TherA_NIGHT | 187 | 181 | 48 | 1 | 133 | 5 | 0.283 | 0.980 | 0.265 | 0.417 [0.322, 0.498] |
| person | TherA_NIGHT_darkinit | 187 | 181 | 64 | 1 | 117 | 5 | 0.369 | 0.985 | 0.354 | 0.520 [0.431, 0.607] |
| person | TherA_VLM4b_night_darkinit | 187 | 181 | 108 | 1 | 73 | 5 | 0.604 | 0.991 | 0.597 | 0.745 [0.692, 0.792] |
| person | B0_s6000 | 187 | 181 | 112 | 1 | 69 | 5 | 0.626 | 0.991 | 0.619 | 0.762 [0.703, 0.817] |
| person | F_s0 | 187 | 181 | 104 | 0 | 77 | 6 | 0.588 | 1.000 | 0.575 | 0.730 [0.667, 0.793] |
| bike | ThermalGen | 39 | 3 | 1 | 5 | 2 | 31 | 0.821 | 0.167 | 0.333 | 0.222 [0.000, 0.600] |
| bike | TherA_NIGHT | 39 | 3 | 2 | 2 | 1 | 34 | 0.923 | 0.500 | 0.667 | 0.571 [0.000, 1.000] |
| bike | TherA_NIGHT_darkinit | 39 | 3 | 2 | 5 | 1 | 31 | 0.846 | 0.286 | 0.667 | 0.400 [0.000, 0.769] |
| bike | TherA_VLM4b_night_darkinit | 39 | 3 | 2 | 7 | 1 | 29 | 0.795 | 0.222 | 0.667 | 0.333 [0.000, 0.667] |
| bike | B0_s6000 | 39 | 3 | 1 | 8 | 2 | 28 | 0.744 | 0.111 | 0.333 | 0.167 [0.000, 0.500] |
| bike | F_s0 | 39 | 3 | 1 | 6 | 2 | 30 | 0.795 | 0.143 | 0.333 | 0.200 [0.000, 0.571] |


### C2 (objects_v2_FV)

#### Per-object v2 (TP/FP/FN/TN of the hot state) night152 (256 px, objects >= 15 px, hot = z > 0.25)

GT hot = object hotter than its 15x15 ring in GT (z_GT > 0.25); pred hot likewise in the prediction. Positive = GT hot.
acc = (TP+TN)/n; precision = TP/(TP+FP); recall = TP/(TP+FN) (= old hit rate restricted to GT-hot objects); F1.
95% CI = cluster bootstrap over images (1000x). bike has very few GT-hot objects -> precision/recall/F1 unstable.

##### night152 (n img = 152)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 92 | 41 | 26 | 11 | 15 | 40 | 0.717 | 0.703 | 0.634 | 0.667 [0.535, 0.782] |
| car | TherA_NIGHT | 92 | 41 | 16 | 7 | 25 | 44 | 0.652 | 0.696 | 0.390 | 0.500 [0.321, 0.659] |
| car | TherA_NIGHT_darkinit | 92 | 41 | 23 | 15 | 18 | 36 | 0.641 | 0.605 | 0.561 | 0.582 [0.451, 0.690] |
| car | TherA_VLM4b_night_darkinit | 92 | 41 | 27 | 9 | 14 | 42 | 0.750 | 0.750 | 0.659 | 0.701 [0.585, 0.800] |
| car | B0_s6000 | 92 | 41 | 15 | 12 | 26 | 39 | 0.587 | 0.556 | 0.366 | 0.441 [0.328, 0.551] |
| car | FV_s0 | 92 | 41 | 23 | 14 | 18 | 37 | 0.652 | 0.622 | 0.561 | 0.590 [0.452, 0.704] |
| car | F_s0 | 92 | 41 | 20 | 13 | 21 | 38 | 0.630 | 0.606 | 0.488 | 0.541 [0.412, 0.649] |
| car | I1_s6000 | 92 | 41 | 19 | 14 | 22 | 37 | 0.609 | 0.576 | 0.463 | 0.514 [0.369, 0.636] |
| person | ThermalGen | 303 | 295 | 149 | 2 | 146 | 6 | 0.512 | 0.987 | 0.505 | 0.668 [0.617, 0.719] |
| person | TherA_NIGHT | 303 | 295 | 84 | 2 | 211 | 6 | 0.297 | 0.977 | 0.285 | 0.441 [0.376, 0.510] |
| person | TherA_NIGHT_darkinit | 303 | 295 | 114 | 2 | 181 | 6 | 0.396 | 0.983 | 0.386 | 0.555 [0.492, 0.617] |
| person | TherA_VLM4b_night_darkinit | 303 | 295 | 171 | 2 | 124 | 6 | 0.584 | 0.988 | 0.580 | 0.731 [0.681, 0.774] |
| person | B0_s6000 | 303 | 295 | 177 | 3 | 118 | 5 | 0.601 | 0.983 | 0.600 | 0.745 [0.692, 0.794] |
| person | FV_s0 | 303 | 295 | 193 | 3 | 102 | 5 | 0.653 | 0.985 | 0.654 | 0.786 [0.741, 0.829] |
| person | F_s0 | 303 | 295 | 171 | 2 | 124 | 6 | 0.584 | 0.988 | 0.580 | 0.731 [0.678, 0.781] |
| person | I1_s6000 | 303 | 295 | 196 | 3 | 99 | 5 | 0.663 | 0.985 | 0.664 | 0.794 [0.753, 0.832] |
| bike | ThermalGen | 67 | 5 | 2 | 9 | 3 | 53 | 0.821 | 0.182 | 0.400 | 0.250 [0.000, 0.500] |
| bike | TherA_NIGHT | 67 | 5 | 3 | 4 | 2 | 58 | 0.910 | 0.429 | 0.600 | 0.500 [0.000, 0.800] |
| bike | TherA_NIGHT_darkinit | 67 | 5 | 3 | 9 | 2 | 53 | 0.836 | 0.250 | 0.600 | 0.353 [0.000, 0.667] |
| bike | TherA_VLM4b_night_darkinit | 67 | 5 | 3 | 12 | 2 | 50 | 0.791 | 0.200 | 0.600 | 0.300 [0.000, 0.533] |
| bike | B0_s6000 | 67 | 5 | 3 | 16 | 2 | 46 | 0.731 | 0.158 | 0.600 | 0.250 [0.000, 0.560] |
| bike | FV_s0 | 67 | 5 | 2 | 7 | 3 | 55 | 0.851 | 0.222 | 0.400 | 0.286 [0.000, 0.615] |
| bike | F_s0 | 67 | 5 | 2 | 13 | 3 | 49 | 0.761 | 0.133 | 0.400 | 0.200 [0.000, 0.500] |
| bike | I1_s6000 | 67 | 5 | 2 | 8 | 3 | 54 | 0.836 | 0.200 | 0.400 | 0.267 [0.000, 0.572] |

##### night152-clean (n img = 98)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 66 | 34 | 21 | 9 | 13 | 23 | 0.667 | 0.700 | 0.618 | 0.656 [0.513, 0.784] |
| car | TherA_NIGHT | 66 | 34 | 15 | 3 | 19 | 29 | 0.667 | 0.833 | 0.441 | 0.577 [0.390, 0.735] |
| car | TherA_NIGHT_darkinit | 66 | 34 | 20 | 9 | 14 | 23 | 0.652 | 0.690 | 0.588 | 0.635 [0.500, 0.761] |
| car | TherA_VLM4b_night_darkinit | 66 | 34 | 24 | 7 | 10 | 25 | 0.742 | 0.774 | 0.706 | 0.738 [0.618, 0.842] |
| car | B0_s6000 | 66 | 34 | 13 | 10 | 21 | 22 | 0.530 | 0.565 | 0.382 | 0.456 [0.318, 0.576] |
| car | FV_s0 | 66 | 34 | 20 | 11 | 14 | 21 | 0.621 | 0.645 | 0.588 | 0.615 [0.471, 0.758] |
| car | F_s0 | 66 | 34 | 17 | 11 | 17 | 21 | 0.576 | 0.607 | 0.500 | 0.548 [0.400, 0.686] |
| car | I1_s6000 | 66 | 34 | 17 | 12 | 17 | 20 | 0.561 | 0.586 | 0.500 | 0.540 [0.385, 0.676] |
| person | ThermalGen | 187 | 181 | 89 | 0 | 92 | 6 | 0.508 | 1.000 | 0.492 | 0.659 [0.596, 0.727] |
| person | TherA_NIGHT | 187 | 181 | 48 | 1 | 133 | 5 | 0.283 | 0.980 | 0.265 | 0.417 [0.322, 0.507] |
| person | TherA_NIGHT_darkinit | 187 | 181 | 64 | 1 | 117 | 5 | 0.369 | 0.985 | 0.354 | 0.520 [0.429, 0.607] |
| person | TherA_VLM4b_night_darkinit | 187 | 181 | 108 | 1 | 73 | 5 | 0.604 | 0.991 | 0.597 | 0.745 [0.697, 0.791] |
| person | B0_s6000 | 187 | 181 | 112 | 1 | 69 | 5 | 0.626 | 0.991 | 0.619 | 0.762 [0.699, 0.818] |
| person | FV_s0 | 187 | 181 | 118 | 1 | 63 | 5 | 0.658 | 0.992 | 0.652 | 0.787 [0.722, 0.841] |
| person | F_s0 | 187 | 181 | 104 | 0 | 77 | 6 | 0.588 | 1.000 | 0.575 | 0.730 [0.664, 0.790] |
| person | I1_s6000 | 187 | 181 | 122 | 1 | 59 | 5 | 0.679 | 0.992 | 0.674 | 0.803 [0.748, 0.851] |
| bike | ThermalGen | 39 | 3 | 1 | 5 | 2 | 31 | 0.821 | 0.167 | 0.333 | 0.222 [0.000, 0.571] |
| bike | TherA_NIGHT | 39 | 3 | 2 | 2 | 1 | 34 | 0.923 | 0.500 | 0.667 | 0.571 [0.000, 1.000] |
| bike | TherA_NIGHT_darkinit | 39 | 3 | 2 | 5 | 1 | 31 | 0.846 | 0.286 | 0.667 | 0.400 [0.000, 0.728] |
| bike | TherA_VLM4b_night_darkinit | 39 | 3 | 2 | 7 | 1 | 29 | 0.795 | 0.222 | 0.667 | 0.333 [0.000, 0.667] |
| bike | B0_s6000 | 39 | 3 | 1 | 8 | 2 | 28 | 0.744 | 0.111 | 0.333 | 0.167 [0.000, 0.500] |
| bike | FV_s0 | 39 | 3 | 1 | 5 | 2 | 31 | 0.821 | 0.167 | 0.333 | 0.222 [0.000, 0.600] |
| bike | F_s0 | 39 | 3 | 1 | 6 | 2 | 30 | 0.795 | 0.143 | 0.333 | 0.200 [0.000, 0.571] |
| bike | I1_s6000 | 39 | 3 | 1 | 6 | 2 | 30 | 0.795 | 0.143 | 0.333 | 0.200 [0.000, 0.545] |


### VRAM (log 5 s của hàng đợi; trong pha train Get-Counter mỗi 60 s)

```
{
 "samples": 5101,
 "total_peak_MiB": 7574,
 "py_shared_peak_MiB": 78,
 "n_shared_gt128": 0
}
```

### Cảnh báo / sự cố (warnings.txt)

```
2026-11-12T04:03:35 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:05:37 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:07:38 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:09:40 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:11:41 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:13:43 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:15:44 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:17:46 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:17:18 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:19:20 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:21:21 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:23:23 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:25:25 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:27:26 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:29:28 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:31:30 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)

```

### p6_phases.txt (60 dòng cuối)

```
2026-11-15 15:16:19 F_S1 best = step 4000 lora (val30 pearson 0.4728, hot_frac 0.5797)
2026-11-15 15:16:20 === stage F_S2 (F seed 2 (= E3b config; data seed 2, LoRA init seed 2), 4000 steps)
2026-11-15 15:16:20 start train F_S2 0->1000 / 4000 (--lr 2e-4 --seed 2 --init-seed 2)
2026-11-15 15:41:00 end   train F_S2 ->1000: 1.206 s/step, torch reserved 3,148 MiB, gpu used max 4,335 MiB, loss first/last50 0.1537/0.1458
2026-11-15 15:41:00 start gen F_S2 mon step_1000.pt -> W:\RGB2Thermal\P4\P6\runs\F_S2\gen\monitor_1000
2026-11-15 15:42:45 end   gen F_S2 mon: 12 img, 106 s
2026-11-15 15:42:45 start eval F_S2 mon -> W:\RGB2Thermal\P4\P6\runs\F_S2\eval\monitor_1000
2026-11-15 15:42:53 end   eval F_S2 mon
2026-11-15 15:42:53 start train F_S2 1000->2000 / 4000 (--lr 2e-4 --seed 2 --init-seed 2)
2026-11-15 16:06:36 end   train F_S2 ->2000: 1.206 s/step, torch reserved 3,148 MiB, gpu used max 4,335 MiB, loss first/last50 0.1537/0.1582
2026-11-15 16:06:36 start gen F_S2 mon step_2000.pt -> W:\RGB2Thermal\P4\P6\runs\F_S2\gen\monitor_2000
2026-11-15 16:08:21 end   gen F_S2 mon: 12 img, 105 s
2026-11-15 16:08:21 start eval F_S2 mon -> W:\RGB2Thermal\P4\P6\runs\F_S2\eval\monitor_2000
2026-11-15 16:08:29 end   eval F_S2 mon
2026-11-15 16:08:30 start train F_S2 2000->3000 / 4000 (--lr 2e-4 --seed 2 --init-seed 2)
2026-11-15 16:32:10 end   train F_S2 ->3000: 1.206 s/step, torch reserved 3,148 MiB, gpu used max 4,335 MiB, loss first/last50 0.1537/0.1540
2026-11-15 16:32:10 start gen F_S2 mon step_3000.pt -> W:\RGB2Thermal\P4\P6\runs\F_S2\gen\monitor_3000
2026-11-15 16:33:56 end   gen F_S2 mon: 12 img, 106 s
2026-11-15 16:33:56 start eval F_S2 mon -> W:\RGB2Thermal\P4\P6\runs\F_S2\eval\monitor_3000
2026-11-15 16:34:04 end   eval F_S2 mon
2026-11-15 16:34:04 start train F_S2 3000->4000 / 4000 (--lr 2e-4 --seed 2 --init-seed 2)
2026-11-15 16:57:55 end   train F_S2 ->4000: 1.208 s/step, torch reserved 3,148 MiB, gpu used max 4,335 MiB, loss first/last50 0.1537/0.1533
2026-11-15 16:57:55 start gen F_S2 mon step_4000.pt -> W:\RGB2Thermal\P4\P6\runs\F_S2\gen\monitor_4000
2026-11-15 16:59:40 end   gen F_S2 mon: 12 img, 105 s
2026-11-15 16:59:40 start eval F_S2 mon -> W:\RGB2Thermal\P4\P6\runs\F_S2\eval\monitor_4000
2026-11-15 16:59:48 end   eval F_S2 mon
2026-11-15 16:59:48 start gen F_S2 sel step_4000.pt -> W:\RGB2Thermal\P4\P6\runs\F_S2\gen\select_4000
2026-11-15 17:15:23 end   gen F_S2 sel: 30 img, 935 s
2026-11-15 17:15:23 start eval F_S2 sel -> W:\RGB2Thermal\P4\P6\runs\F_S2\eval\select_4000
2026-11-15 17:15:44 end   eval F_S2 sel
2026-11-15 17:15:45 F_S2 best = step 4000 lora (val30 pearson 0.4746, hot_frac 0.5493)
2026-11-15 17:15:45 === stage FV_N152 (F_s0 + VLM night cache per-image + dark init, night152; D15 secondary variant)
2026-11-15 17:15:45 TEST_LOG row #21 (FV_N152)
2026-11-15 17:15:45 start gen FV_N152 (F_s0 (E3b lora step 4000) + cache VLM night per-image (P5\vlm_cache\night_night152) + khởi tạo tối (DDIM100, CFG 3.5/1.5)) -> W:\RGB2Thermal\P4\P6\n152\FV_s0\pred
2026-11-15 18:34:12 end   gen FV_N152: 152 img, 4,707 s
2026-11-15 18:34:12 start eval FV_N152 full 256px -> W:\RGB2Thermal\P4\P6\n152\FV_s0\eval_full_256
2026-11-15 18:36:43 end   eval FV_N152 full 256px
2026-11-15 18:36:43 start eval FV_N152 full 480px -> W:\RGB2Thermal\P4\P6\n152\FV_s0\eval_full_480
2026-11-15 18:42:34 end   eval FV_N152 full 480px
2026-11-15 18:42:34 start eval FV_N152 clean 256px -> W:\RGB2Thermal\P4\P6\n152\FV_s0\eval_clean_256
2026-11-15 18:44:15 end   eval FV_N152 clean 256px
2026-11-15 18:44:15 start eval FV_N152 clean 480px -> W:\RGB2Thermal\P4\P6\n152\FV_s0\eval_clean_480
2026-11-15 18:48:03 end   eval FV_N152 clean 480px
2026-11-15 18:48:03 objects v2 + paired (FV_s0 vs F_s0/I1_s6000/ThermalGen/TherA_VLM4b_night_darkinit) started on CPU, IDLE, pid 22140
2026-11-15 18:48:03 === stage E4 (rank 32 / alpha 32, 4000 steps)
2026-11-15 18:48:03 start train E4 1000->2000 / 4000 (--lora-rank 32 --lora-alpha 32)
2026-11-15 19:11:50 end   train E4 ->2000: 1.210 s/step, torch reserved 3,214 MiB, gpu used max 4,401 MiB, loss first/last50 0.1570/0.1506
2026-11-15 19:11:50 start gen E4 mon step_2000.pt -> W:\RGB2Thermal\P4\P6\runs\E4\gen\monitor_2000
2026-11-15 19:13:35 end   gen E4 mon: 12 img, 105 s
2026-11-15 19:13:35 start eval E4 mon -> W:\RGB2Thermal\P4\P6\runs\E4\eval\monitor_2000
2026-11-15 19:13:43 end   eval E4 mon
2026-11-15 19:13:43 start train E4 2000->3000 / 4000 (--lora-rank 32 --lora-alpha 32)
2026-11-15 19:37:25 end   train E4 ->3000: 1.208 s/step, torch reserved 3,216 MiB, gpu used max 4,403 MiB, loss first/last50 0.1570/0.1480
2026-11-15 19:37:25 start gen E4 mon step_3000.pt -> W:\RGB2Thermal\P4\P6\runs\E4\gen\monitor_3000
2026-11-15 19:39:10 end   gen E4 mon: 12 img, 106 s
2026-11-15 19:39:10 start eval E4 mon -> W:\RGB2Thermal\P4\P6\runs\E4\eval\monitor_3000
2026-11-15 19:39:18 end   eval E4 mon
2026-11-15 19:39:19 deadline: E4 stays at step 3000 (no 500-step segment fits, 521 s left)
2026-11-15 19:39:19 stage E4 not finished (deadline)
2026-11-15 19:39:19 start pack
```

### Hình

- `figures/forest_vs_B0_4000.svg` (SVG, phiên 4)
- `figures/sm_monitor_hot_frac.svg` (SVG, phiên 4)
- `figures/sm_monitor_pearson.svg` (SVG, phiên 4)
- `figures/sm_val_loss.svg` (SVG, phiên 4)
- `figures/B0_dW.png` (+ .pdf)
- `figures/B0_gradnorm_lr.png` (+ .pdf)
- `figures/B0_monitor.png` (+ .pdf)
- `figures/B0_train_bands.png` (+ .pdf)
- `figures/B0_train_loss.png` (+ .pdf)
- `figures/B0_val_loss.png` (+ .pdf)
- `figures/compare_bands_B0_E1_E7.png` (+ .pdf)
- `figures/compare_bands_B0_E3a_E3b_E6.png` (+ .pdf)
- `figures/compare_bands_B0_E3b_E2_DAY_E4.png` (+ .pdf)
- `figures/compare_runs.png` (+ .pdf)
- `figures/DAY_dW.png` (+ .pdf)
- `figures/DAY_gradnorm_lr.png` (+ .pdf)
- `figures/DAY_monitor.png` (+ .pdf)
- `figures/DAY_train_bands.png` (+ .pdf)
- `figures/DAY_train_loss.png` (+ .pdf)
- `figures/DAY_val_loss.png` (+ .pdf)
- `figures/E1_dW.png` (+ .pdf)
- `figures/E1_gradnorm_lr.png` (+ .pdf)
- `figures/E1_monitor.png` (+ .pdf)
- `figures/E1_train_bands.png` (+ .pdf)
- `figures/E1_train_loss.png` (+ .pdf)
- `figures/E1_val_loss.png` (+ .pdf)
- `figures/E2_dW.png` (+ .pdf)
- `figures/E2_gradnorm_lr.png` (+ .pdf)
- `figures/E2_monitor.png` (+ .pdf)
- `figures/E2_train_bands.png` (+ .pdf)
- `figures/E2_train_loss.png` (+ .pdf)
- `figures/E2_val_loss.png` (+ .pdf)
- `figures/E3a_dW.png` (+ .pdf)
- `figures/E3a_gradnorm_lr.png` (+ .pdf)
- `figures/E3a_monitor.png` (+ .pdf)
- `figures/E3a_train_bands.png` (+ .pdf)
- `figures/E3a_train_loss.png` (+ .pdf)
- `figures/E3a_val_loss.png` (+ .pdf)
- `figures/E3b_dW.png` (+ .pdf)
- `figures/E3b_gradnorm_lr.png` (+ .pdf)
- `figures/E3b_monitor.png` (+ .pdf)
- `figures/E3b_train_bands.png` (+ .pdf)
- `figures/E3b_train_loss.png` (+ .pdf)
- `figures/E3b_val_loss.png` (+ .pdf)
- `figures/E4_dW.png` (+ .pdf)
- `figures/E4_gradnorm_lr.png` (+ .pdf)
- `figures/E4_monitor.png` (+ .pdf)
- `figures/E4_train_bands.png` (+ .pdf)
- `figures/E4_train_loss.png` (+ .pdf)
- `figures/E4_val_loss.png` (+ .pdf)
- `figures/E6_dW.png` (+ .pdf)
- `figures/E6_gradnorm_lr.png` (+ .pdf)
- `figures/E6_monitor.png` (+ .pdf)
- `figures/E6_train_bands.png` (+ .pdf)
- `figures/E6_train_loss.png` (+ .pdf)
- `figures/E6_val_loss.png` (+ .pdf)
- `figures/E7_dW.png` (+ .pdf)
- `figures/E7_gradnorm_lr.png` (+ .pdf)
- `figures/E7_monitor.png` (+ .pdf)
- `figures/E7_train_bands.png` (+ .pdf)
- `figures/E7_train_loss.png` (+ .pdf)
- `figures/E7_val_loss.png` (+ .pdf)
- `figures/F_S1_dW.png` (+ .pdf)
- `figures/F_S1_gradnorm_lr.png` (+ .pdf)
- `figures/F_S1_monitor.png` (+ .pdf)
- `figures/F_S1_train_bands.png` (+ .pdf)
- `figures/F_S1_train_loss.png` (+ .pdf)
- `figures/F_S1_val_loss.png` (+ .pdf)
- `figures/F_S2_dW.png` (+ .pdf)
- `figures/F_S2_gradnorm_lr.png` (+ .pdf)
- `figures/F_S2_monitor.png` (+ .pdf)
- `figures/F_S2_train_bands.png` (+ .pdf)
- `figures/F_S2_train_loss.png` (+ .pdf)
- `figures/F_S2_val_loss.png` (+ .pdf)
- `figures/forest_vs_B0_4000.png` (+ .pdf)