
**Đọc.**
- Cơ chế "đồng thuận mềm" của R2 **lặp lại ở cả 5 domain/pipeline**: blob giả mà chỉ một nguồn vẽ bị trung bình 50/50 làm mờ dưới ngưỡng, còn blob mà cả hai nguồn cùng vẽ thì còn lại.
  - both − đơn nguồn, blob giả: MSRS +0,47/+0,48; FMB-TG10 +0,42/+0,73; FMB-TG7 +0,52/+0,64; KAIST-N +0,60/+0,51; M3FD-N +0,34/+0,35 (CI rộng: 2 seed B, 34 cụm cảnh).
  - Ở mọi domain, CI dưới đều > 0.
- Cùng cơ chế đó cũng lọc mất **vật thật đơn nguồn**: chỉ 18–51% vật thật đơn nguồn còn sống, so với 88–98% ở nhóm "both". Đây chính là chi phí recall đo ở §6. Lọc đồng thuận không phân biệt thật hay giả; nó chỉ phân biệt "một nguồn" hay "hai nguồn".
- Hệ quả cho bài báo: lợi ích của R2 về false_hot và chi phí về vật sát ngưỡng là **hai mặt của cùng một cơ chế**. Vì thế các luật dán vùng hay dán blob (E2, E8) không thể lấy lại recall mà không mang theo blob giả.
- Hình: `final/figs/F_mechanism.png`. Bảng: `final/T5_mechanism.csv` (cả E1 α 0,3/0,7, E2c-R2, E8_k3).
