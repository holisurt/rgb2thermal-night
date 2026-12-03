## Bảng seed của F (val30, n = 30, select@4000; F_s0 = runs\E3b, F_s1 = runs\F_S1, F_s2 = runs\F_S2)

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
