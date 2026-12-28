# Phần ghi nối thêm vào P4\P6\DECISIONS.md ở CP2

## D26 — TG style TARDAL (7) cho FMB, phân tích độ nhạy (13/12/2026)

- **Lý do (có trước khi xem kết quả style 7):** D-c (D23) tìm thấy 27 khung FMB trùng hoàn toàn với M3FD, tức cùng hệ camera. Style 10 (MSRS) theo D23 không có căn cứ domain.
- **Cách làm:** TG style 7, CFG 2, NFE 20, seed 42–51 trên tập đánh giá FMB của D23 (175 ảnh, ZS 146). Toàn bộ luật D24 chạy lại với TG7 làm nguồn TG (B′ = tone_match(B, TG7)).
- **Báo cáo:** cả hai pipeline (TG10 theo D23 là mốc chính đã đăng ký; TG7 là phân tích độ nhạy). Không thay mốc chính.

## D27 — Phân tích cơ chế và biến thể khám phá (13/12/2026)

- **(a) Cơ chế.** Phân rã blob nóng (giả và thật) thành TG-only, B-only, both. Đo tỉ lệ còn sống trong R2, E1 α 0,3/0,7, E2c-R2. Đo biên độ z của các vật TG bỏ sót. Đo tỉ lệ false hot nằm trên đèn. Đây là phân tích khám phá, trên MSRS 10 seed.
- **(b) R2-sym:** tone-match cả hai nguồn về tham chiếu (μ_ref, σ_ref) = trung bình của (μ, σ) hai nguồn, theo từng ảnh, rồi lấy trung bình 0,5:0,5.
- **(c) E1 với α = 0,4 cố định**, chọn trên MSRS (domain phát triển).
- (b) và (c) được báo cáo như khám phá trên MSRS, FMB và M3FD-N (các domain đã chạm). Chỉ KAIST (nếu có, D28) là kiểm định xác nhận cho (b) và (c).
