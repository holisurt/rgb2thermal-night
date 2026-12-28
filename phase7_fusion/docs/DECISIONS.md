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

## D23 — Dữ liệu đa domain và đường ảnh vào mô hình (13/12/2026)

- **Thay D22** (luật đêm Y_med < 46) bằng nhãn đêm hiệu chỉnh từ nhãn bằng mắt (logistic numpy, 8 đặc trưng chuẩn hóa, L2 = 1e-2, đêm khi p ≥ 0,8; mẫu 288 train + 96 holdout chia đều theo 10 decile Y_med, seed 0; sheet chỉ RGB, không ảnh nhiệt, không output mô hình).
  - Holdout FMB: precision N = 0,935 (43/46), recall N = 0,86 (43/50) → **trượt** (cần ≥ 0,97 và ≥ 0,85; 3 FP đều là ảnh nhãn T).
  - Holdout M3FD: precision N = 0,667 (2/3), recall N = 0,25 (2/8) → **trượt**.
  - Phương án dùng: **dự phòng theo cụm** cho cả hai bộ (cụm là đêm nếu có ≥ 1 ảnh nhãn mắt N và không có ảnh D hay T nào).
  - Số ảnh đêm: **FMB 540** (83 cụm; D22: 38), **M3FD 331** (34 cụm; D22: 255).
  - Cụm cảnh (D-b) tính trên toàn bộ ảnh: FMB 508 cụm / 1.500 ảnh, M3FD 1.340 cụm / 4.200 ảnh (thumbnail **ảnh nhiệt** 64 px, file liền số, NCC ≥ 0,90).
- **Trùng cảnh FMB↔M3FD** (SIFT + ratio 0,75 + RANSAC; lọc sơ bộ top 10 theo cosine vector nhiệt 32×24, M3FD crop 1,0/0,9/0,8):
  - Ngưỡng đăng ký (match khi inlier ≥ 40 và tỉ lệ ≥ 0,3; DUP khi NCC sau warp ≥ 0,85): DUP 25, SCENE 1, NONE 514 (trên 540 ảnh FMB-đêm).
  - Đối chứng dương FMB00037↔M3FD00329: **trượt ở mức cặp** (10 inlier, tỉ lệ 0,526, NCC 0,938 → NONE). Ảnh FMB00037 vẫn ra DUP với M3FD00334, khung cùng cụm cảnh CP0 với 00329 (74 inlier, tỉ lệ 1,000, NCC 1,000).
  - Theo luật đã đăng ký, nới tham số một lần (inlier ≥ 25): **DUP 27, SCENE 3, NONE 510**. Cặp 00037↔00329 vẫn NONE (10 inlier).
  - **Dùng kết quả nới (≥ 25)** vì bảo thủ hơn cho kết luận zero-shot. Kiểm bằng mắt: 24 cặp điểm cao nhất là cùng khung; 1 SCENE gần ngưỡng (FMB train/00974↔M3FD 01258) có vẻ dương tính giả, làm loại thừa 1 cụm.
  - FMB-ZS = **494 ảnh** (66 cụm) trước lấy mẫu; FMB-ALL = 540 ảnh có cờ trùng.
- **Tập đánh giá** (tối đa 3 ảnh/cụm, ≤ 240 ảnh, seed 0):
  - M3FD-N **81** (34 cụm) (eval_set.csv sha256 `540fd6f084a74a9a2f671f5b33ba3109657b44b0d82ed5a44070d8812bcbe520`);
  - FMB **175** (trong đó ZS **146**, 66 cụm; cờ trùng 29) (sha256 `e9015fcc0cd5c6834535a500f75368a83d0f7334861f8cf3e6066a87aceddb63`);
  - KAIST-N: **không dùng**. V19 xác nhận set09–11 ngoài kaist_train (mirror richidubey @32b66ff chỉ có set00–05). Mirror pin koifisharriet/KAIST-Multispectral-Pedestrian-Benchmark @e0b3fec chỉ có ảnh `kaist_test` (1 Hz), không có annotation → không tải.
  - Tên domain trong thư mục run: `m3fdN`, `fmb`.
- **Phân loại rò rỉ:**
  - MSRS: in-distribution cho cả hai mô hình;
  - M3FD: rò rỉ khả dĩ cho cả hai mô hình (nghiêng về TG thì kết luận vượt TG là thận trọng);
  - FMB-ZS: zero-shot nếu không trùng cảnh (146 ảnh ≥ 60 → được kết luận zero-shot);
  - KAIST set09–11: không dùng ở CP1 (V19: set09–11 ngoài kaist_train của TG; TherA: R2T2 train có `KAIST_MDPD.zip`, set chưa rõ).
- **Đường ảnh vào mô hình:**
  - crop vuông giữa ở độ phân giải gốc (FMB `[100,0,700,600]`, M3FD `[128,0,896,768]`); TherA 480 (BICUBIC), TG đọc crop gốc rồi tự resize 256; eval 256 (load_gray cho ảnh, NEAREST cho mask, bbox tỉ lệ hóa theo box);
  - style TG: M3FD = 7, FMB = 10 (KAIST = 14 không dùng); CFG 2, NFE 20;
  - TherA-B v1: prompt v1 (cache VLM trích mới, môi trường G:\fresh_test), z̄ của MSRS, DDIM 100, CFG 3.5/1.5;
  - seed mỗi ảnh = seed + crc32(tên) (TherA); TG: seed + chỉ số trong danh sách file đã sắp xếp (như tg_seed_run).
- **Metric blob** trên domain có ảnh nhiệt sáng: chỉ tính trên ảnh mà GT có ≥ 1 blob hợp lệ theo EVAL-v1, báo n (M3FD-N 50/81, FMB 128/175). Biến thể ngưỡng p98,5 (khi μ + 3σ ≥ 255) chỉ để khám phá.
- MDE Δ recall người (80 %, theo cụm, var_d tham chiếu MSRS clean98): M3FD-N 0,118 (ρ = 0,082) / 0,151 (ρ = 0,2); FMB 0,099 / 0,119.

## D24 — Đặc tả luật fusion E0–E7 (13/12/2026)

- **Ký hiệu chung:** TG, B ở 256 px, float64; B′ = tone_match(B, TG) (D20). z cục bộ: z_X = (X − G_σ * X) / (√(G_σ * X² − (G_σ * X)²) + 1), σ = 8 px. hot_blobs theo EVAL-v1; riêng trong luật (không phải trong đánh giá): nếu μ + 3σ ≥ 255 thì dùng ngưỡng p98,5. L (vùng đèn) = dilate 5 px của {max kênh RGB ≥ 245}, RGB ở 256 px cùng crop. softmask(K) = dilate elip 7×7, rồi Gaussian σ = 2, rồi clip [0, 1].
- **E1:** F = (1 − α)·TG + α·B′. α = 0,5 là R2. Đường α ∈ {0; 0,1; …; 1} chỉ để mô tả. α*_LODO: chọn trên các domain khác, α* = argmax trung bình Δrecall người so với TG, với điều kiện cận dưới CI của Δpearson ≥ −0,01 và ΔDISTS ≤ 0,01; rồi áp lên domain còn lại.
- **E2:** mỗi blob b ∈ hot_blobs(B): (a) đồng thuận: giữ b nếu median z_TG trên b > 0, trọng số s_b = sigmoid(median z_TG / 0,25); (b) lọc đèn: bỏ b nếu ≥ 20 % pixel của b nằm trong L; (c) = (a) + (b). m = softmask(hợp các blob được giữ), nhân trọng số s_b với (a) và (c). F = m·B′ + (1 − m)·G, G ∈ {TG, R2}. **Headline đăng ký trước: E2c-R2.**
- **E3:** S_X = max(0, z_X); w = S_B^p / (S_B^p + S_TG^p + 1e-6), p = 1; biến thể p = ∞ là w = 1[S_B > S_TG]. Làm mịn w bằng Gaussian σ = 2; đặt w = 0 trên L. F = w·B′ + (1 − w)·TG.
- **E4:** dùng m của E2c. Pha trộn Laplacian pyramid 4 tầng của B′ và G ∈ {TG, R2}, trọng số theo Gaussian pyramid của m (Burt & Adelson 1983).
- **E5:** K = 4 seed (42–45). μ_TG, σ²_TG, μ_B′, σ²_B′ theo pixel qua các seed (B′_k tone-match với TG_k). w = σ²_TG / (σ²_TG + σ²_B′ + 1e-6), làm mịn Gaussian σ = 2. F = w·μ_B′ + (1 − w)·μ_TG. Đối chứng: R2-K = 0,5·μ_TG + 0,5·μ_B′.
- **E6:** SDEdit với base ∈ {TG, R2-B} và t* ∈ {200, 400, 600}. z_{t*} = √ᾱ·E(base) + √(1 − ᾱ)·ε; TherA-B khử nhiễu tiếp từ t* (không dark init). Output thô được xem như một nguồn.
- **E7:** X-ens-k = trung bình k seed đầu tiên (42, …), k ∈ {1, 2, 4, 10}. R2-k = 0,5·TG-ens-k + 0,5·B′-ens-k. So sánh chính, cùng số mẫu = 2: R2-1 đối với TG-ens-2 và B′-ens-2.
- **E0** (MSRS): tương quan theo pixel của |TG − GT| và |B′ − GT| trong 3 vùng (vật nóng = blob GT ∪ vật có nhãn nóng; đèn L; nền); trần hợp hai nguồn; tỉ lệ vật chỉ một nguồn bắt được.
- Không chọn tham số nào trên domain test, trừ α*_LODO như trên.
- Ghi chú hiện thực (không đổi đặc tả): z_B trong E3 tính trên B′; mặt nạ có trọng số của E2 = dilate xám (max) của bản đồ trọng số; σ² trong E5 dùng ddof = 1 (tỉ số không phụ thuộc ddof). Code: `P4\P7\tools\fusion_rules.py`; unit test: `P4\P7\tests_rules.md` (9/9 đạt; E1 α = 0,5 giống từng bit R2-B của D20 trên 98/98 ảnh).

## D25 — Kế hoạch phân tích (13/12/2026)

- **Vai trò domain:** MSRS-clean98 là domain phát triển và phân tích sâu (10 seed). M3FD-N, FMB (ZS và ALL) là domain xác nhận (KAIST-N không dùng ở CP1, xem D23). Mọi luật ở D24 đều được báo cáo; không bỏ luật nào.
- **Metric:** chính: recall người, recall xe, pearson, DISTS, false_hot (trên ảnh hợp lệ); phụ: PSNR, SSIM, LPIPS, hot_frac, hot_precision, mEF1, kept/leak/hall/lost, false_hot_on_lamp.
- **So với TG:** tiêu chí D20 (1–4).
- **So với R2 (tiêu chí 5).** Một luật "hơn R2" khi đạt (i) và không vi phạm (ii): (i) Δrecall người ≥ +0,02 với CI > 0, hoặc Δfalse_hot ≤ −0,3 với CI < 0; (ii) không gây hại rõ: cận dưới CI Δpearson ≥ −0,01, ΔDISTS ≤ +0,005, cận dưới CI Δrecall người ≥ −0,03.
- **Bội số so sánh:** Holm giữa các luật trong cùng domain, cho phép so với R2 trên recall người và false_hot.
- **Seed:** mean ± sd (ddof = 1) theo seed; CI bootstrap 2000 lần trên metric theo ảnh đã trung bình qua các seed có sẵn; đơn vị bootstrap: ảnh (MSRS, FMB), cụm cảnh (M3FD), đoạn sequence (KAIST); vật thể thì cluster theo ảnh.
- **Phân tầng đăng ký trước:** kích thước vật (tertile theo diện tích ở 256 px), lớp vật, TG bắt được / bỏ sót, khoảng cách tới L (< 10 px hay ≥ 10 px), tertile độ sáng ảnh RGB.
- **Báo cáo:** mọi kết quả (kể cả kết quả bất lợi) đều được báo; khám phá ngoài kế hoạch phải ghi nhãn "exploratory".

## D26 — TG style TARDAL (7) cho FMB, phân tích độ nhạy (13/12/2026)

- **Lý do (có trước khi xem kết quả style 7):** D-c (D23) tìm thấy 27 khung FMB trùng hoàn toàn với M3FD, tức cùng hệ camera. Style 10 (MSRS) theo D23 không có căn cứ domain.
- **Cách làm:** TG style 7, CFG 2, NFE 20, seed 42–51 trên tập đánh giá FMB của D23 (175 ảnh, ZS 146). Toàn bộ luật D24 chạy lại với TG7 làm nguồn TG (B′ = tone_match(B, TG7)).
- **Báo cáo:** cả hai pipeline (TG10 theo D23 là mốc chính đã đăng ký; TG7 là phân tích độ nhạy). Không thay mốc chính.

## D27 — Phân tích cơ chế và biến thể khám phá (13/12/2026)

- **(a) Cơ chế.** Phân rã blob nóng (giả và thật) thành TG-only, B-only, both. Đo tỉ lệ còn sống trong R2, E1 α 0,3/0,7, E2c-R2. Đo biên độ z của các vật TG bỏ sót. Đo tỉ lệ false hot nằm trên đèn. Đây là phân tích khám phá, trên MSRS 10 seed.
- **(b) R2-sym:** tone-match cả hai nguồn về tham chiếu (μ_ref, σ_ref) = trung bình của (μ, σ) hai nguồn, theo từng ảnh, rồi lấy trung bình 0,5:0,5.
- **(c) E1 với α = 0,4 cố định**, chọn trên MSRS (domain phát triển).
- (b) và (c) được báo cáo như khám phá trên MSRS, FMB và M3FD-N (các domain đã chạm). Chỉ KAIST (nếu có, D28) là kiểm định xác nhận cho (b) và (c).

## D28 — KAIST-N, domain xác nhận chưa chạm (13–14/12/2026)

- **Dữ liệu:**
  - annotation test từ `sejong-rcv/MLPD-Multi-Label-Pedestrian-Detection@8e583929a97b9f959634efa69174435ad0252a57`, file `evaluation_script/KAIST_annotation.json` (sha256 07f525a4…d9a525d; 2.252 ảnh, 4.254 hộp, `info_improved`: **improved annotation, Liu et al., BMVC 2016** cho test-all-20 set06–11) và danh sách `src/imageSets/test-all-20.txt` (sha256 3964851…eecbe3b6f; 2.252 dòng). Chỉ hai file này được tải (1,64 MB).
  - frame từ mirror koifisharriet/KAIST-Multispectral-Pedestrian-Benchmark @e0b3fec736a317101174e1e84d076095eae7be14 (`kaist_test`, 1 Hz): 797/797 frame đêm khớp tên; chỉ tải 240 cặp đã chọn (480 file, 104 MB).
  - đêm = set09–11 (797 frame); **mọi frame đêm đều được nhận** (quy tắc ghi CHANGELOG trước khi lọc);
  - cụm 10 s = (set, video, frame // 200) ở 20 fps (82 cụm), tối đa 3 ảnh/cụm, ≤ 240 ảnh, seed 0 → **240 ảnh, 82 cụm**, eval_set.csv sha256 c804317174961703e0d7074a8422afb769b10729e2f85d968d8fa355d3c6582e.
  - crop [64,0,576,512]; person = hộp `ignore == 0` (277 người, 202 người nóng z_GT > 0,25, 121 ảnh có người); hộp `ignore == 1` (người khó / people / person? theo bộ improved, 100 hộp) bị loại; cyclist → two_wheeler (không có trong file); KAIST không có nhãn xe và đèn → không có recall xe.
  - MDE Δrecall người (80%, α 0,05): 0,105 (ρ 0,082) / 0,127 (ρ 0,2).
- **Pipeline:**
  - TG style KAIST (14), CFG 2, NFE 20, seed 42–51;
  - TherA-B v1 (prompt v1, z̄ của MSRS, DDIM 100, CFG 3.5/1.5), seed 42–45;
  - tone-match và mọi luật theo D24; R2-sym và α 0,4 theo D27; E8 theo D29 với κ* chốt trên MSRS.
- **Giả thuyết đăng ký trước:**
  - **H1:** R2 đạt tiêu chí 1–4 so với TG.
  - **H2:** không luật vùng/trọng số nào (E2a/b/c, E3, E4, cả nền TG lẫn R2) đạt tiêu chí 5 so với R2; và E2c-R2 có Δfalse_hot so với R2 > 0.
  - **H3:** trong R2, tỉ lệ còn sống của blob giả "both" lớn hơn của blob giả đơn nguồn ít nhất 0,2 (CI loại 0).
  - **H4:** gọi g = pearson(B) − pearson(TG) trên KAIST. Nếu |g| ≤ 0,10 thì pearson(R2) > max(pearson(TG), pearson(B)) với CI loại 0. Nếu |g| > 0,10 thì pearson(R2) < pearson của nguồn tốt hơn.
  - **H5:** với cùng số mẫu, recall người của R2-1 lớn hơn TG-ens-2 (CI > 0).
  - **H6 (E8):** E8 với κ* đạt tiêu chí 5 so với R2. Hướng không xác định trước.
- **Thống kê:** theo D25, bootstrap 2000 seed 0 theo cụm 10 s; quy tắc ĐẠT / KHÔNG ĐẠT / KHÔNG KẾT LUẬN cho từng H ghi ở TEST_LOG #35 (trước khi đánh giá).

## D29 — Luật E8 "phục hồi có cổng" (13–14/12/2026)

- **Định nghĩa:** như prompt CP3, mục C1 (code `P4\P7\tools\e8_cp3.py`): blob theo `fusion_rules.hot_blobs_rule`; đơn nguồn = dilate 3 px (ellipse 7×7) không chạm blob nào của nguồn kia; cổng = median z_S (`fusion_rules.zloc`) ≥ κ; m_S = softmask; chỗ hai mặt nạ cùng > 0 → giữ R2; F = m_B·B′ + m_TG·TG + (1 − m_B − m_TG)·R2. Unit test κ = ∞ → R2 giống từng bit: PASS.
- **Dò κ:** chỉ trên MSRS seed 42–46, lưới {0,5; 0,75; 1,0; 1,25; 1,5; 2,0; 3,0}. Mục tiêu: max Δrecall người so với R2, với ràng buộc Δfalse_hot ≤ 0 và Δpearson ≥ −0,005. Báo thêm trên seed 47–51.
- **Áp dụng:** κ* = **∞** (chốt 13/12 23:35, ghi CHANGELOG và RUN_STATUS trước khi áp lên domain khác): **không κ nào trong lưới thỏa ràng buộc** — mọi κ làm tăng false_hot so với R2 (κ = 3: +0,114 [+0,073; +0,157]; κ ≤ 2: +0,95 đến +2,06), Δrecall người trong [−0,001; +0,002]. Vì vậy E8(κ*) ≡ R2 và H6 KHÔNG ĐẠT theo cấu trúc (tiêu chí 5 đòi khác R2). **Khám phá thêm (không phải H6):** E8 với κ = 3,0 (κ vi phạm ít nhất) được chạy trên FMB (khám phá) và KAIST (khám phá), nhãn "E8_k3 (khám phá)".

## D30 — V1: pipeline TG trên KAIST-N (CP4a, ghi 14/12/2026 20:30)

- **Câu hỏi:** TG style 14 yếu trên KAIST-N (pearson ≈ 0,24) do TG tổng quát hóa kém thật, hay do pipeline của mình (tiền xử lý, crop, style)?
- **Biến thể và job (prompt CP4a Pha 2.3):** V1-T0 train-night, style 14, tiền xử lý hiện tại (crop); V1-T1 train-night theo ThermalGen (P_k); V1-Pk KAIST-N 240 ảnh, style 14, mỗi biến thể P_k; V1-S10 KAIST-N style 10 (MSRS), tiền xử lý hiện tại; V1-S7 KAIST-N style 7 (TARDAL/M3FD), tiền xử lý hiện tại. Seed 42. Mọi đầu ra đưa về đúng vùng crop [64,0,576,512] và độ phân giải đánh giá 256 px của KAIST-N trước khi đo. Đánh giá chỉ TG theo EVAL-v1 (pearson, DISTS, PSNR, false_hot; thêm recall người cho KAIST-N).
- **Mốc:** TG14 hiện tại seed 42, pearson trung bình trên KAIST-N (p₀), tính lại đúng số của seed 42 từ `eval_cp3\kaistN`.
- **Biến thể P_k chốt từ đọc code (2.1, `P4\P8\v1_tg_preproc.md`), trước mọi lần sinh ảnh:**
  - **P1 = "khung đầy đủ, ép vuông như ThermalGen test/val".** RGB 640×512 nguyên khung (không crop) đưa thẳng vào transform của TG: Resize((256,256)) bilinear antialias, không giữ tỉ lệ (`GenericDataloader.py:62-72`, `eval_cfg_experiments.py:57-63`). Đầu ra 256×256 phủ cả khung; lấy cột tương ứng vùng đánh giá x ∈ [64,576] → [25,6; 230,4] px, resize về 256×256 bicubic (như GT). Mọi thứ khác giữ nguyên: thứ tự kênh RGB, [0,1] → (x−0,5)/0,5, style 14, euler 20, CFG 2, seed ảnh = seed + chỉ số ảnh.
  - Các mục còn lại (chuẩn hóa RGB/LWIR, thứ tự kênh, 8-bit, không đảo cực, nội suy) **không khác**; không tạo biến thể cho chúng.
- **Sự thật từ 2.1 ảnh hưởng tới 2.2 (ghi trước khi tải):** mirror richidubey @32b66ff chỉ có ảnh trong `kaist_train/set00` (cấu trúc setXX/VXXX) và `kaist_train/set05` (cấu trúc phẳng `set05/lwir`, `set05/visible`); set01–04 không có ảnh. `format_datasets_KAIST.py:21-37` chỉ nhận cặp trong `setXX/VXXX/{visible,lwir}`, nên bỏ qua set05. Nếu TG dùng đúng mirror này thì style 14 chỉ học từ set00 (ban ngày) và **không có frame đêm nào TG đã thấy**.
  - Phương án cho 2.2: tải từ **set05** (đêm, split train của KAIST, cùng cảm biến; nguồn đã duyệt). Giữ luật cách nhau ≥ 200 chỉ số frame; set05 là một video ~2.920 frame nên tối đa ~15 frame, không đủ 30.
  - T0/T1 gắn nhãn "KAIST train-split đêm, TG không thấy theo code". Quy tắc #38 giữ nguyên câu chữ; kết quả đọc kèm nhãn này.
- **Trạng thái GPU lúc đăng ký:** Smart App Control chặn trình thông dịch TG từ 20:27 ngày 14/12. Job 2.3 chỉ chạy khi người dùng mở lại. Không chạy được → V1 = "KHÔNG KẾT LUẬN (chưa chạy)", báo người dùng.
- **Thống kê:** bootstrap 2000 seed 0; theo 82 cụm 10 s (KAIST-N) hoặc theo ảnh (train-night). Δpearson của biến thể so với p₀ ghép cặp theo ảnh, cùng seed 42. Quy tắc kết luận ở TEST_LOG #38.
- **Sau nhánh B/C:** tính lại H1–H5 theo đúng TEST_LOG #35, nhãn "v3 — pipeline sửa" hoặc "v3 — độ nhạy style"; kết quả H1–H6 bản v2 giữ nguyên.

## D31 — V3: độ đồng thuận không cần GT (CP4a, ghi 14/12/2026 20:30)

- **Dữ liệu (chỉ ảnh đã có ở v2):** MSRS clean98 s42–51 (98 ảnh); FMB-ALL · TG10 s42–48 (175); FMB-ALL · TG7 s42–48 (175); M3FD-N s42–43 (81); KAIST-N s42–45 (240). Ghép cặp TG seed k với B seed k như R2 ở v2. Ảnh mới của Pha 2 (nếu có) chỉ tính thêm, nhãn phụ lục.
- **Đặc trưng không dùng GT** (ảnh 256 px vùng đánh giá, `load_gray(·, 256)`; B′ = to_u8(tone_match(B, TG)) như D24 và ảnh 'Bp' đã đánh giá):
  - **a1 (chính):** pearson(TG, B′) toàn ảnh.
  - **a2:** Dice giữa hợp các blob nóng của TG và hợp các blob nóng của B′; blob theo `diag_eval_v2.hot_blobs` (luật EVAL-v1). Cả hai rỗng → NaN, bỏ khỏi a2.
  - **a3:** diện tích các đơn vị đơn nguồn (TG-only + B-only) chia tổng diện tích mọi đơn vị. Đơn vị theo `cp2_mech.units` (dilate 3 px, ellipse 7×7, gộp thành phần liên thông), áp lên **mọi** blob, không tách thật/giả vì không dùng GT. Không có blob → NaN.
  - Mỗi đặc trưng tính theo từng seed rồi lấy trung bình theo seed cho từng ảnh.
- **Kết cục (có GT, từ `per_image.csv` đã có):** Δ_img = pearson(R2) − max(pearson(TG), pearson(B)); tính theo từng seed rồi lấy trung bình theo seed.
- **Luật cổng G_τ:** ảnh có a1 ≥ τ dùng R2, ngược lại dùng B. Hàng của G_τ (theo seed, theo ảnh, theo vật) lấy từ hàng R2 hoặc B của chính ảnh đó. Chỉ số cấp domain tính bằng đúng code v2 (`cp1_stats.Data` / `pair_delta`):
  - trung bình theo seed;
  - recall theo `per_object` (vật có gt_hot);
  - false_hot trên ảnh có blob GT nóng (mọi domain trừ MSRS, như v2);
  - bootstrap 2000 seed 0 theo ảnh, hoặc theo cụm ở KAIST-N (82 cụm 10 s) và M3FD-N (34 cụm cảnh).
- **Chọn τ\*** (chỉ trên tập phát triển = MSRS ∪ FMB-ALL·TG10, gộp ảnh):
  - lưới τ = phân vị {0; 0,1; …; 0,9} của a1 trên tập phát triển, thêm τ = −∞ (luôn R2) và τ = +∞ (luôn B);
  - τ\* = giá trị làm pearson trung bình theo ảnh (mỗi ảnh một trọng số, trung bình theo seed) của G_τ lớn nhất; bằng nhau → chọn τ nhỏ hơn (gần R2 của v2);
  - τ\* ghi vào CHANGELOG và RUN_STATUS **trước** khi tính G_τ\* trên KAIST-N và M3FD-N;
  - τ\* giữ cố định để kiểm lại trên V2 (LLVIP) trước thứ 6.
- **Vai trò từng domain:** KAIST-N là kiểm chính (đã có số v2 nhưng chưa dùng cho V3). M3FD-N là đối chứng rò rỉ, chỉ báo. FMB-ALL·TG7 chỉ báo, vì dùng chung ảnh B với tập phát triển.
- **Spearman và CI:** bootstrap đơn vị (ảnh hoặc cụm), Spearman trên mọi ảnh của mẫu lại, CI phân vị 95 %. p hai phía = 2·min(P(≤0), P(≥0)). a2, a3 chỉ báo, Holm riêng (2 phép thử, KAIST-N). Quy tắc kết luận ở TEST_LOG #39.
- **Code:** `P4\P8\tools\v3_cp4a.py` (mới).

## D30b — bổ sung V1, ghi trước khi sinh ảnh (CP4b, ghi 14/12/2026 21:02)

- **Trong phân phối:** thay V1-T0 bằng **V1-T0d** (KAIST set00 ban ngày, 10 cặp, style 14, crop như KAIST-N). set00 là phần dữ liệu train mà code ThermalGen ghép được từ mirror. Mục đích: kiểm pipeline của mình đúng hay không trên ảnh trong phân phối của style 14.
- **V1-T0 và V1-T1** (set05 đêm, 11 cặp) trở thành phép đo "KAIST đêm ngoài tập test", chỉ báo.
- Các nhánh B và C, biến thể P1, style 10 và 7, mốc p₀ giữ nguyên như D30. (p₀ = 0,239, `P4\P8\v1\p0.json`.)
- Ghi chú thực hiện (CP4b prompt Pha 3): với P1, đầu ra 256×256 được phóng về 640×512, cắt [64:576, 0:512], rồi resize như GT (256×256 bicubic). Tái lập TG đầu phiên CP4b: PASS 100 dB (TGBASE sha256 ac1e17eb…67f7db + tg_shim.py, như CP3).

## D32 — Hoàn tất 10 seed (CP5, ghi 15/12/2026 00:40, trước mọi lần sinh ảnh của CP5)

- Không có giả thuyết fusion mới. Mọi luật, tham số, EVAL-v1, quy tắc bootstrap (theo ảnh: MSRS, FMB; theo cụm: M3FD-N, KAIST-N), tiêu chí 1–5 và quy tắc H1–H5 (#35) giữ nguyên như v2. Kết quả là v3; v2 vẫn là bản đã đăng ký cho CP3.
- **E7 với cặp seed rời nhau:**
  - Với mỗi domain, chia 10 seed thành 5 cặp rời theo thứ tự (42,43), (44,45), (46,47), (48,49), (50,51).
  - Với cặp (i, j): R2-1 = R2 của TG seed i và B seed i; TG-ens-2 = trung bình TG seed i, j; B′-ens-2 = trung bình B′ seed i, j.
  - Δ của từng ảnh lấy trung bình qua 5 cặp; CI bootstrap 2000 theo đơn vị của domain.
  - Báo R2-1 − TG-ens-2 và R2-1 − B′-ens-2 cho recall người, pearson, DISTS, false_hot.
- **V3 với đủ seed:** a1, Δ_img, G_τ với τ\* = 0,2224 **cố định** (không chọn lại). Báo H7, H8 theo đúng #39, nhãn "v3 — đủ seed".

## D33 — V2: LLVIP-N, đêm tối, domain kiểm (CP5, ghi 15/12/2026 00:40, trước khi tải LLVIP)

- Dữ liệu, tập con, crop, nhãn, cụm, pipeline: như Pha V.1–V.3 của prompt CP5:
  - nguồn: link chính thức trong README `bupt-ai-cz/LLVIP`, hoặc mirror Hugging Face ghim commit; chỉ tập test (`visible`, `infrared`, `Annotations`); trần 5 GB, lưu `G:\RGB2Thermal_dl\LLVIP\`;
  - tập LLVIP-N (`data\LLVIP_v2\`): chỉ tập test; cụm = các frame cùng cảnh cách nhau ≤ 10 s, nếu không có thông tin thời gian thì cụm = (cảnh, chỉ số frame // 50); chọn ngẫu nhiên seed 0, ≤ 3 ảnh/cụm, 120 ảnh; không lọc theo độ sáng hay theo có người;
  - crop giữa [128, 0, 1152, 1024] của ảnh 1280×1024, đánh giá ở 256 px như EVAL-v1; nhãn: hộp `person` trong XML, "người nóng" = z_GT > 0,25 như EVAL-v1;
  - GPU: L-TG (TG style LLVIP, seed 42–51), L-TG10 (TG style 10, seed 42–43, độ nhạy), L-B (TherA-B v1: prompt v1, z̄ của MSRS, DDIM 100, CFG 3.5/1.5, seed 42–43).
- **Nhãn rò rỉ:** LLVIP có trong tập train của ThermalGen (theo `v1_tg_preproc.md`), và tập test LLVIP được ThermalGen dùng làm val. Vì vậy với TG, LLVIP-N là **trong phân phối**. Với TherA-B: chưa rõ. V2 kiểm điều kiện **đêm tối**, không kiểm khả năng zero-shot của TG.
- Mọi luật, tham số, tiêu chí 1–5 giữ nguyên như D24/D25.

## D34 — CP6: baseline AVG và sweep α của TAB-Fuse (ghi 23/12/2026 02:37, trước khi chạy)

**CP6.** Bổ sung theo góp ý trước khi nộp bài. Các tập ảnh này đã được xem nhiều lần, nên đây là phép so sánh bổ sung, không phải kiểm chứng độc lập.
(a) AVG = (T + B)/2, mọi seed có đủ hai nguồn. Báo mức trung bình và hiệu ghép cặp với TAB-Fuse, ThermalGen, TherA cho PR, r, DISTS, FHR, PSNR, CI 95 % như D25. Nếu CI chứa 0 thì ghi "không khác biệt có ý nghĩa". Nếu AVG tốt hơn TAB-Fuse ở metric hay setting nào thì báo đúng như vậy.
(b) Sweep α của TAB-Fuse trên 11 mức, seed 42–43. J là trung bình của PR, r, DISTS, FHR sau khi chuẩn hóa min–max theo từng setting. Báo α đạt J cao nhất dù có bằng 0.5 hay không, kèm bản không có DISTS, bỏ lần lượt từng setting và bootstrap trên setting.
(c) Dừng lúc 18:00 ngày 23/12/2026. Chỉ dùng cặp (cấu hình, seed) có đủ mọi ảnh. Sweep thiếu bất kỳ tag nào thì không tính J.

## D35 — CP6b: sweep α của TAB-Fuse đủ seed (ghi 23/12/2026 02:37, trước khi chạy)

**CP6b.** Mở rộng sweep α của TAB-Fuse sang seed 44–51 theo yêu cầu người dùng. Công thức, 11 mức α, metric, cách tính J và tiêu chí giữ nguyên như CP6.
Quy tắc chọn số cho bài: nếu tới 06:00 ngày 24/12/2026 mọi tag có đủ seed (LLVIP 2, các tag khác 10) thì bài dùng bản đủ seed. Nếu thiếu ở bất kỳ tag nào thì bài dùng bản seed 42–43 của CP6. Quy tắc này không phụ thuộc vào kết quả. Nếu hai bản cho α tốt nhất khác nhau thì báo cả hai.

Tình trạng lúc ghi: CP6 chưa chạy. Việc 1 (AVG) và việc 2 (sweep seed 42–43) của CP6 đều chưa có kết quả nào, nên chưa có kết quả nào được xem.
