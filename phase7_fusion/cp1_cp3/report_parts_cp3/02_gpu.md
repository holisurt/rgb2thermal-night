## 2. GPU

**Hàng đợi.** File `P4\P7\tools\g_cp3_queue.ps1` (một tiến trình, PID 28164).
- Trước mỗi ảnh kiểm cờ STOP; dùng `--skip-existing`.
- Dừng sạch lúc 13:45; sau mỗi job đếm ảnh và đọc mã thoát thật.
- TG chạy qua `tg_shim.py`, TherA chạy trong venv gốc. Không có launcher nào bị SAC chặn.

**Kiểm tái lập đầu phiên (23:10–23:12):**
- TG MSRS s42: PSNR **100 dB**, giống từng bit (ngưỡng 99);
- TherA clean98 s42: min PSNR **68,73 dB** (ngưỡng 60).

**Thứ tự đã chạy:**
- **F1** TherA-B FMB s46 (23:12–00:39).
- **F1b** TG10 FMB s46–51: job thêm, xem §9 #2 (00:39–01:01).
- **K1** VLM cache KAIST-N 240/240 (01:01–01:03), rồi TG style 14 s42–51 (01:03–01:51).
- **K2** TherA-B KAIST-N s42, s43, s44, s45, mỗi seed ~1 giờ 58 phút (01:51–09:44).
- **F2** TherA-B FMB s47 (09:44–11:10), s48 (11:10–12:36), rồi s49 (12:36–13:44): dừng sạch theo hạn 13:45 ở 138/175 ảnh (rc 4 = dừng theo hạn), **không dùng** vì chưa đủ ảnh.

Mọi job hoàn tất đều rc 0 và đủ ảnh; job duy nhất không đủ ảnh là F2 s49, bị dừng theo hạn. Tổng thời gian sinh ảnh là 14,45 GPU-giờ trong 14,6 giờ wall-clock (23:10–13:44), tức GPU gần như không nghỉ. Lúc 13:46: GPU 0%, không còn tiến trình python nào của CP3. Số đếm từng job như bảng dưới.
