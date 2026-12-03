# Phase 2A — generalization trên ảnh Wikimedia (không có GT)

> **TRẠNG THÁI: HUMAN REVIEW PENDING.** Phần tự động đã đóng băng v1.0 ngày 2026-09-30. Giả thuyết H1–H7 chưa được kết luận cho tới khi chủ dự án tự chấm theo rubric (append-only). `results/human_evaluation/phase2_human_review_owner01.csv` hiện chỉ chứa **đánh giá sơ bộ của AI**, chưa được chấp nhận làm bằng chứng.

- **Nguồn sự thật:** `results/PHASE2A_V1_FREEZE.md` và `reports/MOC_THUC_NGHIEM_PHASE_2_GENERALIZATION.md` (log thực thi). Protocol đầy đủ nằm ở `../docs/reports/MOC_THUC_NGHIEM_PHASE_2_GENERALIZATION.md`.
- 175 ảnh (5 điều kiện × 35), Euler-20, CFG 2, style MSRS.
- `results/human_evaluation/`: manifest, template rubric, ATTRIBUTION.csv.
- **Không đưa lên repo:**
  - ảnh nguồn, ảnh dự đoán, contact sheet;
  - cache API (`source_registry/api_snapshots`, `phase2_commons_candidates.json`). Digest của chúng ghi trong FREEZE.md.
- Email đã che: SHA256 của 2 manifest trong repo khác bản đóng băng (xem `../THIRD_PARTY.md`).