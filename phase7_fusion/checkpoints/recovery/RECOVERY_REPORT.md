# RECOVERY_REPORT: quét sau sự cố khởi động lại (CP0+), 12/12/2026

Chế độ chỉ đọc. Không xóa, sửa hay di chuyển file nào ngoài `checkpoints\recovery\`. Không dùng GPU, không dùng mạng, không cài gì.
Môi trường kiểm: `P4\TherA\.venv` (Python 3.11, PIL 12.3). Không có pandas, nên CSV được đọc bằng module `csv` của thư viện chuẩn. Chạy trên CPU, ưu tiên IDLE.

## 1. Tóm tắt

1. **Thời điểm:** 05:29:06 ngày 12/12. Lần ghi file cuối của CP0+ lúc 05:28:47. Máy bật lại lúc 05:29:29.
2. **Nguyên nhân: Windows Update tự khởi động lại theo lịch, không phải mất điện.** Có User32 1074 (MoUsoCoreWorker, "Service pack (Planned)") và Kernel-Power 109 "Reboot". Kernel-Boot 20 ghi lần tắt trước thành công. Không có Kernel-Power 41, 6008, WHEA hay dump. Bản cập nhật KB5143579 cài xong lúc 05:31:56.
3. **Thời gian chạy:** CP0+ chạy được 2 giờ 15 phút 34 giây kể từ T0 (03:13:13), trên kế hoạch 5 giờ (tới 08:13).
4. **Đã xong:** Pha 0, G1, G2, A1–A7, D1–D4 (D5 là đề xuất viết tay), VERIFY_ANSWERS. G3: TG s43–51 (9×152 ảnh) và TherA-B s43 (98 ảnh) đều qua kiểm tra. FROZEN: SHA256 khớp 58/58.
5. **Dở dang:** TherA-B s44 mới có 49/98 ảnh, cả 49 ảnh hợp lệ. Ảnh 01012N đang sinh dở nhưng chưa được ghi ra đĩa. Chưa làm: s45, pha E (`seed_variance.csv`), zip `CP0_*.zip`. CP0_REPORT mới là bản nháp lúc 03:51. **Không có file hỏng nào.**
6. **An toàn để chạy tiếp:** có. GPU 35 °C, 6 W/180 W, không có process tính toán. Hai đĩa NVMe Healthy. Không còn cờ chờ khởi động lại. **Nhưng** giờ hoạt động của Windows Update đang đặt 09:00–03:00, tức khung 03:00–09:00 vẫn có thể bị khởi động lại lần nữa (xem mục 6).

## 2. Dòng thời gian (chi tiết trong `incident_timeline.csv`)

| Giờ | Nguồn | Sự kiện |
|---|---|---|
| 00:39 / 01:34 | disk 158 / 153 | Disk 3 trùng định danh, một lần IO retry. Xảy ra trước T0; Disk 3 hiện không còn kết nối, không phải W: hay G:. Không liên quan. |
| 03:13:13 | RUN_STATUS | T0 |
| 04:59:03 | seed_progress | TherA-B s43 xong 98/98 |
| 05:19:07 | RUN_STATUS | Lần cập nhật cuối (s44 33/98) |
| **05:28:47** | file | **Ghi cuối:** s44 `01008N.png`, `seed_progress.csv`, `g3_log.txt` |
| **05:29:06** | **User32 1074** | **MoUsoCoreWorker.exe (SYSTEM) khởi động lại: "Operating System: Service pack (Planned)", 0x80020** |
| 05:29:06 | nvlddmkm 153 | Cùng giây với 1074. Tác vụ CUDA bị ngắt khi tắt máy, là **hệ quả, không phải nguyên nhân** |
| 05:29:12–16 | EventLog 6006, Kernel-Power 109/577 | Tắt sạch, "Power Action Reboot, Reason Kernel API" |
| 05:29:29 | Kernel-Boot 20 | Khởi động. Lần tắt trước thành công = true |
| 05:31:56 | WindowsUpdateClient 19 | Cài xong 2026-12 Security Update **KB5143579** (26300.10251) |

Trong 12 giờ qua **không** thấy: Kernel-Power 41, EventLog 6008, WHEA, Display 4101, lỗi Ntfs/stornvme, sleep (KP 42 hoặc Power-Troubleshooter 1). Không có `C:\Windows\Minidump\*` hay `MEMORY.DMP`.

## 3. Tiến độ (rút gọn từ `progress_matrix.csv`, 73 dòng)

| Pha | Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|---|
| 0 | env.txt, disk_free.txt, gdown 6.5.2 (TherA venv) | DONE | Có file, có dist-info |
| 0 | D21, D22 trong `P4\P6\DECISIONS.md` | DONE | Mỗi mục **1 lần**, không ghi trùng |
| G1, G2 | timing.csv (12 dòng), repro_check.csv (20 dòng) | DONE | G2 PASS: TG trùng từng bit; TherA-B lệch pixel tối đa 1, PSNR ≥ 68.75 dB |
| G3 | TG s43–s51, night152 | DONE | 152/152 mỗi seed, PIL verify+load OK, khớp seed_progress |
| G3 | TherA-B s43, clean98 | DONE | 98/98 OK |
| G3 | **TherA-B s44, clean98** | **PARTIAL** | 49/98, 0 hỏng. Thiếu từ 01012N tới 01372N. seed_progress cũng ghi 49 ảnh, khớp hoàn toàn |
| G3 | TherA-B s45 (s46) | NOT_STARTED | Hàng đợi bị ngắt trước khi tới seed này (theo kế hoạch, s46 vốn không kịp xong) |
| A1–A6 | run_dirs, tree, ledger_check, splits, tau, VERIFY_ANSWERS, hygiene… | DONE | Đều parse được. Tệp MD kết thúc bình thường |
| A3 | repro_eval, repro_eval20, repro_d20 (928 file), a3_compare | DONE | A3 PASS (03:50) |
| A7 | FROZEN\v1 MANIFEST | DONE | SHA256 khớp **58/58**, không thiếu file. 56/56 file raw có thuộc tính +R |
| D1 | FMB test/train.zip, M3FD_Detection.zip | DONE | `testzip()` sạch (1125, 4885, 12603 mục). Không có file tải dở |
| D1 | M3FD_Fusion, roadscene, tno | DONE (cố ý bỏ qua) | Theo DATA_PROVENANCE: Fusion không có nhãn bbox; hai bộ kia ngoài phạm vi |
| D2 | data\FMB\night 38/38/38(/38), data\M3FD\night 255/255/255 | DONE | Khớp số ảnh night trong night_list; mọi ảnh verify OK |
| D3–D5 | alignment_report, label_stats, adapter_tests, power_MDE, scene_clusters | DONE | Đều parse được |
| E | TEST_LOG #29 | DONE | **1 lần**, không ghi trùng |
| E | seed_variance.csv | NOT_STARTED | e_log chỉ có dòng "start". Điều kiện chạy (≥ 2 seed TherA-B mới hoàn tất) chưa bao giờ đạt |
| REPORT | CP0_REPORT.md | PARTIAL | File nguyên vẹn nhưng là bản nháp lúc 03:51, chưa có kết quả G3/E |
| ZIP | CP0_*.zip | NOT_STARTED | Lịch là 07:58 |

## 4. File nghi hỏng (`suspect_files.csv`, 32 dòng, **0 dòng cần xử lý**)

- **Không có file nào CORRUPT.** Mọi ảnh trong các thư mục seed và `data\` đều qua `PIL verify()` và `load()`. Mọi zip đều qua `testzip`. Manifest khớp.
- Ảnh đang sinh lúc sập (01012N) **chưa được ghi**, nên không có PNG dở.
- File 0 byte:
  - 6 file log `audit\*.err` rỗng: stderr trống, vô hại.
  - 20 file `audit\a3c_names\*.png`: là **file giữ chỗ cố ý**, tạo bằng `New-Item` ở `audit\tools\a3_run.ps1:14` để làm danh sách tên. Vô hại.
- File sửa trong 2 phút trước khi khởi động lại:
  - `seed_progress.csv`, `g3_log.txt`, `s44\_timing.csv`: parse được, dòng cuối đầy đủ.
  - Ảnh s44 `01000N`, `01004N`, `01008N`: verify OK.
- **Không cần cách ly file nào.** Nếu muốn thật thận trọng, có thể chép (không di chuyển) 3 ảnh cuối của s44 vào `W:\RGB2Thermal\quarantine\s44_last3\` để so sánh sau. Không bắt buộc.

## 5. Sức khỏe máy (`health_now.txt`, lúc 09:13)

- **GPU:** RTX 5060 Ti, driver 610.88. 35 °C, 1.6/8.1 GB VRAM, 6.15 W. Power limit 180 W (= mặc định = tối đa). Trạng thái P5, không có cờ throttle. Không có process tính toán, chỉ có các ứng dụng desktop (Chrome, Edge, Discord, Steam, Zalo, Teams…).
- **Đĩa:** KIOXIA 1 TB và Kingston 500 GB NVMe đều Healthy/OK.
- **Dung lượng trống:** W: 24.9 GB, G: 145.2 GB, F: 132.2 GB, C: 16.4 GB, P: 109.5 GB.
- **RAM:** dùng 12.2/31.9 GB. Không còn tiến trình `python*` nào.
- **Power:** gói Balanced. Khi cắm điện: Sleep after = 0 (tắt), Hibernate after = 0 (tắt). Hybrid sleep bật, wake timers bật. Hỗ trợ S3, Hibernate, Fast Startup.
- **Windows Update:** ActiveHours 09:00 → 03:00. Không có cờ RebootRequired hay RebootPending. Không đặt tạm dừng cập nhật.

## 6. Kế hoạch chạy tiếp (chỉ đề xuất, chưa làm gì)

| Hạng mục | Chạy tiếp hay làm lại | Ước tính |
|---|---|---|
| **TherA-B s44** | **Chạy tiếp được**, không cần làm lại. `infer_custom.py:460` gán seed theo từng ảnh: `seed + crc32(tên ảnh)`. Lệnh G3 đã có `--skip-existing`. Vì vậy 49 ảnh còn lại sẽ giống hệt khi chạy liền một mạch, trong giới hạn nhiễu GPU (G2: lệch pixel ≤ 1). Chạy lại dòng TherA trong `g3_queue.ps1` với `--seed 44` và **`--deadline` mới**, vì 07:48 đã qua. | 49 × 36.5 s ≈ 30 phút, cộng ~1.5 phút import và nạp model. Nếu tắt bớt ứng dụng dùng GPU, có thể còn ≈ 29.3 s/ảnh, tức ~25 phút. |
| TherA-B s45 (tùy chọn) | Bắt đầu mới. Kế hoạch gốc dự kiến xong s45 lúc 07:02. | 98 × 36.5 s ≈ 61 phút |
| **Pha E** | Chạy lần đầu. Điều kiện ≥ 2 seed mới sẽ đạt khi s44 xong. `e_run.ps1` đang cứng hạn 07:58/07:40, nên **cần sửa mốc thời gian** (hoặc truyền tham số) trước khi chạy. Mục TEST_LOG #29 đã có; **không ghi lại**. | Chưa có số đo. Ước lượng thô 10–20 phút trên CPU 1 luồng, dựa vào A3 (03:24–03:50 cho 3 lượt đánh giá) |
| CP0_REPORT | Cập nhật bản nháp bằng kết quả G3/E và thêm một mục về sự cố này | ~10 phút |
| Zip CP0 | Chạy `build_zip.py` | < 2 phút |
| **Tổng** | Tối thiểu (s44 + E + báo cáo + zip) | **≈ 55–65 phút**. Thêm s45: **≈ 2 giờ** |

- **Cách ly:** không cần (mục 4).
- **D21, D22, TEST_LOG #29:** mỗi mục chỉ xuất hiện 1 lần, không cần đính chính. Đề xuất: khi chạy tiếp, thêm **một dòng ghi chú** trong RUN_STATUS hoặc CP0_REPORT nói rằng G3 bị ngắt lúc 05:29 do Windows Update và s44 được chạy tiếp bằng `--skip-existing`. Không thêm mục DECISIONS mới, vì không có quyết định nào thay đổi.
- **Rủi ro lặp lại sự cố:**
  - **Rủi ro chính là Windows Update.** ActiveHours 09:00–03:00 có nghĩa là khung 03:00–09:00, đúng giờ chạy qua đêm, được phép khởi động lại. Hiện không còn cờ chờ khởi động lại, nên rủi ro ngắn hạn thấp, nhưng các đợt cập nhật sau vẫn có thể lặp lại. Để bạn tự chọn, không tự đổi: (a) **Settings → Windows Update → Pause updates** trong lúc chạy dài; hoặc (b) đổi ActiveHours để phủ khung chạy (tối đa 18 giờ).
  - Không có dấu hiệu quá tải điện hay nhiệt: GPU chạy ở mức mặc định 180 W và không có cờ throttle. **Không cần hạ power limit.** Nếu vẫn muốn giảm tải, có thể chọn 150–160 W (`nvidia-smi -pl`); việc này do bạn quyết.
  - Sleep và hibernate khi cắm điện đều đã tắt. Không có rủi ro từ phía này.
- **Thời gian quét:** khoảng 5 phút (09:11–09:16).
