# P2 REPORT — CP-A (A gate core · B fusion night152 · C RAINY night152 · D 2c · E P3)

Ngày 2026-10-28, 18:23 → khoảng 21:00 · RTX 5060 Ti 8 GB · **không có trình duyệt** ở mọi lần kiểm tra, không lần nào phải tạm dừng.
Các quyết định CP-A được ghi ở `P1b_REPORT.md` mục 7. Nhãn: [M] = đo được, [H] = suy luận.
Test: night152 (report) được dùng cho B và C. Cả hai lần đều ghi trong `TEST_LOG.md` (#6, #7), **không chọn gì dựa trên số test**.

## 0. Tóm tắt
| Việc | Kết quả |
|---|---|
| **A. Gate core** | **ĐẠT, không có lỗi** (`CORE_SANITY.md`). Overfit 1 ảnh: mean_int 78 → 28 (GT 18), pearson 0.23 → 0.77. Theo quyết định: **không chạy lại 2b; chấp nhận 2b âm tính.** Đã tìm và **đo được** cơ chế: rò tín hiệu ở t cuối (terminal SNR ≠ 0). |
| **B. Fusion night152** | F4 − F0 (480 px): mef1_stretch **+0.013** [+0.007, +0.018], pearson +0.017. Đổi lại hot_frac −0.018, DISTS +0.011 (tệ hơn), mEF1 thô −0.145. Ở 256 px, mef1_stretch +0.001 (không có ý nghĩa). F2 > F1 có ý nghĩa nhưng F2 < F0. **Fusion không cải thiện thực chất so với ThermalGen.** |
| **C. RAINY night152** | RAINY − NIGHT: pearson **+0.124** [+0.091, +0.159], hot_frac +0.057, leak −0.018, PSNR +1.0. Đổi lại mef1_stretch −0.074, lost 0.70 so với 0.48. Cả hai còn rất xa ThermalGen. |
| **D. 2c (4-bit)** | Chạy xong trong timebox (18:41 → 20:33). **Dương tính trên val30:** prompt night-aware cho pearson **0.357** so với 0.062 của palette NIGHT (Δ +0.295 [+0.229, +0.362]), hot_frac +0.157, mef1_stretch +0.055, DISTS −0.063, mean_int 41 so với 75. **Nhưng** đặc trưng trích ra **không cùng không gian** với palette phát hành (cosine khoảng 0.03). |
| **F. Thêm: khởi tạo tối (val30)** | Chỉ ở inference, không train: TherA NIGHT đạt mean_int **18.7** (GT 18.8), pearson **0.340** (so với 0.062), DISTS 0.249 (so với 0.357). Ngang hoặc tốt hơn 2c. Chưa chạy test. |
| **E. P3** | Đã ghi các điều chỉnh (đĩa ≥ 15 GB, checkpoint LoRA đặt trên F: nếu W: thiếu). `run_weekend.ps1` chưa viết vì thuộc P3. |

## A. Gate core (chi tiết: `P5\CORE_SANITY.md`)
1. **Scheduler:** inference (DDIM) và core (DDPM) khớp mọi trường. alphas_cumprod diff = 0. `scheduler.pt` là state của LR scheduler, không phải noise scheduler. **Không cần sửa.** [M]
2. **Round-trip VAE:** PSNR 34–39 dB, mean_int thấp hơn GT 1–1.6. [−1, 1], 3 kênh giống nhau, hệ số 0.18215, mode() và sample() tương đương. [M]
3. **x̂0 của model gốc:**
   - t = 50 / 200 / 500 cho PSNR 35.2 / 31.9 / 28.6, pearson 0.95 / 0.89 / 0.75, mean_int 17.5 / 18.2 / 17.2 (GT 18.6).
   - Đường train (fp16) lệch đường inference (fp32) chỉ 0.36% ở ε. [M]
4. **Overfit 01003N** (LoRA r16, lr 1e-4, 300 bước):
   - Ở 3.5/1.5: mean_int **78.3 → 28.3**, pearson **0.229 → 0.770**, PSNR 11.1 → 21.3. Ở CFG 0/0: 66.8 → 46.0, pearson 0.48 → 0.75. **Đạt.**
   - Wrapper sinh ảnh `thera_infer_lora.py` cho kết quả **trùng từng pixel** với `infer_custom.py` (diff 0). [M]
   - Ảnh: `core_sanity\overfit\strip_overfit_01003N.png`.
5. **Val ε-MSE của 2b theo t:**
   - Giảm có ý nghĩa ở mọi t: tương đối −3% đến −6%.
   - Tuyệt đối thì 80% phần giảm nằm ở t = 100–300. ε-MSE ở t ≥ 700 rất nhỏ (≤ 0.022), nên loss gần như không ràng buộc vùng t cao. [M]
6. **Cơ chế khiến 2b âm tính** (thêm `core_leak_check.py`, t = 991):
   - Tại bước đầu của DDIM, √ᾱ = 0.072. Latent của GT tối có trung bình theo kênh [−0.73, −1.65, 0.63, 0.77], tức lệch xa 0.
   - Model gốc dự đoán x̂0 mean **16** khi z_t được dựng từ GT (tình huống lúc train), nhưng **62** khi z_t là nhiễu thuần (tình huống lúc suy luận).
   - Palette 2b làm khoảng cách này rộng ra: 9–11 so với 80–88. [M]
   - Giải thích: model đọc độ sáng từ phần tín hiệu rò, và loss ε không bao giờ phải dạy model "sinh bóng tối từ nhiễu thuần" (Lin et al. 2024). CFG khuếch đại thêm. [H cho quan hệ nhân quả]
   - **Kết luận theo quyết định:** gate đạt và không có lỗi, nên chấp nhận 2b âm tính, không chạy lại.
7. **Kiểm thử chẩn đoán cho hướng sửa:** khởi tạo tối z_T = √ᾱ·z̄ + √(1−ᾱ)·ε, với z̄ là latent trung bình của **train_night**, không train gì.
   - Trên ảnh 01003N: mean 23.1, pearson 0.69 (so với 78 / 0.23).
   - Trên **toàn val30: xem mục F** (phần thêm).

## B. Fusion trên night152 (`results\fusion_night152_{480,256}\summary.md`)
- Chạy F0, F1, F2, F4 với `selected_params.json`: F1/F2 dùng r = 2, eps = 1e-4; F4 dùng w = 1, τ = p90.
- **F3 không chạy**, vì không có cấu hình nào đạt ràng buộc trên dev. Tiêu chí và lưới giữ nguyên, đúng như quyết định.
- Input là output CP2 có sẵn, chạy CPU từ 18:23 đến 18:50. n = 152.

**480 px, tol 4** (mean):
| | mef1_stretch | leak | pearson | hot_frac | DISTS | LPIPS | SSIM | PSNR | mEF1 | lost | KID |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F0 tg_bicubic | 0.569 | 0.057 | 0.564 | **0.507** | **0.215** | **0.340** | 0.749 | 25.72 | **0.366** | 0.585 | **0.019** |
| F1 guided RGB | 0.462 | 0.056 | 0.576 | 0.508 | 0.284 | 0.423 | **0.762** | 25.95 | 0.313 | 0.732 | 0.041 |
| F2 guided TherA | 0.479 | **0.052** | 0.575 | 0.512 | 0.278 | 0.412 | 0.761 | 25.94 | 0.324 | 0.710 | 0.039 |
| F4 gated | **0.582** | 0.058 | **0.581** | 0.489 | 0.226 | 0.344 | 0.749 | **26.19** | 0.221 | **0.576** | 0.024 |
| BL_RGBgray | 0.383 | 0.204 | 0.101 | 0.301 | 0.300 | 0.505 | 0.506 | 16.84 | 0.213 | 0.521 | 0.059 |

**256 px, tol 2** (nối với CP2/CP3):
| | mef1_stretch | leak | pearson | hot_frac | DISTS | LPIPS | SSIM | PSNR | mEF1 | KID |
|---|---|---|---|---|---|---|---|---|---|---|
| F0 | 0.640 | 0.098 | 0.569 | 0.584 | **0.203** | **0.247** | 0.736 | 25.82 | **0.428** | **0.013** |
| F1 | 0.589 | 0.093 | 0.581 | 0.599 | 0.268 | 0.309 | **0.749** | 26.06 | 0.391 | 0.032 |
| F2 | 0.593 | **0.090** | 0.581 | 0.598 | 0.262 | 0.303 | 0.749 | 26.04 | 0.393 | 0.030 |
| F4 | **0.641** | 0.100 | **0.587** | **0.600** | 0.216 | 0.266 | 0.736 | **26.31** | 0.285 | 0.020 |

**Paired delta** (bootstrap 95% CI):
| cặp | px | mef1_stretch | leak | pearson | hot_frac | DISTS | SSIM | mEF1 |
|---|---|---|---|---|---|---|---|---|
| F4 − F0 | 480 | **+0.013** [+0.007, +0.018] | +0.001 [−0.000, +0.002] | **+0.017** [+0.014, +0.021] | **−0.018** [−0.036, −0.001] | +0.011 [+0.009, +0.013] | −0.000 | −0.145 [−0.168, −0.121] |
| F4 − F0 | 256 | +0.001 [−0.003, +0.005] | +0.002 [+0.001, +0.003] | +0.018 [+0.015, +0.021] | +0.016 [−0.001, +0.032] | +0.012 [+0.010, +0.015] | +0.000 | −0.143 [−0.162, −0.123] |
| F2 − F1 | 480 | **+0.017** [+0.014, +0.019] | **−0.004** [−0.006, −0.003] | −0.001 | +0.004 [−0.001, +0.009] | **−0.006** [−0.007, −0.006] | −0.001 | +0.011 [+0.006, +0.016] |
| F2 − F1 | 256 | +0.004 [+0.003, +0.006] | −0.002 [−0.003, −0.001] | −0.001 | −0.000 | −0.006 | −0.001 | +0.003 [+0.001, +0.005] |
| F2 − F0 | 480 | −0.091 [−0.098, −0.083] | −0.005 [−0.007, −0.003] | +0.011 [+0.011, +0.012] | +0.005 [−0.002, +0.013] | +0.063 [+0.060, +0.065] | +0.012 | −0.043 [−0.049, −0.036] |
| F2 − F0 | 256 | −0.047 [−0.051, −0.042] | −0.007 [−0.009, −0.005] | +0.011 | +0.014 [+0.007, +0.022] | +0.059 [+0.057, +0.061] | +0.013 | −0.035 [−0.040, −0.029] |

**Đọc kết quả** [M]:
- **F4** mượn được một ít cấu trúc ở 480 px: mef1_stretch +0.013 và pearson +0.017. Nhưng ở 256 px không còn lợi về cạnh; hot_frac, DISTS, KID và mEF1 thô đều tệ hơn.
- **F2 so với F1:** TherA là guide tốt hơn RGB một cách nhất quán (leak thấp hơn, cạnh tốt hơn). Đây là bằng chứng nhỏ rằng TherA chứa cấu trúc nhiệt có ích.
- **Guided filter (F1/F2)** ở biên lưới vẫn chủ yếu làm mượt ThermalGen: mef1_stretch −0.09, DISTS +0.06.
- **Kết luận:** fusion "TG + TherA gốc" **không vượt F0 một cách thực chất**. Lợi ích chỉ quanh mức nhiễu và đổi lại bằng các metric khác.
- Ảnh 00024N, 00838N, 01004N, 01114N: `fusion\night152\strip_night152_F0_F2_F4.png`.

## C. TherA-RAINY trên night152 (`results\night152_rainy\summary.md`)
- TherA RAINY chạy mới trên 152 ảnh, 18:39–19:53, **29.3 s/ảnh** (không bị chậm dần lần này), peak 5372 MiB.
- TherA NIGHT và ThermalGen lấy từ run CP2. GT tham chiếu: mean_int 19.4, road_ratio 0.218. n = 152, 256 px.

| | PSNR | SSIM | LPIPS | DISTS | mEF1 | leak | lost | pearson | mef1_stretch | hot_frac | mean_int | road_ratio | rgb_likeness | KID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ThermalGen | **25.80** | **0.734** | **0.240** | **0.195** | **0.429** | **0.097** | **0.415** | **0.568** | **0.640** | **0.585** | 17.0 | 0.205 | 0.022 | **0.011** |
| TherA NIGHT | 10.56 | 0.230 | 0.588 | 0.362 | 0.252 | 0.140 | 0.482 | 0.068 | 0.552 | 0.380 | 78.4 | 0.669 | 0.201 | 0.104 |
| TherA RAINY | 11.54 | 0.255 | 0.607 | 0.374 | 0.279 | 0.122 | 0.703 | 0.192 | 0.479 | 0.437 | 81.7 | 0.481 | 0.064 | 0.082 |
| BL_RGBgray | 16.89 | 0.462 | 0.459 | 0.294 | 0.239 | 0.353 | 0.478 | 0.103 | 0.418 | 0.322 | 30.1 | 0.242 | 0.897 | 0.059 |

**RAINY − NIGHT** [M]:
- **Tốt hơn:** pearson **+0.124** [+0.091, +0.159], spearman +0.051, hot_frac **+0.057** [+0.021, +0.093], leak **−0.018** [−0.026, −0.009], SSIM +0.025, PSNR +0.99.
- **Tệ hơn:** mef1_stretch **−0.074** [−0.088, −0.058], DISTS +0.011, LPIPS +0.019. lost tăng mạnh (0.48 → 0.70): RAINY mềm hơn và có ít cạnh hơn.
- **Đọc kết quả:** RAINY giống "ít bám RGB hơn" (rgb_likeness 0.06 so với 0.20) và đường bớt nóng (road_ratio 0.48 so với 0.67), nhưng mất chi tiết.
- Kết quả trên night152 **khớp với hướng đã thấy trên val30** (P1b mục 1).
- Cả hai đều rất xa ThermalGen: RAINY − ThermalGen có pearson −0.376, DISTS +0.179.

## D. 2c: TherA-VLM per-image 4-bit (`results\val30_2c\summary.md`, `vlm_cache\*\_extract_config.json`)
- **Timebox** tính từ 18:41 (bắt đầu thử import) tới 20:33 (xong eval), tức khoảng 1 giờ 52 phút ≤ 3 giờ. Chỉ dùng val30.
- **Môi trường:** `F:\RGB2Thermal_P5\vlm_venv` (torch 2.11 cu128, transformers 4.37.2, peft 0.11.1, bitsandbytes 0.50.2). Code LLaVA của repo TherA import và chạy được. Không phải sửa file nào của TherA.
- **Sự cố đã gỡ:**
  1. Gọi lệnh qua `cmd /c` với prompt có dấu nháy thì thất bại không báo lỗi. Đã đổi sang gọi trực tiếp bằng PowerShell.
  2. Peak VRAM ban đầu là 6.3 GB alloc / **7.3 GB reserved** (vượt 6.5 GB) do merge LoRA vào 4-bit và LoRA ở fp32. Đã sửa bằng `merge_lora=False` và tạo LoRA ở fp16, sau đó **peak còn 5.67 GB alloc / 6.10 GB reserved**. Mỗi ảnh 0.35 s; nạp model 14–22 s.
- **DEVIATION (ghi rõ):**
  - base LLaVA-1.5-7B nạp **4-bit NF4** (double quant, compute fp16);
  - `mm_projector` và `lm_head` **không** lượng tử hóa (để nạp được projector đã fine-tune);
  - LoRA TherA_VLM **không merge** (forward kiểu QLoRA), ở fp16;
  - base là `liuhaotian/llava-v1.5-7b` (định dạng gốc, khớp key LoRA), không phải bản `llava-hf` mà README nhắc.
- **Prompt:**
  - (i) prompt gốc của `infer_custom`: "How would this RGB scene appear in long-wave thermal infrared spectrum" → L = 595.
  - (ii) prompt night-aware: (i) + " at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects" → L = 627.
  - Cache `[L, 4096]` fp16 cho từng ảnh → `infer_custom --cache-dir` (DDIM100, 3.5/1.5, seed 42 per-image).

**Kết quả trên val30** (256 px, GT mean_int 18.8, road_ratio 0.197) [M]:
| | mean_int | pearson | road_ratio | hot_frac | mef1_stretch | leak | DISTS | LPIPS | PSNR | SSIM |
|---|---|---|---|---|---|---|---|---|---|---|
| TherA palette NIGHT | 75.1 | 0.062 | 0.632 | 0.383 | 0.553 | 0.147 | 0.357 | 0.581 | 10.8 | 0.236 |
| TherA VLM4b, prompt gốc | 65.9 | 0.199 | 0.389 | 0.483 | 0.551 | 0.142 | 0.342 | 0.537 | 12.7 | 0.306 |
| **TherA VLM4b, prompt night** | **40.8** | **0.357** | **0.278** | **0.540** | **0.608** | **0.136** | **0.294** | **0.437** | **17.1** | **0.399** |

| cặp (paired, 95% CI) | pearson | hot_frac | mef1_stretch | leak | DISTS |
|---|---|---|---|---|---|
| VLM4b orig − NIGHT | +0.137 [+0.068, +0.210] | +0.100 [+0.018, +0.194] | −0.002 [−0.027, +0.024] | −0.005 | −0.015 [−0.035, +0.005] |
| **VLM4b night − NIGHT** | **+0.295** [+0.229, +0.362] | **+0.157** [+0.085, +0.240] | **+0.055** [+0.036, +0.073] | −0.011 [−0.024, +0.002] | **−0.063** [−0.080, −0.047] |
| VLM4b night − VLM4b orig | +0.158 [+0.095, +0.225] | +0.057 [−0.002, +0.114] | +0.057 [+0.029, +0.085] | −0.006 | −0.049 [−0.072, −0.025] |

**Lưu ý quan trọng** [M]:
- Đặc trưng trích ra **gần như trực giao** với cả 4 palette phát hành:
  - Cosine của khối token ảnh với palette chỉ 0.03; giữa các palette với nhau là 0.31–0.37, giữa các cache của ta là 0.27.
  - Chỉ token BOS trùng (cos 0.99).
  - absmax 110 so với 82.
- Đã thử nhiều vị trí lấy đặc trưng: hidden_states[−1, −2, −3, −5, −9, −17], đầu vào của final-norm, và cả **không LoRA**. Không lựa chọn nào khớp (`vlm_cache\_probe\*.json`). mm_projector đã được kiểm tra là nạp đúng (diff 3e-8).
- **Pipeline trích xuất đã phát hành, cộng với base `liuhaotian/llava-v1.5-7b` và TherA_VLM, không tái tạo được palette.** README cũng ghi code trích cache "chưa upload". Nguyên nhân có thể là base khác, template khác, hoặc 4-bit, nhưng chưa xác định được [H].
- Phần text tail của prompt night có cosine 0.29 với text tail của NIGHT (prompt gốc chỉ 0.02). Có vẻ palette NIGHT được tạo từ một prompt nói về ban đêm [H].
- Dù vậy, TherA vẫn dùng được đặc trưng per-image này và **tốt hơn rõ rệt** trên val30.
- **Nhìn ảnh** (`vlm_cache\strip_val30_2c.png`): prompt night cho đường tối và người nóng, gần GT hơn hẳn. Nhưng có mặt tiền nhà nóng sai và nhiễu texture. Prompt gốc **bịa thêm người** ở 01146N và 01375N.
- **Rủi ro:** chỉ có 1 prompt night, chọn trước khi thấy kết quả, n = 30, và đang dùng đặc trưng nằm ngoài phân phối mà TherA được train. Cần xác nhận trên night152 nếu bạn đồng ý.

## E. Điều chỉnh cho P3 (đã ghi nhận, áp dụng khi viết `run_weekend.ps1`)
- Kiểm tra đĩa đầu script: **≥ 15 GB** trống (thay cho 30 GB). Hiện W: còn 23.6 GB, F: còn 130.6 GB.
- Checkpoint LoRA và state resume: đặt ở `W:\RGB2Thermal\P4\P5\lora_*` nếu W: còn ≥ 15 GB; nếu không thì ở **`F:\RGB2Thermal_P5\lora_*`**. Script sẽ chọn tự động và ghi đường dẫn vào status.
- Kích thước ước tính [H]: mỗi checkpoint LoRA r16 cỡ 13 MB (3.19M tham số fp32) cộng optimizer khoảng 26 MB, tức không đáng kể.
- **Thông tin đo được hữu ích cho P3** [M]: LoRA r16 qua core ở crop 256 chạy **0.45 s/bước** (batch 1), torch reserved 2.95 GB.

## F. (Thêm, ngoài kế hoạch, chỉ trên val30) TherA NIGHT với khởi tạo tối trên toàn val30
- **Lý do chạy thêm:** gate A cho thấy nguyên nhân sai tông là phần tín hiệu rò, và cách sửa này mới chỉ thử trên 1 ảnh train. Kiểm tra trên toàn val30 tốn khoảng 15 phút GPU và không chạm test. **Không chọn tham số nào** (z̄ cố định từ train_night).
- **Cách chạy:** `thera_infer_lora.py --init-mean core_sanity\overfit\train_night_latent_mean.pt`.
  - Giống hệt `infer_custom` (palette NIGHT, DDIM100, 3.5/1.5, seed per-image), **chỉ khác latent khởi đầu**: z_T = √ᾱ(991)·z̄ + √(1−ᾱ(991))·ε.
  - z̄ = trung bình theo kênh của latent GT train_night = [−0.727, −1.650, 0.633, 0.768] (517 ảnh, chỉ train).
- Kết quả: `results\val30_darkinit\summary.md`. Ảnh: `core_sanity\strip_val30_darkinit.png`. [M]

| val30 (GT mean_int 18.8, road_ratio 0.197) | mean_int | pearson | road_ratio | hot_frac | mef1_stretch | leak | DISTS | LPIPS | PSNR | SSIM |
|---|---|---|---|---|---|---|---|---|---|---|
| TherA NIGHT (gốc) | 75.1 | 0.062 | 0.632 | 0.383 | 0.553 | 0.147 | 0.357 | 0.581 | 10.8 | 0.236 |
| **TherA NIGHT + khởi tạo tối** | **18.7** | 0.340 | **0.162** | 0.487 | 0.593 | **0.127** | **0.249** | **0.333** | **22.3** | **0.583** |
| TherA VLM4b night (2c) | 40.8 | **0.357** | 0.278 | **0.540** | **0.608** | 0.136 | 0.294 | 0.437 | 17.1 | 0.399 |

**Paired delta:**
- **darkinit − NIGHT:** pearson **+0.278** [+0.209, +0.348], hot_frac **+0.104** [+0.033, +0.187], mef1_stretch **+0.040** [+0.015, +0.067], leak **−0.020** [−0.035, −0.007], DISTS **−0.108** [−0.122, −0.094], PSNR +11.4.
- **VLM4b night − darkinit:** pearson +0.017 [−0.046, +0.080] và mef1_stretch +0.015 (đều không có ý nghĩa); DISTS **+0.045** (tệ hơn); PSNR −5.2.

**Đọc kết quả:**
- Một thay đổi **chỉ ở inference, không train** đã kéo tông TherA về đúng GT. Mức cải thiện pearson ngang 2c, còn DISTS, LPIPS và PSNR thì tốt hơn 2c.
- Điều này **xác nhận trên 30 ảnh** cơ chế rò tín hiệu ở mục A6 [M cho hiệu ứng; cơ chế vẫn là H].
- **Lưu ý:**
  - z̄ là thống kê tông của domain MSRS-night, lấy từ tập train. Trên một domain khác sẽ cần z̄ riêng.
  - PSNR/SSIM tăng mạnh phần lớn vì tông được hiệu chỉnh. Các metric đáng tin hơn để đọc là pearson, hot_frac, DISTS và mef1_stretch.
  - Chưa thử kết hợp darkinit với 2c, và chưa chạy trên test.

## G. File mới / thay đổi
- **Mới trong `thera_pid_kit\`:** `core_sanity.py`, `core_leak_check.py`, `core_overfit.py`, `thera_infer_lora.py`, `run_gate4.ps1`, `run_fusion_night152.ps1`, `run_rainy_night152.ps1`, `extract_vlm_cache.py`, `probe_vlm_layers.py`, `run_2c.ps1`, `pack_handoff_p5a.py`.
- **Không sửa:** `thera_train_core.py`, vì gate không tìm thấy lỗi. Cũng không sửa file TherA, `fuse.py`, các evaluator, hay run/result cũ.
- **Run mới:**
  - `P5\runs\thera_RAINY_night152_s42` (152 ảnh)
  - `P5\runs\thera_vlm4b_{orig,night}_val30N_s42`
  - `P5\runs\thera_NIGHT_darkinit_val30N_s42` (F)
  - `P5\fusion\night152\{F0,F1,F2,F4}`
  - `P5\core_sanity\overfit\gen_*`
- **Strip ảnh:** `core_sanity\overfit\strip_overfit_01003N.png`, `core_sanity\strip_val30_darkinit.png`, `fusion\night152\strip_night152_F0_F2_F4.png`, `palette_learn\_diag\strip_val30_NIGHT_RAINY_2b.png`, `vlm_cache\strip_val30_2c.png`.
- **Kết quả:** `P5\results\{fusion_night152_480, fusion_night152_256, night152_rainy, val30_2c, val30_darkinit}`, `P5\core_sanity\*.json`, `P5\vlm_cache\{orig,night}` (cache per-image khoảng 2 × 30 × 5 MB).
- **Handoff:** `W:\RGB2Thermal\P4\handoff_P5_A.zip` (xem mục H).

## H. Handoff
`W:\RGB2Thermal\P4\handoff_P5_A.zip`, **4.6 MB**, 116 file (`pack_handoff_p5a.py`):
- **Báo cáo:** P1, P1b, P2, CORE_SANITY, AUDIT, TEST_LOG.
- **Kết quả:** summary.md/json + per_image.csv của val30_p1 (kèm palette_table), val30_2b, val30_2c, val30_darkinit, night152_rainy, fusion_night152_480/256.
- **Fusion:** selection (table, paired dev, selected_params, eval480 dev).
- **Gate A:** core_sanity json, gate4, loss.
- **2b:** loss/val/best_by_val. **2c:** extract config, probe.
- **Strip ảnh:**
  - val30: NIGHT vs RAINY vs 2b; chẩn đoán CFG; 2c; khởi tạo tối.
  - Fusion: F0/F2/F4 trên 4 ảnh night152; test 5 ảnh.
  - Overfit của gate.
- **Code:** toàn bộ kit; splits; phases log.
- **Không đóng gói:** ảnh output đầy đủ, cache VLM, LoRA, palette .pt (không cần cho handoff và nặng).

## I. Cần bạn quyết
1. **2c:** đưa cấu hình "VLM4b + prompt night" lên night152 để xác nhận không? Một lần chạy khoảng 152 × 30 s ≈ 1.3 giờ cộng thời gian trích. Có cần xác nhận lại trên val30 với thêm prompt trước không?
2. **Khởi tạo tối (mục F)** cho pearson +0.28 và DISTS −0.11 trên val30 mà không cần train. Có đưa vào làm cấu hình chính thức không? Nếu có, các bước tiếp theo:
   - (a) chạy trên night152 để báo cáo;
   - (b) kết hợp với 2c (cache per-image + khởi tạo tối);
   - (c) dùng làm chế độ eval mặc định cho LoRA ở P3.
3. **P3 LoRA:** gate đã đạt. Nhưng vì có rò tín hiệu, có thêm offset-noise vào loss hoặc dùng khởi tạo tối lúc eval không, hay giữ đúng kế hoạch gốc?
4. **Fusion:** không vượt F0 một cách thực chất. Có dừng hướng TG + TherA gốc, chỉ giữ để so sánh với TherA + LoRA ở cuối tuần (PF bước 6) không?

### Quyết định CP-A lượt 2 (bạn chốt 2026-10-29; ghi lại trước khi thực hiện)
1. **Khởi tạo tối (darkinit) = chế độ eval CHÍNH THỨC** cho mọi biến thể TherA. Khởi tạo chuẩn giữ làm ablation. Việc trên GPU, theo thứ tự:
   - a. night152: TherA NIGHT + darkinit (z̄ train_night như cũ). Chạy diag_eval_v2 cùng ThermalGen, TherA NIGHT, TherA RAINY. Paired: darkinit − NIGHT, darkinit − ThermalGen. Ghi TEST_LOG.
   - b. val30 (khoảng 15 phút mỗi việc):
     - darkinit + VLM4b night, darkinit + VLM4b orig (dùng cache có sẵn), paired với darkinit một mình. Đây là bài thử xem 2c có đóng góp gì ngoài tông không.
     - RAINY + darkinit, paired với NIGHT + darkinit.
     - darkinit với z̄ chỉ từ 10 ảnh train_night uniform-index.
   - c. **Chỉ khi** (darkinit + VLM4b night) − darkinit có pearson HOẶC hot_frac > 0 với CI không chứa 0: chạy cấu hình đó trên night152. Không thêm prompt mới.
   - d. Fusion F0, F2, F4 trên night152 với guide = TherA NIGHT darkinit, giữ nguyên `selected_params.json`, không tune lại. Paired F4 − F0, F2 − F0.
   - Edge "lost"/"kept" dùng auto-Canny theo median nên lệch theo tông: vẫn báo, nhưng ưu tiên pearson, hot_frac, DISTS, mef1_stretch.
2. **P3** (bắt đầu thứ 5, song song với GPU ở bước 1):
   - Thêm `--noise-offset` (mặc định 0).
   - Eval của trainer trên val30 ở bước 2000/4000: darkinit (dùng để chọn checkpoint), cộng khởi tạo chuẩn ở checkpoint cuối.
   - `run_weekend.ps1` gồm S1 LoRA-night r16 offset 0, S2 offset 0.1, S3 LoRA-day (đối chứng), S4 night152, S5 fusion, S6 day30/flir20, S7 đóng gói. Mỗi run: 4000 bước, bs 1, accum 4, crop 256, lr 1e-4 cosine, warmup 100, checkpoint mỗi 500 bước.
   - Smoke cả 3 cấu hình (50 bước) và dry-run toàn chuỗi (20 bước / 3 ảnh), xong thì xóa output dry-run. Báo ETA. Nếu kịp thì cho phép khởi động hàng đợi từ tối thứ 6.
3. **Handoff** `handoff_P5_A2.zip` (≤ 30 MB): kết quả 1a–1d, strip 4 ảnh night152, `P2b_REPORT.md`, `P3_REPORT.md`.
- Kết quả thực hiện: xem `P2b_REPORT.md` (bước 1) và `P3_REPORT.md` (bước 2).
