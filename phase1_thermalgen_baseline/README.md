# Phase 1 — baseline ThermalGen (1.1 model scaling, 1.2 CFG, 1.3 solver)

- **Câu hỏi:** chất lượng thay đổi thế nào theo kích thước model, CFG và solver/NFE?
- **Nguồn sự thật:**
  - 1.2: `../docs/reports/MOC_THUC_NGHIEM_1_2_CFG_ABLATION.md` (đọc mục POST-AUDIT CORRECTION trước).
  - 1.3: `reports/MOC_1_3_FINAL_REPORT.md` (kết quả 3 seed) và `../docs/reports/MOC_THUC_NGHIEM_1_3_SAMPLING_ABLATION.md` (protocol, Stage 0).
- **Kết quả:**
  - XL/2, MSRS, CFG 2: FID 49.93 ± 0.10.
  - Chọn Euler-20 (NFE thật 20) cho MSRS, FLIR, Boson.
- `scripts/`: các `eval_*` của dự án. Chúng import code ThermalGen upstream; upstream không có trong repo này.
- `results/`: `cfg_ablation/` (JSON/CSV theo dataset + multi-seed), `sampling_steps/` (từng sweep: `results_full.json`, `results_summary.csv`, manifest mẫu), `benchmark_msrs/`.