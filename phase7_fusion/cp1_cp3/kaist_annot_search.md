# Tìm annotation test KAIST (CP2 §6, 13/12/2026 ~13:53)

Công tắc: KAIST_ANNOT_SEARCH = CÓ, KAIST_DOWNLOAD = CÓ. Chỉ liệt kê cây file (tên + kích thước) qua API, ẩn danh. Không tải nội dung file nào.
Công cụ: `P4\P7\tools\k_annot_search.py`. Danh sách đầy đủ: `audit\cp2\`.

| Nguồn | Revision | Số mục | Có annotation test? | Ghi chú | License |
|---|---|---|---|---|---|
| HF `richidubey/KAIST-Multispectral-Pedestrian-Detection-Dataset` | 32b66ff (lastModified 2024-11-04) | 23.251 | **Không** | Chỉ có `kaist_train/set00–05` (ảnh) và README.md. Không có file .txt/.json/.xml/.mat nào, không có thư mục test hay annotation. | card: mit |
| GitHub `SoonminHwang/rgbt-ped-detection` | master @ f238a61 | 58 | **Không** | Mã MATLAB (ACF), `misc/*.pdf`, `models/`. Thư mục `data/` chỉ có `README.md` và script tải (`download_dataset_from_nas.sh`, `download_dataset_from_onedrive.sh`, `kaist_to_voc_format.py`), tức annotation nằm ở máy chủ ngoài (NAS/OneDrive), không nằm trong repo. Không có bộ "improved test annotations" (Liu et al., 2016). | LICENSE.md (API: NOASSERTION) |
| (đối chiếu) mirror pin `koifisharriet` @ e0b3fec, listing CP1 | e0b3fec | — | **Không** | Chỉ `kaist_test/kaist_test_lwir|visible`, không có file nhãn (0 khớp annot/label/.txt/.json/.xml/.mat). | — |

## Kết luận

Không tìm được annotation test KAIST trong hai nguồn được phép liệt kê. Theo §6: ghi lại, **bỏ qua KAIST** (không tải gì, không ghi D28, không TEST_LOG #35), dồn giờ GPU cho G2b (TherA-B s45 FMB).

Phương án an toàn đã chọn: **không** mở thêm nguồn ngoài danh sách (OneDrive/NAS trong script tải, các repo của bên thứ ba có bộ nhãn Liu 2016), vì công tắc chỉ cho phép hai nguồn trên. Việc mở rộng nguồn là quyết định của người dùng (đề xuất CP3).
