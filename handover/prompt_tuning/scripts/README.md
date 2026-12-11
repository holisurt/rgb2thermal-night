# scripts/

Script chạy thật **đã có trong repo** và được tham chiếu tại chỗ, không copy (tránh hai bản lệch nhau). Thư mục này chỉ chứa 4 script nhỏ viết cho bàn giao. Script mới không sửa script nào của repo và không cần sửa import: script nào gọi code của kit thì gọi qua đường dẫn `code/thera_kit/...`.

## Script dùng lại từ repo (không sửa)

| việc | file | ghi chú |
|---|---|---|
| sinh ảnh TherA (+ dark init, + LoRA, + cache VLM theo ảnh) | `code/thera_kit/thera_infer_lora.py` | `--init-mean`, `--reference-cache` hoặc `--cache-dir`, `--seed`, `--names`; dùng `infer_custom.py` của TherA không sửa |
| TherA gốc (code upstream) | `<THERA_ROOT>/infer_custom.py` + `code/thera_kit/patch_thera.py` | `thera_infer_lora.py` không có `--init-mean` cho kết quả trùng từng byte (đã kiểm 2026-12-11) |
| feature TherA-VLM theo ảnh (4-bit) | `code/thera_kit/extract_vlm_cache.py` | env VLM riêng; `--prompt`, `--skip-existing` (kiểm sha256) |
| z̄ (latent mean) | `code/thera_kit/latent_mean.py` | `--ir-dir C1/train_night/ir_all` |
| crop C1, split | `code/thera_kit/prep_c1.py`, `make_night152.py`, `make_splits_p5.py` | lệnh: INSTALL.md §5 |
| đánh giá ảnh | `code/thera_kit/diag_eval_v2.py` (+ `struct_eval.py`, `eval_common.py`) | pearson, hot_frac, hot_z_med, hot_precision, false_hot_per_img, DISTS, LPIPS, PSNR, SSIM, mEF1 / mEF1-stretch, edge 3-way (`c_kept/leak/hall/lost`), `--pair A:B` (bootstrap 2000) |
| đánh giá theo vật thể | `code/thera_kit/p6_objects_v2.py` | recall / FP rate người, xe, xe đạp; cột `clean`; CPU |
| paired theo vật thể | `code/thera_kit/p6_objects_paired.py` | cluster bootstrap theo ảnh, 2000 lần |
| bảng tổng hợp P6 | `code/thera_kit/p6_paired.py`, `p6_final.py` | đường dẫn của workstation; tham khảo cách dựng bảng |
| lệnh mẫu (Linux/Docker) | `docker/scripts/{extract_vlm,infer,eval,prepare_data}.sh` | |

## Script mới (bàn giao)

| file | việc | đã kiểm |
|---|---|---|
| `run_config.py` | chạy một `configs/*.json`: trích VLM (nếu có) rồi `thera_infer_lora.py`; output `<config>/<phiên bản>/seed<k>`; từ chối ghi đè output và cache của prompt khác; ghi `_handover_run.json` | smoke test 2026-12-11 với R0, R1, R3 (INSTALL.md §6) |
| `build_results_baseline.py` | sinh `RESULTS_BASELINE.md` + `results/baseline_256.csv` từ CSV trong repo; tự tính lại 108 giá trị từ `per_image.csv` / `per_object_v2.csv` để kiểm | sai khác ≤ 2.1e-14 |
| `export_splits.py` | sinh `splits/*.txt` từ manifest / split đã commit; `--check` để so | khớp thư mục ảnh của workstation |
| `check_data.py` | kiểm một thư mục ảnh đã dựng có đúng stem của một split (và đúng 480×480) | chạy trên dữ liệu workstation: OK; phép thử âm: MISMATCH |

Chạy từ gốc repo, ví dụ `python handover/prompt_tuning/scripts/run_config.py configs/R1_thera_night_darkinit.json --help`.
