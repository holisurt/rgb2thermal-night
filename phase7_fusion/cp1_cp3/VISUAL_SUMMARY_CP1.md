# VISUAL_SUMMARY_CP1 (13/12/2026)

Montage: mỗi hàng dùng chung một dải hiển thị cho mọi cột (p1–p99 của GT), nên chênh tông giữa các cột là thật. Mọi hình nằm ở `P4\P7\figures\cp1\` (PNG, cạnh dài ≤ 1600 px). Phần "đọc hình" chỉ mô tả những gì thấy được. Số liệu và CI nằm trong `CP1_REPORT.md` và `P4\P7\stats\`.

1. **montage_msrs.png.** 4 ảnh cũ (00024N, 00838N, 01004N, 01114N) và 2 ảnh ngẫu nhiên seed 0 (01037N, 01098N), seed 42. Cột: RGB | GT | TG | B | R2 | E2c-R2 | mặt nạ E2c.
   - TG thường làm mờ hoặc bỏ người nhỏ ở xa (00838N, 01004N). B vẽ người rõ nhưng nền sáng và nhiều chi tiết giả hơn (01114N).
   - R2 và E2c-R2 nhìn gần như nhau. Mặt nạ E2c chỉ phủ vài blob nhỏ, nên E2c-R2 khác R2 rất ít.
2. **montage_m3fdN.png.** 6 ảnh M3FD-N ngẫu nhiên seed 0, seed 42.
   - **TG gần như chép lại GT**: mây, mặt tiền nhà, xe buýt giống tới chi tiết (03899, 03887). Điều này khớp với việc M3FD nằm trong train của TG (D23: rò rỉ).
   - B có phong cách khác (nền tối hơn, tương phản cao). R2 kéo ảnh TG về phía B nên mất phần "chép".
3. **montage_fmb.png.** 6 ảnh FMB ngẫu nhiên seed 0, seed 42. Mỗi hàng dùng cùng một dải hiển thị cho mọi cột, lấy theo p1–p99 của GT.
   - TG (style MSRS) ra ảnh rất tối, chỉ còn vài cạnh. B gần GT hơn hẳn về bố cục và vật nóng (xe 00604, người 01019), dù tông khác.
   - R2 và E2c-R2 tối vì B được tone-match theo TG. Mặt nạ E2c bắt được xe và người ở 00604, 00986.
4. **winloss_msrs.png.** 6 ảnh R2/E2c-R2 cải thiện nhiều nhất so với TG (trái) và 6 ảnh tệ nhất (phải). Xếp theo Δrecall người rồi Δpearson, trung bình 10 seed; ảnh hiển thị là seed 42.
   - Bên trái: TG bỏ người ở xa hoặc người ngồi, fusion giữ lại được (00838N, 00914N).
   - Bên phải: mức tụt nhỏ hơn hẳn (Δrecall ≤ −0,2). Đó là ảnh có người lớn mà TG đã bắt tốt, và lấy trung bình làm giảm tương phản của họ (00984N, 00730N).
5. **crops_msrs.png.** Seed 42, crop quanh người.
   - Trái: 12 người TG bỏ sót mà R2 bắt được. Phải: tất cả 5 trường hợp ngược lại.
   - Ở các ca R2 bắt được, TG thường cho người mờ hoặc lẫn nền. Ở 5 ca ngược lại, R2 làm người tối đi vì B tối ở đó.
6. **alpha_curve.png.** E1, đường α từ 0 (TG) đến 1 (B′). MSRS: mean ± sd qua 10 seed; domain mới: seed 42.
   - MSRS: pearson đạt đỉnh ở α ≈ 0,4; recall người phẳng trong khoảng α 0,4–0,7; false_hot thấp nhất ở α 0,2–0,3; DISTS tăng đều theo α.
   - M3FD-N: recall, pearson và DISTS tốt nhất ở α ≈ 0–0,1 (TG gần GT); false_hot thấp nhất ở α 0,2–0,4.
   - FMB và FMB-ZS: pearson và recall tăng gần đơn điệu theo α (B tốt hơn TG); false_hot thấp nhất ở α ≈ 0,8; DISTS gần như phẳng (ảnh tối do tone-match theo TG).
   - Ba domain có α tốt nhất khác nhau rõ rệt.
7. **ens_k_msrs.png.** E7, MSRS: TG-ens-k, B′-ens-k và R2-k với k = 1, 2, 4, 10.
   - R2-k cao hơn TG-ens-k ở mọi k, cả về recall người lẫn pearson.
   - TG-ens-k tăng recall rất ít và dừng ở khoảng 0,55. R2-1 (2 mẫu) vượt TG-ens-10 (10 mẫu) về recall.
8. **forest_msrs.png.** Δ so với TG (3 cột trái) và so với R2 (3 cột phải), CI 95 %. Đỏ = headline E2c-R2.
   - So với TG, phần lớn luật có Δrecall > 0.
   - So với R2, gần như mọi luật E2/E3/E4/E6 nằm bên phải 0 ở false_hot và bên trái hoặc quanh 0 ở recall. Chỉ các điểm E1 α 0,1–0,4 nằm bên trái 0 ở false_hot.
9. **errbar_msrs_10seed.png.** TG, B, R2, E2c-R2: mean ± sd qua 10 seed.
   - sd nhỏ (pearson ±0,003; recall người ±0,015–0,026), nên thứ hạng TG < B < R2 ổn định qua các seed.
   - E2c-R2 có false_hot cao hơn R2 (4,19 so với 3,51).
10. **strata_msrs.png.** Recall theo tầng, gộp vật × seed: kích thước người (tertile), gần đèn (< 10 px), TG bắt / bỏ sót.
    - R2 cao nhất ở nhóm người nhỏ và nhóm gần đèn.
    - Ở nhóm TG bỏ sót, B bắt lại nhiều nhất (0,53), R2 0,42. Ở nhóm TG bắt được, R2 giữ 0,92.
11. **da_sheet_FMB_1.png, da_sheet_M3FD_1.png.** Sheet nhãn D-a mẫu (48 ô RGB 160 px).
    - Nhiều ảnh FMB "chạng vạng" (T) có Y_med thấp, giống ảnh đêm. Đây là nguồn 3 FP của logistic.
    - Ở M3FD, ảnh đêm thật ít và tập trung theo cụm.
12. **dc_overlap_sheet_inl25.png.** 24 cặp FMB↔M3FD điểm cao nhất và 12 cặp gần ngưỡng (ngưỡng inlier 25).
    - 24 cặp đầu là cùng khung (chồng gần khít).
    - Trong các cặp gần ngưỡng có 2 DUP thật (00117↔01168, 00118↔01170) và 1 SCENE có vẻ dương tính giả (train/00974↔01258).
13. **dc_overlap_sheet.png.** Cùng sheet ở ngưỡng đăng ký 40 (để so sánh).
