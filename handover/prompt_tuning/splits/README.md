# splits/: danh sách stem (không có ảnh)

Mỗi file có một stem MSRS mỗi dòng (ví dụ `00008N`; ảnh là `<stem>.png`), sắp xếp tăng dần. Sinh bằng `scripts/export_splits.py` từ các file đã commit trong repo; `--check` để so lại.

| file | n | nguồn MSRS | nguồn trong repo | vai trò (RULES.md §1) |
|---|---|---|---|---|
| `train_night.txt` | 517 | train, đêm | `phase5_thera_diagnosis/C1/splits/train_night.txt` | train LoRA, z̄ |
| `val30_night.txt` | 30 | train, đêm (rời train_night) | `phase5_thera_diagnosis/C1/splits/splits.json` | **dev cho prompt** |
| `night182.txt` | 182 | test, đêm | `phase4_model_comparison/protocol_C1/msrs/manifest_c1.json` (`cond == night`) | = night152 ∪ night30_dev |
| `night30_dev.txt` | 30 | test, đêm | = night182 − night152 | dev của nhánh fusion |
| `night152.txt` | 152 | test, đêm | `phase4_model_comparison/protocol_C1/msrs/manifest_night152.json` | report |
| `night152_clean.txt` | 98 | test, đêm | `phase6_lora_finetune/night152_clean/night152_clean.json` (`keep`) | report, bảng chính (D5) |

- Split MSRS dùng là split chính thức của bộ dữ liệu: `train/` (1083 ảnh: 547 đêm, 536 ngày) và `test/` (361 ảnh: 182 đêm, 179 ngày). Nguồn số: `splits.json`, `manifest_c1.json`.
- Luật chọn val30: `round(i·(nN − 1)/(k − 1))`, i = 0..29, trên các stem đêm của train đã sắp xếp (`splits.json`, `val30_rule`). night30 dùng cùng luật trên night182 (`prep_c1.py` dòng 85); `make_night152.py` lấy night152 = night182 − night30.
- Danh sách 54 ảnh bị loại khỏi night152-clean kèm lý do: `phase6_lora_finetune/night152_clean/night152_clean_drop.txt` và `phase6_lora_finetune/cpu/neardup/neardup.csv`.
