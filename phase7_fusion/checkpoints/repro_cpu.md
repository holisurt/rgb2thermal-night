# repro_cpu (CP0+ A3, 12/12/2026): tái lập trên CPU

Mọi job chạy trên CPU, `CUDA_VISIBLE_DEVICES=''`, ưu tiên IDLE. Script gốc giữ nguyên; wrapper nằm trong `audit\tools\` (`a3_run.ps1`, `a3_compare.py`, `a3b_d20.py`, `a3b_imgcmp.py`). Kết quả ghi vào `audit\repro_eval`, `audit\repro_d20`. Không ghi đè file cũ nào.

| Bước | Việc làm | So với | Kết quả | max \|diff\| | PASS |
|---|---|---|---|---|---|
| A3a | diag_eval_v2 (256, tol 2, CPU, `--no-kid`) cho ThermalGen, NIGHT + dk (A), VLM night + dk (B) trên night152 | `P5\results\night152_hotprec\summary.json` và `P5\fusion_region\step0_check\summary.json` | 243 số mỗi file, cùng tập ảnh | 2,643e-09 (ThermalGen.lpips) | **PASS** (≤ 1e-6) |
| A3c | Chạy lại A3a lần 2 trên 20 ảnh | Lần 1 | 60 dòng, 2.160 ô CSV giống từng ký tự | 0 | **PASS** |
| A3b-1 | `fusion_region.py gen`: sinh lại R1-A, R1-B, R2-A, R2-B và mask-A, mask-B (152 ảnh mỗi loại) | `P5\fusion_region\img\*` | 912/912 ảnh giống bit | 0 | **PASS** |
| A3b-2 | diag_eval (4 cấu hình), p6_objects_v2, p6_objects_paired (10 cặp, B = 2000), analyze, render_tables | `P5\fusion_region\analysis.json` (mọi số, kể cả CI; bootstrap seed 0) | 1.612 trường số; 0 trường lệch > 1e-6; 0 trường thiếu | 3,170e-09 | **PASS** |
| A3b-3 | `tables.md` sinh lại | `P5\fusion_region\tables.md` | giống từng byte | — | **PASS** |

**Kết luận:** kết quả D20 (ledger §4.4–4.7) tái lập hoàn toàn trên CPU từ ảnh đã đóng băng. Sai khác ≤ 3,2e-09 là nhiễu số thực của DISTS/LPIPS trên CPU.

Log: `audit\a3_log.txt`, `audit\a3_compare.md`, `audit\repro_d20\compare_d20.md`, `audit\a3b_imgcmp.log`.

Ghi chú TEST_LOG: A3 chỉ chạy lại các eval đã có trên night152 (test), không sinh mô hình mới và không chọn tham số. Không mở mục TEST_LOG riêng; lý do ở CP0_REPORT §8.
