# CP6b: sweep α của TAB-Fuse đủ seed

Đăng ký D35, TEST_LOG #43 (23/12/2026 02:37, trước khi CP6 và CP6b chạy). Chỉ dùng CPU và ảnh đã sinh.

**Bản dùng cho bài: đủ seed.** Mọi tag có đủ seed trước 06:00 ngày 24/12/2026, nên quy tắc đã đăng ký chọn bản này. Hai bản cho cùng α tốt nhất là 0.5.

## 1. J(α)

J là trung bình PR, r, DISTS, FHR sau chuẩn hóa min–max theo từng setting, 1 là tốt nhất. α = 0 là ThermalGen, 0.5 là TAB-Fuse, 1 là TherA (với F_eq, α = 1 là B′).

| α | J đủ seed | J 2 seed | J không DISTS đủ seed | J không DISTS 2 seed | F_eq J đủ seed | F_eq J 2 seed | F_eq J không DISTS đủ seed | F_eq J không DISTS 2 seed |
|---|---|---|---|---|---|---|---|---|
| 0.0 | 0.350 | 0.346 | 0.328 | 0.323 | 0.362 | 0.359 | 0.333 | 0.328 |
| 0.1 | 0.475 | 0.471 | 0.467 | 0.463 | 0.485 | 0.481 | 0.472 | 0.469 |
| 0.2 | 0.624 | 0.627 | 0.636 | 0.639 | 0.629 | 0.630 | 0.637 | 0.641 |
| 0.3 | 0.740 | 0.740 | 0.762 | 0.760 | 0.744 | 0.742 | 0.765 | 0.763 |
| 0.4 | 0.809 | 0.809 | 0.832 | 0.832 | 0.810 | 0.812 | 0.832 | 0.834 |
| 0.5 | 0.833 | 0.834 | 0.850 | 0.852 | 0.828 | 0.833 | 0.847 | 0.853 |
| 0.6 | 0.798 | 0.794 | 0.801 | 0.795 | 0.797 | 0.796 | 0.800 | 0.800 |
| 0.7 | 0.757 | 0.752 | 0.754 | 0.747 | 0.750 | 0.745 | 0.749 | 0.743 |
| 0.8 | 0.693 | 0.687 | 0.688 | 0.680 | 0.684 | 0.678 | 0.684 | 0.676 |
| 0.9 | 0.583 | 0.570 | 0.576 | 0.558 | 0.572 | 0.560 | 0.572 | 0.558 |
| 1.0 | 0.454 | 0.439 | 0.452 | 0.431 | 0.444 | 0.428 | 0.443 | 0.422 |

J của TAB-Fuse lệch giữa hai bản tối đa 0.016.

## 2. Độ bền của α tốt nhất

| Kiểm tra | Đủ seed | 2 seed |
|---|---|---|
| α tốt nhất theo J | 0.5 | 0.5 |
| α tốt nhất theo J khi bỏ msrs | 0.5 | 0.5 |
| α tốt nhất theo J khi bỏ fmb7 | 0.5 | 0.5 |
| α tốt nhất theo J khi bỏ fmb | 0.4 | 0.4 |
| α tốt nhất theo J khi bỏ m3fdN | 0.5 | 0.5 |
| α tốt nhất theo J khi bỏ kaistN | 0.5 | 0.5 |
| α tốt nhất theo J khi bỏ llvipN | 0.5 | 0.5 |
| bootstrap trên setting: tỉ lệ α tốt nhất theo J in [0.4, 0.6] | 0.9175 | 0.921 |
| α tốt nhất theo J_noDISTS | 0.5 | 0.5 |
| α tốt nhất theo J_noDISTS khi bỏ msrs | 0.5 | 0.5 |
| α tốt nhất theo J_noDISTS khi bỏ fmb7 | 0.5 | 0.5 |
| α tốt nhất theo J_noDISTS khi bỏ fmb | 0.4 | 0.4 |
| α tốt nhất theo J_noDISTS khi bỏ m3fdN | 0.5 | 0.5 |
| α tốt nhất theo J_noDISTS khi bỏ kaistN | 0.5 | 0.5 |
| α tốt nhất theo J_noDISTS khi bỏ llvipN | 0.5 | 0.5 |
| bootstrap trên setting: tỉ lệ α tốt nhất theo J_noDISTS in [0.4, 0.6] | 0.9565 | 0.9655 |

Với cả hai bản, chỉ khi bỏ `fmb` (FMB, style MSRS) thì α tốt nhất chuyển từ 0.5 sang 0.4.

## 3. Các α đạt tiêu chí so với TAB-Fuse (đủ seed)

Hiệu là α trừ TAB-Fuse, kèm CI 95 %. DISTS và FHR âm là tốt hơn.

| Setting | α | ΔPR | Δr | ΔDISTS | ΔFHR | Cũng đạt ở bản 2 seed |
|---|---|---|---|---|---|---|
| MSRS | 0.4 | -0.009 [-0.020; +0.001] | +0.005 [+0.002; +0.009] | +0.000 [-0.001; +0.001] | -0.365 [-0.499; -0.239] | không |
| FMB (style MSRS) | 0.6 | +0.009 [-0.000; +0.019] | +0.038 [+0.032; +0.043] | -0.014 [-0.015; -0.013] | -0.351 [-0.481; -0.220] | không |
| FMB (style MSRS) | 0.7 | +0.011 [-0.005; +0.025] | +0.065 [+0.055; +0.075] | -0.023 [-0.025; -0.020] | -0.598 [-0.831; -0.371] | có |
| FMB (style MSRS) | 0.8 | +0.003 [-0.017; +0.023] | +0.082 [+0.070; +0.095] | -0.025 [-0.029; -0.021] | -0.737 [-1.044; -0.429] | có |
| FMB (style MSRS) | 0.9 | +0.000 [-0.026; +0.026] | +0.091 [+0.076; +0.106] | -0.020 [-0.024; -0.015] | -0.645 [-1.013; -0.293] | không |
| FMB (style MSRS) | 1.0 | +0.004 [-0.027; +0.035] | +0.093 [+0.077; +0.109] | -0.008 [-0.013; -0.002] | -0.439 [-0.848; -0.036] | có |
| M3FD-N | 0.0 | +0.057 [+0.029; +0.083] | +0.025 [+0.018; +0.032] | -0.032 [-0.037; -0.028] | +0.016 [-0.170; +0.189] | có |
| M3FD-N | 0.1 | +0.062 [+0.034; +0.087] | +0.026 [+0.020; +0.034] | -0.028 [-0.032; -0.023] | -0.066 [-0.223; +0.067] | có |
| M3FD-N | 0.2 | +0.061 [+0.035; +0.085] | +0.025 [+0.019; +0.031] | -0.021 [-0.024; -0.018] | -0.108 [-0.250; +0.010] | có |
| M3FD-N | 0.3 | +0.052 [+0.029; +0.073] | +0.020 [+0.016; +0.025] | -0.014 [-0.016; -0.011] | -0.110 [-0.209; -0.027] | có |
| M3FD-N | 0.4 | +0.027 [+0.014; +0.041] | +0.012 [+0.009; +0.015] | -0.007 [-0.008; -0.005] | -0.076 [-0.138; -0.020] | có |

Có 11 cặp (setting, α) đạt, so với 8 ở bản 2 seed; không cặp nào của bản 2 seed bị mất. Vậy α = 0.5 có J tổng hợp cao nhất nhưng không phải mức tốt nhất ở từng setting. Không α nào đạt tiêu chí ở FMB (style M3FD), KAIST-N và LLVIP-N. Chưa hiệu chỉnh cho so sánh nhiều lần.

## 4. Seed thực dùng

| Setting | Số seed | Seed |
|---|---|---|
| MSRS | 10 | 42 43 44 45 46 47 48 49 50 51 |
| FMB (style M3FD) | 10 | 42 43 44 45 46 47 48 49 50 51 |
| FMB (style MSRS) | 10 | 42 43 44 45 46 47 48 49 50 51 |
| M3FD-N | 10 | 42 43 44 45 46 47 48 49 50 51 |
| KAIST-N | 10 | 42 43 44 45 46 47 48 49 50 51 |
| LLVIP-N | 2 | 42 43 |

## 5. Kiểm tra và vận hành

- Số dòng seed 44–51: 49216/49216, khớp từng tag; không có dòng trùng (config, seed, name). `cp6_stats10.py` ghi `COMPLETE`.
- SKIP chỉ có ở `llvipN` seed 44–51, đúng như cho phép.
- Chạy 04:26–08:47 ngày 23/12/2026, 4 worker, khoảng 1,28 giây/dòng mỗi worker lúc đầu. Không worker nào lỗi hay phải chạy lại.
- CP6b bắt đầu sau khi thống kê cuối của CP6 xong (13 giây), để bản 2 seed không lẫn seed 44–51. File trong `stats` không đổi từ lúc đó.
- Hai script `cp6_sweepx.py`, `cp6_stats10.py` khớp SHA256 trong prompt. `cp6_eval.py`, `cp6_stats.py` không bị sửa.
