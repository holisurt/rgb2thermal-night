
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
