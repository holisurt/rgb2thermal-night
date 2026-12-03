# Phase 4 (CP1–CP3) — ThermalGen / TherA / PID trên MSRS đêm

- **Protocol C1:** crop vuông giữa ảnh ở độ phân giải gốc. Mỗi model chạy ở độ phân giải riêng. Khi đánh giá, mọi output và GT được chuyển sang xám và resize 256 BICUBIC chung (`present_2026-10-27_README.md`).
- **Nguồn sự thật:** `CP1_SETUP_REPORT.md`, `CP2_PID_REPORT.md`, `CP3_DIAG_REPORT.md`.
- **Kết quả (n = 182 ảnh đêm):** ThermalGen PSNR 25.73 / FID 70.0; TherA 10.64 / 147.9; PID 6.47 / 224.6.
- PID đã bị loại khỏi dự án. Output PID vẫn nằm trong `results/`; cách tải lại PID xem `../THIRD_PARTY.md`.