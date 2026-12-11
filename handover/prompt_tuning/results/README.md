# results/: chỉ số của các run chuẩn (không có ảnh)

`baseline_256.csv`: bảng tổng hợp (sinh bởi `scripts/build_results_baseline.py`). Mỗi dòng gồm (tập, cấu hình), mean + CI 95% của 8 metric chính, hot_z_med, mEF1-stretch, recall người / xe, độ lệch chuẩn giữa 3 seed (chỉ FV), và **đường dẫn nguồn**.

Các CSV theo ảnh / theo vật thể **đã nằm trong repo** nên không copy lại:

| cấu hình | per_image.csv (256 px) | per_object_v2.csv |
|---|---|---|
| ThermalGen, TherA + dk, TherA-B v1 (VLM v1 + dk) | `phase6_lora_finetune/n152/FV_s0/eval_{full,clean}_256/per_image.csv` (eval GPU, P6) · `phase5_thera_diagnosis/results/night152_hotprec/per_image.csv` (eval CPU, P5, chỉ night152 đầy đủ) | `phase6_lora_finetune/cpu/objects_v2_final/per_object_v2.csv` (cột `clean`) |
| TherA gốc (NIGHT, khởi tạo chuẩn) | `phase6_lora_finetune/final/eval_extra_{full,clean}_256/per_image.csv` · `phase5_thera_diagnosis/results/night152_hotprec/per_image.csv` | như trên (`TherA_NIGHT`) |
| FV (3 seed LoRA) | `phase6_lora_finetune/n152/FV_s{0,1,2}/eval_{full,clean}_256/per_image.csv` | như trên (`FV_s0`, `FV_s1`, `FV_s2`) |
| dev val30_night, 6 biến thể prompt × khởi tạo | `phase5_thera_diagnosis/results/val30_darkinit_ab/per_image.csv` | không có |
| bảng tổng hợp P6 | `phase6_lora_finetune/final/main_table.csv`, `objects_final.csv`, `paired_main.csv` | |

Tên model trong các CSV: `ThermalGen`, `TherA_NIGHT` (gốc), `TherA_NIGHT_darkinit`, `TherA_VLM4b_night_darkinit` (= TherA-B v1), `TherA_VLM4b_orig[_darkinit]` (chỉ val30), `FV_s{k}`.
