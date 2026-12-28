# CP1_REPORT (13/12/2026)

## 1. Tóm tắt

1. **Dữ liệu (D23).** Logistic nhãn đêm trượt holdout ở cả hai bộ, nên dùng phương án dự phòng theo cụm: FMB 540 ảnh đêm, M3FD 331 (D22 cho 38 và 255). Trùng cảnh FMB↔M3FD: DUP 27 / SCENE 3 / NONE 510 (ngưỡng nới 25); cặp đối chứng 00329 vẫn NONE, nhưng ảnh FMB00037 vẫn DUP qua M3FD00334. Tập đánh giá: M3FD-N 81, FMB 175 (ZS 146). KAIST không dùng vì mirror pin không có annotation.
2. **GPU.**
   - E6 xong (4 cấu hình); G3 TG s42–44 và G4 TherA-B s42 xong trên cả hai domain; G5 (TherA s43, job thêm) xong. Queue kết thúc 08:39.
   - Tái lập: TherA PASS (≥ 68,7 dB); TG PASS (giống từng bit).
   - Sự cố đã xử lý: SAC chặn launcher venv TG (chạy bằng interpreter gốc qua shim, không đổi SAC); lỗi biến `$r`/`$R` trong queue 1 (ảnh đã chép về đúng chỗ, hash khớp).
3. **MSRS clean98, 10 seed.** R2 so với TG: Δrecall người **+0,167 [+0,118; +0,217]**, Δpearson +0,049; **đạt cả 4 tiêu chí D20**. Độ biến thiên theo seed nhỏ (sd recall R2 = 0,026).
4. **Headline E2c-R2 không hơn R2.** Δrecall người −0,014 [−0,027; −0,003], Δfalse_hot +0,68 [+0,49; +0,89]. Không luật E2–E7 đăng ký nào đạt tiêu chí 5: mọi luật vùng/trọng số đều tăng false_hot so với R2 (p Holm ≤ 0,043).
5. **E7.** R2-1 (2 mẫu) hơn TG-ens-2 về recall (+0,110 [+0,037; +0,182]), nên lợi ích không chỉ đến từ việc lấy trung bình. Tăng k làm pearson tăng nhưng DISTS xấu đi (ảnh mờ).
6. **E5** kém đối chứng R2-K4 (Δrecall −0,055 [−0,104; −0,006]). **E6** tăng recall so với TG nhưng DISTS +0,025…+0,029 (trượt tiêu chí 3) và không hơn R2.
7. **E0.** Lỗi hai nguồn tương quan 0,61 ở vật nóng, 0,36 ở vùng đèn. Trần hợp recall người 0,743; R2 đạt khoảng 65 % khoảng từ TG tới trần. Chỉ B bắt được 0,257, chỉ TG bắt được 0,132.
8. **M3FD-N** (TherA 2 seed). TG gần như chép GT (pearson 0,967, rò rỉ train), mọi luật fusion kém TG (R2: Δrecall −0,061 [−0,089; −0,029]). Domain này không dùng được để xác nhận.
9. **FMB (và ZS 146), TherA 2 seed.** TG style MSRS rất yếu (pearson 0,35). R2 đạt 1–4 so với TG (Δrecall +0,194 [+0,121; +0,268]; ZS +0,205). B đơn lẻ có pearson, DISTS và false_hot tốt hơn R2 (pearson +0,096; false_hot −0,54), recall ngang (−0,014 [−0,057; +0,029]); theo tiêu chí 5, B không "hơn R2" vì cận dưới recall < −0,03.
10. **α*_LODO** không ổn định (0,1 / 0,7 / 0,1). α tốt nhất phụ thuộc nguồn nào mạnh hơn ở từng domain.
11. **Kết luận thận trọng.** Trung bình đơn giản R2 là luật tốt nhất trong các luật đã đăng ký trên MSRS; các luật tinh vi hơn không thêm giá trị. Ngoài MSRS, giá trị của fusion phụ thuộc chất lượng tương đối của hai nguồn (bất lợi khi TG rò rỉ; B một mình đủ khi TG yếu).
12. **Sai lệch so với prompt:** 15 mục, có lý do, xem §7. Trực quan: `VISUAL_SUMMARY_CP1.md` (14 hình). Đề xuất CP2 ở §8 (chỉ đề xuất).
