## 8. Hình (bản cuối CP3)

Mọi hình ở `P4\P7\final\figs\`, mỗi hình có PNG 300 dpi và PDF (vector). Cả bộ dùng một bảng màu (categorical, thứ tự cố định: màu theo domain, không theo hạng), chữ ≥ 7,5 pt, nhãn tiếng Anh. Tôi đã kiểm từng hình bằng mắt sau khi có số KAIST cuối; các lỗi bố cục đã sửa được ghi trong CHANGELOG.

| hình | nội dung | ghi chú |
|---|---|---|
| **F_qual** | hàng MSRS, FMB-TG7, KAIST-N, M3FD-N × cột RGB, GT, TG, B, R2, E8 | ảnh chọn theo luật cố định: seed 42, ngẫu nhiên seed 0 trong số ảnh có ≥ 1 người nóng (`F_qual_picks.json`). Thang hiển thị = p1–p99 của GT theo hàng. Cột E8 là **κ = 3 (khám phá)** vì κ\* = ∞ cho cột giống hệt R2 |
| **F_seeds** | recall người, pearson, false_hot theo từng seed: TG, B, R2 × 5 domain | chấm = 1 seed; đen = mean ± sd |
| **F_forest** | Δ so với TG (recall, pearson, false_hot, DISTS) của B, R2, E2c-R2, E8_k3 × 7 domain/pipeline | CI bootstrap theo ảnh hoặc cụm |
| **F_mechanism** | tỉ lệ sống trong R2 của blob giả và thật, theo nhóm TG-only / B′-only / both × 5 domain | §5 |
| **F_when** | trục x: g = B − TG (pearson, recall); trục y: R2 − nguồn tốt hơn | **KAIST-N là ngôi sao "prediction test"**. Đã sửa chú giải che điểm M3FD-N |
| **F_alpha** | E1(α) với α 0…1 × 4 metric × 5 domain | đã chuyển chú giải xuống dưới (trước đó đè lên đường) |
| **F_ens** | E7 trên MSRS: TG-ens-k, B′-ens-k, R2 của ensemble k, k = 1, 2, 4, 10 | |
| (C4) `figures/cp3/nearthr_msrs` | vật sát ngưỡng: bị rơi và được giữ | §6 |
| (D28) `figures/cp3/kaist_contact.png` | contact sheet kiểm tra căn chỉnh và nhãn KAIST | §3.1 |
