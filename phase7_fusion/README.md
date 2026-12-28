# Phase 7: fusion ThermalGen + TherA (TAB-Fuse), CP0–CP6

Mã, báo cáo và số liệu của phần fusion. Số kết quả nằm trong các báo cáo được dẫn dưới đây, README này không chép lại.

## Sơ đồ thư mục

| Thư mục | Nguồn trong workspace | Nội dung |
|---|---|---|
| `p5_region_fusion/` | `P4\P5\fusion*`, `P4\P5\results\fusion_*` | chọn luật fusion trên tập dev, fusion theo vùng, kết quả đánh giá |
| `docs/` | `P4\P6` | `DECISIONS.md` (các quyết định D…), `TEST_LOG.md` (đăng ký trước, đánh số #…) |
| `cp1_cp3/` | `P4\P7` | mã (`tools/`), số liệu từng ảnh và từng vật (`eval*/`), thống kê (`stats*/`), bảng chốt (`final/`) |
| `cp4/` | `P4\P8` | CP4a, CP4b |
| `cp5/` | `P4\P9` | CP5 |
| `cp6/` | `P4\P10` | CP6, CP6b |
| `checkpoints/` | `checkpoints` | báo cáo CP0–CP3, `RUN_STATUS.md`, `DATA_PROVENANCE.md` |
| `audit/` | `audit` | script và log kiểm tra |
| `frozen/` | `FROZEN` | các bản đóng băng số liệu v1, v2 và bản nháp v2, v3 |
| `other/` | `P4\thera_pid_kit`, `P4\P5\logs`, thư mục gốc | script `fuse*`/`fusion*`, log và báo cáo fusion theo vùng |
| `data/` | `data\FMB_v2`, `M3FD_v2`, `KAIST_v2`, `LLVIP_v2` | danh sách ảnh đánh giá, cụm cảnh, nhãn ngày/đêm, thống kê nhãn và sha256; không có ảnh hay annotation gốc |
| `paper_analysis/` | `TABFuse_ICISN2027_V15_RESEARCH_ARCHIVE.zip` (`analysis/`, `config/`) | script và số liệu cho bảng, hình của bài báo; cấu hình thí nghiệm. `calibration_splits_seed0.npz` không kèm theo: chạy `analysis/selection_baselines.py` với seed 0 (mặc định) để tạo lại cùng các phép chia; script tạo chúng trong bộ nhớ, không ghi ra file `.npz` |

## Các CP và báo cáo

| CP | Nội dung | Báo cáo |
|---|---|---|
| Trước CP0 | fusion theo vùng trên MSRS đêm | `other/REPORT_fusion_region_2026-12-11.md` |
| CP0 | kiểm lại số liệu, kiểm kê và chuẩn bị dữ liệu | `checkpoints/CP0_REPORT.md` |
| CP1 | dữ liệu đêm FMB, M3FD; so các luật fusion | `checkpoints/CP1_REPORT.md` |
| CP2 | cơ chế, baseline cho FMB, thêm seed | `checkpoints/CP2_REPORT.md` |
| CP3 | xác nhận trên KAIST đêm, chốt số liệu và hình | `checkpoints/CP3_REPORT.md` |
| CP4a | kiểm pipeline ThermalGen trên KAIST; quy tắc chọn không cần GT | `cp4/CP4a_REPORT.md` |
| CP4b | chạy phần kiểm pipeline còn lại của CP4a | `cp4/CP4b_REPORT.md` |
| CP5 | đủ seed; kiểm trên LLVIP đêm | `cp5/CP5_REPORT.md`, `cp5/V2_REPORT.md` |
| CP6 | baseline AVG và sweep α | `cp6/CP6_REPORT.md` |
| CP6b | sweep α đủ seed | `cp6/CP6b_REPORT.md` |

## Đã bỏ khỏi branch

- Ảnh dataset, ảnh sinh ra và mọi hình có chứa chúng (montage, contact sheet, hình định tính). Chỉ giữ biểu đồ thuần.
- Dataset, annotation gốc và danh sách file của kho bên thứ ba.
- Weights, tensor (`.pt`, `.npz`), cache VLM, `__pycache__`, file zip, PDF.
- File đánh dấu và log phụ: `.done`, `.err`, `.jsonl`, `.sha256`, file không có đuôi.

## Lưu ý

- Thư mục `figs` ở bản gốc được đổi tên thành `figures`. Đường dẫn trong báo cáo và script vẫn là đường dẫn của workspace gốc (`W:\RGB2Thermal\P4\...`), nên script không chạy thẳng từ đây.
- Tên tài khoản Windows trong đường dẫn đã thay bằng `USER`. Những file đó, kể cả file trong `frozen/`, có sha256 khác với bản gốc và manifest gốc.
