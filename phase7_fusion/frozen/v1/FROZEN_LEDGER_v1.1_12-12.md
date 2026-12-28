# FROZEN LEDGER v1.1: nhánh Fusion, RGB→Thermal ban đêm (nhóm 2)

Đóng băng ngày 12/12/2026, cập nhật v1.1 lúc 14:30 sau khi CP0+ xác minh · Hà Duyên Hưng (HUST) · Thay thế mọi bảng số trong: `FUSION_SPEC_handoff_12-12.md`, `BaoCao_Fusion_Vung_TrungBinh_11-12.docx`, `Fusion_2Vong_DayDu_11-12.docx`, `KeHoach_Fusion_DaDomain_11-12.docx`.

Đặt file này tại `W:\RGB2Thermal\FROZEN\v1\FROZEN_LEDGER_v1.1_12-12.md`. Bản v1 (đã có SHA256 trong manifest) giữ nguyên, không ghi đè.

**Thay đổi so với v1:**
- CP0+ đã đối chiếu 542 số với file gốc: 523 khớp, 19 khớp sau làm tròn, 0 sai, 0 thiếu nguồn.
- Đã tái lập lại toàn bộ:
  - eval TG/A/B, sai khác ≤ 2,6e-09;
  - D20: 912/912 ảnh giống bit, `tables.md` giống từng byte;
  - GPU seed 42: TG giống bit; TherA-B lệch pixel ≤ 1, PSNR ≥ 68,75 dB.
- Mọi [F\*] được nâng lên [F]. Các câu hỏi V01–V18 đã có trả lời, chỉ còn V03 mở. Nguồn: `CP0_REPORT.md`, `VERIFY_ANSWERS.md`.

## 0. Quy ước

**Nhãn trạng thái của mỗi số:**

| Nhãn | Nghĩa |
|---|---|
| **[F]** | FROZEN: đã đối chiếu giữa ≥ 2 tài liệu và kiểm số học (Δ = hiệu hai giá trị tuyệt đối, tỉ lệ trần). Dùng được trong bài. |
| **[F\*]** | FROZEN chờ đối chiếu: số lấy từ 1 tài liệu, chưa so với file gốc. CP0 phải xác nhận. |
| **[P]** | PENDING: chưa rõ, có mã câu hỏi Vxx ở §7. Không được dùng trong bài trước khi CP0 trả lời. |
| **[X]** | SUPERSEDED: đã sai hoặc đã bị thay. Không dùng. |

**Quy tắc sau khi đóng băng:**
1. Số đã [F] không sửa đè. Muốn đổi phải thêm mục mới ở §6 (ERRATA), ghi lý do và file bằng chứng.
2. Mọi kết quả mới (từ CP1 trở đi) ghi vào ledger v2, không ghi vào v1.
3. Bộ đánh giá EVAL-v1 (§2) giữ nguyên cho mọi thí nghiệm fusion. Đổi bộ đánh giá = đổi phiên bản.
4. Số viết theo kiểu Việt (dấu phẩy thập phân), 3 chữ số sau dấu phẩy. CP0 so với file gốc theo dung sai ±0,0015.

## 1. Phạm vi đóng băng

- **Thuộc phạm vi:** Phase 4 baseline (ThermalGen, TherA), Phase 5 fusion F0–F4, Phase 6 phân tích theo vật thể và FV (chỉ để tham chiếu), thí nghiệm D20 (R1/R2).
- **Sổ quyết định** [F]: `P4\P6\DECISIONS.md` (D1–D20 thuộc phạm vi v1; CP0+ thêm D21, D22). TEST_LOG gồm `P4\P5\TEST_LOG.md` (#1–#13) và `P4\P6\TEST_LOG.md` (#14–#28; CP0+ thêm #29). Không có `P4\P5\DECISIONS.md`.
- **Ngoài phạm vi (đã bàn giao):** khởi tạo tối và prompt tuning, nằm ở branch `handover/prompt-tuning` (commit e5ab37b, không merge).
- **Nguồn đóng băng cho mọi thí nghiệm fusion:** TG-s42 và TherA-B v1-s42 (§3). Nguồn A chỉ còn là baseline phụ.

## 2. Giao thức đánh giá EVAL-v1 [F]

| Hạng mục | Quy định |
|---|---|
| Độ phân giải | 256 px, crop C1. Mọi ảnh nạp bằng `struct_eval.load_gray(…, 256)` (PIL bicubic → uint8). Metric vật nóng chỉ tính ở 256 px (D8). |
| Blob nóng | Pixel ≥ max(p98,5; μ + 3σ) của chính ảnh, vùng liền ≥ 15 px (`diag_eval_v2.hot_blobs`). Đã kiểm: dùng GT làm ảnh sinh cho độ chính xác 0,998. |
| hot_frac, hot_z_med, hot_precision, false_hot_per_img | Vành 15×15 quanh blob, ngưỡng z > 0,25. Code: `diag_eval_v2.py` dòng 72–106 (`hot_blobs`, `hot_z`, `prec_cols`). hot_frac = tỉ lệ blob nóng của GT có z_pred > 0,25. **Trên domain có ảnh nhiệt sáng, metric này suy biến** (xem §8). |
| Recall theo vật thể | Mẫu số = người/xe có nhãn **và nóng trong GT** (night152: 295 người, 41 xe; clean: 181 người, 34 xe). Một vật được tính là bắt được nếu ảnh sinh làm nó nổi lên với z > 0,25. MSRS dùng nhãn segmentation (lớp 1 car, 2 person), lõi = thành phần liên thông ≥ 15 px, vành = dilate 15×15. Code: `p6_objects_v2.py` dòng 36–83. Adapter bbox (`audit\tools\eval_adapter.py`) cho kết quả giống hệt trên mask MSRS, nhưng recall bằng bbox **cao hơn** recall bằng mask: người +0,034, xe +0,089 trên night152. |
| Adapter bbox (domain khác) | Lõi = bbox, vành = bbox nới rộng, cùng ngưỡng z, cùng bộ lọc "nóng trong GT". Cần tính cả trên MSRS (bbox suy ra từ mask) để so được giữa các domain. |
| Metric khác | pearson; DISTS, LPIPS, PSNR, SSIM; mEF1-stretch (9 ngưỡng Canny 40…240, dung sai 2 px); kept / leak / hall / lost; độ sáng trung bình; KID (chỉ ở Phase 5). |
| Thống kê | Δ theo cặp, bootstrap 2000 lần, CI 95% theo ảnh. Recall dùng cluster bootstrap theo ảnh. |
| Bốn tiêu chí "có ích" (D20, so với TG) | (1) Δ recall người ≥ +0,05 và CI > 0; (2) cận dưới CI của Δ pearson ≥ −0,01; (3) Δ DISTS ≤ +0,01; (4) Δ false hot ≤ +1,5/ảnh. |
| Tập MSRS | night152 = 152 ảnh đêm thuộc test. night152-clean = 98 ảnh (bỏ 54 ảnh gần trùng ±3 khung với MSRS-train; danh sách `night152_clean.json`). Luật clean98 là SSIM với ảnh train gần nhất cách ±3 khung; chạy lại ra đúng 98. dev night30 = 30 ảnh đêm MSRS-**test** ngoài night152 (`C1\msrs\rgb_night30`): 0 ảnh trùng night152, nhưng **30/30 gần trùng ±3 khung với MSRS-train**. |
| Baseline TG chuẩn | `P4\runs\thermalgen_L2e20_msrsN_s42`, 256 px gốc, **không** qua resample 480 px. F0 của Phase 5 = TG qua bicubic 256→480→256. Chênh DISTS +0,008 và LPIPS +0,007 **chỉ do resample** (V01). |

## 3. Nguồn mô hình

| ID | Mô tả | Run dir | Trạng thái |
|---|---|---|---|
| TG | ThermalGen L/2 bản phát hành (NeurIPS 2025, arXiv 2509.24878), checkpoint msrsN, 256 px, seed 42 | `P4\runs\thermalgen_L2e20_msrsN_s42` | [F] |
| A | TherA bản phát hành (CVPR 2026, arXiv 2602.19430) + palette NIGHT + dark init, 480 px, seed 42 | `P5\runs\thera_NIGHT_darkinit_night152_s42` | [F], chỉ baseline phụ |
| **B = TherA-B v1** | TherA bản phát hành + TherA-VLM (LLaVA-1.5-7B + LoRA, 4-bit) với prompt night v1 + dark init, 480 px, seed 42 | `P5\runs\thera_vlm4b_night_darkinit_night152_s42` | [F], **nguồn đóng băng cho fusion** |
| FV | LoRA fine-tune (release v0.6.1) + VLM, trung bình 3 seed | `P4\P6\n152\FV_s{0,1,2}`: 3 seed **train** LoRA (E3b), seed inference 42, có dark init | [F], chỉ tham chiếu |

- **Dark init:** z_T = √ᾱ_T·z̄ + √(1−ᾱ_T)·ε, với z̄ = [−0,727; −1,650; 0,633; 0,768] [F]. z̄ là latent trung bình (VAE mode × sf, 480 px) của **517 ảnh nhiệt đêm MSRS-train** (`P5\C1\train_night`), không có ảnh test [F]. Ở t₀ = 991 (DDIM100), ᾱ = 0,00513, √ᾱ = 0,0716 [F].
- **Prompt v1** [F]: "How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects".
- **Thời gian/ảnh** [F] (đo trên RTX 5060 Ti):
  - TG 1,16 s; nạp model 13,7 s.
  - VLM 0,34 s; nạp model 21,4 s; embedding không phụ thuộc seed, có cache.
  - TherA 29,3–30,7 s khi GPU chạy một mình, ~36,5 s khi có job CPU chạy cùng; nạp model 12,6 s.
  - Con số "VLM ~15 s/ảnh" là sai.
- **Sampler** [F]:
  - TherA: DDIM 100 bước, CFG 3.5/1.5, eta 0, seed mỗi ảnh = seed + crc32(tên).
  - TG: euler NFE 20, CFG 2, style MSRS (index 10), ngẫu nhiên theo seed.
- **Tone-match** dùng cho fusion [F]: S′ = (S − mean S)/std S × std TG + mean TG, tính theo từng ảnh, std là ddof = 0. Đây cũng là phép chuẩn hóa F3/F4 đã dùng.

## 4. Kết quả đóng băng

### 4.1 Dark init (TherA gốc → A, night152-clean)

| | pearson | PSNR (dB) | Độ sáng | Trạng thái |
|---|---|---|---|---|
| TherA gốc | 0,068 | 10,5 | 78,4 | [F] |
| A (TherA + dk) | 0,322 | 21,4 | 23,3 | [F] (khớp BaoCao bảng 3) |
| GT | — | — | 18,5 | [F] |

### 4.2 Phase 5: fusion "mượn cấu trúc/cạnh" (night152, 256 px)

**Kết luận [F]:** không có ích. Mọi cải thiện ≤ 0,02, và phương pháp nào cũng phải đánh đổi.

**Tham số đã chọn** (chọn trên dev night30, 480 px, dung sai 4 px):
- F1: guided filter, ảnh dẫn RGB, r = 2, eps = 1e-4.
- F2: như F1 nhưng ảnh dẫn TherA.
- F4: gating, w = 1, τ = p90 (vòng 1). Vòng 2 dùng lại nguyên tham số này, không chọn lại.
- F3 không chạy trên test vì trượt ràng buộc leak trên dev (0,067 và 0,078 > 0,066).

Giá trị tuyệt đối [F]. F0 là TG phóng lên 480 px rồi đo lại ở 256 px, nên **không phải** baseline TG chuẩn; chênh lệch chỉ do resample:

| | pearson | mEF1-st | hot_frac | hot_z_med | DISTS | LPIPS | PSNR | SSIM | kept | leak | hall | lost | Độ sáng |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F0 | 0,569 | 0,640 | 0,584 | 0,413 | 0,203 | 0,247 | 25,82 | 0,736 | 0,783 | 0,097 | 0,120 | 0,416 | 16,98 |
| F1 | 0,581 | 0,589 | 0,599 | 0,440 | 0,268 | 0,309 | 26,06 | 0,749 | 0,817 | 0,093 | 0,090 | 0,521 | 16,98 |
| F2 v1 | 0,581 | 0,593 | 0,598 | 0,438 | 0,262 | 0,303 | 26,04 | 0,749 | 0,814 | 0,090 | 0,096 | 0,513 | 16,98 |
| F4 v1 | 0,587 | 0,641 | 0,600 | 0,427 | 0,216 | 0,266 | 26,31 | 0,736 | 0,782 | 0,100 | 0,119 | 0,406 | 16,83 |
| F2 v2 | 0,581 | 0,592 | 0,598 | 0,440 | 0,263 | 0,303 | 26,05 | 0,749 | 0,817 | 0,088 | 0,096 | 0,517 | 16,98 |
| F4 v2 | 0,575 | 0,650 | 0,592 | 0,382 | 0,205 | 0,255 | 26,07 | 0,733 | 0,782 | 0,099 | 0,119 | 0,402 | 16,87 |
| RGB xám | 0,103 | 0,418 | 0,322 | 0,018 | 0,294 | 0,459 | 16,89 | 0,462 | 0,647 | 0,353 | 0,000 | 0,478 | 30,11 |

v1 = ảnh dẫn TherA gốc; v2 = ảnh dẫn TherA + dk. KID: F0 0,013 · F1 0,032 · F2 0,030 · F4 v1 0,020 · F4 v2 0,017.

**Δ chính so với F0** [F] (đã kiểm khớp với bảng trên):
- F4 v2: mEF1 +0,011 ▲, pearson +0,006 ▲, hot_frac +0,008 (ns), hot_z_med −0,030 ▼.
- F2 v1: hot_frac +0,014 ▲, mEF1 −0,047 ▼, DISTS +0,059 ▼, lost +0,097.

### 4.3 Trần bổ sung (phân tích theo vật thể, Phase 6) [F]

Recall: ThermalGen / nguồn / hợp hai nguồn (= trần).

| Tập | Nguồn | Người | Người chỉ nguồn thấy | Xe |
|---|---|---|---|---|
| night152 (295 người, 41 xe) | A | 0,505 / 0,386 / 0,654 | 44 | 0,634 / 0,561 / 0,878 |
| | B | 0,505 / 0,580 / 0,722 | 64 | 0,634 / 0,659 / 0,927 |
| clean (181 người, 34 xe) | A | 0,492 / 0,354 / 0,630 | 25 | 0,618 / 0,588 / 0,882 |
| | B | 0,492 / 0,597 / 0,740 | 45 | 0,618 / 0,706 / 0,941 |

### 4.4 D20: R1/R2, giá trị tuyệt đối [F]

**Định nghĩa:**
- R1 = m·S′ + (1 − m)·TG, với m = hot_blobs(S) → dilate một lần bằng kernel ellipse 7×7 → Gaussian σ = 2 → clip [0, 1]. m tính trên **S thô**; vì ngưỡng blob là tương đối nên kết quả giống tính trên S′.
- R2 = 0,5·TG + 0,5·S′.
- Ảnh ghép clip 0–255, làm tròn uint8.
- Thời gian chạy: CPU, 17 phút.

**night152** (n = 152; độ sáng GT 19,36):

| | pearson | hot_frac | hot_z_med | hot_prec | false hot | DISTS | LPIPS | PSNR | SSIM | mEF1-st | hall | lost | Độ sáng | Người | Xe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TG | 0,568 | 0,585 | 0,410 | 0,631 | 3,25 | 0,195 | 0,240 | 25,80 | 0,734 | 0,640 | 0,120 | 0,415 | 16,98 | 0,505 | 0,634 |
| A | 0,325 | 0,447 | 0,220 | 0,521 | 6,94 | 0,258 | 0,355 | 21,38 | 0,547 | 0,590 | 0,204 | 0,252 | 22,61 | 0,386 | 0,561 |
| B | 0,450 | 0,578 | 0,327 | 0,568 | 5,83 | 0,225 | 0,296 | 23,57 | 0,608 | 0,635 | 0,203 | 0,204 | 15,79 | 0,580 | 0,659 |
| R1-A | 0,536 | 0,584 | 0,360 | 0,558 | 7,01 | 0,199 | 0,262 | 25,22 | 0,722 | 0,622 | 0,121 | 0,407 | 17,49 | 0,525 | 0,634 |
| R2-A | 0,543 | 0,623 | 0,410 | 0,655 | 4,17 | 0,213 | 0,267 | 26,06 | 0,715 | 0,637 | 0,144 | 0,385 | 16,98 | 0,529 | 0,683 |
| R1-B | 0,568 | 0,624 | 0,399 | 0,587 | 6,25 | 0,193 | 0,250 | 25,53 | 0,727 | 0,638 | 0,120 | 0,406 | 17,40 | 0,627 | 0,683 |
| **R2-B** | **0,604** | **0,682** | **0,486** | **0,691** | 3,55 | 0,201 | 0,245 | **26,49** | 0,733 | **0,663** | 0,139 | 0,376 | 16,97 | **0,634** | **0,805** |

**night152-clean** (n = 98):

| | pearson | hot_frac | hot_z_med | hot_prec | false hot | DISTS | LPIPS | PSNR | SSIM | mEF1-st | hall | lost | Độ sáng | Người | Xe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TG | 0,546 | 0,545 | 0,352 | 0,597 | 3,53 | 0,201 | 0,247 | 25,87 | 0,728 | 0,621 | 0,128 | 0,423 | 16,26 | 0,492 | 0,618 |
| A | 0,322 | 0,428 | 0,217 | 0,516 | 6,90 | 0,259 | 0,357 | 21,44 | 0,555 | 0,579 | 0,200 | 0,252 | 23,31 | 0,354 | 0,588 |
| B | 0,466 | 0,577 | 0,327 | 0,576 | 5,59 | 0,223 | 0,293 | 23,82 | 0,619 | 0,628 | 0,201 | 0,196 | 15,81 | 0,597 | 0,706 |
| R1-A | 0,523 | 0,553 | 0,319 | 0,555 | 6,95 | 0,203 | 0,265 | 25,37 | 0,716 | 0,607 | 0,129 | 0,414 | 16,77 | 0,519 | 0,647 |
| R2-A | 0,527 | 0,593 | 0,357 | 0,644 | 4,29 | 0,216 | 0,266 | 26,19 | 0,717 | 0,628 | 0,145 | 0,388 | 16,27 | 0,503 | 0,735 |
| R1-B | 0,559 | 0,608 | 0,372 | 0,590 | 6,13 | 0,196 | 0,252 | 25,71 | 0,722 | 0,624 | 0,127 | 0,412 | 16,71 | 0,646 | 0,706 |
| **R2-B** | **0,599** | **0,677** | **0,457** | **0,706** | **3,35** | 0,204 | 0,244 | **26,69** | **0,736** | **0,657** | 0,140 | 0,383 | 16,26 | 0,652 | **0,794** |

### 4.5 Δ so với TG theo cặp [F]

Các ô không có CI: CI đầy đủ nằm ở `fusion_region\tables.md`; CP0 phải chép vào bản v1.1.

**night152:**

| | Người | Xe | Pearson | hot_frac | hot_prec | False hot | DISTS | PSNR |
|---|---|---|---|---|---|---|---|---|
| R1-A | +0,020 [−0,017; +0,060] | +0,000 [−0,156; +0,149] | −0,032 [−0,041; −0,024] | −0,002 | −0,073 | +3,76 [+3,27; +4,24] | +0,004 | −0,58 |
| R2-A | +0,024 [−0,035; +0,077] | +0,049 [−0,143; +0,222] | −0,025 [−0,038; −0,011] | +0,038 | +0,025 | +0,92 [+0,57; +1,30] | +0,018 | +0,26 |
| R1-B | +0,122 [+0,075; +0,175] | +0,049 [−0,103; +0,195] | −0,000 [**−0,0102**; +0,010] | +0,039 | −0,043 | +3,00 [+2,55; +3,46] | −0,002 | −0,27 |
| **R2-B** | **+0,129 [+0,074; +0,183]** | +0,171 [+0,000; +0,324] | **+0,036 [+0,023; +0,049]** | +0,097 | +0,061 | +0,30 [−0,10; +0,72] | +0,006 [+0,003; +0,009] | +0,69 |

**night152-clean:**

| | Người | Pearson | hot_frac | hot_prec | False hot | DISTS | PSNR |
|---|---|---|---|---|---|---|---|
| R1-A | +0,028 [−0,017; +0,074] | −0,023 [−0,033; −0,013] | +0,007 | −0,042 | +3,42 [+2,84; +4,01] | +0,002 | −0,50 |
| R2-A | +0,011 [−0,064; +0,085] | −0,019 [−0,037; −0,002] | +0,048 | +0,047 | +0,76 [+0,26; +1,26] | +0,015 | +0,32 |
| R1-B | +0,155 [+0,089; +0,219] | +0,012 [+0,000; +0,024] | +0,063 | −0,007 | +2,60 [+2,03; +3,18] | −0,005 | −0,16 |
| **R2-B** | **+0,160 [+0,092; +0,229]** | **+0,053 [+0,038; +0,068]** | +0,132 | +0,109 | −0,18 [−0,70; +0,33] | +0,003 [−0,001; +0,007] | +0,82 |

### 4.6 So với nguồn và R1 so với R2 (night152) [F]

| | Người | Xe | Pearson | hot_prec | False hot | DISTS | PSNR |
|---|---|---|---|---|---|---|---|
| R2-B − B | +0,054 [+0,007; +0,103] | +0,146 [+0,028; +0,265] | +0,154 | +0,123 | −2,28 | −0,024 | +2,92 |
| R1-B − B | +0,047 [+0,000; +0,100] | +0,024 | +0,118 | +0,019 | +0,42 | −0,032 | +1,96 |
| R1-B − R2-B | −0,007 [−0,044; +0,030] | −0,122 [−0,263; +0,000] | −0,036 [−0,044; −0,029] | −0,104 | +2,70 [+2,30; +3,13] | −0,008 | −0,96 |
| R1-A − R2-A | −0,003 | −0,049 | −0,008 (ns) | −0,098 | +2,84 | −0,014 | −0,85 |

### 4.7 Tỉ lệ trần đạt được và 4 tiêu chí [F]

Tỉ lệ trần = (recall cấu hình − recall TG) / (recall trần − recall TG), tính cho người.

| Cấu hình | Tỉ lệ trần (night152 / clean) | (1) Người | (2) Pearson | (3) DISTS | (4) False hot | Có ích? (night152 / clean) |
|---|---|---|---|---|---|---|
| R1-A | 0,14 / 0,20 | ✗ / ✗ | ✗ / ✗ | ✓ / ✓ | ✗ / ✗ | Không / Không |
| R2-A | 0,16 / 0,08 | ✗ / ✗ | ✗ / ✗ | ✗ / ✗ | ✓ / ✓ | Không / Không |
| R1-B | 0,56 / 0,62 | ✓ / ✓ | ✗ (−0,0102) / ✓ | ✓ / ✓ | ✗ / ✗ | Không / Không |
| **R2-B** | **0,59 / 0,64** | ✓ / ✓ | ✓ / ✓ | ✓ / ✓ | ✓ / ✓ | **CÓ / CÓ** |

### 4.8 Tham chiếu FV (night152-clean, khác lần chạy, không so theo cặp) [F]

| | Pearson | hot_frac | False hot | DISTS | PSNR | Người | Xe | Số seed |
|---|---|---|---|---|---|---|---|---|
| FV | 0,498 | 0,607 | 3,61 | 0,226 | 23,42 | 0,667 | 0,539 | 3 (trung bình) |
| R2-B | 0,599 | 0,677 | 3,35 | 0,204 | 26,69 | 0,652 | 0,794 | 1 |

## 5. Kết luận đóng băng (được dùng trong bài)

- **K1 [F]:** Fusion "mượn cấu trúc/cạnh" của TherA (F1–F4) không có ích. Mọi cải thiện ≤ 0,02, phương pháp nào cũng đánh đổi. TherA kém ThermalGen ở mọi metric cạnh.
- **K2 [F]:** ThermalGen và TherA-B **bổ sung nhau theo vật nóng**. Trần recall người là 0,722 trên night152 (TG 0,505) và 0,740 trên clean (TG 0,492). Có 64 người trên night152 (45 trên clean) chỉ TherA-B thấy.
- **K3 [F]:** R2-B, tức trung bình 0,5 : 0,5 sau tone-match, không train gì, là cấu hình duy nhất đạt cả 4 tiêu chí trên cả hai tập. So với TG:
  - pearson +0,036 / +0,053;
  - recall người +0,129 / +0,160;
  - false hot +0,30 / −0,18 (không có ý nghĩa thống kê).
  - R2-B đạt 59% / 64% trần.
- **K4 [F]:** Ghép cứng theo blob (R1-B) có recall người ngang R2-B (−0,007, ns) nhưng thêm 2,70 false hot/ảnh. Quan sát định tính cho thấy chủ yếu là đèn. → Bài toán mở: tìm luật ghép theo vùng vượt được R2.
- **K5 [F]:** Nguồn A quá yếu (pearson 0,325), mọi cấu hình dùng A đều trượt. Luật ghép chỉ có lợi khi cả hai nguồn đủ mạnh và lỗi ít trùng nhau.
- **K6 [F]:** Chưa tách được phần lợi do "trung bình giảm nhiễu" với phần lợi do "bổ sung giữa hai mô hình". Việc này sẽ do E7 trả lời.
- **Giới hạn bắt buộc ghi kèm K2–K5:**
  - chỉ 1 seed;
  - chỉ 1 domain (MSRS);
  - giả thuyết bổ sung được rút ra từ chính night152;
  - TherA có MSRS trong dữ liệu train (theo code); chưa biết có gồm split test không [P V03];
  - recall xe chỉ có 41 vật (CI chạm 0).

## 6. ERRATA và tài liệu bị thay [X]

| Mã | Nội dung sai hoặc đã thay | Đúng là | Ở đâu |
|---|---|---|---|
| X01 | "Fusion làm mất vật nóng −0,033" | Chỉ đúng ở 480 px. Ở 256 px: hot_frac +0,008 (ns), hot_z_med −0,030 | `OnTap_…`, `GiaiThich_…` (chưa sửa) |
| X02 | "Bổ sung thật sự chỉ xuất hiện sau khi fine-tune"; "fusion không thêm được vật nóng TG bỏ sót" | Sai với R1/R2: TherA-B không fine-tune đã cho +0,129 người. Câu cũ chỉ đúng cho F1–F4 | Fusion_2Vong §8 |
| X03 | "Lấy cạnh TherA" | Chưa từng được số liệu ủng hộ (K1) | các tài liệu cũ |
| X04 | night152-clean = 136 | = 98 | các tài liệu cũ |
| X05 | "TherA chưa thấy MSRS" | R2T2 chứa 1.340 cặp MSRS, split "Train". Con số này > 1.083 ảnh của MSRS-train. Code TherA xác nhận MSRS có trong train, nhưng split vẫn chưa rõ [P V03] | các tài liệu cũ |
| X06 | "night152 không dùng để chọn gì" | Giả thuyết bổ sung được rút ra từ night152 (Phase 6) | BaoCao §2 |
| X07 | Thời gian TherA 31 s + VLM 15 s ≈ 45 s/ảnh; "~5 giờ GPU/domain" | Chờ V02 | BaoCao §3.4, §7; KeHoach §6 |
| X08 | Mỗi domain có ≥ 30 ảnh dev, chọn α*, τ, t* trên dev | Domain nhỏ (40–96 cặp): tham số cố định hoặc leave-one-domain-out (LODO); MSRS chỉ dùng tham số cố định hoặc chuyển từ domain khác | KeHoach §3, §4, §5 |
| X09 | Lịch 11–14/12 | Thay bằng lịch checkpoint ở §9 | KeHoach §7 |
| X10 | Khung bài 7 mục | Theo khung thầy: Abstract / Intro / Methodology / Experiment & Result / Conclusion; 10 seed → mean ± std; biểu đồ error bar | KeHoach §9 |
| X11 | Bước tiếp theo: trung bình TG + FV; kiểm chứng trên M3FD | Ngoài phạm vi: fusion chỉ dùng TG + TherA không fine-tune; M3FD chưa có dữ liệu | BaoCao §8 |
| X12 | Chú thích "in đậm = tốt nhất cột" | Bảng 2 không có ô nào in đậm | BaoCao bảng 2 |
| X13 | F0 (Phase 5) dùng như baseline TG | Baseline TG chuẩn là TG 256 px gốc (DISTS 0,195, không phải 0,203); chênh lệch chỉ do resample | Fusion_2Vong bảng 4 |
| X14 | Thiếu trích dẫn | Bổ sung: Everaert et al., *Exploiting the Signal-Leak Bias in Diffusion Models*, WACV 2024 (cơ sở của dark init); Tang et al., PIAFusion, Information Fusion 83–84:79–92, 2022 (nguồn MSRS); De Vita & Belagiannis, WACV 2025 (thay bản arXiv 2412.00205) | KeHoach §10 |
| X15 | "TherA ổn định giữa các seed" | Chưa có số liệu. Không dùng cho tới khi có kết quả nhiều seed (D21) | handoff §2 |
| X16 | z̄ = trung bình của "khoảng 10 ảnh" | 517 ảnh nhiệt đêm MSRS-train | Fusion_2Vong §1 |
| X17 | M3FD "zero-shot" với TherA; TG "test 840 giữ ngoài" | Code TherA ghi M3FD có trong dữ liệu train (`frozen_vlm_ip2p_dataset.py:106,156`). TG chia M3FD 80/20 bằng shuffle không seed, nên không biết ảnh nào thuộc test | ledger v1 §8 |
| X18 | dev night30 "sạch" | Thuộc MSRS-test nhưng 30/30 ảnh gần trùng MSRS-train; tham số Phase 5 được chọn trên dev gần trùng train | Fusion_2Vong §3 |
| X19 | Các .docx trong `Downloads` còn chứa X01/X02 | `Fusion_2Vong_DayDu_11-12`, `Fusion_2Vong_KetQua_KhoiTaoToi_11-12`, `OnTap_…_10-12`, `BaoCao_Fusion_Vung_TrungBinh_11-12`, `finetune+fusion`, `HanhTrinh_…` | A6 |

## 7. Câu hỏi: đã giải quyết và còn mở

**Đã giải quyết bởi CP0+** (chi tiết trong `VERIFY_ANSWERS.md`): V01, V02, V04–V18. Các câu trả lời đã được đưa vào §1–§4 và §6 của bản này.

**Còn mở:**

| Mã | Câu hỏi | Trạng thái và cách kiểm |
|---|---|---|
| V03 | R2T2-MSRS (1.340 cặp) có chứa ảnh MSRS-test, đặc biệt night152, không? | Dataset card trên HF để trống; bộ dữ liệu ~43 GB, chỉ có split `train`. Cách kiểm đề xuất: đọc **danh sách tên file** qua HF API tree (không tải ảnh). Cần người dùng cho phép truy cập mạng |
| V19 | KAIST: split KAIST mà TG và TherA dùng để train có gồm set06–11 (test) không? | Đọc `ThermalGen\datasets_preprocess\KAIST` và `configs\datasets\KAIST.yml` trên máy |
| V20 | FMB có thật chỉ 38 ảnh đêm không? Luật Y_med < 46 có bỏ sót các cảnh đêm có đèn không? | Contact sheet cho thấy có thể bỏ sót. Đề xuất gán nhãn ngày/đêm bằng mắt, không nhìn output mô hình, theo tiêu chí đăng ký trước ở D23 |

## 8. Bộ dữ liệu: dữ kiện sau CP0+ và đề xuất chốt

**Chuẩn rò rỉ:**
- Loại ở **mức ảnh**: ảnh test không được nằm trong dữ liệu train của mô hình nguồn.
- Một bộ mà mô hình đã train trên split train của nó thì gắn nhãn **in-distribution**.
- Bộ mà cả hai mô hình chưa thấy thì gắn nhãn **zero-shot**.
- Nếu không xác định được ở mức ảnh thì ghi **"rò rỉ khả dĩ"** và nói rõ nó nghiêng về phía nào.

| Bộ (đêm theo D22, τ\* = 46) | Ảnh | Người nóng | Xe nóng | Lamp | Căn chỉnh (256 px) | TG đã thấy | TherA đã thấy | MDE Δ người (80%) |
|---|---|---|---|---|---|---|---|---|
| MSRS night152 | 152 | 295 | 41 | 0 | (bộ ước lượng không tin cậy trên RGB đêm) | train; test giữ ngoài (`MSRS.yml`) | có trong train, split chưa rõ [P V03] | 0,075 |
| MSRS clean98 | 98 | 181 | 34 | 0 | — | như trên, đã bỏ ảnh gần trùng train | như trên | 0,096 |
| FMB | **38** | 31 | 16 | 4 | trung vị shift 2,3 px; 9 ảnh nghi lệch | **zero-shot** (không có config) | chưa thấy bằng chứng | **0,22** |
| M3FD | 255 (127 cụm cảnh) | 449 | 151 | 1 | trung vị 1,9 px; 10 ảnh nghi lệch | **rò rỉ khả dĩ**: khoảng 80% ảnh nằm trong train, không xác định được ảnh nào | **có trong train** theo code | 0,06 (lạc quan vì chưa tính cụm) |
| KAIST test-đêm | ~797 (chưa tải) | bbox người | — | — | beam-splitter | domain đã thấy; test? [V19] | domain đã thấy; test? | — |

**Hai phát hiện ảnh hưởng tới phương pháp đánh giá:**

1. **Metric blob nóng của EVAL-v1 suy biến trên ảnh nhiệt sáng.**
   - Độ sáng trung bình của ảnh nhiệt: MSRS 19, FMB 77, M3FD 92.
   - Ngưỡng μ + 3σ vượt 255 ở 8/38 ảnh FMB và 85/255 ảnh M3FD.
   - GT không có blob nào ở 21/38 ảnh FMB và 161/255 ảnh M3FD.
   - **Recall theo vật thể không bị ảnh hưởng**, vì nó dùng z của vật so với vành chứ không dùng ngưỡng blob.
2. **Recall tính bằng bbox cao hơn recall tính bằng mask** trên MSRS: người +0,034, xe +0,089. Khi so giữa các domain, phải báo recall bbox của MSRS cho cùng chuẩn.

**Đề xuất chốt** (chờ người dùng duyệt, rồi đăng ký ở D23 trước khi chạy mô hình):
- **CSDL chính 1: MSRS** night152 và clean98. In-distribution; đã có kết quả.
- **CSDL chính 2: M3FD-đêm** (255 ảnh, 127 cụm).
  - Đủ power.
  - Có nhãn xe và người.
  - Rò rỉ khả dĩ với **cả hai** mô hình. Nếu chỉ TG đã thấy ảnh test, rò rỉ đó **làm TG mạnh hơn**, nên mọi kết luận "fusion > TG" trên M3FD là **thận trọng** (khó đạt hơn), không bị thổi phồng. Ghi rõ trong bài.
- **CSDL 3 (đề xuất): KAIST test-đêm**, lấy mẫu khoảng 300 ảnh theo sequence. Cần tải và cần trả lời V19.
- **FMB-đêm:** domain zero-shot duy nhất, nhưng 38 ảnh là quá ít (MDE 0,22). Báo mô tả, hoặc mở rộng tập đêm bằng cách gán nhãn bằng mắt (V20), không nhìn output mô hình, đăng ký trước.

**Nội dung cần đăng ký ở D23** (trước khi sinh ảnh trên domain mới):
1. Danh sách ảnh của từng bộ (file list + SHA256).
2. Đường ảnh vào mô hình:
   - crop vuông giữa ở độ phân giải gốc (FMB `[100,0,700,600]`, M3FD `[128,0,896,768]`);
   - TherA resize về 480, TG về 256;
   - GT và nhãn dùng cùng box crop, eval ở 256 bằng `load_gray`.
3. Style ThermalGen: M3FD → TARDAL (7); FMB → MSRS (10); KAIST → style KAIST. CFG 2, NFE 20 giữ nguyên.
4. TherA-B v1: cache VLM prompt v1 trích mới cho từng ảnh; **giữ z̄ của MSRS**; DDIM100, CFG 3.5/1.5.
5. **Metric chính trên domain mới:** pearson, DISTS, PSNR, recall người và recall xe (bbox với M3FD/KAIST, mask với FMB; MSRS báo cả mask lẫn bbox).
6. **Metric blob** (hot_frac, false_hot, false_hot_on_lamp):
   - chỉ tính trên ảnh mà GT có ≥ 1 blob hợp lệ theo EVAL-v1, và báo số ảnh n;
   - thêm một biến thể khám phá: nếu μ + 3σ ≥ 255 thì dùng ngưỡng p98,5. Biến thể này không dùng cho tiêu chí.
7. **Bootstrap:** theo cụm cảnh (M3FD), theo sequence (KAIST), theo ảnh (MSRS, FMB).
8. **Căn chỉnh:** giữ mọi ảnh trong phân tích chính; thêm phân tích độ nhạy loại các ảnh nghi lệch.

## 9. Kế hoạch (cập nhật 12/12, 14:30)

| Mốc | Thời gian | Nội dung | GPU (ước tính, ~31 s/ảnh TherA) |
|---|---|---|---|
| CP0-finish | T7 chiều | Chạy tiếp TherA-B s44 (--skip-existing); pha E (seed 42–44); hoàn tất `CP0_REPORT` và zip. Sau đó GPU tự chạy s45–s51 trên clean98, có file STOP để dừng | s44 ~25 phút; mỗi seed sau ~50 phút |
| Người dùng duyệt | T7 tối | Bộ dữ liệu (M3FD chính; KAIST: tải hay không; FMB: gán nhãn đêm bằng mắt hay không); truy cập HF tree cho V03; nội dung D23 | — |
| CP1 | T7 tối → CN sáng | Đăng ký D23; sinh TG + TherA-B seed 42 trên M3FD 255 + FMB 38 (+ KAIST ~300); chạy E1–E4, E7 trên MSRS với tham số cố định (D24) | ~5 giờ cho 593 ảnh |
| CP2 | CN | Chạy các luật trên domain mới; chọn tham số LODO; seed 43–46 trên domain mới | ~5 giờ/seed |
| CP3 | T2 tối | Bảng cuối: mean ± std theo seed và CI bootstrap; hình error bar | — |
| Mốc 1 | T3 15/12 | Báo cáo .docx | — |
| Mốc 2 | 16–18/12 | Khung bài báo theo 5 mục của thầy | — |

**Điều kiện vận hành:**
- Tạm dừng Windows Update trước mọi lần chạy dài. Sự cố 05:29 là do Update tự khởi động lại; active hours đang đặt 09:00–03:00.
- Đóng Chrome, Edge, Steam, Discord khi GPU chạy. Có các app này, TherA chậm từ 30,7 s lên 36,5 s mỗi ảnh.

**Quy ước zip** giữ như v1: `CP<n>_<YYYYMMDD-HHMM>.zip`, ≤ 25 MB, không chứa ảnh hàng loạt.
