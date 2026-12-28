## 9. CHANGELOG và mọi lệch so với prompt

Toàn bộ thay đổi, mỗi dòng một thay đổi kèm SHA256 sau thay đổi, nằm ở `P4\P7\CHANGELOG.md` (trong zip). Mốc thời gian trong CHANGELOG là **chuẩn**. Bảng dưới liệt kê mọi lệch.

| # | lệch | lý do / phương án an toàn | ảnh hưởng |
|---|---|---|---|
| 1 | Bắt đầu 13/12 23:08 thay vì 14/12 01:00 | prompt dán lúc 23:07 và người dùng duyệt nguồn MLPD lúc đó; bắt đầu sớm cho thêm ~2 giờ GPU | không đổi giao thức |
| 2 | Thêm job GPU **F1b**: TG style 10 FMB s46–51 (~22 phút) | CP2 chỉ có TG10 FMB s42–45; B s46+ cần TG cùng seed để ghép cặp theo D23 | FMB-TG10 dùng được mọi seed B mới |
| 3 | KAIST: chỉ tải **240** cặp frame đã chọn (104 MB), không tải đủ 797 frame đêm | ít dữ liệu hơn mức cho phép (≤ 1 GB); quy tắc chọn được ghi trước khi lọc | không |
| 4 | KAIST: hộp `ignore = 1` (100 hộp) **bị loại** khỏi nhãn person, không tính là âm hay dương | theo quy ước đánh giá KAIST/MLPD; ghi D28 trước khi sinh ảnh | recall chỉ tính trên người rõ |
| 5 | **κ\* = ∞** (không κ nào thỏa ràng buộc): E8 ≡ R2, H6 KHÔNG ĐẠT theo cấu trúc; thêm **E8_k3** làm phân tích **khám phá**, với họ Holm riêng | giữ đúng ràng buộc đã đăng ký, không nới sau khi xem số | §4 |
| 6 | Nhãn giờ trong TEST_LOG #35–#37 ("23:5x", "23:55") và D29 ("chốt 23:35") **không chính xác**. Giờ thật: #37 ≈ 23:24; #35, #36, D28, D29 ≈ 23:33; κ\* chốt ≈ 23:31 | file chỉ được ghi nối, nên không sửa tại chỗ; đính chính ghi ở CHANGELOG | thứ tự "đăng ký trước khi đánh giá" vẫn đúng: lần sinh ảnh KAIST đầu tiên lúc 01:03 |
| 7 | Bộ điều phối CPU **`cp3_auto.ps1`** tự đánh giá mỗi seed ngay khi đủ ảnh (≤ 5 tiến trình 1 luồng, IDLE; dừng 14:05) | prompt yêu cầu đánh giá song song với GPU; tránh phải chờ thủ công | không |
| 8 | `cp3_stats.py` **loại cặp (cấu hình, seed) chưa đủ ảnh**, ngoài việc loại seed B chưa đủ | lần chạy thử đầu gặp E8_k3 FMB-TG7 s46 có 51 ảnh vì B s46 chưa xong | đúng nguyên tắc "chỉ dùng seed đủ ảnh" |
| 9 | Cột E8 trong **F_qual** hiển thị **κ = 3** (khám phá), vì κ\* = ∞ sẽ cho cột giống hệt R2 | chú thích hình ghi rõ | chỉ ảnh minh họa |
| 10 | E8_k3 chạy bổ sung trên **M3FD-N s42–43** bằng tay (cp3_auto không có job M3FD-N) | báo cáo E8 trên mọi domain | thêm 1 dòng trong §4.2 |
| 11 | `DATA_PROVENANCE.md` được **ghi nối thêm** mục KAIST CP3 (không sửa phần cũ) | prompt §3 yêu cầu ghi nguồn tải | không |
| 12 | Chạy lại ensemble E7 của FMB-TG10 vào `eval_cp3` (TG10 nay đủ 10 seed). Thêm vào `cp3_stats.py` bước khử trùng lặp, trong đó thư mục sau thắng | có TG-ens-10 cho T4; tránh đếm hai lần | số cũ không đổi: `cp1_stats` vốn đã lập chỉ mục theo cùng khóa, dòng sau thắng |
| 13 | `cp3_auto.ps1` dừng sớm lúc 13:23 bằng cờ STOP_EVAL (hạn gốc 14:05) | mọi seed đủ ảnh đã đánh giá xong | không |
| 14 | Hai chỗ trình bày trong hình: chú giải F_when và F_alpha chuyển ra ngoài vùng vẽ | kiểm bằng mắt thấy chú giải che dữ liệu | không đổi số |
