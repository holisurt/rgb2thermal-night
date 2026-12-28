# Phần ghi nối CP6 và CP6b

## DECISIONS.md

## D34 — CP6: baseline AVG và sweep α của TAB-Fuse (ghi 23/12/2026 02:37, trước khi chạy)

**CP6.** Bổ sung theo góp ý trước khi nộp bài. Các tập ảnh này đã được xem nhiều lần, nên đây là phép so sánh bổ sung, không phải kiểm chứng độc lập.
(a) AVG = (T + B)/2, mọi seed có đủ hai nguồn. Báo mức trung bình và hiệu ghép cặp với TAB-Fuse, ThermalGen, TherA cho PR, r, DISTS, FHR, PSNR, CI 95 % như D25. Nếu CI chứa 0 thì ghi "không khác biệt có ý nghĩa". Nếu AVG tốt hơn TAB-Fuse ở metric hay setting nào thì báo đúng như vậy.
(b) Sweep α của TAB-Fuse trên 11 mức, seed 42–43. J là trung bình của PR, r, DISTS, FHR sau khi chuẩn hóa min–max theo từng setting. Báo α đạt J cao nhất dù có bằng 0.5 hay không, kèm bản không có DISTS, bỏ lần lượt từng setting và bootstrap trên setting.
(c) Dừng lúc 18:00 ngày 23/12/2026. Chỉ dùng cặp (cấu hình, seed) có đủ mọi ảnh. Sweep thiếu bất kỳ tag nào thì không tính J.

## D35 — CP6b: sweep α của TAB-Fuse đủ seed (ghi 23/12/2026 02:37, trước khi chạy)

**CP6b.** Mở rộng sweep α của TAB-Fuse sang seed 44–51 theo yêu cầu người dùng. Công thức, 11 mức α, metric, cách tính J và tiêu chí giữ nguyên như CP6.
Quy tắc chọn số cho bài: nếu tới 06:00 ngày 24/12/2026 mọi tag có đủ seed (LLVIP 2, các tag khác 10) thì bài dùng bản đủ seed. Nếu thiếu ở bất kỳ tag nào thì bài dùng bản seed 42–43 của CP6. Quy tắc này không phụ thuộc vào kết quả. Nếu hai bản cho α tốt nhất khác nhau thì báo cả hai.

Tình trạng lúc ghi: CP6 chưa chạy. Việc 1 (AVG) và việc 2 (sweep seed 42–43) của CP6 đều chưa có kết quả nào, nên chưa có kết quả nào được xem.

## TEST_LOG.md

| 42 | 2026-12-23 02:37 (ghi trước khi chạy), CP6 (D34), CPU | MSRS, FMB (TG7, TG10), M3FD-N, KAIST-N, LLVIP-N | TEST_LOG #42 — **CP6.** Bổ sung theo góp ý trước khi nộp bài. Các tập ảnh này đã được xem nhiều lần, nên đây là phép so sánh bổ sung, không phải kiểm chứng độc lập. (a) AVG = (T + B)/2, mọi seed có đủ hai nguồn. Báo mức trung bình và hiệu ghép cặp với TAB-Fuse, ThermalGen, TherA cho PR, r, DISTS, FHR, PSNR, CI 95 % như D25. Nếu CI chứa 0 thì ghi "không khác biệt có ý nghĩa". Nếu AVG tốt hơn TAB-Fuse ở metric hay setting nào thì báo đúng như vậy. (b) Sweep α của TAB-Fuse trên 11 mức, seed 42–43. J là trung bình của PR, r, DISTS, FHR sau khi chuẩn hóa min–max theo từng setting. Báo α đạt J cao nhất dù có bằng 0.5 hay không, kèm bản không có DISTS, bỏ lần lượt từng setting và bootstrap trên setting. (c) Dừng lúc 18:00 ngày 23/12/2026. Chỉ dùng cặp (cấu hình, seed) có đủ mọi ảnh. Sweep thiếu bất kỳ tag nào thì không tính J. | MỚI: AVG, TAB_a0.1–0.4 và 0.6–0.9 (trong bộ nhớ); CŨ: ảnh TG, TherA-B, CSV CP1–CP5; không sinh ảnh | có | **Không**: công thức, α, seed, metric cố định trước khi chạy |
| 43 | 2026-12-23 02:37 (ghi trước khi chạy), CP6b (D35), CPU | MSRS, FMB (TG7, TG10), M3FD-N, KAIST-N, LLVIP-N | TEST_LOG #43 — **CP6b.** Mở rộng sweep α của TAB-Fuse sang seed 44–51 theo yêu cầu người dùng. Công thức, 11 mức α, metric, cách tính J và tiêu chí giữ nguyên như CP6. Quy tắc chọn số cho bài: nếu tới 06:00 ngày 24/12/2026 mọi tag có đủ seed (LLVIP 2, các tag khác 10) thì bài dùng bản đủ seed. Nếu thiếu ở bất kỳ tag nào thì bài dùng bản seed 42–43 của CP6. Quy tắc này không phụ thuộc vào kết quả. Nếu hai bản cho α tốt nhất khác nhau thì báo cả hai. Tình trạng lúc ghi: CP6 chưa chạy. Việc 1 (AVG) và việc 2 (sweep seed 42–43) của CP6 đều chưa có kết quả nào, nên chưa có kết quả nào được xem. | MỚI: TAB_a* seed 44–51 (trong bộ nhớ); CŨ: ảnh TG, TherA-B; không sinh ảnh | có | **Không**: quy tắc chọn số cho bài cố định trước khi chạy |
