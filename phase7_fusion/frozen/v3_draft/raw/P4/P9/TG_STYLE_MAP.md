# Mục bổ sung: ánh xạ style id của ThermalGen (chú trọng LLVIP)

Ghi lúc 2026-12-16, CP5. Mục này chỉ đọc mã nguồn ThermalGen trong `W:\RGB2Thermal\ThermalGen`; không chạy gì và không sửa gì.

## 1. Style id lấy từ đâu

1. `GenericDataloader.py:51` gọi `load_datasets_config(train_dataset_names)`, hàm này đọc `configs/datasets/<tên>.yml` cho từng bộ dữ liệu.
2. Ở dòng 113, 124 và 139, `dataset_index = *_datasets_cfg[tên].dataset_index`. Như vậy nhãn lấy từ file yml của chính bộ dữ liệu.
3. `generic_preprocess` (dòng 228–233) trả về bộ ba `(rgb, thermal, dataset_index)`. `dataset_index` chính là nhãn lớp, hay "style", mà mô hình SiT có điều kiện được học.
4. Đối chứng: `thermalgen_demo.py:177` và dòng 191 dùng `* 7  # class labels for M3FD (Refer to configs/datasets)`.

**Hệ quả:** style id **không** phải vị trí trong danh sách `train_datasets`. Ví dụ, KAIST đứng thứ 12 trong danh sách (vị trí 11 nếu đếm từ 0), nhưng có `dataset_index: 14`.

## 2. Bảng `dataset_index` (đọc từ `configs/datasets/*.yml`)

| index | bộ dữ liệu | index | bộ dữ liệu |
|---|---|---|---|
| 0 | Boson_night | 12 | Multispectral_mir |
| 1 | BosonPlus_day | 13 | Multispectral_nir |
| 2 | BosonPlus_night | **14** | **KAIST** |
| 3 | DJI_day | 15 | METU |
| 4 | Caltech | 16 | tno |
| **5** | **LLVIP** | 17 | roadscene |
| 6 | NII_CU | 18 | SMOD_day |
| **7** | **TARDAL (M3FD)** | 19 | SMOD_night |
| 8 | Freiburg_day | 20 | OSU |
| 9 | Freiburg_night | 21 | FLIR |
| **10** | **MSRS** | 22 | AVIID |
| 11 | Multispectral_fir | | |

Dữ liệu dùng để train mô hình sit_l2_concat có 16 bộ, theo `configs/train/sit_cond/sit_l2_concat.yml`: BosonPlus_day, DJI_day, Boson_night, BosonPlus_night, Caltech, LLVIP, NII_CU, TARDAL, Freiburg_day, Freiburg_night, MSRS, KAIST, SMOD_day, SMOD_night, FLIR, AVIID. Ở LLVIP (vị trí 5) và MSRS (vị trí 10), vị trí trong danh sách tình cờ trùng `dataset_index`. Ở TARDAL (vị trí 7) cũng trùng. Ở KAIST (vị trí 11, index 14) thì không trùng.

## 3. LLVIP trong ThermalGen

`configs/datasets/LLVIP.yml`:
- `dataset_index: 5`
- train: `LLVIP/train`
- val: `LLVIP/test`
- test: `LLVIP/test`

**Hệ quả cho LLVIP-N (D33):**
- **Style 5 đúng là LLVIP.** Mọi job L-TG ở CP5 dùng `--style 5` (log `g_cp5_queue`; `_run_config.json` ghi `style_dataset_index: 5`).
- **Ảnh của LLVIP-N lấy từ tách test của LLVIP**, và ThermalGen dùng chính tách này làm val/test. Vì vậy TG không train trên các ảnh này, nhưng chúng nằm trong phân phối của style 5: cùng cảm biến, cùng kiểu cảnh, cùng nguồn. Nhãn "TG có thể rò rỉ / trong phân phối" ở D33 là thận trọng và đúng hướng.
- **Tiền xử lý khác ThermalGen.** ThermalGen ép vuông cả khung (`Resize((256,256))`, `GenericDataloader.py:62-72`). CP5 cho TG chạy trên crop đã đăng ký [128,0,1152,1024]. Đây là lệch số 2 trong V2_REPORT. CP4b (V1, KAIST) đã cho thấy cách tiền xử lý này không phải nguyên nhân chính khiến TG yếu, nhưng tôi chưa kiểm riêng trên LLVIP.
- **Kiểm độ nhạy bằng style 10 (MSRS)** cho kết quả kém hơn style 5: pearson −0,065 so với 0,133. Điều này khớp với style 5 là style đúng cho LLVIP.

## 4. Các style đã dùng trong dự án

| domain | style | nguồn |
|---|---|---|
| MSRS | 10 | MSRS.yml |
| FMB (TG10, chính) | 10 | MSRS.yml (D23) |
| FMB (TG7, độ nhạy) | 7 | TARDAL.yml (D26) |
| M3FD-N | 7 | TARDAL.yml; demo của ThermalGen cũng dùng 7 cho M3FD |
| KAIST-N | 14 | KAIST.yml; CP4b: style 14 chỉ học từ set00 ban ngày |
| LLVIP-N | 5 (chính), 10 (độ nhạy) | LLVIP.yml, MSRS.yml |

## 5. Bằng chứng (sha256)

```
1a81f11e0a0a33f9b4b64c816f2b32b52fd558fc1b48ef4a9105ae90e26096f0  configs/datasets/LLVIP.yml
4a6cd186cf4d51e3d3bc18cacccf7a00c0ccf24b4de575a1f50300c842f08879  configs/datasets/KAIST.yml
e13b685e5f58c181a641dcdae2b58f01f77b32e1368276b4514eb187f24a8a52  configs/datasets/MSRS.yml
6c3d7554a0eccd97be44fdcc5290ea5fede567b3766bf309e1d62263b6e3c51e  configs/datasets/TARDAL.yml
10bd303304d25df57713704523a46cb73572f4fa62b698bf1ac71d9cece69e7f  configs/train/sit_cond/sit_l2_concat.yml
2ca4d5a353a6fcbc317a30f3ceed0e0b60119db19bc45bab37ea0f8d3ee2ebf1  dataloaders/GenericDataloader.py
```
