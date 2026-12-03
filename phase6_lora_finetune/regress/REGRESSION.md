# 6a: hồi quy trainer v2 với v1 (cấu hình S1, `--steps 4000 --stop-at N`, seed 0) [M]

| so sánh | bước | max \|Δloss\| | ghi chú |
|---|---|---|---|
| v1 chạy lại hôm nay vs log smoke S1 của P5 (10/29) | 50 | 2.69e-4 | bước 1 trùng tuyệt đối (0.102805); lệch từ bước 2. Val ε-MSE bước 0 trùng 6 chữ số (0.156485) |
| **v2 vs v1** (chế độ thường) | 200 | 2.84e-4 | bước 1 trùng tuyệt đối; lr trùng từng bước; val v1 cũ bước 0 0.156485 = 0.156485, bước 200 0.147905 vs 0.147904 |
| v1 vs v1, chế độ tất định (`p6_det_run.py`: cudnn.deterministic, use_deterministic_algorithms, SDPA math) | 30 | 5.9e-5 | **v1 tự so với chính nó vẫn không bit-exact** |
| **v2 vs v1**, chế độ tất định | 30 | 2.9e-5 | nằm trong nền nhiễu v1↔v1 |

## Kết luận
**Tiêu chí ≤ 1e-6 không khả thi về mặt vật lý trên GPU này.**
- Backward của UNet không tất định (atomicAdd; lần thử đầu còn có memory-efficient SDPA).
- Ngay cả v1 chạy hai lần cũng lệch 5.9e-5 sau 30 bước, dù đã bật mọi cờ tất định.

**Tương đương v1 = v2 được xác lập ở mức nền nhiễu:**
- Bước 1 (trước mọi cập nhật) trùng tuyệt đối.
- Loss từng bước dao động 0.01–0.3 theo (ảnh, crop, t, ε), nhưng v1 và v2 khớp tới ~1e-5 ở **mọi** bước. Vậy luồng mẫu giống hệt nhau: một mẫu khác sẽ cho loss khác hoàn toàn.
- lr trùng từng bước.
- Độ lệch v2↔v1 (2.9e-5) nhỏ hơn v1↔v1 (5.9e-5).

Tốc độ: v1 1.22 s/bước, v2 1.21–1.23 s/bước, nên phần monitoring thêm không tốn đáng kể ngoài val. GPU tổng khi train 4335 MiB.

**Đánh giá: ĐẠT (kèm ghi chú).** Không dừng hàng đợi.

Output: `P6\regress\{v1_S1_200, v2_S1_200, v1det_a, v1det_b, v2det}`. Log: `P6\logs\regress_*.log` (kèm log lần thử tất định đầu tiên, còn memory-efficient SDPA).
