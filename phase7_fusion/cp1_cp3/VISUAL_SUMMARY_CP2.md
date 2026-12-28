# VISUAL_SUMMARY_CP2 — đọc hình CP2 (13/12/2026)

Hình ở `P4\P7\figures\cp2\` (cùng thư mục trong zip); 7 hình (≤ 14). Mọi ảnh ghép chỉ được tạo trong bộ nhớ, không lưu hàng loạt. Montage chọn ảnh theo quy tắc cố định, không chọn tay.

1. **mech_survival.png** (C1, MSRS 10 seed). Cột = tỉ lệ đơn vị blob còn sống theo nhóm TG-only / B-only / both, cho 4 luật, kèm CI 95%. Trái: blob giả; phải: blob thật.
   - Trong R2 (cột xanh dương), blob đơn nguồn còn khoảng 0,33 (giả) và 0,50 (thật); blob "both" còn 0,80 và 0,98.
   - E1 α 0,3/0,7 giữ blob đơn nguồn của nguồn được tăng trọng số.
   - E2c-R2 nâng B-only giả lên 0,50: đó là chỗ false_hot tăng.
2. **mech_amplitude.png** (C1b). Mỗi điểm là một (vật TG bỏ sót × seed). Trục x: z trong B′; trục y: z trong R2.
   - Đường khớp qua gốc có hệ số 0,78 (không phải 0,5).
   - Các điểm xanh (B′ bắt) phần lớn vẫn nằm trên ngưỡng 0,25 trong R2 (77%). Phần rơi xuống là các vật có z_B′ sát ngưỡng.
3. **mech_example.png** (C1, minh họa). 3 ảnh MSRS (names[::33], seed 42).
   - Viền đỏ: blob giả của TG, B′ và R2. Cột 3: đơn vị TG-only (cam), B-only (xanh dương), both (xanh lá) trên GT.
   - R2 giữ blob giả "both" và bỏ phần lớn blob đơn nguồn.
   - Đơn vị được vẽ sau khi dilate 3 px nên trông lớn hơn blob.
4. **montage_fmb_tg7.png** (C3). 5 ảnh FMB (names[::35], seed 42): RGB, GT, TG10, TG7, B, R2(TG10), R2(TG7).
   - TG10 tối và mất cấu trúc; TG7 gần tông GT. R2(TG10) bị kéo tối theo TG10; R2(TG7) giữ tông và vật nóng.
   - Ảnh 00438: TG7 tạo nền cây sáng, B tối hơn; R2(TG7) nằm giữa.
5. **forest_alldomains.png** (C5). Δ so với TG (CI 95%) của R2, E2c-R2, B, R2-sym, E1 α 0,4 trên MSRS, FMB-ZS/ALL (TG10 và TG7) và M3FD-N, ở 3 panel recall người / pearson / false_hot.
   - Trên MSRS và FMB (cả hai style), R2 và R2-sym nằm bên phải 0 ở recall. Trên M3FD-N (đối chứng rò rỉ), mọi luật nằm bên trái.
   - B có pearson vượt TG10 rất xa trên FMB, nhưng chỉ ngang TG7.
6. **alpha_curve_all.png** (C5). Đường E1 α (mean ± sd theo seed) cho MSRS, FMB-ALL TG10, FMB-ALL TG7, M3FD-N.
   - MSRS và FMB-TG7 có đỉnh pearson ở α 0,4–0,6. FMB-TG10 tăng đơn điệu về phía B. M3FD-N giảm đơn điệu (TG chép GT).
   - Hình dạng đường phụ thuộc nguồn nào mạnh hơn.
7. **when_fusion_helps.png** (C5). Mỗi điểm là một domain/pipeline. Trục x: chênh lệch chất lượng hai nguồn (B − TG); trục y: Δ của R2 so với nguồn tốt hơn.
   - Pearson: R2 hơn nguồn tốt hơn chỉ khi |pearson(B) − pearson(TG)| nhỏ (MSRS −0,08; FMB-TG7 +0,02). Khi chênh lệch lớn (FMB-TG10 +0,34; M3FD-N −0,13), R2 thua nguồn tốt hơn.
   - Recall: R2 ≥ nguồn tốt hơn ở MSRS và FMB, thua ở M3FD-N.
