## 3. KAIST-N: dữ liệu và giả thuyết H1–H6

### 3.1 Dữ liệu (D28)

| bước | kết quả |
|---|---|
| Liệt kê repo MLPD qua GitHub API | `sejong-rcv/MLPD-Multi-Label-Pedestrian-Detection` @ 8e583929a97b…, 56 mục. Có `evaluation_script/KAIST_annotation.json` và `src/imageSets/test-all-20.txt`. Không cần dùng MS-DETR. |
| Tải | **Chỉ 2 file**, tổng 1,64 MB (≤ 20 MB). Nguồn, commit và SHA256 ở `audit\cp3\downloads.csv` và `checkpoints\DATA_PROVENANCE.md`. |
| Kiểm annotation | **2.252 ảnh test, 797 ảnh đêm** (set09–11), đúng con số yêu cầu. 4.254 hộp, mọi hộp đều là category `person`, kèm cờ `ignore` (864) và `occlusion`. Trường `info_improved` ghi rõ: **improved annotation, Liu et al., BMVC 2016** (denny1108) cho test-all-20 set06–11. |
| Ghép với mirror pin koifisharriet @ e0b3fec736a3… | **797/797** frame đêm có đủ `visible` + `lwir` trong `kaist_test` (1 Hz, tên khớp `setXX_VYYY_IZZZZZ`). |
| Chọn tập (quy tắc ghi CHANGELOG **trước** khi lọc) | Mọi frame đêm đều được nhận (419/797 có ≥ 1 người không bị ignore). Cụm 10 s = (set, video, frame // 200): 82 cụm. Lấy ≤ 3 ảnh/cụm (seed 0) được 244 ảnh, bỏ ngẫu nhiên còn **240 ảnh / 82 cụm**. |
| Tải frame | Chỉ 240 cặp đã chọn: 480 file, **104 MB** (≤ 1 GB), lưu ở `G:\RGB2Thermal_dl\KAIST\koif`. |
| Tập đánh giá `data\KAIST_v2` | crop [64,0,576,512]. `eval_set.csv` có SHA256 ảnh/nhãn; SHA256 của chính file là c8043171…6582e. Có thêm `label_stats.csv`, `power_MDE.csv` và `names.txt`. |
| Nhãn | person = hộp `ignore = 0`: **277 người, 202 người nóng** (z_GT > 0,25), 121 ảnh có người. 100 hộp `ignore = 1` (people / person? / khó) bị loại. Không có cyclist, xe hay đèn, nên KAIST **không có recall xe**. |
| Lực thống kê | MDE Δrecall người (80%, α 0,05) = 0,105 (ρ 0,082) / 0,127 (ρ 0,2). Lớn hơn MSRS (0,096) một chút. |
| Kiểm bằng mắt | `figures/cp3/kaist_contact.png` (24 frame = selection[::10], RGB | IR | IR + hộp). Ảnh RGB và LWIR căn chỉnh đúng; hộp nằm đúng người; vài hộp bị crop cắt ở mép. |

D28, D29 và TEST_LOG #35–#37 được ghi lúc 23:24–23:33 ngày 13/12. Thời điểm này **trước** khi sinh bất kỳ ảnh KAIST nào (cờ `KAIST_READY` đặt ngay sau đó) và trước lần đánh giá đầu tiên.
