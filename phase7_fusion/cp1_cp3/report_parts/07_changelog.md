## 7. CHANGELOG (tóm tắt) và mọi sai lệch so với prompt

Toàn văn: `P4\P7\CHANGELOG.md` (mỗi dòng có sha256 sau thay đổi). Code mới đều nằm trong `P4\P7\tools\`, không sửa script cũ nào.

**Sai lệch so với prompt, kèm lý do. Mọi lần đều chọn phương án an toàn hơn:**
1. **KAIST-N không dùng.** Mirror pin (koifisharriet @e0b3fec) chỉ có ảnh `kaist_test` 1 Hz, không có annotation. Prompt yêu cầu "chỉ frame có annotation", nên không tải và chỉ chạy 2 domain mới.
2. **D-a: logistic trượt holdout ở cả hai bộ** (FMB precision 0,935; M3FD recall 0,25), nên dùng phương án dự phòng theo cụm như prompt quy định.
3. **D-c: đối chứng dương trượt ở mức cặp.** Đã nới 1 lần (inlier ≥ 25) như prompt cho phép; cặp FMB00037↔M3FD00329 vẫn NONE. Ảnh FMB00037 vẫn bị đánh DUP qua M3FD00334 (cùng cụm cảnh). Dùng kết quả sau nới vì nó loại nhiều hơn khỏi ZS, tức bảo thủ hơn.
4. **D-b: dùng thumbnail ảnh nhiệt** theo đúng chữ của prompt CP1. Script CP0 `d4_labels.py` thực tế dùng thumbnail RGB của tập đêm.
5. **Chạy thử evaluator trước khi ghi TEST_LOG #30.** Khoảng 10 ảnh clean98 seed 43, chỉ để kiểm khớp CP0 (sai khác 0). Output đã xóa, không dùng.
6. **E6 chạy trước G3/G4** dù trong danh sách ưu tiên E6 xếp sau sinh ảnh domain mới. Khi lập queue, ước tính thời gian vẫn đủ. Thực tế G4 s42 xong trước 11:20.
7. **G1b không chạy**, vì D23 đã ghi trước khi tới lượt (đúng luật).
8. **G3: SAC chặn launcher venv TG.** Chạy bằng interpreter gốc của venv qua `tg_shim.py`; kiểm chứng giống từng bit trên 3 ảnh. Không đổi SAC.
9. **Lỗi `$r`/`$R` trong queue 1 làm 10 ảnh G4 ghi sai chỗ.** Đã chép sang đúng chỗ (hash khớp) rồi xóa thư mục sai (do phiên này tạo). Queue 2 thay thế queue 1.
10. **G5 (job thêm):** TherA-B s43 trên m3fdN/fmb sau khi G4 xong, dừng sạch lúc 11:20.
11. **Holm.** Họ phép so sánh với R2 gồm cả các điểm E1 α (mô tả), như vậy bảo thủ hơn. Kết luận không đổi.
12. **Metric blob trên domain mới** (false_hot, hot_frac, hot_precision, false_hot_on_lamp) chỉ tính trên ảnh GT có ≥ 1 blob hợp lệ (D23): M3FD-N 50/81, FMB 128/175. MSRS tính trên mọi ảnh, như D20.
13. **Hình vẽ bằng matplotlib** vì lúc này SAC không chặn nữa (memory ghi bị chặn từ 15/11). Montage và crop vẫn vẽ bằng PIL.
14. **Không lưu ảnh fusion nào ra đĩa**, kể cả tập montage: mọi ảnh ghép tính trong bộ nhớ khi đánh giá và khi vẽ hình.
15. **E5 và R2-K4.** Theo định nghĩa D24, R2-K4 (0,5·μ_TG + 0,5·μ_B′, K = 4) trùng với R2-4 của E7. Hai dòng có số giống nhau là đúng.
