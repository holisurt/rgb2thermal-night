## D5: night152 và night152-clean (report; KHÔNG chọn gì theo night152)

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
