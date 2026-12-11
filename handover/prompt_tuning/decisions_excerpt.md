# decisions_excerpt: trích DECISIONS / TEST_LOG liên quan tới dark init, prompt/VLM, đánh giá

> **Trích nguyên văn** (sinh bằng script từ các file đã commit). Mỗi mục ghi file nguồn. Bản đầy đủ: `docs/decisions/DECISIONS_P6.md`, `docs/decisions/TEST_LOG_P5.md`, `docs/decisions/TEST_LOG_P6.md`, `phase5_thera_diagnosis/P*_REPORT.md`. Thứ tự: theo thời gian.

## 1. Quy tắc tập test (P5, 2026-10-28)

Nguồn: `docs/decisions/TEST_LOG_P5.md` (đầu file)

Quy tắc (cập nhật theo quyết định 2026-10-28):
- **night30** (`C1\msrs\rgb_night30`) = **dev**: được dùng để chọn tham số fusion và cho mọi so sánh phát triển có ThermalGen.
- **night152** (`C1\msrs\rgb_night152`, `manifest_night152.json`) = **report**: chỉ chạy cấu hình cuối.
- **night182** chỉ dùng để nối số với CP2.
- **val30_night** (MSRS-train) chỉ dùng để chọn checkpoint palette/LoRA của TherA; không so với ThermalGen.

## 2. Quyết định CP-A: thử VLM 4-bit với 2 prompt (2026-10-28)

Nguồn: `phase5_thera_diagnosis/P1b_REPORT.md` §7, mục D

- **D. 2c** (timebox 3 giờ, làm sau A–C): extractor TherA_VLM 4-bit trong vlm_venv chạy trên val30, với prompt gốc và 1 prompt night-aware. Cache per-image → TherA → diag_eval_v2.

## 3. Dark init là chế độ eval chính thức; điều kiện đưa VLM v1 lên night152 (2026-10-29)

Nguồn: `phase5_thera_diagnosis/P2_REPORT.md`, "Quyết định CP-A lượt 2", mục 1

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

## 4. z̄ cố định cho mọi biến thể, không tune; metric hot_precision (2026-10-29)

Nguồn: `phase5_thera_diagnosis/P2b_REPORT.md`, "Quyết định (2026-10-29, sau lượt 2)", mục 2 và 4

2. **z̄ giữ cố định cho mọi biến thể, không tune.** Tông lệch của 2c + darkinit (mean_int 15.8 so với GT 19.4 trên night152) là **hạn chế đã biết**, ghi vào mọi báo cáo dùng cấu hình này.
4. **Metric mới** (CPU, làm ngay): thêm `hot_precision` và `false_hot_per_img` vào `diag_eval_v2.py`, eval lại night152 trên output đã có. Kết quả ở `P5\P2c_REPORT.md`.

## 5. DECISIONS P6 liên quan (D5, D8, D9, D15, D17, seed suy luận)

Nguồn: `docs/decisions/DECISIONS_P6.md`

| # | Quyết định | Áp dụng trong code (phiên 2) |
|---|---|---|
| D5 | **night152-clean:** bỏ 54 ảnh có ảnh train gần nhất trong ±3 khung (danh sách từ `cpu\neardup`). Mọi bảng night152 từ nay báo cả night152 và night152-clean (n = 98). | `P6\night152_clean\` (`night152_clean.json`, `_keep.txt`, `_drop.txt`, `names\` = 98 ảnh RGB để dùng với `--names-dir`). Tiêu chí: `best_ssim_train` trong `neardup.csv` cách ≤ 3 số khung (54 ảnh: 53 khớp với train_night, 1 với val30_night). |
| D8 | **Metric vật nóng (hot_frac, hot_precision, false_hot, object v2) CHỈ báo ở 256 px** (hằng số blob định nghĩa ở 256). Bảng 480 px chỉ giữ PSNR/SSIM/LPIPS/DISTS/KID/pearson. | `p6_paired.py`: bảng mean và bảng paired @480 bỏ hot_frac/hot_precision/false_hot. val30 (select/monitor) đã ở 256 px (mặc định `diag_eval_v2 --size 256`). |
| D9 | **Mọi run có night152 đều chạy `p6_objects_v2`** và báo riêng **recall + FP rate** cho person và car (không chỉ F1). | Hàng đợi phiên 3 không sinh ảnh night152 nào (I1/E6/E3a/E3b/E2 chỉ val30). Job CPU phiên 3 `p6_objects_paired.py`: Δrecall và ΔFP-rate paired, cluster bootstrap theo ảnh. |
| D15 | **I1**: val30 ns nhưng night152 cho Δ cùng chiều, cùng độ lớn (+0.02 pearson) → val30 thiếu lực cho hiệu ứng ~0.02. Không đổi D10 hồi tố; I1 báo như kết quả riêng. **ĐĂNG KÝ TRƯỚC** cho F hai biến thể inference, báo **CẢ HAI** bất kể kết quả: **F** (palette NIGHT + khởi tạo tối) = chính; **FV** = F + cache VLM night per-image + khởi tạo tối = phụ. | Stage `F_N152` (`n152\F_s0`) và `FV_N152` (`n152\FV_s0`), cùng ckpt E3b@4000. Pack báo cả hai trong "Tóm tắt 1 trang", không chọn giữa chúng. |
| — | **Inference seed cố định 42** cho mọi lần sinh ảnh. Seed train mới của F khác seed trong `runs\E3b\config.json`. | Mọi lệnh `thera_infer_lora.py` dùng `--seed 42` (giữ nguyên). |
| D17 | **Dao động seed** (F 3 seed, val30): pearson sd 0.005 / range 0.010; hot_frac range 0.030; DISTS range 0.005. Hai seed cùng cấu hình vẫn "khác rõ" ở DISTS/SSIM/LPIPS → **CI paired theo ảnh không chứa dao động train**. Kết quả vững vượt dao động seed: **DAY, E3a (pearson), E7 (DISTS, LPIPS)**. E3b > B0@4000 về pearson phần lớn do seed; nhưng chiều Δ của F so với B0@4000 nhất quán 3/3 seed ở pearson, hot_frac, LPIPS (LPIPS tốt hơn rõ cả 3). | Báo cáo cuối: `summary_4000` + cột "vượt dao động seed?" + đoạn giải thích D17. |

## 6. Ghi chú kỹ thuật: dark init với lịch nhiễu zero-terminal-SNR (E7)

Nguồn: `docs/decisions/DECISIONS_P6.md`, "Ghi chú kỹ thuật khi áp dụng (phiên 2)"

- **E7 + "khởi tạo tối" (ablation phụ):** với scheduler của E7 (`rescale_betas_zero_snr`, `trailing`), timestep đầu là 999 và ᾱ = **0 đúng tuyệt đối** [M]. Công thức khởi tạo tối cũ `sqrt(ᾱ_T0)·z̄ + sqrt(1−ᾱ_T0)·ε` vì vậy **trùng hệt khởi tạo chuẩn**, chạy theo nghĩa đen là vô nghĩa. Biến thể đã dùng (`thera_infer_lora.py --e7-dark-init`): x_T = sqrt(ᾱ0)·z̄ + sqrt(1−ᾱ0)·ε với ᾱ0 = ᾱ của **schedule gốc** TherA tại timestep DDIM đầu tiên (t = 991 với DDIM100, ᾱ0 = 0.00513). Đây đúng là x_T của protocol B0, sau đó chạy sampler E7. Kết quả ghi vào `runs\E7\select_aux.csv`, **không** dùng cho luật chọn.
- `p6_post.py select` với tag chứa `darkinit` ghi vào `select_aux.csv`, không vào `select.csv`.

## 7. TEST_LOG: các lần chạm night152 của dark init / VLM

Nguồn: `docs/decisions/TEST_LOG_P5.md`

| # | Thời điểm | Tập | Mục đích | Output đã dùng | Có dùng GT? | Có ảnh hưởng tới lựa chọn nào không |
|---|---|---|---|---|---|---|
| 8 | 2026-10-29 00:10–01:26 | **night152 = report** | CP-A2 1a: TherA NIGHT + darkinit (z̄ train_night cố định từ CP-A, DDIM100, 3.5/1.5, seed 42 per-image) chạy MỚI trên 152 ảnh → `P5\runs\thera_NIGHT_darkinit_night152_s42`. diag_eval_v2 256 px cùng ThermalGen, TherA NIGHT, TherA RAINY; pair darkinit−NIGHT, darkinit−ThermalGen, darkinit−RAINY → `results\night152_darkinit` | MỚI: NIGHT+darkinit. CŨ: ThermalGen, TherA NIGHT (CP2), TherA RAINY (CP-A) | có | **Không**: darkinit được quyết từ val30 trước khi chạy test, không chọn gì dựa trên số test |
| 9 | 2026-10-29 01:26–01:53 | **night152 = report** | CP-A2 1d: fusion F0, F2, F4 (CPU) với `selected_params.json` giữ nguyên, guide = TherA NIGHT + darkinit (#8) → `P5\fusion\night152_darkinit`. diag_eval_v2 480 px (tol 4) và 256 px (tol 2); pair F4−F0, F2−F0, F4−F4(guide NIGHT gốc, CP-A) → `results\fusion_night152_darkinit_{480,256}` | MỚI: F0/F2/F4. CŨ: ThermalGen, F4 của CP-A | có | **Không**: tham số không tune lại, chỉ đổi guide theo quyết định |
| 10 | 2026-10-29 02:26–03:45 | **night152 = report** | CP-A2 1c (chỉ chạy vì luật trên val30 đạt: pearson +0.096 [+0.058,+0.143], `results\val30_darkinit_ab\decision_1c.json`): trích cache VLM4b với prompt night (đúng prompt của 2c, không thêm prompt) cho 152 ảnh → `P5\vlm_cache\night_night152`; TherA + cache + darkinit → `P5\runs\thera_vlm4b_night_darkinit_night152_s42`. diag_eval_v2 256 px cùng ThermalGen, NIGHT+darkinit (#8); pair với cả hai → `results\night152_darkinit_2c` | MỚI: VLM4b night+darkinit. CŨ: ThermalGen, #8 | có | **Không**: quyết định chạy dựa trên luật val30 định trước |
| 12 | 2026-10-29 09:25–09:48 (+ kiểm chứng tới 10:05) | **night152 = report** | P2c: **chỉ eval lại, không sinh ảnh**. `diag_eval_v2.py` mới (thêm `hot_precision`, `false_hot_per_img`), CPU, 256 px, trên output ĐÃ CÓ: ThermalGen, TherA NIGHT (CP2), NIGHT+darkinit (#8), VLM4b night+darkinit (#10), RAINY (#7) → `results\night152_hotprec`. Pair VLM4b night dk − NIGHT dk, VLM4b night dk − ThermalGen, NIGHT dk − ThermalGen. Kiểm chứng: GT làm ảnh sinh (`results\night152_hotprec_sanityGT`); cùng input chạy code cũ (scratch) để diff; 20 ảnh đầu chạy đơn luồng code cũ/mới (scratch); strip overlay 4 ảnh (00024N, 00838N, 01004N, 01114N) → `P5\hotprec` | CŨ: cả 5 output | có | **Không**: chỉ thêm cột metric; không chọn tham số/cấu hình nào |

## 8. Mẫu ghi đăng ký trước (dùng cho prompt mới)

Ghi vào file quyết định của nhóm **trước khi** sinh ảnh night152, theo đúng dạng các mục ở trên:

| # | Quyết định | Áp dụng trong code |
|---|---|---|
| Dxx | **Prompt v2 lên night152 — ĐĂNG KÝ TRƯỚC, báo bất kể kết quả.** Prompt v2 (nguyên văn trong PROMPTS.md) được chọn trên val30_night theo luật … (ghi luật). So: v2 + dk − v1 + dk, v2 + dk − dk; tiêu chí … | config `configs/R?_vlm_v2_darkinit.json` @ commit …; seeds …; eval 256 px tol 2, night152 + night152-clean; TEST_LOG #… |
