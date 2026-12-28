# CP3 — KAIST xác nhận, luật E8, chốt số liệu và hình (13/12 23:08 → 14/12 ~14:00)

## 1. Tóm tắt (12 dòng)

1. **KAIST-N xây xong theo D28.** Nguồn: annotation test của MLPD @8e58392 (2 file, 1,6 MB) cùng 240 cặp frame đêm từ mirror pin @e0b3fec (104 MB). Tập có 240 ảnh, 82 cụm 10 s, 202 người nóng. D28, D29 và TEST_LOG #35–#37 được ghi **trước** khi sinh ảnh KAIST đầu tiên.
2. **GPU chạy hết hàng đợi, mọi job rc 0 và đủ ảnh.** Gồm: TG14 KAIST s42–51; TherA-B KAIST s42–45; TherA-B FMB s46–48; TG10 FMB s46–51 (thêm). Tái lập đầu phiên: TG 100 dB, TherA 68,7 dB. s49 FMB dừng sạch lúc 13:45 khi chưa đủ ảnh và không được dùng.
3. **H1 ĐẠT:** R2 hơn TG trên KAIST ở cả 4 tiêu chí. Δrecall người +0,145 [+0,087; +0,197]; Δpearson +0,36.
4. **H2 ĐẠT:** không luật vùng hay trọng số nào hơn R2 theo tiêu chí 5. E2c-R2 tăng false_hot +0,136 [+0,087; +0,186].
5. **H3 ĐẠT:** blob giả "both" sống trong R2 nhiều hơn blob giả đơn nguồn +0,51 đến +0,60. Nhóm "both" nhỏ (~12 blob/seed) nên CI rộng.
6. **H4 ĐẠT (phép thử dự đoán):** g = +0,49 (B tốt hơn hẳn). Đúng như dự báo, R2 kém B về pearson: −0,128 [−0,149; −0,108].
7. **H5 ĐẠT:** R2-1 hơn TG-ens-2 về recall người +0,124 [+0,068; +0,176]. Nhưng R2-1 **không** hơn B′-ens-2 (−0,030, CI chứa 0).
8. **H6 KHÔNG ĐẠT theo cấu trúc.** Trên MSRS, không κ nào thỏa ràng buộc (mọi κ tăng false_hot), nên κ\* = ∞ và E8 ≡ R2 (unit test giống từng bit). E8_k3 (khám phá) tăng false_hot ở **cả 7** domain/pipeline (+0,04 đến +0,27) mà không thêm recall.
9. **Cơ chế đồng thuận mềm lặp lại ở 5 domain** (MSRS, FMB-TG10, FMB-TG7, M3FD-N, KAIST-N). Chính cơ chế này làm mất vật thật đơn nguồn (chỉ 18–51% còn sống).
10. **Vật sát ngưỡng (MSRS):** R2 làm rơi 23% vật mà TG bỏ sót và B bắt được. Nhóm bị rơi khác nhóm được giữ ở **z của B′ thấp** (AUC 0,21) và **TG tương phản âm** (AUC 0,24). Kích thước, khoảng cách tới đèn và độ sáng không phân biệt được hai nhóm.
11. **Đã chốt:** bảng T1–T6 cùng TABLES_FINAL.md; 7 hình cuối (PNG 300 dpi + PDF, kiểm bằng mắt, sửa 2 lỗi chú giải); FROZEN\v2_draft (ledger, raw, MANIFEST, chỉ đọc).
12. **Rủi ro chính:** TG style 14 yếu bất thường trên KAIST (pearson 0,24; có thể do lệch tiền xử lý), nên biên của H1 và H5 có thể bị phóng đại. M3FD-N mới có 2 seed B. Có 14 lệch hoặc bổ sung, đều ghi ở §9.
