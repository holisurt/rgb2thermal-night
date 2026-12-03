# thera_pid_kit — Phase 4 (protocol C1): TherA + PID + ThermalGen anchor

| File | Chạy ở đâu | Việc |
|---|---|---|
| prep_c1.py | local (CPU) | Center-square crop MSRS test + FLIR-361 → `C1/<ds>/{rgb_all,ir_all,rgb_night,rgb_day,rgb_night30}` + `manifest_c1.json` |
| patch_thera.py | local | Thêm `--skip-existing`, `--per-image-seed`, `_timing.csv` vào TherA `infer_custom.py` |
| patch_pid.py | Colab | Sửa import Lightning mới + `--seed`, `--skip-existing`, `_timing.csv` cho PID |
| run_local.ps1 | local | `-Block setup|smoke|A|B|C|D|eval` |
| PID_C1_colab_T4.ipynb | Colab T4 | Setup PID, smoke, MSRS-C1, FLIR-C1, seeds |
| eval_common.py | local | PSNR/SSIM/LPIPS/FID/KID, cùng 1 evaluator cho cả 3 model |
| struct_eval.py | local | Tầng A/C/D: SSIM, MS-SSIM, GMSD, DISTS, mEF1, kept/leak/hall/lost (+dark/dim/lit), seed stability |

Đã kiểm thử trong sandbox: patch áp dụng sạch trên commit hiện tại của TherA và PID (compile OK);
prep_c1.py + struct_eval.py chạy đúng trên dữ liệu tổng hợp (model "leaky" bị bắt đúng leak≈0.48 ở vùng sáng).
Chưa chạy được trên GPU: eval_common.py, nhánh torch của struct_eval.py, notebook PID, run_local.ps1.
