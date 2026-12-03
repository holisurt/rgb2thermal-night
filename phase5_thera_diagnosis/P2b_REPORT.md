# P2b REPORT — CP-A lượt 2, bước 1 (darkinit chính thức: 1a night152, 1b val30, 1c 2c+darkinit, 1d fusion)

Ngày 2026-10-29, 00:09 → 04:40 (GPU bước 1: 00:09 → 03:49; P3 smoke/dry-run: 03:49 → 04:30). RTX 5060 Ti 8 GB. Nhãn: [M] = đo được, [H] = suy luận. Quyết định được ghi ở `P2_REPORT.md` mục I.
- **Trình duyệt:** msedge (×7) mở suốt cả lượt. Theo quy tắc mới, chỉ ghi `WARN` vào `logs\cpa2_phases.txt` ở mọi ranh giới stage; job không dừng.
- **Tốc độ:** TherA chạy ổn định 29.2–29.7 s/ảnh, không bị chậm dần. Dedicated của process tối đa 6240 MiB, shared tối đa 78 MiB (≤ 6.5 GB). Torch peak 5367–5369 MiB. [M]
- **Test:** night152 bị chạm ở 1a, 1c, 1d (`TEST_LOG.md` #8–#10). Không chọn gì dựa trên số test.
- **Script:** `run_cpa2.ps1` (zbar → 1a → 1d chạy nền trên CPU → 1b → 1c có điều kiện → zbar2), `run_fusion_darkinit152.ps1`, `latent_mean.py`. `thera_infer_lora.py` có thêm `--cache-dir`.

## 0. Tóm tắt
| Việc | Kết quả |
|---|---|
| **1a night152, darkinit** | **Lặp lại đúng mức của val30:** darkinit − NIGHT có pearson **+0.257** [+0.225, +0.290], hot_frac +0.067, DISTS **−0.105**, mef1_stretch +0.038. mean_int 22.6 (GT 19.4). **Vẫn kém ThermalGen:** pearson −0.244, hot_frac −0.138, DISTS +0.063, mef1_stretch −0.050. |
| **1b val30** | (i) **2c có đóng góp ngoài tông:** (VLM4b night + dk) − dk có pearson **+0.096** [+0.058, +0.143], hot_frac +0.062 [+0.002, +0.121], DISTS −0.026, mef1_stretch +0.046. Prompt orig đóng góp ít hơn. (ii) RAINY + dk **kém** NIGHT + dk (DISTS +0.042, mef1_stretch −0.069), nên giữ NIGHT. (iii) **z̄ từ 10 ảnh ≈ z̄ từ 517 ảnh** (Δ pearson +0.001). |
| **1c night152, 2c + darkinit** | Luật đạt nên đã chạy. (VLM4b night + dk) − dk: pearson **+0.126** [+0.102, +0.150], hot_frac **+0.131** [+0.099, +0.166], DISTS −0.033, mef1_stretch +0.045. **So với ThermalGen:** hot_frac −0.007 [−0.052, +0.037] và mef1_stretch −0.005 [−0.020, +0.010], **không còn khác biệt có ý nghĩa**; pearson vẫn −0.118, DISTS +0.030. Đây là cấu hình TherA tốt nhất tới nay. |
| **1d fusion, guide dk** | F4 − F0: mef1_stretch **+0.031** [+0.025, +0.037] ở 480 px và +0.011 ở 256 px; DISTS ±0.000. Đổi lại hot_frac −0.033 ở 480 px. So với F4 có guide cũ: mEF1 thô +0.136, DISTS −0.011. Có cải thiện nhưng vẫn nhỏ. |
| **Vận hành** | GPU 00:09 → 03:49, đúng thứ tự a → b → c, không lỗi. 1d chạy CPU song song. Peak dedicated 6240 MiB. Browser chỉ ghi WARN. |

## 1a. night152: TherA NIGHT + darkinit (`results\night152_darkinit`) [M]
n = 152, 256 px. GT: mean_int 19.4, road_ratio 0.218. z̄ train_night giữ đúng như CP-A. Tính lại trên 517 ảnh cho ra [−0.7266, −1.6502, 0.6330, 0.7676], **trùng** file cũ.

| | pearson | hot_frac | DISTS | mef1_stretch | leak | lost* | mean_int | road_ratio | PSNR | SSIM | LPIPS | KID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ThermalGen | **0.568** | **0.585** | **0.195** | **0.640** | **0.097** | 0.415 | 17.0 | 0.205 | **25.80** | **0.734** | **0.240** | **0.011** |
| TherA NIGHT | 0.068 | 0.380 | 0.362 | 0.552 | 0.140 | 0.482 | 78.4 | 0.669 | 10.56 | 0.230 | 0.588 | 0.104 |
| TherA RAINY | 0.192 | 0.437 | 0.374 | 0.479 | 0.122 | 0.703 | 81.7 | 0.481 | 11.54 | 0.255 | 0.607 | 0.082 |
| **TherA NIGHT + darkinit** | 0.325 | 0.447 | 0.258 | 0.590 | 0.126 | 0.252 | 22.6 | 0.203 | 21.38 | 0.547 | 0.355 | 0.048 |

\* lost/kept dùng auto-Canny theo median nên lệch theo tông (xem mục 4).

| paired (95% CI) | pearson | hot_frac | DISTS | mef1_stretch | leak | PSNR |
|---|---|---|---|---|---|---|
| **darkinit − NIGHT** | **+0.257** [+0.225, +0.290] | **+0.067** [+0.038, +0.097] | **−0.105** [−0.111, −0.097] | **+0.038** [+0.028, +0.047] | −0.013 [−0.018, −0.009] | +10.8 |
| darkinit − RAINY | +0.133 [+0.105, +0.160] | +0.010 [−0.025, +0.045] | −0.116 | +0.111 [+0.094, +0.128] | +0.004 | +9.8 |
| darkinit − ThermalGen | **−0.244** [−0.273, −0.214] | **−0.138** [−0.183, −0.096] | **+0.063** [+0.056, +0.070] | −0.050 [−0.068, −0.033] | +0.029 | −4.4 |

**Đọc kết quả:**
- Darkinit **lặp lại trên test** đúng mức đã thấy trên val30: pearson +0.257 (val30 +0.278), DISTS −0.105 (val30 −0.108), tông 22.6 so với GT 19.4, mặt đường hết "nóng" (road_ratio 0.20).
- So với RAINY trên night152, darkinit tốt hơn ở mọi metric ưu tiên trừ hot_frac (ngang).
- **Vẫn còn xa ThermalGen** ở cả 4 metric ưu tiên. Khoảng cách pearson gần như không đổi so với RAINY − TG (−0.376 → −0.244).

## 1b. val30 (`results\val30_darkinit_ab`, n = 30, GT mean_int 18.8) [M]
| | pearson | hot_frac | DISTS | mef1_stretch | leak | mean_int | road_ratio | PSNR | KID |
|---|---|---|---|---|---|---|---|---|---|
| TherA NIGHT + darkinit (F, CP-A) | 0.340 | 0.487 | 0.249 | 0.593 | 0.127 | 18.7 | 0.162 | 22.26 | 0.050 |
| **+ VLM4b night** | **0.436** | 0.549 | **0.223** | **0.639** | 0.129 | 14.3 | 0.155 | **23.76** | **0.010** |
| + VLM4b orig | 0.388 | **0.566** | 0.250 | 0.596 | 0.126 | 10.5 | 0.072 | 23.04 | 0.027 |
| RAINY + darkinit | 0.312 | 0.415 | 0.291 | 0.524 | **0.124** | 24.4 | 0.080 | 19.13 | 0.075 |
| NIGHT + darkinit, z̄ 10 ảnh | 0.341 | 0.484 | 0.246 | 0.594 | 0.127 | 17.9 | 0.160 | 22.47 | 0.050 |
| *(tham chiếu, khởi tạo chuẩn)* VLM4b night | 0.357 | 0.540 | 0.294 | 0.608 | 0.136 | 40.8 | 0.278 | 17.05 | 0.045 |

| paired (95% CI) | pearson | hot_frac | DISTS | mef1_stretch | leak |
|---|---|---|---|---|---|
| **VLM4b night + dk − darkinit** | **+0.096** [+0.058, +0.143] | **+0.062** [+0.002, +0.121] | **−0.026** [−0.035, −0.017] | **+0.046** [+0.022, +0.071] | +0.002 [−0.005, +0.009] |
| VLM4b orig + dk − darkinit | +0.047 [+0.002, +0.098] | +0.079 [+0.015, +0.141] | +0.001 [−0.012, +0.015] | +0.003 [−0.028, +0.036] | −0.002 |
| RAINY + dk − NIGHT + dk | −0.028 [−0.068, +0.019] | **−0.072** [−0.144, −0.003] | **+0.042** [+0.032, +0.051] | **−0.069** [−0.099, −0.041] | −0.004 |
| z̄ 10 ảnh − z̄ 517 ảnh | +0.001 [−0.001, +0.003] | −0.003 [−0.010, +0.000] | −0.002 [−0.004, −0.001] | +0.001 [−0.001, +0.003] | −0.001 |
| VLM4b night + dk − VLM4b night | +0.078 [+0.041, +0.119] | +0.009 [−0.037, +0.056] | −0.071 [−0.092, −0.051] | +0.031 [+0.014, +0.050] | −0.007 |
| RAINY + dk − RAINY | +0.125 [+0.074, +0.181] | −0.021 [−0.076, +0.033] | −0.082 [−0.093, −0.071] | +0.048 [+0.022, +0.076] | −0.017 |

**Đọc kết quả:**
- **2c có đóng góp ngoài tông.** Khi tông đã được darkinit sửa (cả hai cùng khởi đầu từ z̄), cache per-image với prompt night vẫn cho pearson +0.096 và mef1_stretch +0.046, DISTS −0.026, KID 0.050 → 0.010. hot_frac chỉ vừa qua ngưỡng (CI dưới +0.002).
  - Khi chưa có darkinit, 2c night chỉ ngang darkinit (P2 mục F). Hai hiệu ứng cộng được với nhau: 2c còn mang thông tin theo từng ảnh. [M cho hiệu ứng; cơ chế là H]
  - Prompt orig đóng góp ít hơn (pearson +0.047 vừa đủ, DISTS và mef1_stretch không đổi).
- **Lưu ý về tông:** cộng hai thứ thì ảnh bị **tối quá**: mean_int 14.3 với prompt night và 10.5 với prompt orig, trong khi GT là 18.8; road_ratio 0.155 và 0.072. z̄ được tính cho palette NIGHT, còn cache per-image tự nó đã kéo tối (P2 mục D: 40.8 so với 75). [H]
- **RAINY + darkinit kém NIGHT + darkinit.** Lợi thế của RAINY ở khởi tạo chuẩn (P1b/CP-A C) phần lớn là do tông: khi tông đã được sửa thì RAINY thua về DISTS, mef1_stretch, hot_frac. → **Giữ NIGHT làm palette chính.**
- **Chỉ cần khoảng 10 ảnh nhiệt của sensor đích.** z̄ từ 10 ảnh uniform-index ([−0.749, −1.732, 0.668, 0.820]) cho kết quả gần như trùng z̄ từ 517 ảnh (Δpearson +0.001, ΔDISTS −0.002). Đây là chi phí dữ liệu rất thấp để chuyển sang sensor mới. [M trên MSRS; với sensor khác là H]

## 1c. night152: VLM4b night + darkinit (chạy theo luật của 1c) [M]
- **Luật** (`results\val30_darkinit_ab\decision_1c.json`): CI dưới của pearson = +0.058 > 0, nên chạy. Đúng prompt night của 2c, không thêm prompt.
- **Trích cache 152 ảnh:** 02:26–02:28, peak 5.68 GB alloc / 6.10 GB reserved, L = 627.
- **Inference:** 02:28–03:43, 29.3 s/ảnh. **Eval:** `results\night152_darkinit_2c`, n = 152.

| | pearson | hot_frac | DISTS | mef1_stretch | leak | lost* | mean_int | road_ratio | PSNR | SSIM | LPIPS | rgb_likeness | KID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ThermalGen | **0.568** | **0.585** | **0.195** | **0.640** | **0.097** | 0.415 | 17.0 | 0.205 | **25.80** | **0.734** | **0.240** | 0.022 | **0.011** |
| TherA NIGHT + darkinit | 0.325 | 0.447 | 0.258 | 0.590 | 0.126 | 0.252 | 22.6 | 0.203 | 21.38 | 0.547 | 0.355 | 0.093 | 0.048 |
| **TherA VLM4b night + darkinit** | 0.450 | 0.578 | 0.225 | 0.635 | 0.130 | 0.204 | 15.8 | 0.167 | 23.57 | 0.608 | 0.296 | 0.039 | 0.017 |

| paired (95% CI) | pearson | hot_frac | DISTS | mef1_stretch | leak | PSNR |
|---|---|---|---|---|---|---|
| **VLM4b night + dk − NIGHT + dk** | **+0.126** [+0.102, +0.150] | **+0.131** [+0.099, +0.166] | **−0.033** [−0.038, −0.028] | **+0.045** [+0.035, +0.055] | +0.004 [+0.000, +0.008] | +2.2 |
| VLM4b night + dk − ThermalGen | **−0.118** [−0.146, −0.090] | −0.007 [−0.052, +0.037] | **+0.030** [+0.024, +0.037] | −0.005 [−0.020, +0.010] | +0.033 [+0.027, +0.039] | −2.2 |

**Đọc kết quả:**
- Hiệu ứng trên test **mạnh hơn** trên val30 (hot_frac +0.131 so với +0.062), và hướng của 4 metric ưu tiên đều khớp val30.
- Về **hot_frac và mef1_stretch**, TherA (VLM4b night + darkinit) đã **ngang ThermalGen trên night152** (CI chứa 0). ThermalGen vẫn tốt hơn rõ ở pearson, DISTS, leak, PSNR/SSIM.
- Lưu ý: ThermalGen đã thấy MSRS-train (đã biết từ trước), còn TherA chỉ dùng z̄ (4 số) cộng prompt.
- **Rủi ro, ghi lại để không đọc quá mức:**
  - Mới có **1 prompt**, viết trước khi xem kết quả, và đặc trưng nằm ngoài phân phối train của TherA (cosine 0.03 với palette, P2 mục D).
  - Ảnh **hơi tối hơn GT** (15.8 so với 19.4).
  - Nhìn strip thì có chỗ **sinh thêm người** (01004N: 2 người, GT chỉ có 1) và **vẫn thiếu xe nóng** (01004N). [M khi nhìn ảnh, n = 4]

## 1d. Fusion trên night152, guide = TherA NIGHT + darkinit (`results\fusion_night152_darkinit_{480,256}`) [M]
- F0, F2, F4 với `selected_params.json` giữ nguyên (F2 r = 2, eps = 1e-4; F4 w = 1, τ = p90). CPU, 01:26–01:53.
- F0 không dùng guide, nên trùng số của CP-A (mef1_stretch 0.569 / 0.640), đúng như kỳ vọng.

| 480 px, tol 4 | mef1_stretch | leak | pearson | hot_frac | DISTS | LPIPS | SSIM | PSNR | mEF1 | KID |
|---|---|---|---|---|---|---|---|---|---|---|
| F0 | 0.569 | 0.057 | 0.564 | **0.507** | 0.215 | 0.340 | 0.749 | 25.72 | **0.366** | **0.019** |
| F2 (guide dk) | 0.480 | **0.050** | 0.575 | 0.514 | 0.278 | 0.409 | **0.761** | 25.94 | 0.327 | 0.039 |
| **F4 (guide dk)** | **0.600** | 0.057 | 0.567 | 0.474 | **0.214** | **0.338** | 0.744 | 25.92 | 0.357 | 0.022 |
| F4 (guide NIGHT gốc, CP-A) | 0.582 | 0.058 | **0.581** | 0.489 | 0.226 | 0.344 | 0.749 | **26.19** | 0.221 | 0.024 |

| paired (95% CI) | px | mef1_stretch | leak | pearson | hot_frac | DISTS | mEF1 |
|---|---|---|---|---|---|---|---|
| **F4 − F0** | 480 | **+0.031** [+0.025, +0.037] | +0.000 | +0.003 [−0.002, +0.007] | **−0.033** [−0.054, −0.012] | +0.000 [−0.002, +0.001] | −0.009 [−0.027, +0.009] |
| F4 − F0 | 256 | **+0.011** [+0.006, +0.015] | +0.001 | +0.006 [+0.002, +0.010] | +0.008 [−0.010, +0.025] | +0.002 [+0.000, +0.003] | −0.034 [−0.049, −0.020] |
| F2 − F0 | 480 | −0.089 [−0.097, −0.082] | −0.007 | +0.011 | +0.007 [+0.000, +0.015] | +0.064 | −0.040 |
| F2 − F0 | 256 | −0.048 | −0.010 | +0.012 | +0.014 [+0.008, +0.021] | +0.060 | −0.034 |
| F4 dk − F4 NIGHT | 480 | +0.018 [+0.014, +0.022] | −0.001 | −0.014 | −0.014 [−0.030, +0.001] | −0.011 | **+0.136** |
| F4 dk − F4 NIGHT | 256 | +0.010 | −0.001 | −0.012 | −0.008 | −0.011 | +0.108 |

**Đọc kết quả:**
- **Guide darkinit làm F4 tốt hơn F4 cũ** ở mef1_stretch, DISTS và nhất là mEF1 thô. mEF1 thô trước đây là −0.145 so với F0, nay không còn khác biệt có ý nghĩa ở 480 px. Lý do là guide tối giống tông GT nên cổng ít đưa cạnh sai vào. Đổi lại, pearson giảm nhẹ so với F4 cũ. [M; giải thích là H]
- **F4 − F0:** mef1_stretch tăng có ý nghĩa ở cả hai độ phân giải (+0.031 / +0.011), DISTS không đổi. Nhưng hot_frac giảm ở 480 px (−0.033) và mEF1 thô vẫn âm ở 256 px.
  - So với lượt trước (+0.013 / +0.001), lợi ích cạnh rõ hơn. Vẫn là **mức cải thiện nhỏ**, không thay đổi bản chất: ThermalGen vẫn là phần chính.
- F2 vẫn chủ yếu làm mượt ThermalGen (mef1_stretch −0.09, DISTS +0.06).

## 2. Ảnh
- `P5\darkinit\strip_night152_darkinit.png` (4 ảnh night152: 00024N, 00838N, 01004N, 01114N). Các cột: RGB | GT | ThermalGen | TherA NIGHT | NIGHT + darkinit | + 2c | F4 (guide darkinit).
- **Nhận xét khi xem 4 ảnh** [M, định tính]:
  - NIGHT gốc sáng trắng với mặt đường nóng. Darkinit đưa tông về gần GT: người nóng, đường lạnh, nhưng mặt tiền nhà vẫn còn ấm (00838N).
  - +2c làm người nóng nổi rõ hơn: 00838N có 3 người giống GT, trong khi darkinit chỉ thấy mờ. Nhưng ở 01004N nó sinh thêm 1 người và không tạo được chiếc xe tải nóng của GT. ThermalGen cũng chỉ tạo xe ấm nhẹ.
  - Ở 01114N, xe đạp vẫn hiện rõ trong mọi biến thể TherA (bám cấu trúc RGB), còn trong GT và ThermalGen gần như không thấy.
  - F4 trông gần như ThermalGen, chỉ thêm biên người rõ hơn một chút.

## 3. File mới
- **Run:**
  - `P5\runs\thera_NIGHT_darkinit_night152_s42`
  - `thera_vlm4b_{night,orig}_darkinit_val30N_s42`
  - `thera_RAINY_darkinit_val30N_s42`
  - `thera_NIGHT_darkinit_n10_val30N_s42`
  - `thera_vlm4b_night_darkinit_night152_s42`
  - `P5\fusion\night152_darkinit\{F0,F2,F4}`
  - `P5\vlm_cache\night_night152` (152 cache)
- **Kết quả:** `P5\results\{night152_darkinit, val30_darkinit_ab (+ decision_1c.json), night152_darkinit_2c, fusion_night152_darkinit_480, fusion_night152_darkinit_256}`
- **z̄:** `P5\darkinit\zbar_train_night_n10.pt`, `zbar_train_night_all_recheck.pt`, `zbar_train_day.pt`, `zbar_flir_train.pt` (kèm .json)
- **Không sửa/xóa** run hay result cũ.

## 4. Lưu ý khi đọc metric cạnh
- `c_lost` / `c_kept` dùng auto-Canny với ngưỡng theo median của ảnh, nên phụ thuộc tông.
- Ví dụ: darkinit − ThermalGen có lost **−0.164**, tức có vẻ "giữ cạnh tốt hơn ThermalGen". Điều này mâu thuẫn với mef1_stretch (−0.050) và với cảm nhận khi nhìn ảnh.
- Vì vậy kết luận dựa trên pearson, hot_frac, DISTS, mef1_stretch. Cột lost chỉ để tham khảo.

## 5. Cần bạn quyết
1. **LoRA cuối tuần và 2c.** Hàng đợi đang chạy đúng như đã chốt: LoRA train và eval với **palette NIGHT** cộng darkinit. Nhưng 1c cho thấy cache per-image (prompt night) cộng darkinit là cấu hình TherA tốt nhất, và đóng góp của nó cộng thêm được vào darkinit.
   - Có muốn thêm một biến thể, chẳng hạn S8: eval best LoRA với cache VLM4b night + darkinit trên val30, rồi trên night152 nếu luật đạt? Chi phí khoảng 15 phút + 75 phút, không cần trích thêm cache vì 152 cache night152 đã có.
   - Hoặc train LoRA với cache per-image? Cách này cần trích cache cho 517 ảnh train_night (khoảng 4 phút) và sửa trainer để đọc cache theo ảnh. Tôi **chưa làm** vì ngoài phạm vi đã chốt.
2. **Tông của 2c + darkinit hơi tối** (15.8 so với GT 19.4 trên night152). z̄ hiện được tính cho palette NIGHT. Hiệu chỉnh riêng cho 2c (ví dụ chọn trên val30) là một bước tune nhỏ. Có làm không, hay giữ z̄ cố định cho mọi biến thể (như hiện tại)?
3. **Fusion:** guide darkinit giúp F4 thêm một chút (mef1_stretch +0.031 ở 480 px), nhưng vẫn là cải thiện nhỏ trên nền ThermalGen. S5 sẽ chạy lại với guide là best LoRA. Sau đó có dừng hẳn hướng fusion không?

### Quyết định (2026-10-29, sau lượt 2)
1. **S8: có**, chạy bằng script riêng `thera_pid_kit\run_s8.ps1`; `run_weekend.ps1` và hàng đợi PID 956 giữ nguyên.
   - S8 chờ dấu hiệu S7 xong ("end   S7 package" trong `P5\logs\weekend_phases.txt`), kiểm tra mỗi 10 phút. Log riêng ở `P5\logs\s8_phases.txt`. Chạy lại được giữa chừng.
   - Best LoRA lấy theo `best.json` của hàng đợi (luật val30 đã chốt), không chọn lại.
   - **val30:** best LoRA + cache VLM4b night (`P5\vlm_cache\night`) + darkinit (z̄ train_night), so với best LoRA + palette NIGHT + darkinit (output S1/S2/S3 đã có). Paired, CI bootstrap.
   - **Luật:** chỉ khi pearson **hoặc** hot_frac có cận dưới CI > 0 thì chạy night152 (cache `P5\vlm_cache\night_night152` đã có), và ghi TEST_LOG.
   - Đóng gói `handoff_P5_S8.zip` (≤ 30 MB).
   - Train LoRA với cache per-image: **không** làm.
2. **z̄ giữ cố định cho mọi biến thể, không tune.** Tông lệch của 2c + darkinit (mean_int 15.8 so với GT 19.4 trên night152) là **hạn chế đã biết**, ghi vào mọi báo cáo dùng cấu hình này.
3. **Fusion dừng sau S5.** Không thêm cấu hình mới.
4. **Metric mới** (CPU, làm ngay): thêm `hot_precision` và `false_hot_per_img` vào `diag_eval_v2.py`, eval lại night152 trên output đã có. Kết quả ở `P5\P2c_REPORT.md`.
