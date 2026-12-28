# CP5 — chỉ mục tài liệu (dành cho người đọc hoặc Claude kiểm)

Nên đọc theo thứ tự sau. Mọi đường dẫn tính từ gốc `W:\RGB2Thermal`, giống đường dẫn bên trong zip.

| # | file | nội dung |
|---|---|---|
| 1 | `P4/P9/CP5_REPORT.md` | báo cáo CP5, 8 mục: tóm tắt, seed, thay đổi #40, E7 cặp rời, V3, hình, lệch so với prompt, SAC |
| 2 | `P4/P9/V2_REPORT.md` | V2 LLVIP-N: H9–H12, E7, V3 kiểm trên V2 |
| 3 | `P4/P9/TG_STYLE_MAP.md` | mục bổ sung: style id ThermalGen, LLVIP = 5; có dòng mã nguồn và sha256 |
| 4 | `P4/P9/final/TABLES_FINAL_v3.md` | bảng T1–T6 v3 có cột v2, danh sách thay đổi, E7 cặp rời |
| 5 | `P4/P9/final/changes_vs_v2.csv` | mọi kết luận "đổi" và con số "dịch đáng kể" theo #40 |
| 6 | `P4/P9/final/T1…T6_*.csv` | bảng số đầy đủ |
| 7 | `P4/P9/stats/e7_pairs.csv`, `P4/P9/v3/*` | E7 theo D32; V3 đủ seed (`verdict_v3_fullseeds.json`) |
| 8 | `P4/P9/v2/*` | số liệu V2 (`v2_verdict.json`, `v2_hypotheses.csv`, `v2_e7.csv`, `v2_levels.csv`) |
| 9 | `P4/P9/figs/*.png` và `.pdf` | 8 hình, 300 dpi |
| 10 | `P4/P9/registry_appended_cp5.md` | bản sao D32, D33, TEST_LOG #40–#41 (đăng ký trước khi có dữ liệu) |
| 11 | `FROZEN/v3_draft/FROZEN_LEDGER_v3_draft.md`, `MANIFEST.sha256` | sổ cái mọi con số kèm nguồn; manifest của bản đóng băng nháp v3 |
| 12 | `P4/P9/seed_inventory.csv`, `P4/P9/gpu_progress_cp5.csv`, `P4/P9/g_cp5_log.txt`, `audit/cp5/auto_log.txt` | kiểm kê seed, nhật ký GPU và CPU |
| 13 | `P4/P7/CHANGELOG.md`, `checkpoints/RUN_STATUS.md`, `checkpoints/DATA_PROVENANCE.md` | nhật ký thay đổi, trạng thái, nguồn dữ liệu |
| 14 | `P4/P9/stats/<tag>/*.csv`, `P4/P9/eval/llvipN*/…` | số liệu chi tiết theo từng domain |
| 15 | `P4/P9/tools/*.py`, `*.ps1` | mã CP5; các script P7 chỉ được import, không bị sửa |
| 16 | `data/LLVIP_v2/eval_set.csv`, `audit/cp5/downloads.csv`, `audit/cp5/llvip_files.csv` | tập đánh giá LLVIP-N, nguồn tải, sha256 từng file |

**Không có trong zip:** ảnh dữ liệu (MSRS, FMB, M3FD, KAIST, LLVIP), ảnh sinh ra, dataset, weights, venv, secret hay email. Ảnh duy nhất là các hình trong `P4/P9/figs/`.

**Các giai đoạn trước:** v2 đã đóng băng ở `FROZEN/v2`, gói CP3 nằm ở `checkpoints/CP3_*.zip`, CP4a/b ở `checkpoints/CP4*.zip`.
