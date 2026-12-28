# DATA_PROVENANCE (CP0+ D1–D2, 12/12/2026)

**Giấy phép / điều kiện dùng:** chỉ dùng nội bộ cho nghiên cứu, cần trích dẫn bài gốc, không phân phối lại.
Không file ảnh nào của FMB hay M3FD được đưa vào repo hay zip CP0. Zip chỉ chứa contact sheet đã thu nhỏ.

## 1. File đã tải (gdown 6.5.2, venv `P4\TherA\.venv`; thư mục tải `G:\RGB2Thermal_dl\`)

| Bộ | File | URL file | Thư mục nguồn | Thời điểm tải xong | Kích thước (byte) | SHA256 |
|---|---|---|---|---|---|---|
| FMB | test.zip | https://drive.google.com/uc?id=1AamLVgMG5JCkhUOZi-xKTymZXCNklnaq | https://drive.google.com/drive/folders/1T_jVi80tjgyHTQDpn-TjfySyW4CK1LlF | 2026-12-12 03:19:55 | 215.770.349 | 40776f5fe666bc5f43858f69d2781a498ab99f16c6e62f1d51c4989733ce1712 |
| FMB | train.zip | https://drive.google.com/uc?id=1nk2R2yZ05SDe2lDpsk2D5RAngMBPUPsB | (như trên) | 2026-12-12 03:20:12 | 913.506.312 | 2b17d9ef076c78ad9b418d73714e0a6fdef0b7444d4fb3d4e5fa25f91f1be9b0 |
| M3FD | M3FD_Detection.zip | https://drive.google.com/uc?id=1C8kkYkj1Xls6UtvJ4h6UajiPcvaQ7eeI | https://drive.google.com/drive/folders/1H-oO7bgRuVFYDcMGvxstT1nmy0WF_Y_6 | 2026-12-12 03:21:46 | 6.117.900.029 | 62780f67569cd35e631aba449a45781e4eff4f3e2a4bb962dd02551f110a3407 |

Danh sách đầy đủ của 2 thư mục Drive có trong `dl_listing_FMB.csv` và `dl_listing_M3FD.csv`.

**Có trong thư mục M3FD nhưng KHÔNG tải:**
- `M3FD_Fusion.zip`: không có nhãn bbox.
- `roadscene.zip`, `tno.zip`: là các bộ dữ liệu khác, nằm ngoài phạm vi được phép tải.

Lý do: chỉ M3FD_Detection có cặp RGB–IR kèm nhãn bbox VOC.

Các zip vẫn được giữ nguyên tại `G:\RGB2Thermal_dl\`, không xóa.

## 2. Nội dung zip (đã kiểm bằng cách liệt kê)

**FMB**
- `train/` và `test/`, mỗi thư mục gồm `{Infrared, Visible, Label, color}`.
- 1.220 cặp train và 280 cặp test, đều 800×600.
- `Label` là ảnh mode L, id 0–14.
- Zip **không có bảng tên lớp**: KHÔNG TÌM THẤY. Đã tìm mọi file không phải ảnh trong 2 zip và trong listing Drive.
- Ánh xạ id → lớp xác định bằng cách nhìn ảnh (`figures/fmb_label_ids.png`, `audit\fmb_label_ids.json`):
  1 Road, 2 Sidewalk, 3 Building, 4 Traffic light, 5 Sign, 6 Vegetation, 7 Sky, 8 Person, 9 Car, 10 Truck, 11 Bus, 12 Motorcycle, 13 Bicycle, 14 Pole.
- **Độ tin cậy:** trung bình với 4, 5, 14; cao với 8, 9, 7, 1. Cần đối chiếu với bài FMB (SegMiF, ICCV 2023) trước khi dùng nhãn.
- Đèn đường thuộc Pole (14). "lamp" theo prompt được lấy là Traffic light (4).

**M3FD_Detection**
- Gồm `Annotation/` (VOC xml), `Ir/`, `Vis/`; 4.200 cặp.
- Ảnh đêm đều 1024×768; ảnh ngày có vài kích thước lạ.
- Lớp trong ảnh đêm (số box): Car 1.194, People 741, Bus 34, Motorcycle 28, Truck 3, Lamp 1.

## 3. Lọc đêm (luật D22, đăng ký trước, chỉ dùng RGB)

- **Luật:** đêm khi Y_med < τ*, với:
  - Y_med = trung vị luma BT.601 của ảnh RGB, sau khi resize cạnh ngắn về 256 (PIL BICUBIC).
  - τ* = 46: argmax độ chính xác so với hậu tố D/N của MSRS-train, quét τ từ 10 đến 120. Độ chính xác 0,969 trên 1.083 ảnh.
- **Cận biên:** |Y_med − τ*| ≤ 8. Chỉ báo cáo, **không chỉnh tay**.

| Bộ | Tổng | Đêm | Cận biên | Đêm theo split |
|---|---|---|---|---|
| FMB | 1.500 | **38** | 52 | train 33, test 5 |
| M3FD | 4.200 | **255** | 314 | (không có split) |

- FMB đêm < 100. Theo prompt, đây là **cờ fallback KAIST test-đêm**: chỉ ghi lại, phiên này không tải KAIST.
- Contact sheet cận biên (`figures/borderline_*.png`) cho thấy nhiều ảnh FMB/M3FD bị luật xếp "ngày" khi Y≈46–55 nhưng nhìn bằng mắt là chạng vạng hoặc đêm có đèn. FMB phơi sáng sáng hơn MSRS, nên luật τ hiệu chỉnh trên MSRS có thể **đếm thiếu** ảnh đêm của FMB/M3FD. Chỉ báo cáo, chưa đổi luật; đổi luật thì cần một D mới.

## 4. Giải nén (chỉ ảnh đêm) → `W:\RGB2Thermal\data\{FMB,M3FD}\night\`

- Gồm `rgb\`, `thermal\`, `labels\` (FMB: mask id; M3FD: xml), và với FMB thêm `labels_color\`.
- Có `night_list.csv` và `night_list_all.csv` (mọi ảnh với Y_med, cờ đêm và cận biên, tên member trong zip).
- Không trùng tên giữa train và test FMB, nên không cần thêm tiền tố.
- Số cặp đã giải nén: FMB 38, M3FD 255.

## 5. Mức "đã thấy" (cập nhật so với ledger §6)

| Bộ | ThermalGen | TherA (R2T2) |
|---|---|---|
| FMB-đêm | Không có config FMB trong `ThermalGen\configs\datasets\` (23 file, index 0–22): **zero-shot** | Không có chuỗi "FMB" trong code TherA: **chưa thấy bằng chứng**. R2T2 card chưa đọc (không tải). |
| M3FD-đêm | `TARDAL.yml` (index 7) dùng `TARDAL/M3FD_Detection/{train,test}`. `preprocess/format_datasets_TARDAL.py` dùng `random.shuffle` **không seed**, rồi chia 80/20. Không khôi phục được danh sách test 840 ảnh, nên mỗi ảnh có khoảng 80% khả năng nằm trong train của TG: **KHÔNG thể coi là "test giữ ngoài"** như ledger ghi. | `P4\TherA\llava\data\frozen_vlm_ip2p_dataset.py:106` "Note: FLIR and M3FD are now included in training"; `:156` "Includes: All MIRAGE_HD datasets (FLIR/M3FD/AVIID1/MSRS/VIVID/NSAVP/VTMOT/IR500K)". `vlm_guided_ip2p_dataset.py:101`: M3FD và FLIR là validation mặc định của VLM. **Mâu thuẫn với ledger ("zero-shot")**: M3FD nhiều khả năng đã được TherA thấy. |

## CP3 (13/12/2026, 23:10–23:31): KAIST-N (KAIST_SOURCE = MLPD, người dùng duyệt 13/12 23:07)

| file | nguồn | revision | byte | SHA256 | lưu tại |
|---|---|---|---|---|---|
| `evaluation_script/KAIST_annotation.json` (improved annotation, Liu et al. BMVC 2016; 2.252 ảnh test, 4.254 hộp) | GitHub sejong-rcv/MLPD-Multi-Label-Pedestrian-Detection (raw.githubusercontent.com) | 8e583929a97b9f959634efa69174435ad0252a57 | 1.595.993 | 07f525a4a28ebf96b026c367d9222115896671f9512a29b441307efa4d9a525d | `data\KAIST_v2\annot_src\` |
| `src/imageSets/test-all-20.txt` (2.252 dòng) | như trên | 8e583929a97b9f959634efa69174435ad0252a57 | 42.788 | 3964851243559a86560774ce2eabfc9e52e40c1c7f76efc0e47a280eecbe3b6f | `data\KAIST_v2\annot_src\` |
| 240 cặp frame đêm `kaist_test/kaist_test_{visible,lwir}/setXX_VYYY_IZZZZZ_*.png` (480 file) | HF dataset koifisharriet/KAIST-Multispectral-Pedestrian-Benchmark | e0b3fec736a317101174e1e84d076095eae7be14 | 104.472.562 | từng file trong `data\KAIST_v2\eval_set.csv` (sha256_rgb, sha256_ir) | `G:\RGB2Thermal_dl\KAIST\koif\` |

- Không tải file nào khác (không tải bộ KAIST đầy đủ, không NAS/OneDrive, không MS-DETR). Listing: `audit\cp3\gh_sejong-rcv__MLPD-Multi-Label-Pedestrian-Detection_tree.txt`; log tải: `audit\cp3\downloads.csv`, `audit\cp3\kaist_fetch.json`.
- Tập đánh giá KAIST-N (D28): `data\KAIST_v2\eval_set.csv`, sha256 c804317174961703e0d7074a8422afb769b10729e2f85d968d8fa355d3c6582e (240 ảnh, 82 cụm 10 s).
- Rò rỉ: ThermalGen `kaist_train` = set00–05 (V19), test set09–11 ngoài train. TherA gốc: KAIST không có trong danh sách MIRAGE_HD của code (FLIR/M3FD/AVIID1/MSRS/VIVID/NSAVP/VTMOT/IR500K); nội dung IR500K chưa kiểm.


## CP4a (14/12/2026): KAIST train-split đêm, kiểm V1 (2.2; người dùng duyệt 14/12 20:15)

- **Nguồn:** HF `richidubey/KAIST-Multispectral-Pedestrian-Detection-Dataset`, commit ghim `32b66fff6c174a93a9d220fc67709003c89721dd`. Repo có 2 commit, cùng ngày 2024-11-04. Liệt kê qua API: `audit\\cp4a\\richidubey_set05_listing.json`.
- **Đã tải:** 11 cặp frame `kaist_train/set05` (visible + lwir, JPG), tổng 22 file, 3.85 MB (trần 15 MB). SHA256 từng file trong `audit\\cp4a\\downloads.csv`. Lưu tại `G:\\RGB2Thermal_dl\\KAIST\\train_night_check\\`.
- **Quy tắc chọn:** ghi CHANGELOG trước khi chọn. Ứng viên là các frame có đủ cả hai kênh. Xáo bằng seed 0, nhận tham lam mỗi frame cách mọi frame đã nhận ≥ 200 chỉ số, dừng ở 30. Video có 2.920 frame nên chỉ được 11.
- **Lệch so với prompt:** mirror không có ảnh set03 và set04, nên không đủ 10 frame mỗi set; chỉ set05 có lwir.
- **Lưu ý về set05:** theo code `format_datasets_KAIST.py:21-37`, TG bỏ qua set05 vì set05 không có cấp thư mục `VXXX`. Vì vậy các frame này là **KAIST đêm cùng cảm biến mà TG không thấy**, không phải ảnh trong phân phối (D30).
- **Không tải:** nhãn hộp, set00, hay bất kỳ file nào khác.
- **Dữ liệu dẫn xuất** `P4\\P8\\data\\train_night\\` (`rgb_tg`, `rgb_full`, `gt256`):
  - crop [64,0,576,512] giống KAIST-N;
  - không đưa vào zip.


## CP4b (14/12/2026): KAIST set00 ban ngày, kiểm V1 trong phân phối (D30b; nằm trong hạn mức 15 MB đã duyệt 20:15)

- **Nguồn:** cùng mirror HF richidubey, commit ghim `32b66fff6c174a93a9d220fc67709003c89721dd`. Liệt kê qua API: `audit\\cp4a\\richidubey_set00_listing.json`. set00 có 5 video (V000, V001, V006, V007, V008), tổng 8.643 cặp.
- **Đã tải:** 10 cặp (visible + lwir JPG), tổng 20 file, 3.61 MB. SHA256 từng file được ghi nối vào `audit\\cp4a\\downloads.csv`. Lưu tại `G:\\RGB2Thermal_dl\\KAIST\\train_day_check\\`.
- **Dung lượng cả phiên CP4a + CP4b:** 7.46 MB, dưới trần 15 MB.
- **Quy tắc chọn:** ghi CHANGELOG trước khi chọn. Xáo bằng seed 0, nhận tham lam; trong cùng một video, mỗi frame mới phải cách mọi frame đã nhận ≥ 200 chỉ số; dừng ở 10 cặp.
- **Dữ liệu dẫn xuất:** `P4\\P8\\data\\train_day\\` (crop [64,0,576,512]; `rgb_full`). Khung đầy đủ của KAIST-N được chép từ mirror koif đã tải ở CP3 sang `G:\\RGB2Thermal_dl\\KAIST\\kaistN_full_cp4b\\` (240 file); phần crop của chúng giống từng pixel với `data\\KAIST_v2\\rgb_tg`. Không đưa vào zip.

## CP5 (15/12/2026) — LLVIP (V2, D33)

- Nguồn: link chính thức trong README `bupt-ai-cz/LLVIP` (`download_dataset.md`) chỉ có Google Drive và Baidu, nên dùng mirror Hugging Face `jsonhash/LLVIP`, **ghim commit** `ac1fd33a71b5b6290638800a724c323f99307152`, file `LLVIP.zip` (4 003 858 172 B; LFS sha256 `b3b55475…8b45`, trùng bản `McCheng/LLVIP@e50976ad`).
- Cách tải: chỉ đọc central directory của zip bằng HTTP Range (liệt kê trước khi tải, `audit/cp5/llvip_zip_listing.json`), rồi **tải lẻ chỉ tập test**: `visible/test` 3463, `infrared/test` 3463, `Annotations` của 3463 tên test. Không tải train, không tải cả file zip. CRC32 của từng file được zipfile kiểm khi đọc; SHA256 từng file trong `audit/cp5/llvip_files.csv`.
- Dung lượng: 744.1 MB trên đĩa (HTTP 744.9 MB), lưu `G:\RGB2Thermal_dl\LLVIP\LLVIP\`; trần 5 GB.
- Tập đánh giá: `data/LLVIP_v2/` (120 ảnh, 64 cụm, 7 cảnh), `eval_set.csv` sha256 `3dee1f914a7146a7a58d38c794f25dcfd04c502db80725af06ab91475bf11447`.
- Lưu ý rò rỉ: LLVIP train có trong tập train của ThermalGen; LLVIP test là val của ThermalGen (D33).
