# V1 · 2.1 — ThermalGen trên KAIST và pipeline của mình (CP4a, 14/12/2026)

Phần này chỉ đọc code (CPU). Code ThermalGen nằm ở `W:\RGB2Thermal\ThermalGen` (bản clone repo gốc, có cả `.venv` cài đặt). Mô hình dùng là `xjh19972/ThermalGen-L-2`, bản snapshot a57367b trong cache HF. Đường dẫn trong bảng tính từ `ThermalGen\`, trừ khi ghi khác.

## Bảng so sánh

| mục | ThermalGen train/eval KAIST | pipeline của mình (KAIST-N, CP3) | khác? |
|---|---|---|---|
| Split KAIST khi train | Chỉ đọc thư mục `kaist_train` của mirror HF richidubey (`preprocess\format_datasets_KAIST.py:8`; `datasets_preprocess\KAIST\README.md:5`). Duyệt `setXX/VXXX/{visible,lwir}` và **bỏ qua** set nào không có cấp `VXXX` (`format_datasets_KAIST.py:21-37`). Ghép mọi cặp trùng tên, không lọc ngày/đêm (`:44-50`). | Test set09–11 (đêm), từ mirror koifisharriet @e0b3fec (`P4\P7\tools\k_kaist_cp3.py:2-7`). | — |
| Mirror thực có gì (listing @32b66ff, `audit\cp2\hf_richidubey__…_tree.txt`) | `set00/V000…` có 8.643 cặp (ngày). `set05` có 2.920 cặp nhưng cấu trúc phẳng `set05/lwir`, `set05/visible` (không có `VXXX`). set01–04 không có ảnh (set03, set04 chỉ có `.DS_Store`). **Nếu TG dùng mirror này thì style 14 chỉ học từ set00 ban ngày, không có frame KAIST đêm nào.** | — | **khác về dữ liệu style** (ngày ↔ đêm). Đây không phải lỗi pipeline của mình. |
| File style, chỉ số | `configs\datasets\KAIST.yml:1-5`: `dataset_index: 14`, chỉ có khối `train`. Có trong `train_datasets` (`configs\train\sit\sit_l2_q.yml:53`), không có trong val/test (`:58-79`; `configs\test\sit\sit_l2_q.yml:53` là `# - KAIST`). | style 14 (`P4\P7\tools\tg_run_cp2.py:3`, `--style 14`). | không |
| Kích thước vào mô hình | 256×256 (`sit_l2_q.yml:89` `train_image_size: [256, 256]`; `eval_cfg_experiments.py:60`). | 256×256, cùng transform `get_transforms()` của TG (`tg_run_cp2.py:39,44,51-53`). | không |
| Resize / crop khi **train** | `v2.RandomResizedCrop(256, scale=(0.5, 1.0))`, bilinear antialias, tỉ lệ mặc định (3/4, 4/3) (`dataloaders\GenericDataloader.py:56-60`). Lấy vùng ngẫu nhiên 50–100 % diện tích của **khung đầy đủ** 640×512, rồi ép về vuông. | — | — |
| Resize / crop khi **val/test** | `v2.Resize((256,256))` của **khung đầy đủ**, không crop, **không giữ tỉ lệ** 640×512 → 256×256 (`GenericDataloader.py:62-72`; `eval_cfg_experiments.py:57-63`). | Crop giữa 512×512 tại [64,0,576,512] (giữ tỉ lệ, bỏ 2 dải 64 px), rồi TG Resize 512 → 256 (`k_kaist_cp3.py:8,29,125-127`). | **KHÁC: khung và tỉ lệ** → biến thể **P1** |
| Chuẩn hóa RGB | PIL RGB (`GenericDataloader.py:197-203` `decode("pil")`), [0,1] rồi Normalize mean 0,5 std 0,5 (`:231`; `dataloaders\norm_params.py:7-8`); trong mô hình nhân `RGB_normalizer` 0,18215 sau VAE (`thermalgen.py:314-315`; HF `config.json`). | `Image.open(...).convert("RGB")` → `eval_transform` (ToImage, Resize, ToDtype scale, Normalize 0,5) (`tg_run_cp2.py:51-53`; `eval_cfg_experiments.py:58-63`). | không |
| Thứ tự kênh | Shard ghi bằng `cv2.imread` + `cv2.imencode(".png")` (BGR → PNG đúng màu) (`format_datasets_KAIST.py:70-79`); đọc lại bằng PIL → RGB. | PIL RGB. CP3 đã kiểm: tương quan 1,0 với frame gốc sau crop/resize. | không |
| Chuẩn hóa LWIR (đích train) | `v2.Grayscale(1)` của ảnh lwir 3 kênh (luma), 8-bit, [0,1] rồi Normalize 0,5/0,5 cố định (không min-max) (`GenericDataloader.py:230-232`; `norm_params.py:4-5`). Không đảo cực. Đầu ra dự đoán: `mul(0.5).add(0.5).clamp(0,1)` (`tg_run_cp2.py:86`). | GT = lwir `.convert("L")` (luma 8-bit) → crop → 256 bicubic (`k_kaist_cp3.py:128-129`). Không đảo cực, không min-max. Pearson không đổi theo biến đổi affine. | không (chỉ khác bicubic ↔ bilinear ở GT, không đáng kể) |
| Định dạng file nguồn | JPG của mirror (`kaist_train/.../*.jpg`). | PNG của mirror koif (`kaist_test_visible/*.png`). Chưa rõ có được chuyển không mất mát từ JPG gốc hay không. | có thể khác nhẹ (nén); **không tạo biến thể** (không có JPG gốc của set09–11 trong nguồn đã duyệt) |
| TG tự đánh giá trên KAIST | **Không có**: KAIST bị comment trong mọi config test (`configs\test\**\*.yml`, ví dụ `test\sit\sit_l2_q.yml:53`), không có trong val (`train\sit\sit_l2_q.yml:58-67`). | — | — |

## Bộ dữ liệu train của TG và bảng style (để dùng cho V2)

Danh sách train của ThermalGen-L/2 (`configs\train\sit\sit_l2_q.yml:41-57`): BosonPlus_day, DJI_day, Boson_night, BosonPlus_night, Caltech, **LLVIP**, NII_CU, TARDAL, Freiburg_day, Freiburg_night, MSRS, KAIST, SMOD_day, SMOD_night, FLIR, AVIID (16 bộ).

Val (`:58-67`): LLVIP, NII_CU, MSRS, TARDAL, FLIR, AVIID… Test (`:68-79`): BosonPlus_day, Boson_night, BosonPlus_night, LLVIP, NII_CU, Freiburg_day/night, MSRS, TARDAL, FLIR, AVIID.

| index | style (`configs\datasets\*.yml`) | split dùng | ghi chú |
|---|---|---|---|
| 0 | Boson_night | train/val/test | |
| 1 | BosonPlus_day | train/val/test | |
| 2 | BosonPlus_night | train/val/test | |
| 3 | DJI_day | train | |
| 4 | Caltech | train | |
| **5** | **LLVIP** | train = `LLVIP/train`; val = test = `LLVIP/test` (`LLVIP.yml`) | **LLVIP có trong train.** Tập test của LLVIP được dùng làm **val** (có thể đã dùng để chọn checkpoint) → V2 trên LLVIP test không hoàn toàn "chưa thấy" |
| 6 | NII_CU | train/val/test | |
| 7 | TARDAL (M3FD_Detection) | train = `TARDAL/M3FD_Detection/train`; val/test = `…/test` | style dùng cho M3FD-N, FMB-TG7 |
| 8 | Freiburg_day | train/val/test | |
| 9 | Freiburg_night | train/val/test | |
| 10 | MSRS | train = `MSRS/train`; val/test = `MSRS/test` | style dùng cho MSRS, FMB-TG10 |
| 11–13 | Multispectral_fir/mir/nir | train | không có trong `sit_l2_q.yml` train list |
| 14 | KAIST | train | xem trên: chỉ set00 (ngày) nếu dùng mirror richidubey |
| 15 | METU | val/test | |
| 16 | tno | val/test | |
| 17 | roadscene | val/test | |
| 18 | SMOD_day | train | |
| 19 | SMOD_night | train | |
| 20 | OSU | val/test | |
| 21 | FLIR | train/val/test | |
| 22 | AVIID | train/val/test | |

## Kết luận

Pipeline của mình khác ThermalGen ở **một điểm về tiền xử lý**, và đó là biến thể duy nhất sẽ chạy (D30).

**P1 — khung và tỉ lệ.**
- ThermalGen val/test đưa **khung đầy đủ 640×512, ép vuông** vào mô hình. Khi train, nó crop ngẫu nhiên 50–100 % khung đầy đủ rồi cũng ép vuông.
- Mình crop giữa 512×512 (giữ tỉ lệ) rồi mới resize.
- Biến thể P1:
  1. đưa khung đầy đủ vào `Resize((256,256))`;
  2. lấy lại cột [25,6; 230,4] của đầu ra (tương ứng vùng đánh giá [64,576]);
  3. resize về 256×256.

Các mục còn lại **không khác**: chuẩn hóa RGB/LWIR, thứ tự kênh, 8-bit, không đảo cực, style 14. Riêng định dạng PNG ↔ JPG có thể khác nhẹ, nhưng không có dữ liệu để tạo biến thể.

**Phát hiện quan trọng hơn mọi điểm tiền xử lý.**
- Theo listing mirror và code ghép cặp, style 14 (KAIST) của TG **chỉ học từ KAIST set00 ban ngày**: set05 đêm bị bỏ qua do cấu trúc thư mục phẳng, set01–04 trống.
- Vì vậy KAIST-N (đêm) nằm ngoài phân phối của chính style 14. Đây là vấn đề **chọn style / dữ liệu style**, không phải lỗi pipeline của mình. Nó làm nhánh C (style 10 MSRS đêm, style 7) trở thành phép thử có ý nghĩa.
- Chưa loại trừ khả năng nhóm ThermalGen dùng một bản mirror có cấu trúc khác lúc train. Theo API (`audit\cp4a\richidubey_set05_listing.json`), repo HF chỉ có 2 commit, cùng ngày 2024-11-04: ffbad44 và 32b66ff. Cả hai đều có trước bài ThermalGen.

**Hệ quả cho 2.2.**
- Không có frame KAIST đêm nào "TG đã thấy". Frame đêm duy nhất trong mirror là set05, và TG bỏ qua set05.
- 2.2 vì vậy đo "KAIST đêm, split train, cùng cảm biến, TG không thấy", **không phải** mức trần trong phân phối.
- Phép đo trần thật cần frame set00 (ngày). Việc đó nằm ngoài phạm vi tải đã duyệt, nên không làm.
