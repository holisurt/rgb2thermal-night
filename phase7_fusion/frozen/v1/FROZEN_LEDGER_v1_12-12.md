# FROZEN LEDGER v1: nhánh Fusion, RGB→Thermal ban đêm (nhóm 2)

Đóng băng ngày 12/12/2026 · Hà Duyên Hưng (HUST) · Thay thế mọi bảng số trong: `FUSION_SPEC_handoff_12-12.md`, `BaoCao_Fusion_Vung_TrungBinh_11-12.docx`, `Fusion_2Vong_DayDu_11-12.docx`, `KeHoach_Fusion_DaDomain_11-12.docx`.

Đặt file này tại `W:\RGB2Thermal\FROZEN\v1\FROZEN_LEDGER_v1.md`.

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
- **Sổ quyết định:** DECISIONS tới **D20**, TEST_LOG tới **#28** [F\*]. Đường dẫn file đang không thống nhất: prompt ghi `P4\P5\DECISIONS.md`, báo cáo ghi `P6\DECISIONS.md` [P V07].
- **Ngoài phạm vi (đã bàn giao):** khởi tạo tối và prompt tuning, nằm ở branch `handover/prompt-tuning` (commit e5ab37b, không merge).
- **Nguồn đóng băng cho mọi thí nghiệm fusion:** TG-s42 và TherA-B v1-s42 (§3). Nguồn A chỉ còn là baseline phụ.

## 2. Giao thức đánh giá EVAL-v1 [F]

| Hạng mục | Quy định |
|---|---|
| Độ phân giải | 256 px, crop C1. Mọi ảnh nạp bằng `struct_eval.load_gray(…, 256)` (PIL bicubic → uint8). Metric vật nóng chỉ tính ở 256 px (D8). |
| Blob nóng | Pixel ≥ max(p98,5; μ + 3σ) của chính ảnh, vùng liền ≥ 15 px (`diag_eval_v2.hot_blobs`). Đã kiểm: dùng GT làm ảnh sinh cho độ chính xác 0,998. |
| hot_frac, hot_z_med, hot_precision, false_hot_per_img | Vành 15×15 quanh blob, ngưỡng z > 0,25. Định nghĩa chính xác ở mức code: [P V10]. |
| Recall theo vật thể | Mẫu số = người/xe có nhãn **và nóng trong GT** (night152: 295 người, 41 xe; clean: 181 người, 34 xe). Một vật được tính là bắt được nếu ảnh sinh làm nó nổi lên với z > 0,25. MSRS dùng nhãn segmentation. Định nghĩa ở mức code: [P V11]. |
| Adapter bbox (domain khác) | Lõi = bbox, vành = bbox nới rộng, cùng ngưỡng z, cùng bộ lọc "nóng trong GT". Cần tính cả trên MSRS (bbox suy ra từ mask) để so được giữa các domain. |
| Metric khác | pearson; DISTS, LPIPS, PSNR, SSIM; mEF1-stretch (9 ngưỡng Canny 40…240, dung sai 2 px); kept / leak / hall / lost; độ sáng trung bình; KID (chỉ ở Phase 5). |
| Thống kê | Δ theo cặp, bootstrap 2000 lần, CI 95% theo ảnh. Recall dùng cluster bootstrap theo ảnh. |
| Bốn tiêu chí "có ích" (D20, so với TG) | (1) Δ recall người ≥ +0,05 và CI > 0; (2) cận dưới CI của Δ pearson ≥ −0,01; (3) Δ DISTS ≤ +0,01; (4) Δ false hot ≤ +1,5/ảnh. |
| Tập MSRS | night152 = 152 ảnh đêm thuộc test. night152-clean = 98 ảnh (bỏ 54 ảnh gần trùng ±3 khung với MSRS-train; danh sách `night152_clean.json`). dev night30: chưa rõ lấy từ đâu [P V04]. |
| Baseline TG chuẩn | `P4\runs\thermalgen_L2e20_msrsN_s42`, 256 px gốc, **không** qua resample 480 px. F0 của Phase 5 là một baseline khác [P V01]. |

## 3. Nguồn mô hình

| ID | Mô tả | Run dir | Trạng thái |
|---|---|---|---|
| TG | ThermalGen L/2 bản phát hành (NeurIPS 2025, arXiv 2509.24878), checkpoint msrsN, 256 px, seed 42 | `P4\runs\thermalgen_L2e20_msrsN_s42` | [F] |
| A | TherA bản phát hành (CVPR 2026, arXiv 2602.19430) + palette NIGHT + dark init, 480 px, seed 42 | `P5\runs\thera_NIGHT_darkinit_night152_s42` | [F], chỉ baseline phụ |
| **B = TherA-B v1** | TherA bản phát hành + TherA-VLM (LLaVA-1.5-7B + LoRA, 4-bit) với prompt night v1 + dark init, 480 px, seed 42 | `P5\runs\thera_vlm4b_night_darkinit_night152_s42` | [F], **nguồn đóng băng cho fusion** |
| FV | LoRA fine-tune (release v0.6.1) + VLM, trung bình 3 seed | bảng chuẩn 27/11 [P V12] | [F\*], chỉ tham chiếu |

- **Dark init:** z_T = √ᾱ_T·z̄ + √(1−ᾱ_T)·ε, với z̄ = [−0,727; −1,650; 0,633; 0,768] [F]. z̄ là latent trung bình của khoảng 10 ảnh nhiệt đêm; chưa rõ là ảnh nào [P V05]. Ở bước nhiễu nhất (t ≈ 991), √ᾱ ≈ 0,072 [F\*].
- **Prompt v1** [F]: "How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects".
- **Thời gian/ảnh:** [P V02]. Hai số đo đang mâu thuẫn:
  - TherA ~31 s + VLM ~15 s (BaoCao, KeHoach, bản kiểm clone sạch);
  - TherA ~29,3 s + VLM 0,344 s, cộng 21,5 s nạp model một lần (handoff);
  - TG ~1,2 s ở cả hai nguồn.
- **Tone-match** dùng cho fusion [F]: S′ = (S − mean S)/std S × std TG + mean TG, tính theo từng ảnh. Đây cũng là phép chuẩn hóa F3/F4 đã dùng.

## 4. Kết quả đóng băng

### 4.1 Dark init (TherA gốc → A, night152-clean)

| | pearson | PSNR (dB) | Độ sáng | Trạng thái |
|---|---|---|---|---|
| TherA gốc | 0,068 | 10,5 | 78,4 | [F\*] |
| A (TherA + dk) | 0,322 | 21,4 | 23,3 | [F] (khớp BaoCao bảng 3) |
| GT | — | — | 18,5 | [F\*] |

### 4.2 Phase 5: fusion "mượn cấu trúc/cạnh" (night152, 256 px)

**Kết luận [F]:** không có ích. Mọi cải thiện ≤ 0,02, và phương pháp nào cũng phải đánh đổi.

**Tham số đã chọn** (chọn trên dev night30, 480 px, dung sai 4 px):
- F1: guided filter, ảnh dẫn RGB, r = 2, eps = 1e-4.
- F2: như F1 nhưng ảnh dẫn TherA.
- F4: gating, w = 1, τ = p90 (vòng 1). Vòng 2 có chọn lại tham số không: [P V06].
- F3 không chạy trên test vì trượt ràng buộc leak trên dev (0,067 và 0,078 > 0,066).

Giá trị tuyệt đối [F\*]. F0 là TG phóng lên 480 px rồi đo lại ở 256 px, nên **không phải** baseline TG chuẩn [P V01]:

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
- R1 = m·S′ + (1 − m)·TG, với m = hot_blobs(S) → dilate một lần bằng kernel ellipse 7×7 → Gaussian σ = 2 → clip [0, 1]. m tính trên S hay S′: [P V13].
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

### 4.8 Tham chiếu FV (night152-clean, khác lần chạy, không so theo cặp) [F\*]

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
  - TherA có thể đã thấy một phần test MSRS [P V03];
  - recall xe chỉ có 41 vật (CI chạm 0).

## 6. ERRATA và tài liệu bị thay [X]

| Mã | Nội dung sai hoặc đã thay | Đúng là | Ở đâu |
|---|---|---|---|
| X01 | "Fusion làm mất vật nóng −0,033" | Chỉ đúng ở 480 px. Ở 256 px: hot_frac +0,008 (ns), hot_z_med −0,030 | `OnTap_…`, `GiaiThich_…` (chưa sửa) |
| X02 | "Bổ sung thật sự chỉ xuất hiện sau khi fine-tune"; "fusion không thêm được vật nóng TG bỏ sót" | Sai với R1/R2: TherA-B không fine-tune đã cho +0,129 người. Câu cũ chỉ đúng cho F1–F4 | Fusion_2Vong §8 |
| X03 | "Lấy cạnh TherA" | Chưa từng được số liệu ủng hộ (K1) | các tài liệu cũ |
| X04 | night152-clean = 136 | = 98 | các tài liệu cũ |
| X05 | "TherA chưa thấy MSRS" | R2T2 chứa 1.340 cặp MSRS, split "Train". Con số này > 1.083 ảnh của MSRS-train [P V03] | các tài liệu cũ |
| X06 | "night152 không dùng để chọn gì" | Giả thuyết bổ sung được rút ra từ night152 (Phase 6) | BaoCao §2 |
| X07 | Thời gian TherA 31 s + VLM 15 s ≈ 45 s/ảnh; "~5 giờ GPU/domain" | Chờ V02 | BaoCao §3.4, §7; KeHoach §6 |
| X08 | Mỗi domain có ≥ 30 ảnh dev, chọn α*, τ, t* trên dev | Domain nhỏ (40–96 cặp): tham số cố định hoặc leave-one-domain-out (LODO); MSRS chỉ dùng tham số cố định hoặc chuyển từ domain khác | KeHoach §3, §4, §5 |
| X09 | Lịch 11–14/12 | Thay bằng lịch checkpoint ở §9 | KeHoach §7 |
| X10 | Khung bài 7 mục | Theo khung thầy: Abstract / Intro / Methodology / Experiment & Result / Conclusion; 10 seed → mean ± std; biểu đồ error bar | KeHoach §9 |
| X11 | Bước tiếp theo: trung bình TG + FV; kiểm chứng trên M3FD | Ngoài phạm vi: fusion chỉ dùng TG + TherA không fine-tune; M3FD chưa có dữ liệu | BaoCao §8 |
| X12 | Chú thích "in đậm = tốt nhất cột" | Bảng 2 không có ô nào in đậm | BaoCao bảng 2 |
| X13 | F0 (Phase 5) dùng như baseline TG | Baseline TG chuẩn là TG 256 px gốc (DISTS 0,195, không phải 0,203) [P V01] | Fusion_2Vong bảng 4 |
| X14 | Thiếu trích dẫn | Bổ sung: Everaert et al., *Exploiting the Signal-Leak Bias in Diffusion Models*, WACV 2024 (cơ sở của dark init); Tang et al., PIAFusion, Information Fusion 83–84:79–92, 2022 (nguồn MSRS); De Vita & Belagiannis, WACV 2025 (thay bản arXiv 2412.00205) | KeHoach §10 |
| X15 | "TherA ổn định giữa các seed" | Chưa có số liệu. Không dùng cho tới khi có kết quả nhiều seed | handoff §2 |

## 7. Câu hỏi mở, giao cho CP0

| Mã | Câu hỏi | Ảnh hưởng |
|---|---|---|
| V01 | F0 khác TG (DISTS 0,203 so với 0,195; LPIPS 0,247 so với 0,240): do resample 256→480→256 hay do nguyên nhân khác? | Chọn baseline trong bài |
| V02 | Thời gian thật mỗi ảnh của TherA, VLM (theo ảnh và lúc nạp model), TG | Chi phí, lịch GPU, yêu cầu 10 seed |
| V03 | R2T2-MSRS (1.340 cặp) có chứa ảnh nào thuộc night152 hoặc MSRS-test không? | Rò rỉ phía TherA trên tập chính |
| V04 | dev night30 lấy từ đâu? Có trùng night152 hoặc MSRS-train không? | Tính hợp lệ của Phase 5 |
| V05 | z̄ được tính từ những ảnh nào? | Rò rỉ test; chuyển sang domain khác |
| V06 | F4 vòng 2 có chọn lại tham số trên dev không? | Mô tả Phase 5 |
| V07 | DECISIONS/TEST_LOG nằm ở đâu, mục cuối là gì? Nội dung D20 có khớp §2 không? | Đăng ký trước |
| V08 | Split MSRS trên đĩa (train/test, số ảnh); ThermalGen dùng split nào; night152 và clean98 được tạo ra sao | Bảng rò rỉ |
| V09 | Embedding VLM có phụ thuộc seed không? Có cache không? | Chi phí nhiều seed |
| V10 | Code định nghĩa hot_frac, hot_z_med, hot_precision, false_hot | Mục Phương pháp của bài |
| V11 | Code recall: điều kiện "nóng trong GT", lõi/vành, ánh xạ lớp người/xe | Adapter bbox |
| V12 | Nguồn số FV (bảng 27/11), số seed, có dùng dark init không | Bảng tham chiếu |
| V13 | `fusion_region.py`: tone-match có đúng công thức §3 không; mặt nạ tính trên S hay S′ | Mô tả R1 |
| V14 | Trên máy đã có dữ liệu nào trong datasets.csv; csv ghi "Registered test domain" (LLVIP) và "acquired and evaluated" (M3SVD): ai làm, kết quả ở đâu | Chọn 2 CSDL |
| V15 | Cấu hình sampler của TherA (scheduler, số bước, CFG, timestep đầu) và của ThermalGen (số bước, CFG, có ngẫu nhiên theo seed không) | E5, E6, nhiều seed |
| V16 | Các commit có email cá nhân (chỉ liệt kê, không rewrite) | Repo đang public |
| V17 | Các số đánh dấu [F\*] ở §3–§4 có khớp file gốc không | Nâng [F\*] lên [F] |

## 8. Bộ dữ liệu (theo datasets.csv của thầy) và đề xuất chọn ≥ 2 CSDL

**Bảng tổng hợp.** Hai cột "TG/TherA đã thấy" lấy từ handoff và supplement TherA; cần CP0 xác nhận.

| Bộ | Số cặp (csv) | Góc nhìn | Đêm | Nhãn | Căn chỉnh (csv) | TG đã thấy | TherA (R2T2) đã thấy | License | Đề xuất |
|---|---|---|---|---|---|---|---|---|---|
| MSRS | 291 (csv); máy có bộ đầy đủ | lái xe | night152 / clean98 | segmentation | tác giả đã loại cặp lệch rõ | train (test 361 giữ ngoài?) [P V08] | 1.340 cặp "Train" [P V03] | chưa có license rõ; chỉ dùng nghiên cứu | **CSDL 1** |
| KAIST | 96 cặp test, 6 sequence, mirror lấy mẫu 1 Hz | lái xe | chỉ một phần (test đêm thường là set09–11) [P V14] | bbox người (mirror có hay không?) [P V14] | beam-splitter, tốt | train 8.643 | train 6.457 | CC BY-NC-SA 4.0 | **CSDL 2** |
| LLVIP | 48 (47 sạch) | CCTV | toàn bộ | bbox người | tốt; phụ thuộc theo site | train; test giữ ngoài | **toàn bộ 15.488, kể cả test** | phi thương mại, cấm dùng nhận dạng danh tính | Domain phụ (nếu kịp), báo riêng với cờ rò rỉ TherA |
| M3SVD | 30 clip MP4 | ? | ? | ? | đồng bộ theo NXB; có nén/enhance | không | không | chưa rõ | Không dùng làm chính (ảnh hưởng codec) |
| VTUAV | 96 cặp, 6 sequence test | UAV | ? | bbox tracking 1 đối tượng | căn khung đầu cố định; sai lệch còn lại chưa kiểm | không | R2T2 không nhắc; có VTMOT | CC BY-NC 4.0 | Chỉ khi thầy đồng ý, phụ lục |
| SegFly | 40 cặp, scene_09 | aerial | ? | có lẽ segmentation | bản xem trước, 1 scene | không | không | CC BY-NC-SA 4.0 | Chỉ khi thầy đồng ý, phụ lục |
| Delft OSM (Isaac Sim) | dựng cảnh | mô phỏng | — | — | ảnh nhiệt là proxy tổng hợp | — | — | ODbL | Chỉ định tính / demo, **không tính metric** |
| Loại | ThermalGen-Dataset (bị chặn), Caltech Aerial (508 GB, chưa tải), DroneVehicle (chưa phát hành), FLIR / M3FD (chưa tải), HIT-UAV (chỉ có ảnh nhiệt) | | | | | | | | |

**[X] Đề xuất cũ "MSRS + KAIST-đêm" đã bị thay (cập nhật 12/12, 03:20).** Lý do: người dùng bỏ giới hạn góc mặt đất, và chuẩn rò rỉ được sửa lại như sau.

**Chuẩn rò rỉ mới:**
- Chỉ loại ở **mức ảnh**: ảnh test không được nằm trong dữ liệu train của mô hình nguồn.
- Không loại một bộ chỉ vì mô hình đã train trên split train của bộ đó. Bộ như vậy được gắn nhãn **in-distribution**.
- Bộ mà cả hai mô hình chưa thấy được gắn nhãn **zero-shot**.

**Ứng viên mới, cần kiểm (CP0 kê dữ liệu trên máy; CP1 tải nếu người dùng duyệt):**

| Bộ | Nhãn | TG | TherA |
|---|---|---|---|
| FMB-đêm | segmentation | zero-shot | zero-shot |
| M3FD-đêm | bbox, có lớp lamp | test 840 giữ ngoài | zero-shot |
| KAIST test-đêm | khoảng 797 ảnh, bbox | in-distribution | in-distribution |
| FLIR-aligned test-đêm | bbox | test giữ ngoài | zero-shot |
| RGBT-CC dark | 1.017 cặp, nhãn điểm | zero-shot | zero-shot |
| LLVIP test | — | test giữ ngoài | **rò rỉ ảnh**; chỉ dùng làm đối chứng rò rỉ |

**Đề xuất chốt:** MSRS (đã có) + **FMB-đêm** + **M3FD-đêm**. Nếu FMB có dưới 100 ảnh đêm thì thay bằng KAIST test-đêm. Danh sách chốt sẽ ghi vào v1.1 sau CP0.

## 9. Kế hoạch checkpoint (Claude Code triển khai, gửi zip ở mỗi mốc)

| CP | Thời điểm | Nội dung | GPU |
|---|---|---|---|
| **CP0** | T7 12/12, sáng | Đối chiếu ledger với file gốc, trả lời V01–V17, kê dữ liệu trên máy, tạo `FROZEN\v1` kèm SHA256. Không tải gì, không chạy model | Không |
| CP1 | T7 12/12, tối | Pipeline đa domain (config cho từng domain, adapter bbox); luật E1–E4 và E7 trên MSRS với tham số cố định (D21); đo thời gian thật (V02); bắt đầu hàng đợi nhiều seed qua đêm | Có |
| CP2 | CN 13/12, tối | KAIST-đêm: chuẩn bị dữ liệu, bảng rò rỉ, sinh TG + B nhiều seed, chạy E0–E4 và E7; chọn tham số LODO | Có |
| CP3 | T2 14/12, tối | Kết quả 10 seed (mean ± std) và CI bootstrap; E5/E6 nếu kịp; hình error bar; bảng cuối | Có |
| Mốc 1 | T3 15/12 | Báo cáo .docx kết quả fusion | — |
| Mốc 2 | T4–T6 16–18/12 | Khung bài báo theo 5 mục của thầy | — |

**Ước tính 10 seed** (tạm dùng 29,3 s/ảnh, chờ V02 xác nhận):
- 9 seed B thêm trên clean98: khoảng 7,2 giờ GPU.
- KAIST 150 ảnh × 10 seed: khoảng 12,2 giờ GPU.
- TG: không đáng kể.
- Nếu V02 cho ra số 31 s + 15 s, phải giảm xuống còn 5 seed hoặc dùng tập con.

**Quy ước zip ở mọi CP:**
- Tên file: `W:\RGB2Thermal\checkpoints\CP<n>_<YYYYMMDD-HHMM>.zip`, dung lượng ≤ 25 MB.
- Nội dung:
  - `REPORT.md`;
  - `tables\*.csv`;
  - `per_image\*.csv`;
  - `figures\*.png` (≤ 6 hình);
  - `DECISIONS_diff.md`, `TEST_LOG_diff.md`;
  - `MANIFEST.sha256`;
  - `env.txt` (phiên bản gói, git HEAD).
- Không đưa ảnh dataset hay ảnh sinh hàng loạt vào zip, chỉ hình ghép minh họa.
