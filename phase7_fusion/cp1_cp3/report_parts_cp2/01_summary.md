# Báo cáo CP2 — cơ chế, baseline công bằng cho FMB, thêm seed, KAIST (13/12/2026)

## 1. Tóm tắt

1. **GPU xong hết phần đăng ký**, trừ KAIST:
   - G1: TG style 7, FMB, s42–51;
   - G2a, G2b: TherA-B s44, s45 trên FMB;
   - thêm job đuôi TG10 s45.
   Tái lập TG giống từng bit. GPU rảnh từ 17:25.
2. **C1: giả thuyết "R2 là bộ lọc đồng thuận mềm" được ủng hộ** (MSRS, 10 seed). Trong R2:
   - blob giả chỉ một nguồn có còn sống 0,33 (TG-only) / 0,32 (B-only), so với 0,80 khi cả hai nguồn có;
   - blob thật: 0,51 / 0,50 so với 0,98;
   - Δ(both − đơn nguồn) ≈ +0,47, CI loại 0.
3. **C1, phần biên độ: phép xấp xỉ "z_R2 ≈ 0,5·z_B′" bị bác.** Hệ số thực là 0,78 [0,74; 0,83]. 77% vật TG bỏ sót mà B′ bắt được vẫn vượt ngưỡng trong R2. Khoảng cách 0,416 so với 0,526 đến từ các vật sát ngưỡng.
4. **C1, đèn:** chỉ 24% false hot của B nằm trên đèn, ngang TG (25%). Tiền đề của E2b sai. E2c-R2 tăng false_hot vì nó cứu lại blob giả B-only (0,50 so với 0,32 ở R2).
5. **C2 (khám phá): R2-sym là phép affine của R2**, nên recall, pearson và false_hot không đổi. R2-sym chỉ sửa tông tuyệt đối (FMB-TG10: DISTS −0,081, PSNR +3,2 dB). Không đạt tiêu chí 5 ở đâu.
6. **C2 (khám phá): E1 α 0,4 phụ thuộc nguồn nào mạnh hơn.**
   - Đạt tiêu chí 5 trên MSRS (trong mẫu) và M3FD-N (rò rỉ).
   - Thua R2 trên FMB-TG10; ngang R2 trên FMB-TG7.
   - Không có α cố định nào tốt đồng đều.
7. **C3: style 7 hợp FMB hơn nhiều** (pearson TG 0,669 so với 0,350). Khi đó R2 hơn cả TG7 lẫn B:
   - pearson +0,035 và false_hot −1,00 so với B;
   - recall so với B +0,030 [−0,008; +0,067], chưa có ý nghĩa.
   Không luật D24 nào hơn R2 trong pipeline này.
8. **C4: với 4 seed B, "B so với R2" (TG10) nằm đúng ở biên tiêu chí 5(ii).**
   - B hơn R2 ổn định ở pearson (+0,10), DISTS (−0,09) và false_hot (−0,6).
   - Recall ngang nhau, cận dưới CI khoảng −0,03: trượt trên FMB-ALL (−0,033), đạt trên FMB-ZS (−0,028).
   - R2 vẫn đạt tiêu chí 1–4 so với TG10 ở mọi số seed (recall +0,18).
9. **C5 — khi nào fusion có ích:** R2 hơn nguồn tốt hơn khi hai nguồn gần ngang nhau (MSRS, FMB-TG7). R2 thua nguồn tốt hơn khi một nguồn yếu hẳn (FMB-TG10) hoặc rò rỉ GT (M3FD-N). E5 không hơn R2-K4 trên FMB (cả hai style), giống MSRS.
10. **KAIST bị bỏ qua:** hai nguồn được phép không có annotation test. Không tải gì, không ghi D28/#35. Có 12 sai lệch so với prompt (§9). Đề xuất CP3 (§10) cần người dùng quyết định nguồn annotation KAIST.
