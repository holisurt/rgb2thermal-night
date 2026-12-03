## D4: val30 paired per-image (n = 30; DDIM100, CFG 3.5/1.5, dark init trừ E7 = protocol E7)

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

### E4

**E4@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0090 | [-0.0052, +0.0245] | 0.50 | CI contains 0 |
| hot_frac | 30 | +0.0155 | [-0.0293, +0.0625] | 0.33 | CI contains 0 |
| hot_precision | 30 | +0.0319 | [-0.0301, +0.0920] | 0.47 | CI contains 0 |
| false_hot_per_img | 30 | -0.4667 | [-0.9667, +0.0333] | 0.17 | CI contains 0 |
| dists | 30 | +0.0012 | [-0.0037, +0.0062] | 0.53 | CI contains 0 |
| lpips | 30 | -0.0039 | [-0.0104, +0.0023] | 0.43 | CI contains 0 |
| psnr | 30 | +0.6564 | [+0.2976, +1.0411] | 0.73 | better |
| ssim | 30 | -0.0238 | [-0.0396, -0.0089] | 0.37 | worse |
| mean_int | 30 | -2.5343 | [-3.1900, -1.9146] | 0.03 |  |

**E4@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1356 | [+0.0966, +0.1739] | 0.90 | better |
| hot_frac | 30 | +0.0486 | [-0.0207, +0.1161] | 0.47 | CI contains 0 |
| hot_precision | 30 | +0.1275 | [+0.0379, +0.2097] | 0.73 | better |
| false_hot_per_img | 30 | -4.3000 | [-5.9667, -2.6333] | 0.10 | better |
| dists | 30 | -0.0167 | [-0.0266, -0.0052] | 0.23 | better |
| lpips | 30 | -0.0307 | [-0.0459, -0.0129] | 0.20 | better |
| psnr | 30 | +1.0983 | [+0.5441, +1.6569] | 0.77 | better |
| ssim | 30 | +0.0150 | [-0.0096, +0.0399] | 0.60 | CI contains 0 |
| mean_int | 30 | -1.3691 | [-2.4182, -0.3592] | 0.30 |  |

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
