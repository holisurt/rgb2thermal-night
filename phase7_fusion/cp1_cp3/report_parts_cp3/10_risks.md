## 10. Rủi ro còn lại cho bài báo

1. **Rò rỉ ở KAIST.**
   - ThermalGen: style 14 = KAIST.yml, train trên `kaist_train` (set00–05); test set09–11 nằm ngoài train. TG vẫn đã thấy **cùng camera và cùng khu vực**, nên KAIST-N là "khác cảnh, cùng domain" với TG, không phải zero-shot.
   - TherA-B: KAIST không có trong danh sách MIRAGE_HD của code. Nội dung IR500K chưa kiểm, nên không loại trừ được việc TherA-B đã thấy KAIST.
   - Cần ghi rõ trong bài.
2. **TG style 14 yếu bất thường trên KAIST-N**: pearson ≈ 0,24, PSNR ≈ 14,8 dB, ảnh sáng bão hòa, bầu trời "nóng". Đã loại trừ hai lỗi kỹ thuật: hình học khớp (đã kiểm F_qual), và ảnh vào TG đúng thứ tự kênh (tương quan với frame gốc sau crop/resize = 1,0 ở cả 3 kênh). Nhưng có thể do **lệch tiền xử lý**: crop [64,0,576,512] và chuẩn hóa LWIR 8-bit của mirror có thể khác dữ liệu train KAIST của TG. Chưa kiểm vì không được tải thêm dữ liệu. Hệ quả: H1 và H5 trên KAIST đạt với **biên rất lớn**; độ lớn này không nên được trình bày như đại diện cho TG.
3. **H3 trên KAIST dựa trên nhóm nhỏ**: chỉ ~11–12 blob giả "both" mỗi seed (so với ~130 TG-only và ~640 B′-only), nên CI rộng. Kết luận đúng chiều ở mọi seed, nhưng độ lớn không chắc.
4. **E8**: H6 KHÔNG ĐẠT theo cấu trúc (κ\* = ∞). Phát biểu được bảo vệ là: "phục hồi theo cổng biên độ không cải thiện R2; ở mọi κ đã thử, nó tăng false_hot". Không được trình bày E8_k3 như kết quả xác nhận.
5. **Số seed B không đều giữa các domain**: MSRS 10; FMB và KAIST 4–6; M3FD-N 2. CI ở M3FD-N còn rộng; M3FD-N cũng là đối chứng rò rỉ (TG và TherA có thể đã thấy M3FD).
6. **Vật sát ngưỡng (§6) là khám phá**, chưa có giả thuyết đăng ký trước.
7. **Bảng và hình là bản nháp đóng băng v2** (`FROZEN\v2_draft`, chỉ đọc). Bản chính thức phải tạo lại từ `raw\` và đối chiếu `MANIFEST.sha256`.
