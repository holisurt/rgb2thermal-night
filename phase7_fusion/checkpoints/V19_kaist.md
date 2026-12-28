# V19: KAIST trong dữ liệu train của ThermalGen (TG) và TherA

CP0-finish, 12/12/2026. Chỉ đọc code và config; không dùng mạng (`HF_LISTING = KHÔNG`).

## Trả lời ngắn

- **TG có train trên KAIST:** CÓ. KAIST nằm trong `train_datasets` của mọi config train; không có trong `val_datasets` hay `test_datasets`.
- **TG train trên set nào:** code lấy **mọi** `setXX` có trong thư mục `kaist_train` của bản mirror trên HF `richidubey/KAIST-Multispectral-Pedestrian-Detection-Dataset`. Code không ghi danh sách set cụ thể.
- **TG có train trên set06–11 không:** **KHÔNG XÁC ĐỊNH từ code.**
  - Theo quy ước của benchmark KAIST, train = set00–05 và test = set06–11. Nếu thư mục `kaist_train` của mirror theo đúng quy ước này thì TG **không** thấy set06–11.
  - Muốn xác nhận phải liệt kê tên thư mục trên HF (bước 4, cần `HF_LISTING = CÓ`).
  - `ThermalGen\datasets_raw\KAIST` không tồn tại trên máy, nên không kiểm tại chỗ được.
- **TherA:** không tìm thấy chữ "KAIST" ở bất kỳ đâu trong code TherA (`P4\TherA\**`, trừ `.venv`). Danh sách dữ liệu train mà code in ra là MIRAGE_HD (FLIR/M3FD/AVIID1/MSRS/VIVID/NSAVP/VTMOT/IR500K), không có KAIST.
  - Tuy vậy, file JSON thực tế dùng để train không có trong repo, và nội dung bộ R2T2 cũng chưa được liệt kê (V03). Vì vậy kết luận chỉ là "không có bằng chứng TherA dùng KAIST", chưa phải "đã chứng minh không dùng".

## Bằng chứng (đường dẫn:dòng)

| Nguồn | Nội dung |
|---|---|
| `ThermalGen\configs\datasets\KAIST.yml:1-5` | `dataset_index: 14`; chỉ có khối `train:` với `datafolder_name: KAIST`, không có val/test |
| `ThermalGen\preprocess\format_datasets_KAIST.py:8` | `RAW_DATA_PATH_KAIST = "datasets_raw/KAIST/KAIST-Multispectral-Pedestrian-Detection-Dataset/kaist_train"` (chỉ đọc thư mục `kaist_train`) |
| `ThermalGen\preprocess\format_datasets_KAIST.py:21-26` | `for set_name in sorted(os.listdir(RAW_DATA_PATH_KAIST))`: lấy mọi `setXX/VXXX` có trong thư mục, không lọc theo set |
| `ThermalGen\preprocess\format_datasets_KAIST.py:44-50` | Lấy mọi cặp `visible`/`lwir` cùng tên, không lọc ngày/đêm |
| `ThermalGen\datasets_preprocess\KAIST\README.md:5` | Nguồn: `https://huggingface.co/datasets/richidubey/KAIST-Multispectral-Pedestrian-Detection-Dataset` |
| `ThermalGen\configs\train\sit\sit_l2_q.yml:53` | `- KAIST` trong `train_datasets` (dòng 41–57) |
| `ThermalGen\configs\train\sit\sit_l2_q.yml:58-79` | `val_datasets` và `test_datasets` **không** có KAIST |
| `ThermalGen\configs\train\{cyclegan,ldm,pix2pix,pix2pixHD,sit,sit_cond,vqgan}\*.yml` | Mọi config train đều có `- KAIST` (ví dụ `sit_cond\sit_l2_concat.yml:52`) |
| `ThermalGen\configs\test\**\*.yml` | KAIST đều bị comment (`# - KAIST`), ví dụ `test\sit\sit_l2_q.yml:53` |
| `P4\runs\thermalgen_L2e20_msrsN_s42\_run_config.json` | Model dùng trong dự án: `xjh19972/ThermalGen-L-2`, `dataset_index 10` (style MSRS) |
| `P4\TherA\llava\data\frozen_vlm_ip2p_dataset.py:105-107` | Chỉ loại `DTUAV`, `DUTUAV`, `visdrone`; "FLIR and M3FD are now included in training" |
| `P4\TherA\llava\data\frozen_vlm_ip2p_dataset.py:156` | `Includes: All MIRAGE_HD datasets (FLIR/M3FD/AVIID1/MSRS/VIVID/NSAVP/VTMOT/IR500K)` |
| Tìm `(?i)kaist` trong `P4\TherA` (trừ `.venv`) | 0 kết quả |

## Hệ quả (chỉ mô tả, không kết luận mới)

- Nếu sau này dùng KAIST làm tập ngoài, chỉ nên dùng **set06–11** (đêm: set09–11), và phải xác nhận trước bằng danh sách tên thư mục `kaist_train` của mirror rằng các set này không nằm trong đó.
- Ảnh KAIST thuộc train của TG có thể không ở 256 px mà ở dạng đã crop/resize trong shard `.tar`, nên không so được ảnh với ảnh tại chỗ.
