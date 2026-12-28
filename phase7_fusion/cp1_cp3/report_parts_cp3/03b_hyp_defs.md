### 3.2 Giả thuyết đã đăng ký (D28) và quy tắc kết luận (TEST_LOG #35)

Giả thuyết và quy tắc được ghi lúc 23:24–23:33 ngày 13/12, **trước** khi sinh ảnh KAIST đầu tiên. Không giả thuyết nào bị sửa sau khi xem số.

| H | phát biểu (D28) | ĐẠT khi |
|---|---|---|
| H1 | R2 đạt tiêu chí 1–4 so với TG | cả 4 tiêu chí đạt |
| H2 | không luật vùng/trọng số nào (E2a/b/c, E3, E4, nền TG hay R2) đạt tiêu chí 5 so với R2; và Δfalse_hot(E2c-R2 − R2) > 0 | không luật nào đạt tiêu chí 5, và ước lượng điểm > 0 |
| H3 | trong R2, blob giả "both" sống nhiều hơn blob giả đơn nguồn ít nhất 0,2 | Δ ≥ 0,2 và CI dưới > 0 cho **cả** TG-only và B′-only. KHÔNG ĐẠT nếu CI trên < 0,2 ở một nhóm |
| H4 | g = pearson(B) − pearson(TG). Nếu \|g\| ≤ 0,10: R2 hơn cả hai nguồn. Nếu \|g\| > 0,10: R2 kém nguồn tốt hơn | theo nhánh, CI loại 0 đúng hướng |
| H5 | cùng số mẫu: recall người R2-1 > TG-ens-2 | CI dưới > 0 |
| H6 | E8(κ\*) đạt tiêu chí 5 so với R2 | tiêu chí 5 |

Thống kê dùng mọi seed B đã đủ 240 ảnh lúc đóng gói, cùng mọi seed TG đủ ảnh. Bootstrap theo **cụm 10 s** (82 cụm), 2000 lần, seed 0.
