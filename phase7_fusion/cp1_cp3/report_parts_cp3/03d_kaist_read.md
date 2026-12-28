### 3.4 Mức tuyệt đối trên KAIST-N và cách đọc

| cấu hình | recall người | pearson | DISTS ↓ | false_hot/ảnh |
|---|---|---|---|---|
| TG (style 14, 10 seed) | 0,197 [0,153; 0,248] | 0,237 [0,195; 0,276] | 0,307 | 0,63 [0,46; 0,82] |
| B = TherA-B (4 seed) | 0,361 [0,290; 0,432] | 0,728 [0,702; 0,751] | 0,193 | 3,13 [2,71; 3,52] |
| **R2** (4 seed) | 0,334 [0,266; 0,404] | 0,599 [0,572; 0,626] | 0,263 | 1,25 [1,00; 1,50] |
| R2-sym (khám phá D27) | 0,334 | 0,599 | 0,232 | 1,25 |
| E1 α 0,4 (khám phá D27) | 0,313 | 0,531 | 0,270 | 0,85 |

Mức trung bình qua seed; CI 95% bootstrap theo cụm 10 s. Nguồn: `stats_cp3/kaistN/levels.csv`.

**Đọc.**
- **KAIST là domain mà B là nguồn tốt hơn hẳn** (g = +0,49, lớn nhất trong mọi domain). TG style 14 yếu bất thường ở đây; xem rủi ro §10.2.
- Đúng như dự đoán đăng ký trước, cùng chiều với FMB-TG10:
  - R2 **hơn TG** rõ (H1);
  - R2 **kém B** về pearson và DISTS (H4, nhánh |g| > 0,10);
  - recall người của R2 ngang B: R2 − B = −0,027 [−0,067; +0,014];
  - R2 cắt false_hot của B **~60%** (−1,88 [−2,13; −1,62] blob/ảnh);
  - R2 kém B rất xa về PSNR (−11,9 dB), vì TG kéo tông lệch xa GT.
- Đây là **phép thử dự đoán**: điểm KAIST (ngôi sao trong F_when) rơi đúng vùng mà quy luật "khi một nguồn tốt hơn hẳn, trung bình 50/50 kém nguồn đó về tương quan" dự báo.
- **H2:** không luật vùng hay trọng số nào hơn R2 theo tiêu chí 5. Luật mạnh nhất là E2c-R2: nó **tăng** false_hot so với R2 (+0,136 [+0,087; +0,186]).
- **H3:** blob giả mà cả hai nguồn cùng vẽ sống sót trong R2 nhiều hơn blob giả đơn nguồn 0,51–0,60. Đây là cơ chế đồng thuận mềm, lặp lại trên miền mới. **Cảnh báo:** nhóm "both" chỉ có ~11–12 blob giả mỗi seed (46 qua 4 seed), nên CI rộng.
- **H5:** cùng 2 mẫu sinh, R2-1 (một TG + một B) có recall người hơn TG-ens-2 là +0,124 [+0,068; +0,176]. Nhưng R2-1 **không** hơn B′-ens-2 (−0,030 [−0,077; +0,022]). Lợi ích của R2 trên KAIST đến từ việc thêm B, không phải từ việc ghép.
- **H6:** KHÔNG ĐẠT theo cấu trúc (κ\* = ∞, xem §4).
