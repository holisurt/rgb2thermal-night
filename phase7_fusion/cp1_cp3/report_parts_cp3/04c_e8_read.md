
**Đọc.**
- E8_k3 **không hơn R2 ở domain nào**. Tiêu chí 5 (i) trượt ở cả 7 domain/pipeline; (ii) đạt, nghĩa là E8 không làm hỏng pearson, DISTS hay recall.
- Δfalse_hot luôn **dương**: +0,04 (M3FD-N) đến +0,27 (FMB-ZS TG7) blob/ảnh (KAIST-N +0,26). Δrecall người ≤ +0,004.
- Kết luận cho bài báo: phục hồi blob đơn nguồn theo cổng biên độ chỉ đổi thêm blob giả lấy gần như không recall. Điều này khớp với cơ chế ở §5 và §6.
- Số đầy đủ (mọi metric, p Holm của họ "D29 exploratory"): `final/T3_rules_vs_R2.csv`.
