# Bước 0: so diag_eval_v2 chạy lại với night152_hotprec (max |Δ| trên mean, CI thấp, CI cao)

| model | metric | cũ | mới | max abs diff |
|---|---|---|---|---|
| ThermalGen | dists | 0.194822 | 0.194822 | 0.00e+00 |
| ThermalGen | pearson | 0.568144 | 0.568144 | 2.22e-16 |
| ThermalGen | hot_frac | 0.585173 | 0.585173 | 0.00e+00 |
| ThermalGen | hot_precision | 0.630520 | 0.630520 | 0.00e+00 |
| ThermalGen | false_hot_per_img | 3.250000 | 3.250000 | 0.00e+00 |
| TherA_NIGHT_darkinit | dists | 0.257838 | 0.257838 | 0.00e+00 |
| TherA_NIGHT_darkinit | pearson | 0.324556 | 0.324556 | 1.11e-16 |
| TherA_NIGHT_darkinit | hot_frac | 0.447106 | 0.447106 | 0.00e+00 |
| TherA_NIGHT_darkinit | hot_precision | 0.521353 | 0.521353 | 0.00e+00 |
| TherA_NIGHT_darkinit | false_hot_per_img | 6.940789 | 6.940789 | 0.00e+00 |
| TherA_VLM4b_night_darkinit | dists | 0.224998 | 0.224998 | 0.00e+00 |
| TherA_VLM4b_night_darkinit | pearson | 0.450150 | 0.450150 | 1.67e-16 |
| TherA_VLM4b_night_darkinit | hot_frac | 0.577841 | 0.577841 | 0.00e+00 |
| TherA_VLM4b_night_darkinit | hot_precision | 0.568075 | 0.568075 | 0.00e+00 |
| TherA_VLM4b_night_darkinit | false_hot_per_img | 5.828947 | 5.828947 | 0.00e+00 |

Mọi cột số khác (psnr, ssim, lpips, ...): max abs diff = 2.22e-16

KẾT QUẢ: KHỚP (±1e-6)
