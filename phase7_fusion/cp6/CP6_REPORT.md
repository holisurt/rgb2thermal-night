# CP6: baseline AVG và sweep α của TAB-Fuse

Đăng ký D34, TEST_LOG #42 (23/12/2026 02:37, trước khi chạy). Chỉ dùng CPU và ảnh đã sinh. Các tập ảnh này đã được xem nhiều lần, nên đây là phép so sánh bổ sung, không phải kiểm chứng độc lập.

## Tóm tắt

- AVG so với TAB-Fuse, 30 ô (6 setting × 5 metric): AVG hơn 11 ô, kém 11 ô, không khác biệt có ý nghĩa 8 ô.
- AVG hơn ở 4/5 metric trên FMB (style MSRS) và M3FD-N. AVG kém ở 4/5 metric trên KAIST-N và 3/5 metric trên MSRS, LLVIP-N.
- J(α) của TAB-Fuse (seed 42–43) cao nhất tại α = 0.5 (0.834); tiếp theo là α = 0.4 (0.809) và 0.6 (0.794). Bỏ DISTS: vẫn 0.5. Bỏ FMB (style MSRS): α tốt nhất là 0.4. Bỏ từng setting khác: vẫn 0.5.
- α = 0.5 không tốt nhất ở từng setting riêng: có 8 cặp (setting, α) đạt tiêu chí hơn TAB-Fuse, tất cả nằm ở FMB (style MSRS) với α ≥ 0.7 và M3FD-N với α ≤ 0.4.

## 1. Baseline AVG = (T + B)/2

Mọi seed có đủ hai nguồn: 42–51, riêng LLVIP-N 42–43. PR, r, PSNR cao hơn là tốt; DISTS, FHR thấp hơn là tốt. CI 95 %: bootstrap 2000 theo ảnh (MSRS, FMB) hoặc theo cụm (M3FD-N, KAIST-N, LLVIP-N). "Hơn"/"kém" nghĩa là CI không chứa 0; chưa hiệu chỉnh cho so sánh nhiều lần.

#### AVG so với TAB-Fuse

| Setting | Metric | AVG | TAB-Fuse | AVG − TAB-Fuse [CI 95 %] | AVG |
|---|---|---|---|---|---|
| MSRS | PR | 0.653 | 0.654 | -0.001 [-0.014; +0.015] | không khác biệt có ý nghĩa |
| MSRS | r | 0.594 | 0.599 | -0.005 [-0.009; -0.001] | kém |
| MSRS | DISTS | 0.195 | 0.195 | +0.000 [-0.001; +0.001] | không khác biệt có ý nghĩa |
| MSRS | FHR | 3.698 | 3.508 | +0.190 [+0.049; +0.343] | kém |
| MSRS | PSNR | 26.253 | 26.328 | -0.075 [-0.118; -0.033] | kém |
| FMB (style M3FD) | PR | 0.511 | 0.500 | +0.011 [-0.000; +0.022] | không khác biệt có ý nghĩa |
| FMB (style M3FD) | r | 0.724 | 0.719 | +0.005 [+0.000; +0.010] | **hơn** |
| FMB (style M3FD) | DISTS | 0.211 | 0.210 | +0.001 [+0.000; +0.002] | kém |
| FMB (style M3FD) | FHR | 1.492 | 1.648 | -0.156 [-0.228; -0.088] | **hơn** |
| FMB (style M3FD) | PSNR | 19.033 | 19.022 | +0.011 [-0.017; +0.041] | không khác biệt có ý nghĩa |
| FMB (style MSRS) | PR | 0.494 | 0.482 | +0.012 [-0.006; +0.029] | không khác biệt có ý nghĩa |
| FMB (style MSRS) | r | 0.669 | 0.593 | +0.075 [+0.062; +0.089] | **hơn** |
| FMB (style MSRS) | DISTS | 0.251 | 0.262 | -0.012 [-0.015; -0.009] | **hơn** |
| FMB (style MSRS) | FHR | 2.659 | 3.240 | -0.580 [-0.835; -0.335] | **hơn** |
| FMB (style MSRS) | PSNR | 15.093 | 14.814 | +0.278 [+0.226; +0.330] | **hơn** |
| M3FD-N | PR | 0.819 | 0.816 | +0.003 [-0.001; +0.009] | không khác biệt có ý nghĩa |
| M3FD-N | r | 0.946 | 0.942 | +0.003 [+0.001; +0.006] | **hơn** |
| M3FD-N | DISTS | 0.151 | 0.154 | -0.002 [-0.004; -0.001] | **hơn** |
| M3FD-N | FHR | 0.308 | 0.362 | -0.054 [-0.098; -0.018] | **hơn** |
| M3FD-N | PSNR | 24.022 | 23.884 | +0.138 [+0.058; +0.225] | **hơn** |
| KAIST-N | PR | 0.311 | 0.337 | -0.026 [-0.040; -0.011] | kém |
| KAIST-N | r | 0.534 | 0.598 | -0.064 [-0.074; -0.055] | kém |
| KAIST-N | DISTS | 0.240 | 0.232 | +0.009 [+0.007; +0.010] | kém |
| KAIST-N | FHR | 0.879 | 1.240 | -0.362 [-0.449; -0.284] | **hơn** |
| KAIST-N | PSNR | 20.109 | 20.310 | -0.202 [-0.237; -0.168] | kém |
| LLVIP-N | PR | 0.719 | 0.737 | -0.018 [-0.041; +0.000] | không khác biệt có ý nghĩa |
| LLVIP-N | r | 0.304 | 0.315 | -0.011 [-0.017; -0.005] | kém |
| LLVIP-N | DISTS | 0.281 | 0.278 | +0.003 [+0.003; +0.004] | kém |
| LLVIP-N | FHR | 5.229 | 5.417 | -0.188 [-0.604; +0.250] | không khác biệt có ý nghĩa |
| LLVIP-N | PSNR | 12.861 | 12.909 | -0.048 [-0.071; -0.027] | kém |


### So với hai nguồn

#### AVG so với ThermalGen

| Setting | Metric | AVG | ThermalGen | AVG − ThermalGen [CI 95 %] | AVG |
|---|---|---|---|---|---|
| MSRS | PR | 0.653 | 0.486 | +0.167 [+0.117; +0.218] | **hơn** |
| MSRS | r | 0.594 | 0.549 | +0.045 [+0.030; +0.060] | **hơn** |
| MSRS | DISTS | 0.195 | 0.201 | -0.006 [-0.011; -0.002] | **hơn** |
| MSRS | FHR | 3.698 | 3.207 | +0.491 [+0.149; +0.864] | kém |
| MSRS | PSNR | 26.253 | 25.866 | +0.387 [+0.172; +0.599] | **hơn** |
| FMB (style M3FD) | PR | 0.511 | 0.368 | +0.142 [+0.082; +0.199] | **hơn** |
| FMB (style M3FD) | r | 0.724 | 0.669 | +0.055 [+0.034; +0.079] | **hơn** |
| FMB (style M3FD) | DISTS | 0.211 | 0.221 | -0.010 [-0.015; -0.004] | **hơn** |
| FMB (style M3FD) | FHR | 1.492 | 3.298 | -1.806 [-2.123; -1.489] | **hơn** |
| FMB (style M3FD) | PSNR | 19.033 | 19.019 | +0.014 [-0.250; +0.252] | không khác biệt có ý nghĩa |
| FMB (style MSRS) | PR | 0.494 | 0.296 | +0.198 [+0.120; +0.272] | **hơn** |
| FMB (style MSRS) | r | 0.669 | 0.348 | +0.321 [+0.283; +0.359] | **hơn** |
| FMB (style MSRS) | DISTS | 0.251 | 0.359 | -0.109 [-0.113; -0.104] | **hơn** |
| FMB (style MSRS) | FHR | 2.659 | 5.328 | -2.669 [-3.168; -2.166] | **hơn** |
| FMB (style MSRS) | PSNR | 15.093 | 11.326 | +3.767 [+3.627; +3.902] | **hơn** |
| M3FD-N | PR | 0.819 | 0.873 | -0.054 [-0.078; -0.028] | kém |
| M3FD-N | r | 0.946 | 0.967 | -0.022 [-0.028; -0.016] | kém |
| M3FD-N | DISTS | 0.151 | 0.121 | +0.030 [+0.026; +0.034] | kém |
| M3FD-N | FHR | 0.308 | 0.378 | -0.070 [-0.224; +0.098] | không khác biệt có ý nghĩa |
| M3FD-N | PSNR | 24.022 | 27.282 | -3.260 [-4.078; -2.475] | kém |
| KAIST-N | PR | 0.311 | 0.197 | +0.114 [+0.069; +0.157] | **hơn** |
| KAIST-N | r | 0.534 | 0.237 | +0.297 [+0.269; +0.326] | **hơn** |
| KAIST-N | DISTS | 0.240 | 0.307 | -0.067 [-0.070; -0.063] | **hơn** |
| KAIST-N | FHR | 0.879 | 0.630 | +0.249 [+0.094; +0.415] | kém |
| KAIST-N | PSNR | 20.109 | 14.760 | +5.348 [+5.183; +5.511] | **hơn** |
| LLVIP-N | PR | 0.719 | 0.649 | +0.070 [-0.020; +0.161] | không khác biệt có ý nghĩa |
| LLVIP-N | r | 0.304 | 0.135 | +0.169 [+0.129; +0.212] | **hơn** |
| LLVIP-N | DISTS | 0.281 | 0.320 | -0.039 [-0.048; -0.030] | **hơn** |
| LLVIP-N | FHR | 5.229 | 6.083 | -0.854 [-1.887; +0.182] | không khác biệt có ý nghĩa |
| LLVIP-N | PSNR | 12.861 | 11.645 | +1.216 [+0.926; +1.505] | **hơn** |

#### AVG so với TherA

| Setting | Metric | AVG | TherA | AVG − TherA [CI 95 %] | AVG |
|---|---|---|---|---|---|
| MSRS | PR | 0.653 | 0.610 | +0.043 [+0.008; +0.080] | **hơn** |
| MSRS | r | 0.594 | 0.466 | +0.128 [+0.111; +0.145] | **hơn** |
| MSRS | DISTS | 0.195 | 0.224 | -0.029 [-0.032; -0.025] | **hơn** |
| MSRS | FHR | 3.698 | 5.356 | -1.658 [-2.097; -1.254] | **hơn** |
| MSRS | PSNR | 26.253 | 23.817 | +2.436 [+2.228; +2.646] | **hơn** |
| FMB (style M3FD) | PR | 0.511 | 0.486 | +0.025 [-0.005; +0.055] | không khác biệt có ý nghĩa |
| FMB (style M3FD) | r | 0.724 | 0.686 | +0.038 [+0.028; +0.047] | **hơn** |
| FMB (style M3FD) | DISTS | 0.211 | 0.255 | -0.043 [-0.047; -0.040] | **hơn** |
| FMB (style M3FD) | FHR | 1.492 | 2.801 | -1.309 [-1.641; -1.000] | **hơn** |
| FMB (style M3FD) | PSNR | 19.033 | 17.648 | +1.385 [+1.153; +1.649] | **hơn** |
| FMB (style MSRS) | PR | 0.494 | 0.486 | +0.008 [-0.015; +0.032] | không khác biệt có ý nghĩa |
| FMB (style MSRS) | r | 0.669 | 0.686 | -0.018 [-0.022; -0.013] | kém |
| FMB (style MSRS) | DISTS | 0.251 | 0.255 | -0.004 [-0.008; -0.000] | **hơn** |
| FMB (style MSRS) | FHR | 2.659 | 2.801 | -0.141 [-0.413; +0.125] | không khác biệt có ý nghĩa |
| FMB (style MSRS) | PSNR | 15.093 | 17.648 | -2.555 [-2.869; -2.208] | kém |
| M3FD-N | PR | 0.819 | 0.520 | +0.299 [+0.205; +0.394] | **hơn** |
| M3FD-N | r | 0.946 | 0.840 | +0.106 [+0.087; +0.128] | **hơn** |
| M3FD-N | DISTS | 0.151 | 0.187 | -0.035 [-0.042; -0.029] | **hơn** |
| M3FD-N | FHR | 0.308 | 3.558 | -3.250 [-4.096; -2.424] | **hơn** |
| M3FD-N | PSNR | 24.022 | 19.358 | +4.664 [+4.446; +4.873] | **hơn** |
| KAIST-N | PR | 0.311 | 0.358 | -0.048 [-0.090; -0.002] | kém |
| KAIST-N | r | 0.534 | 0.726 | -0.192 [-0.215; -0.169] | kém |
| KAIST-N | DISTS | 0.240 | 0.193 | +0.047 [+0.043; +0.051] | kém |
| KAIST-N | FHR | 0.879 | 3.069 | -2.191 [-2.469; -1.895] | **hơn** |
| KAIST-N | PSNR | 20.109 | 27.344 | -7.235 [-7.712; -6.736] | kém |
| LLVIP-N | PR | 0.719 | 0.535 | +0.184 [+0.088; +0.289] | **hơn** |
| LLVIP-N | r | 0.304 | 0.369 | -0.065 [-0.107; -0.026] | kém |
| LLVIP-N | DISTS | 0.281 | 0.271 | +0.011 [+0.003; +0.019] | kém |
| LLVIP-N | FHR | 5.229 | 5.979 | -0.750 [-1.546; +0.069] | không khác biệt có ý nghĩa |
| LLVIP-N | PSNR | 12.861 | 12.209 | +0.652 [+0.317; +0.959] | **hơn** |


## 2. Sweep α của TAB-Fuse (seed 42–43)

α = 0 là ThermalGen, α = 1 là TherA, α = 0.5 là TAB-Fuse (F_eq: α = 1 là B′). J là trung bình PR, r, DISTS, FHR sau chuẩn hóa min–max theo từng setting, 1 là tốt nhất. Cột TAB_PR, TAB_r, TAB_DISTS, TAB_FHR là điểm chuẩn hóa của từng metric, trung bình trên 6 setting.

| alpha | TAB_J | TAB_J_noDISTS | FEQ_J | FEQ_J_noDISTS | TAB_PR | TAB_r | TAB_DISTS | TAB_FHR |
|---|---|---|---|---|---|---|---|---|
| 0.0 | 0.346 | 0.323 | 0.359 | 0.328 | 0.253 | 0.266 | 0.413 | 0.450 |
| 0.1 | 0.471 | 0.463 | 0.481 | 0.469 | 0.462 | 0.405 | 0.496 | 0.522 |
| 0.2 | 0.627 | 0.639 | 0.630 | 0.641 | 0.692 | 0.539 | 0.592 | 0.685 |
| 0.3 | 0.740 | 0.760 | 0.742 | 0.763 | 0.807 | 0.660 | 0.677 | 0.814 |
| 0.4 | 0.809 | 0.832 | 0.812 | 0.834 | 0.882 | 0.759 | 0.743 | 0.854 |
| 0.5 | 0.834 | 0.852 | 0.833 | 0.853 | 0.920 | 0.826 | 0.781 | 0.810 |
| 0.6 | 0.794 | 0.795 | 0.796 | 0.800 | 0.858 | 0.850 | 0.791 | 0.676 |
| 0.7 | 0.752 | 0.747 | 0.745 | 0.743 | 0.818 | 0.829 | 0.767 | 0.595 |
| 0.8 | 0.687 | 0.680 | 0.678 | 0.676 | 0.762 | 0.766 | 0.707 | 0.511 |
| 0.9 | 0.570 | 0.558 | 0.560 | 0.558 | 0.659 | 0.671 | 0.606 | 0.346 |
| 1.0 | 0.439 | 0.431 | 0.428 | 0.422 | 0.530 | 0.555 | 0.463 | 0.207 |

- argmax J = 0.5
- argmax J without msrs = 0.5
- argmax J without fmb7 = 0.5
- argmax J without fmb = 0.4
- argmax J without m3fdN = 0.5
- argmax J without kaistN = 0.5
- argmax J without llvipN = 0.5
- bootstrap over settings: share of argmax J in [0.4, 0.6] = 0.921
- argmax J_noDISTS = 0.5
- argmax J_noDISTS without msrs = 0.5
- argmax J_noDISTS without fmb7 = 0.5
- argmax J_noDISTS without fmb = 0.4
- argmax J_noDISTS without m3fdN = 0.5
- argmax J_noDISTS without kaistN = 0.5
- argmax J_noDISTS without llvipN = 0.5
- bootstrap over settings: share of argmax J_noDISTS in [0.4, 0.6] = 0.9655

Đạt tiêu chí so với TAB-Fuse:
- fmb 0.7 seeds 42 43 {'PR': '+0.009 [-0.013; +0.031]', 'r': '+0.065 [+0.055; +0.075]', 'DISTS': '-0.023 [-0.025; -0.020]', 'FHR': '-0.559 [-0.832; -0.289]'}
- fmb 0.8 seeds 42 43 {'PR': '-0.005 [-0.030; +0.020]', 'r': '+0.082 [+0.069; +0.095]', 'DISTS': '-0.025 [-0.029; -0.021]', 'FHR': '-0.820 [-1.184; -0.465]'}
- fmb 1.0 seeds 42 43 44 45 46 47 48 49 50 51 {'PR': '+0.004 [-0.027; +0.035]', 'r': '+0.093 [+0.077; +0.109]', 'DISTS': '-0.008 [-0.013; -0.002]', 'FHR': '-0.439 [-0.848; -0.036]'}
- m3fdN 0.0 seeds 42 43 44 45 46 47 48 49 50 51 {'PR': '+0.057 [+0.029; +0.083]', 'r': '+0.025 [+0.018; +0.032]', 'DISTS': '-0.032 [-0.037; -0.028]', 'FHR': '+0.016 [-0.170; +0.189]'}
- m3fdN 0.1 seeds 42 43 {'PR': '+0.059 [+0.025; +0.090]', 'r': '+0.026 [+0.020; +0.033]', 'DISTS': '-0.027 [-0.032; -0.023]', 'FHR': '-0.010 [-0.220; +0.194]'}
- m3fdN 0.2 seeds 42 43 {'PR': '+0.054 [+0.021; +0.085]', 'r': '+0.025 [+0.019; +0.031]', 'DISTS': '-0.021 [-0.024; -0.017]', 'FHR': '-0.090 [-0.235; +0.047]'}
- m3fdN 0.3 seeds 42 43 {'PR': '+0.048 [+0.021; +0.076]', 'r': '+0.020 [+0.016; +0.025]', 'DISTS': '-0.014 [-0.016; -0.011]', 'FHR': '-0.120 [-0.240; -0.010]'}
- m3fdN 0.4 seeds 42 43 {'PR': '+0.026 [+0.006; +0.046]', 'r': '+0.012 [+0.009; +0.014]', 'DISTS': '-0.007 [-0.008; -0.005]', 'FHR': '-0.120 [-0.208; -0.041]'}

Lưu ý khi đọc tiêu chí: `cp6_stats.py` dùng mọi seed chung của từng cặp, nên α = 0 và α = 1 dùng 10 seed (LLVIP-N 2), còn các α khác dùng seed 42–43. Cột `seeds` trong `criterion_alpha.csv` ghi rõ. Bảng J dùng seed 42–43 cho mọi α.

### Mức từng setting

| Metric (TAB-Fuse) | Setting | α=0.0 | α=0.1 | α=0.2 | α=0.3 | α=0.4 | α=0.5 | α=0.6 | α=0.7 | α=0.8 | α=0.9 | α=1.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PR | MSRS | 0.500 | 0.561 | 0.605 | 0.627 | 0.666 | 0.680 | 0.669 | 0.671 | 0.655 | 0.630 | 0.608 |
| PR | FMB (style M3FD) | 0.379 | 0.418 | 0.475 | 0.505 | 0.523 | 0.521 | 0.518 | 0.521 | 0.518 | 0.509 | 0.484 |
| PR | FMB (style MSRS) | 0.304 | 0.361 | 0.413 | 0.445 | 0.466 | 0.500 | 0.502 | 0.509 | 0.495 | 0.493 | 0.484 |
| PR | M3FD-N | 0.872 | 0.867 | 0.862 | 0.857 | 0.834 | 0.809 | 0.763 | 0.712 | 0.643 | 0.582 | 0.531 |
| PR | KAIST-N | 0.205 | 0.238 | 0.290 | 0.314 | 0.334 | 0.354 | 0.366 | 0.374 | 0.381 | 0.376 | 0.376 |
| PR | LLVIP-N | 0.649 | 0.693 | 0.737 | 0.754 | 0.746 | 0.737 | 0.684 | 0.640 | 0.640 | 0.596 | 0.535 |
| r | MSRS | 0.551 | 0.572 | 0.590 | 0.602 | 0.607 | 0.601 | 0.586 | 0.563 | 0.534 | 0.500 | 0.466 |
| r | FMB (style M3FD) | 0.672 | 0.686 | 0.698 | 0.709 | 0.718 | 0.723 | 0.725 | 0.722 | 0.714 | 0.703 | 0.690 |
| r | FMB (style MSRS) | 0.350 | 0.398 | 0.448 | 0.500 | 0.551 | 0.597 | 0.635 | 0.662 | 0.680 | 0.688 | 0.690 |
| r | M3FD-N | 0.967 | 0.969 | 0.967 | 0.962 | 0.954 | 0.942 | 0.927 | 0.909 | 0.888 | 0.865 | 0.841 |
| r | KAIST-N | 0.238 | 0.305 | 0.378 | 0.455 | 0.531 | 0.599 | 0.655 | 0.694 | 0.717 | 0.727 | 0.727 |
| r | LLVIP-N | 0.135 | 0.167 | 0.202 | 0.241 | 0.279 | 0.315 | 0.343 | 0.361 | 0.370 | 0.372 | 0.369 |
| DISTS | MSRS | 0.201 | 0.199 | 0.197 | 0.196 | 0.194 | 0.194 | 0.196 | 0.200 | 0.206 | 0.214 | 0.224 |
| DISTS | FMB (style M3FD) | 0.221 | 0.218 | 0.212 | 0.207 | 0.206 | 0.209 | 0.215 | 0.222 | 0.231 | 0.242 | 0.254 |
| DISTS | FMB (style MSRS) | 0.359 | 0.338 | 0.318 | 0.298 | 0.279 | 0.262 | 0.247 | 0.239 | 0.237 | 0.242 | 0.254 |
| DISTS | M3FD-N | 0.121 | 0.126 | 0.132 | 0.139 | 0.146 | 0.153 | 0.159 | 0.165 | 0.172 | 0.179 | 0.187 |
| DISTS | KAIST-N | 0.307 | 0.293 | 0.278 | 0.262 | 0.246 | 0.231 | 0.218 | 0.206 | 0.197 | 0.192 | 0.193 |
| DISTS | LLVIP-N | 0.320 | 0.311 | 0.301 | 0.292 | 0.284 | 0.278 | 0.273 | 0.269 | 0.266 | 0.267 | 0.271 |
| FHR | MSRS | 3.383 | 3.112 | 2.923 | 2.857 | 3.102 | 3.449 | 3.872 | 4.163 | 4.668 | 5.077 | 5.439 |
| FHR | FMB (style M3FD) | 3.129 | 2.887 | 2.551 | 2.285 | 1.895 | 1.684 | 1.625 | 1.715 | 1.992 | 2.371 | 2.746 |
| FHR | FMB (style MSRS) | 5.086 | 4.828 | 4.457 | 4.062 | 3.688 | 3.230 | 2.961 | 2.672 | 2.410 | 2.543 | 2.746 |
| FHR | M3FD-N | 0.380 | 0.300 | 0.220 | 0.190 | 0.190 | 0.310 | 0.610 | 1.200 | 1.900 | 2.710 | 3.390 |
| FHR | KAIST-N | 0.663 | 0.607 | 0.568 | 0.602 | 0.888 | 1.214 | 1.701 | 2.306 | 2.653 | 2.910 | 3.126 |
| FHR | LLVIP-N | 6.083 | 6.062 | 5.604 | 5.208 | 5.167 | 5.417 | 5.875 | 5.875 | 5.750 | 5.917 | 5.979 |
| PSNR | MSRS | 25.884 | 26.185 | 26.409 | 26.523 | 26.510 | 26.355 | 26.059 | 25.630 | 25.090 | 24.469 | 23.797 |
| PSNR | FMB (style M3FD) | 19.061 | 19.214 | 19.278 | 19.266 | 19.191 | 19.060 | 18.882 | 18.656 | 18.385 | 18.065 | 17.695 |
| PSNR | FMB (style MSRS) | 11.312 | 11.926 | 12.585 | 13.290 | 14.040 | 14.825 | 15.625 | 16.404 | 17.093 | 17.575 | 17.695 |
| PSNR | M3FD-N | 27.261 | 27.328 | 26.791 | 25.926 | 24.923 | 23.882 | 22.867 | 21.901 | 20.998 | 20.157 | 19.380 |
| PSNR | KAIST-N | 14.741 | 15.652 | 16.644 | 17.735 | 18.946 | 20.303 | 21.834 | 23.542 | 25.329 | 26.815 | 27.370 |
| PSNR | LLVIP-N | 11.645 | 12.053 | 12.391 | 12.649 | 12.822 | 12.909 | 12.913 | 12.840 | 12.693 | 12.480 | 12.209 |

## 3. Kiểm tra và vận hành

- **Verify:** PASS cả 6 tag. Lệch xám tối đa 0 tại α = 0, 0.5, 1; r, DISTS, FHR của TAB-Fuse tính lại trùng số đã lưu.
- **Số dòng:** AVG 7930/7930, sweep 14224/14224, khớp từng tag. Không có dòng trùng (config, seed, name).
- **SKIP:** chỉ `llvipN` seed 44–51 ở việc 1, đúng như dự kiến.
- **So với bài:** TAB-Fuse trên MSRS khớp ví dụ Table 2 trong prompt (PR 0.654, r 0.599, DISTS 0.195, FHR 3.508). Không tìm thấy file nguồn của bài (.tex) trên máy nên các ô còn lại của Table 2 chưa được so trực tiếp. Thay vào đó đã so TG, B, R2-sym với số theo seed của CP5 trên cùng seed: lệch tối đa 0.0e+00.
- **ThermalGen trên LLVIP-N:** bảng ở đây dùng seed 42–43 (PR 0.649, r 0.135, FHR 6.083). Trung bình 10 seed của CP5 là PR 0.644, r 0.133, FHR 5.983. Nếu bài dùng bản 10 seed thì số sẽ lệch quá 0.001; nguyên nhân là số seed.
- **Thời gian (23/12/2026):** bắt đầu 02:38, AVG xong 03:11, sweep xong 04:26, trước hạn 18:00. Không worker nào lỗi hay phải chạy lại.
- **Khác prompt:** thêm `cp6_extract_register.py`, `cp6_run.py`, `cp6_check_pack.py`, `cp6_report.py` để trích code, điều phối, kiểm và đóng gói. Bốn script gốc giữ nguyên, khớp SHA256. CP6b chỉ bắt đầu sau khi thống kê cuối của CP6 xong, để bản 2 seed không lẫn seed 44–51.
- **Chưa xong:** không còn việc nào của CP6. CP6b (seed 44–51) đang chạy lúc viết báo cáo; zip CP6 không chứa kết quả của CP6b.
