# Phase 3 — downstream perception (FLIR + YOLO11s)

- **Câu hỏi:** detector train trên nhiệt thật giữ được bao nhiêu hiệu năng khi thay ảnh thật bằng ảnh ThermalGen (L/2, CFG 4, Euler-20)?
- **Nguồn sự thật:** `reports/MOC_THUC_NGHIEM_PHASE_3_DOWNSTREAM_PERCEPTION.md` (run `phase3_20261001T173922Z`).
- **Kết quả:** mAP50 giảm từ 0.433 xuống 0.132 (giữ 30.6%); mAP50-95 giảm từ 0.226 xuống 0.061 (giữ 26.8%).
- `scripts/`: pipeline `phase3/*.py` và `LESSONS.md`. Test nằm ở `../code/thermalgen_scripts/tests/`.
- **Không đưa lên repo:** checkpoint detector, ảnh tổng hợp, dataset YOLO, nhãn `.txt` theo ảnh, prediction JSON của pilot.