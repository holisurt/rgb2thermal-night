# P6 — DECISIONS (người dùng quyết sau phiên 1; ghi lúc bắt đầu phiên 2, 2026-11-12 11:2x)

Các quyết định dưới đây là của người dùng. Claude chỉ ghi lại và áp dụng, không tự quyết R1/R2.

| # | Quyết định | Áp dụng trong code (phiên 2) |
|---|---|---|
| D1 | **B0 = S1 kéo dài 8000 bước: XÁC NHẬN.** Checkpoint chọn của B0 = **step 6000** theo luật (giữ nguyên `runs\B0\best.json`). | Stage `B0_N152` dùng `runs\B0\ckpt\step_6000.pt`, cảnh báo nếu `best.json` khác 6000/lora. |
| D2 | **R1: N = 4000 cho mọi ablation.** Lệch luật hội tụ, lý do: paired CI trên val30 cho thấy 4000/6000/8000 − 2000 đều chứa 0 (pearson, hot_precision, DISTS); điểm giảm ở 4000 là nhiễu; ngân sách GPU. | `run_p6.ps1`: mọi E* có `steps = 4000`, `sel = @(4000)` (select val30 chỉ ở 4000; monitor val12 vẫn mỗi 1000). Select 2000 của E1 đã chạy ở phiên 1 thì giữ lại. |
| D3 | **Bỏ eval EMA cho ablation** (EMA − thường @8000 ≈ 0). Chỉ giữ EMA cho cấu hình cuối F. | `ema = $false` cho mọi E*: không chạy select `_ema`. Trainer vẫn lưu ckpt EMA (rẻ), không eval. |
| D4 | **So sánh ablation: Ei@4000 vs B0@4000** (cùng bước), paired per-image trên val30. Ngoài ra luôn tính paired vs model gốc (hàng `TherA_NIGHT_darkinit` có sẵn trong `select_per_image`). | `pack_p6.py` (phiên 2): bảng paired tự động từ `select_per_image_step4000_lora.csv` của Ei và B0; CI bootstrap theo ảnh. |
| D5 | **night152-clean:** bỏ 54 ảnh có ảnh train gần nhất trong ±3 khung (danh sách từ `cpu\neardup`). Mọi bảng night152 từ nay báo cả night152 và night152-clean (n = 98). | `P6\night152_clean\` (`night152_clean.json`, `_keep.txt`, `_drop.txt`, `names\` = 98 ảnh RGB để dùng với `--names-dir`). Tiêu chí: `best_ssim_train` trong `neardup.csv` cách ≤ 3 số khung (54 ảnh: 53 khớp với train_night, 1 với val30_night). |

## Quyết định sau phiên 2 (ghi lúc bắt đầu phiên 3, 2026-11-13 02:3x)

| # | Quyết định | Áp dụng trong code (phiên 3) |
|---|---|---|
| D6 | **E7 + "khởi tạo tối" (select_aux) bị LOẠI khỏi mọi bảng/kết luận**: định nghĩa không nhất quán với model ZTSNR. | `p6_paired.py` / `pack_p6.py`: bỏ mọi bảng/dòng `select_aux` và `*_darkinit` của E7. File gốc `runs\E7\select_aux.csv` giữ nguyên trên đĩa, không báo cáo. |
| D7 | **R2 tạm thời**: E1 không giữ (pearson/hot_frac ns vs B0@4000). E7 không giữ như thành phần (DISTS xấu hơn), báo cáo như kết quả riêng (sửa lịch nhiễu thay được khởi tạo tối; chưa hội tụ ở 4000). Quyết định cuối sau khi đủ ablation. | Chỉ ghi nhận. "Tóm tắt 1 trang" của report phiên 3 dùng cùng tiêu chí làm **gợi ý** cho thí nghiệm mới (giữ nếu pearson hoặc hot_frac better với CI không chứa 0 và không metric chính nào worse); người dùng quyết. |
| D8 | **Metric vật nóng (hot_frac, hot_precision, false_hot, object v2) CHỈ báo ở 256 px** (hằng số blob định nghĩa ở 256). Bảng 480 px chỉ giữ PSNR/SSIM/LPIPS/DISTS/KID/pearson. | `p6_paired.py`: bảng mean và bảng paired @480 bỏ hot_frac/hot_precision/false_hot. val30 (select/monitor) đã ở 256 px (mặc định `diag_eval_v2 --size 256`). |
| D9 | **Mọi run có night152 đều chạy `p6_objects_v2`** và báo riêng **recall + FP rate** cho person và car (không chỉ F1). | Hàng đợi phiên 3 không sinh ảnh night152 nào (I1/E6/E3a/E3b/E2 chỉ val30). Job CPU phiên 3 `p6_objects_paired.py`: Δrecall và ΔFP-rate paired, cluster bootstrap theo ảnh. |

## Quyết định sau phiên 3 (ghi lúc bắt đầu phiên 4, 2026-11-15 02:1x)

| # | Quyết định | Áp dụng trong code (phiên 4) |
|---|---|---|
| D10 | **E6 và I1: không giữ như thành phần** trên val30 (ns so với B0). I1 vẫn được đo trên test theo vật thể (D12). | Chỉ ghi nhận. E6/I1 vẫn có trong bảng tổng hợp @4000 và bảng paired để tham chiếu. |
| D11 | **E3b đạt luật R2**, nhưng paired E3b@4000 − B0@6000 và − B0@8000 đều ns ở mọi metric chính → **LR 2e-4 ≈ train lâu hơn**. Ghi nhận: **"trần hiệu năng"** của cấu hình hiện tại, và **LR / số bước thay thế nhau**. **Ứng viên cấu hình cuối F = rank 16, LR 2e-4, 4000 bước** (chốt sau phiên 4). | Chỉ ghi nhận. F chưa train ở phiên 4 (hàng đợi: E2, DAY, I1_N152, E7_N152, E4). |
| D12 | **Ưu tiên kiểm tra đánh đổi người/xe**: I1 trên night152 với metric theo vật thể. | Stage mới `I1_N152` và `E7_N152` (`run_p6.ps1` → `N152-Model`): sinh 152 ảnh, eval 256/480 full + clean với B0 s6000 / ThermalGen / NIGHT + dk / VLM night + dk, paired mới − mỗi model; CPU (1 luồng, IDLE) `p6_objects_v2 --with-b0 --model` → `cpu\objects_v2_{I1,E7}` và `p6_objects_paired --pairs` → `cpu\objects_paired_{I1,E7}` (recall + FP rate person/car, cluster bootstrap theo ảnh). Stage đối chứng `DAY` (B0 config, `--train P5\C1\train_day`, 4000 bước, select val30). |

## Quyết định sau phiên 4 (ghi lúc bắt đầu phiên 5a, 2026-11-15 11:4x, TRƯỚC khi chạy)

| # | Quyết định | Áp dụng trong code (phiên 5a) |
|---|---|---|
| D13 | **DAY kém B0 rõ** (pearson −0.147, hot_frac −0.087, DISTS +0.033) → **dữ liệu ĐÊM là yếu tố quyết định**. | Chỉ ghi nhận. |
| D14 | **E2 (DoRA) không giữ. CHỐT F = rank 16, alpha 16, LR 2e-4, cosine warmup 100, 4000 bước, bs1×accum4 (= E3b).** **E3b chính là seed thứ nhất của F** (F_s0 = `runs\E3b`, lora step 4000); không train lại. Không eval EMA cho F (D3). | F_s0 = `runs\E3b\ckpt\step_4000.pt` (config: seed 0, LoRA init theo seed toàn cục mặc định của torch, không đặt). Seed train mới: **F_S1 = `--seed 1 --init-seed 1`**, **F_S2 = `--seed 2 --init-seed 2`** (khác seed 0 của E3b ở cả luồng dữ liệu lẫn khởi tạo LoRA). `runs\F_S1`, `runs\F_S2`: sel = 4000, ema = false. |
| D15 | **I1**: val30 ns nhưng night152 cho Δ cùng chiều, cùng độ lớn (+0.02 pearson) → val30 thiếu lực cho hiệu ứng ~0.02. Không đổi D10 hồi tố; I1 báo như kết quả riêng. **ĐĂNG KÝ TRƯỚC** cho F hai biến thể inference, báo **CẢ HAI** bất kể kết quả: **F** (palette NIGHT + khởi tạo tối) = chính; **FV** = F + cache VLM night per-image + khởi tạo tối = phụ. | Stage `F_N152` (`n152\F_s0`) và `FV_N152` (`n152\FV_s0`), cùng ckpt E3b@4000. Pack báo cả hai trong "Tóm tắt 1 trang", không chọn giữa chúng. |
| D16 | **E7**: kết quả riêng (car recall +0.24 vs B0; tông sáng → PSNR −3.3). Kéo lên 8000 bước ở phiên 5b, chỉ val30. | Không chạy ở phiên 5a. |
| — | **Inference seed cố định 42** cho mọi lần sinh ảnh. Seed train mới của F khác seed trong `runs\E3b\config.json`. | Mọi lệnh `thera_infer_lora.py` dùng `--seed 42` (giữ nguyên). |

## Quyết định sau phiên 5a (ghi lúc bắt đầu phiên 5b, 2026-11-16 00:2x, TRƯỚC khi chạy)

| # | Quyết định | Áp dụng trong code (phiên 5b) |
|---|---|---|
| D17 | **Dao động seed** (F 3 seed, val30): pearson sd 0.005 / range 0.010; hot_frac range 0.030; DISTS range 0.005. Hai seed cùng cấu hình vẫn "khác rõ" ở DISTS/SSIM/LPIPS → **CI paired theo ảnh không chứa dao động train**. Kết quả vững vượt dao động seed: **DAY, E3a (pearson), E7 (DISTS, LPIPS)**. E3b > B0@4000 về pearson phần lớn do seed; nhưng chiều Δ của F so với B0@4000 nhất quán 3/3 seed ở pearson, hot_frac, LPIPS (LPIPS tốt hơn rõ cả 3). | Báo cáo cuối: `summary_4000` + cột "vượt dao động seed?" + đoạn giải thích D17. |
| D18 | **Test: F_s0 ≈ B0_s6000** (ns mọi metric chính, PSNR +0.71) → LR/số bước thay thế nhau, xác nhận trên test. **FV − F tái lập I1 − B0** (pearson +0.019, DISTS −0.008, person recall +0.07). FV ≈ I1. | Chỉ ghi nhận. |
| D19 | **Bỏ E7X**: E7 báo ở bước 4000, ghi "chưa hội tụ hoàn toàn" vào hạn chế. Thay bằng **FV cho F_s1, F_s2 trên night152 — ĐĂNG KÝ TRƯỚC tại đây, báo bất kể kết quả**. F vẫn là biến thể chính (D15). | Stage `FS_N152` (F_s1, F_s2) và `FVS_N152` (FV_s1, FV_s2), `-MustFit`: không bắt đầu sinh một bộ nếu không xong trước 07:55; bộ dở không bao giờ được eval (FV báo với số seed đã xong). Stage `FINAL` (`p6_final.py`) bắt đầu muộn nhất 08:00 (`-FinalAt`). |

## Ghi chú kỹ thuật khi áp dụng (phiên 2)
- **E7 + "khởi tạo tối" (ablation phụ):** với scheduler của E7 (`rescale_betas_zero_snr`, `trailing`), timestep đầu là 999 và ᾱ = **0 đúng tuyệt đối** [M]. Công thức khởi tạo tối cũ `sqrt(ᾱ_T0)·z̄ + sqrt(1−ᾱ_T0)·ε` vì vậy **trùng hệt khởi tạo chuẩn**, chạy theo nghĩa đen là vô nghĩa. Biến thể đã dùng (`thera_infer_lora.py --e7-dark-init`): x_T = sqrt(ᾱ0)·z̄ + sqrt(1−ᾱ0)·ε với ᾱ0 = ᾱ của **schedule gốc** TherA tại timestep DDIM đầu tiên (t = 991 với DDIM100, ᾱ0 = 0.00513). Đây đúng là x_T của protocol B0, sau đó chạy sampler E7. Kết quả ghi vào `runs\E7\select_aux.csv`, **không** dùng cho luật chọn.
- `p6_post.py select` với tag chứa `darkinit` ghi vào `select_aux.csv`, không vào `select.csv`.

## D20: Fusion theo vùng ThermalGen + TherA (không fine-tune), ĐĂNG KÝ TRƯỚC (ghi 2026-12-11 02:3x, TRƯỚC khi sinh ảnh ghép)

`P4\P5\DECISIONS.md` không tồn tại → ghi ở file quyết định đang dùng (P6). TEST_LOG #28.

- **Lý do:** F1–F4 (P5) chỉ mượn cấu trúc/cạnh của TherA, cải thiện ≤ 0,02. Theo vật thể, TG và TherA bổ sung nhau ở vật nóng (người: TG 0,505, VLM night + dk 0,580; trần hợp ≈ 0,72). Thí nghiệm này thử họ **mượn nội dung (vật nóng)** cùng một mốc đơn giản.
- **Dữ liệu:** chỉ ảnh đã sinh sẵn. TG = `P4\runs\thermalgen_L2e20_msrsN_s42` (256 px); A = `P5\runs\thera_NIGHT_darkinit_night152_s42`; B = `P5\runs\thera_vlm4b_night_darkinit_night152_s42` (480 px). Mọi thứ ở 256 px; mọi ảnh nạp bằng `struct_eval.load_gray` (PIL BICUBIC → uint8), đúng hàm `diag_eval_v2.py` dùng. Tập chính night152 (152); phụ night152-clean (98, `night152_clean.json`), chỉ lọc.
- **Bước 0:** diag_eval_v2 (256, tol 2, CPU) cho TG/A/B; pearson, hot_frac, hot_precision, false_hot_per_img, DISTS phải khớp `P5\results\night152_hotprec\summary.json` ±1e-6, không thì dừng.
- **R1 (S ∈ {A, B}):** (1) S′ = (S − mean S)/std S · std TG + mean TG, theo ảnh; (2) mặt nạ = hợp các blob `diag_eval_v2.hot_blobs(S)` (≥ max(p98,5; μ+3σ), ≥ 15 px; gọi hàm của evaluator); (3) nới 3 px (dilate, kernel elip 7×7), làm mềm Gaussian σ = 2 → m ∈ [0,1]; (4) R1 = m·S′ + (1−m)·TG, clip 0–255, làm tròn uint8, PNG 256 px. Không dùng GT/nhãn.
- **R2 (mốc):** R2 = 0,5·TG + 0,5·S′ (cùng clip/làm tròn).
- **4 cấu hình:** R1-A, R1-B, R2-A, R2-B; mốc TG, A, B. Không thêm biến thể nào.
- **Đánh giá:** diag_eval_v2 256 px tol 2 (CPU, `--no-kid`); `p6_objects_v2.py` (recall người/xe, cột clean); paired bootstrap 2000, CI 95% (theo ảnh: `struct_eval.boot_ci`, seed 0; theo vật thể: cluster bootstrap theo ảnh, `p6_objects_paired.py`): mỗi cấu hình − TG, − nguồn S, R1 − R2 cùng nguồn. Tỉ lệ trần (recall người) = (rec_R1 − rec_TG)/(rec_hợp − rec_TG), rec_hợp = GT-hot được TG **hoặc** S bắt.
- **Tiêu chí "có ích" (so với TG, trên night152), phải đạt cả 4:** (1) Δ recall người ≥ +0,05 và CI không chứa 0; (2) cận dưới CI Δ pearson ≥ −0,01; (3) Δ DISTS ≤ +0,01 (so trên ước lượng điểm); (4) Δ false_hot_per_img ≤ +1,5. Báo thêm night152-clean; nếu đổi chiều thì ghi rõ.

## D21 — Biến thiên theo seed (12/12/2026)

- Mục đích: đo độ biến thiên của TG, TherA-B v1 và R2-B (cấu hình D20, không đổi gì) theo seed, để báo dạng mean ± std theo yêu cầu.
- Seed: TG 42–51 trên night152 (nếu TG ngẫu nhiên theo seed); TherA-B 42 và 43, 44, … trên clean98, chạy theo thứ tự seed cho tới khi hết giờ.
- Không chọn tham số nào. Không thêm biến thể. Báo mọi seed đã chạy xong, không bỏ seed nào.
- Thống kê: mean ± std (ddof = 1) theo seed; Δ(R2-B − TG) theo cặp seed.

## D22 — Quy tắc chuẩn bị dữ liệu FMB/M3FD (12/12/2026)

- Night: Y_med (BT.601, ảnh 256 px) < τ*. τ* chọn bằng accuracy trên nhãn D/N của MSRS-train (chỉ dùng RGB), quét 10–120, hòa thì lấy τ nhỏ hơn. Không chỉnh tay.
- Căn chỉnh: chỉ báo cáo; quyết định loại ảnh (nếu có) đăng ký ở D23 trước khi chạy mô hình.
- Nhãn: ánh xạ person / vehicle / two_wheeler / lamp như prompt CP0+ §5 D4. Recall dùng EVAL-v1, M3FD dùng adapter bbox. Thêm metric `false_hot_on_lamp`.
- M3FD: cluster bootstrap theo cụm cảnh; đánh dấu ảnh thuộc test của ThermalGen nếu có danh sách.
- Chưa chạy mô hình nào trên FMB/M3FD trong phiên này.
