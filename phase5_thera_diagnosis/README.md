# Phase 5 — chẩn đoán TherA

- **Câu hỏi:** vì sao TherA cho ảnh quá sáng trên MSRS đêm, và sửa được lúc inference không?
- **Nguồn sự thật:** `AUDIT_THERA_TRAIN.md`, `CORE_SANITY.md`, `P1_REPORT.md`, `P1b_REPORT.md`, `P2_REPORT.md`, `P2b_REPORT.md`, `P2c_REPORT.md`, `P3_REPORT.md`, `TEST_LOG.md`.
- **Phát hiện:** tín hiệu rò ở t ≈ 991 (terminal SNR ≠ 0). **Khởi tạo tối** (z̄ của tập train) sửa được lỗi này (pearson trên night152 +0.26). Thêm VLM 2c giúp tiếp. Fusion với ThermalGen thì không.
- **Split:** `C1/splits/` (train_night 517, val30_night 30, train_day 536; không trùng với test).
- Hàng đợi LoRA cuối tuần (S1–S8) **không bao giờ chạy**. P6 thay bằng B0.