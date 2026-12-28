# Fusion theo vùng ThermalGen + TherA (không fine-tune), night152, 2026-12-11

**Kết luận ngắn:** theo 4 tiêu chí đăng ký trước, chỉ **R2-B** (trung bình TG + VLM night + dk đã chuẩn hóa tông) **có ích**, trên cả night152 và night152-clean. **R1 (ghép theo vùng blob nóng) không hơn R2** ở recall người (−0,007, CI chứa 0). R1 lại kém R2 rõ ở pearson, hot_frac, hot_precision và điểm nóng giả (+2,7 blob/ảnh). R1-B trượt vì điểm nóng giả tăng +3,0 blob/ảnh: mặt nạ lấy mọi blob của TherA, gồm cả blob giả. Nguồn A (NIGHT + dk) không giúp được gì: cả R1-A lẫn R2-A đều trượt.

Đăng ký trước: `P4\P6\DECISIONS.md` mục **D20** (`P4\P5\DECISIONS.md` không tồn tại). TEST_LOG: `P4\P6\TEST_LOG.md` **#28**. Output: `P4\P5\fusion_region\`. Script: `P4\thera_pid_kit\fusion_region.py` (mới). Không xóa file, không commit, không chạy mô hình, không dùng GPU.

## Bước 0: kiểm tra số liệu: KHỚP

`diag_eval_v2.py` chạy lại (256 px, tol 2, CPU) cho TG, A, B trên night152 rồi so với `P5\results\night152_hotprec\summary.json`. Ở pearson, hot_frac, hot_precision, false_hot_per_img và DISTS (mean và hai đầu CI), sai khác lớn nhất là **2,2e-16**. Mọi cột khác cũng ≤ 2,2e-16. Chi tiết: `fusion_region\step0_compare.md`.

## Giá trị tuyệt đối, night152 (n = 152; recall theo vật thể: GT-hot gồm 295 người, 41 xe)

| | pearson | hot_frac | hot_z_med | hot_prec | false_hot/ảnh | DISTS | LPIPS | PSNR | SSIM | mEF1-s | kept | leak | hall | lost | độ sáng | rec người | rec xe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TG | 0,568 | 0,585 | 0,410 | 0,631 | 3,25 | 0,195 | 0,240 | 25,80 | 0,734 | 0,640 | 0,783 | 0,097 | 0,120 | 0,415 | 16,98 | 0,505 | 0,634 |
| A (NIGHT+dk) | 0,325 | 0,447 | 0,220 | 0,521 | 6,94 | 0,258 | 0,355 | 21,38 | 0,547 | 0,590 | 0,669 | 0,126 | 0,204 | 0,252 | 22,61 | 0,386 | 0,561 |
| B (VLM+dk) | 0,450 | 0,578 | 0,327 | 0,568 | 5,83 | 0,225 | 0,296 | 23,57 | 0,608 | 0,635 | 0,667 | 0,130 | 0,203 | 0,204 | 15,79 | 0,580 | 0,659 |
| R1-A | 0,536 | 0,584 | 0,360 | 0,558 | 7,01 | 0,199 | 0,262 | 25,22 | 0,722 | 0,622 | 0,780 | 0,099 | 0,121 | 0,407 | 17,49 | 0,525 | 0,634 |
| R2-A | 0,543 | 0,623 | 0,410 | 0,655 | 4,17 | 0,213 | 0,267 | 26,06 | 0,715 | 0,637 | 0,748 | 0,108 | 0,144 | 0,385 | 16,98 | 0,529 | 0,683 |
| R1-B | 0,568 | 0,624 | 0,399 | 0,587 | 6,25 | 0,193 | 0,250 | 25,53 | 0,727 | 0,638 | 0,783 | 0,098 | 0,120 | 0,406 | 17,40 | 0,627 | 0,683 |
| **R2-B** | **0,604** | **0,682** | **0,486** | **0,691** | 3,55 | 0,201 | 0,245 | **26,49** | 0,733 | **0,663** | 0,759 | 0,102 | 0,139 | 0,376 | 16,97 | **0,634** | **0,805** |

Bảng tương tự cho night152-clean nằm ở `fusion_region\tables.md`.

## So theo cặp, night152 (Δ [CI 95%]; theo ảnh: bootstrap 2000; recall: cluster bootstrap 2000 theo ảnh)

| cặp | Δ rec người | Δ rec xe | Δ pearson | Δ hot_frac | Δ hot_prec | Δ false_hot | Δ DISTS | Δ PSNR |
|---|---|---|---|---|---|---|---|---|
| R1-B − TG | **+0,122 [+0,075, +0,175]** | +0,049 [−0,103, +0,195] | −0,000 [−0,010, +0,010] | +0,039 [+0,011, +0,064] | −0,043 [−0,074, −0,011] | **+3,00 [+2,55, +3,46]** | −0,002 [−0,004, −0,000] | −0,27 [−0,39, −0,17] |
| R2-B − TG | **+0,129 [+0,074, +0,183]** | +0,171 [+0,000, +0,324] | **+0,036 [+0,023, +0,049]** | +0,097 [+0,068, +0,127] | +0,061 [+0,026, +0,096] | +0,30 [−0,10, +0,72] | +0,006 [+0,003, +0,009] | +0,69 [+0,56, +0,82] |
| R1-B − B | +0,047 [+0,000, +0,100] | +0,024 [−0,140, +0,170] | +0,118 [+0,098, +0,139] | +0,046 [+0,012, +0,079] | +0,019 [−0,006, +0,045] | +0,42 [+0,01, +0,78] | −0,032 [−0,038, −0,027] | +1,96 [+1,71, +2,23] |
| R2-B − B | +0,054 [+0,007, +0,103] | +0,146 [+0,028, +0,265] | +0,154 [+0,138, +0,169] | +0,105 [+0,078, +0,133] | +0,123 [+0,092, +0,156] | −2,28 [−2,76, −1,82] | −0,024 [−0,029, −0,019] | +2,92 [+2,65, +3,20] |
| **R1-B − R2-B** | −0,007 [−0,044, +0,030] | −0,122 [−0,263, +0,000] | **−0,036 [−0,044, −0,029]** | −0,058 [−0,081, −0,038] | −0,104 [−0,130, −0,078] | **+2,70 [+2,30, +3,13]** | −0,008 [−0,011, −0,005] | −0,96 [−1,08, −0,85] |
| R1-A − TG | +0,020 [−0,017, +0,060] | +0,000 [−0,156, +0,149] | −0,032 [−0,041, −0,024] | −0,002 [−0,023, +0,018] | −0,073 [−0,105, −0,042] | +3,76 [+3,27, +4,24] | +0,004 [+0,002, +0,006] | −0,58 [−0,71, −0,48] |
| R2-A − TG | +0,024 [−0,035, +0,077] | +0,049 [−0,143, +0,222] | −0,025 [−0,038, −0,011] | +0,038 [+0,011, +0,063] | +0,025 [−0,004, +0,053] | +0,92 [+0,57, +1,30] | +0,018 [+0,015, +0,022] | +0,26 [+0,12, +0,40] |
| R1-A − A | +0,139 [+0,073, +0,206] | +0,073 [−0,139, +0,275] | +0,211 [+0,187, +0,236] | +0,137 [+0,102, +0,173] | +0,033 [+0,008, +0,058] | +0,07 [−0,42, +0,51] | −0,059 [−0,066, −0,053] | +3,84 [+3,33, +4,43] |
| R2-A − A | +0,142 [+0,092, +0,191] | +0,122 [−0,064, +0,302] | +0,219 [+0,202, +0,237] | +0,176 [+0,148, +0,207] | +0,137 [+0,106, +0,169] | −2,77 [−3,36, −2,15] | −0,045 [−0,051, −0,039] | +4,69 [+4,19, +5,25] |
| R1-A − R2-A | −0,003 [−0,052, +0,046] | −0,049 [−0,194, +0,073] | −0,008 [−0,018, +0,003] | −0,040 [−0,061, −0,017] | −0,098 [−0,119, −0,077] | +2,84 [+2,43, +3,24] | −0,014 [−0,018, −0,011] | −0,85 [−0,99, −0,70] |

Đủ mọi cột (LPIPS, SSIM, mEF1-stretch, c_lost) và bản night152-clean: `fusion_region\tables.md`. Theo vật thể: `fusion_region\objects_paired\summary.md`.

## Tỉ lệ trần đạt được (recall người)

Recall hợp = tỉ lệ người GT-hot được TG **hoặc** S bắt. Số hợp khớp bảng trong prompt.

| cấu hình | night152: TG → cấu hình / hợp | tỉ lệ | night152-clean: TG → cấu hình / hợp | tỉ lệ |
|---|---|---|---|---|
| R1-A | 0,505 → 0,525 / 0,654 | 0,14 | 0,492 → 0,519 / 0,630 | 0,20 |
| R2-A | 0,505 → 0,529 / 0,654 | 0,16 | 0,492 → 0,503 / 0,630 | 0,08 |
| R1-B | 0,505 → 0,627 / 0,722 | **0,56** | 0,492 → 0,646 / 0,740 | **0,62** |
| R2-B | 0,505 → 0,634 / 0,722 | **0,59** | 0,492 → 0,652 / 0,740 | **0,64** |

## 4 tiêu chí (so với TG)

| cấu hình | (1) Δ rec người ≥ +0,05, CI > 0 | (2) cận dưới CI Δ pearson ≥ −0,01 | (3) Δ DISTS ≤ +0,01 | (4) Δ false_hot ≤ +1,5 | **night152** | **night152-clean** |
|---|---|---|---|---|---|---|
| R1-A | ✗ / ✗ | ✗ / ✗ | ✓ / ✓ | ✗ / ✗ | không | không |
| R2-A | ✗ / ✗ | ✗ / ✗ | ✗ (+0,018) / ✗ (+0,015) | ✓ / ✓ | không | không |
| R1-B | ✓ / ✓ | ✗ (−0,0102, sát ngưỡng) / ✓ (+0,000) | ✓ / ✓ | ✗ (+3,00) / ✗ (+2,60) | **không** | **không** |
| R2-B | ✓ / ✓ | ✓ (+0,023) / ✓ (+0,038) | ✓ (+0,006) / ✓ (+0,003) | ✓ (+0,30) / ✓ (−0,18) | **CÓ** | **CÓ** |

(ô = night152 / night152-clean)

Kết luận không đổi chiều giữa hai tập. Chỉ tiêu chí (2) của R1-B đổi: trượt trên night152 với cận dưới −0,0102, cách ngưỡng 0,0002, nhưng đạt trên clean. Dù vậy R1-B vẫn trượt ở cả hai tập vì tiêu chí (4).

## Đọc kết quả

- **Mượn vật nóng có tác dụng, nhưng phải dùng nguồn B.** Với B, cả R1 và R2 đều lấy được khoảng 56–64% phần trần recall người (+0,12–0,16). Với A, mức lấy được chỉ 8–20% và CI chứa 0.
- **Cổng vùng (R1) không thêm gì so với trung bình (R2).** Recall người như nhau. R1 dán nguyên các blob của TherA, gồm cả blob giả (B có 5,8 blob giả/ảnh so với 3,25 của TG), nên điểm nóng giả tăng +3,0 blob/ảnh. R2 pha 50% với TG nên phần lớn blob giả không còn vượt ngưỡng: false_hot chỉ +0,3, hot_precision còn tăng +0,06.
- **R2-B hơn cả hai nguồn** ở pearson, hot_frac, hot_precision, PSNR và mEF1-stretch. Đây là hiệu ứng ensemble của hai ước lượng có sai số khác nhau. Cái giá: DISTS +0,006 và c_hall +0,02 (cạnh ảo tăng nhẹ), vẫn trong ngưỡng.
- R2-B cần chạy cả hai mô hình khi sinh ảnh, cộng bước trích VLM. Luật ghép không dùng GT hay nhãn.

## Ảnh ghép

`P4\P5\fusion_region\montage_R_B.png`: các cột là RGB | GT | TG | B | mặt nạ m(B) | R1-B | R2-B. Mỗi hàng là một ảnh (00024N, 00838N, 01004N, 01114N). Ô nhiệt giãn tông theo p1–p99 GT của hàng; mặt nạ hiển thị nguyên 0–1.

![montage](P4/P5/fusion_region/montage_R_B.png)

## Thời gian, phần chưa làm, sai lệch so với prompt

- **Thời gian:** 02:18–02:35, khoảng 17 phút (hạn 90). Làm đủ 5 bước, không bỏ bước nào.
- **Sai lệch và diễn giải:**
  1. Quyết định ghi ở `P4\P6\DECISIONS.md` (D20) và TEST_LOG ở `P4\P6\TEST_LOG.md` (#28), vì `P4\P5\DECISIONS.md` không có và P6 là bộ đang dùng.
  2. Thứ tự: R1-B, R2-B, R1-A và R2-A được sinh và đánh giá trong cùng một lần chạy (mỗi lần CPU chỉ mất vài phút), không tách thành hai bước.
  3. diag_eval chạy với `--no-kid --no-baselines` trên CPU, nên không báo KID. Bản cũ `night152_hotprec` cũng là CPU, vì vậy Bước 0 khớp tuyệt đối. Paired theo ảnh tính từ `per_image.csv` của hai lần chạy (Bước 0 cho TG/A/B, `eval` cho 4 cấu hình) bằng đúng `struct_eval.boot_ci` (2000 lần, seed 0) mà `--pair` dùng.
  4. "Nới 3 px" = dilate một lần với kernel elip 7×7. Gaussian σ = 2 áp trên mặt nạ nhị phân đã nới, sau đó clip về [0, 1]. Ảnh ghép được làm tròn thành uint8 PNG 256 px; với ảnh 256 px, `load_gray` không resize nữa.
  5. Tiêu chí (3) và (4) xét trên ước lượng điểm của Δ, vì prompt không nói dùng CI. Tiêu chí (1) dùng Δ recall và CI theo vật thể (cluster bootstrap).
  6. `p6_objects_v2.py` và `p6_objects_paired.py` không sửa code; output được trỏ vào `P5\fusion_region\` bằng `--out-name ..\..\P5\fusion_region\…`. p6_objects_paired dùng bootstrap 2000, giống prompt; bảng F1 của p6_objects_v2 dùng 1000, không đưa vào tiêu chí.
- **Lưu ý:** night152 là tập report và không có tập kiểm chứng riêng. Không có tham số nào được chọn theo night152; R2-B là mốc đã đăng ký trước, không phải cấu hình được chọn sau khi xem kết quả.
