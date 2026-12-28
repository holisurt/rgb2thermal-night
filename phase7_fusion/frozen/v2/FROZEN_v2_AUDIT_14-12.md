# FROZEN v2 — biên bản kiểm độc lập của Claude (14/12/2026, 20:30)

Biên bản này đi kèm `FROZEN\v2\` (bản sao của `FROZEN\v2_draft\` do Claude Code tạo lúc 13:45). Nó ghi lại những gì đã được kiểm độc lập, những chỗ phải trình bày khác đi so với báo cáo CP3, và các nhận định có thể làm đổi kết luận (chưa kiểm).

Nguồn kiểm: `checkpoints\CP3_20261214-1345.zip` (354 file).

## 1. Đã kiểm

| # | nội dung | kết quả |
|---|---|---|
| A1 | Mọi giá trị số trong `FROZEN_LEDGER_v2_draft.md` (T1–T6) so với `final\T1…T6_*.csv` | **8.272 / 8.272 khớp** (sai số tương đối ≤ 1e-9) |
| A2 | T2: mean, sd, số seed của TG, B, R2 ở 7 domain/pipeline, tính lại từ `stats_cp3\<dom>\per_seed.csv` | **110 / 110 dòng khớp** |
| A3 | KAIST-N H1, H4: tính lại từ `eval_cp3\kaistN\*\per_image.csv` và `per_object.csv`, bootstrap 2000 theo 82 cụm 10 s, seed 42–45 | R2 − TG: recall người +0,145 [+0,084; +0,198], pearson +0,362, DISTS −0,044 (khớp). R2 − B: recall −0,027 [−0,068; +0,014], pearson −0,128 [−0,148; −0,108] (khớp) |
| A4 | false_hot trên KAIST-N | Khớp khi tính trên 206/240 ảnh có blob GT nóng (76 cụm), đúng quy ước EVAL-v1. Báo cáo CP3 không ghi điều này (xem N1) |
| A5 | Thứ tự đăng ký | D28, D29, TEST_LOG #35–#37 ghi lúc 23:24–23:33 ngày 13/12; cờ KAIST_READY lúc 23:33; ảnh KAIST đầu tiên lúc 01:03 ngày 14/12 (`g_cp3_log.txt`). **Đúng thứ tự** |
| A6 | Chọn κ\* cho E8 | Chỉ dùng MSRS seed 42–46 (`kappa_grid.csv`, tập `select_42_46`); mọi κ đều `feasible = False` ở cả tập chọn và tập báo cáo 47–51 |
| A7 | Bí mật, email, ảnh dữ liệu trong zip | Không có |
| A8 | Độ lệch do seed so với độ rộng CI | SD giữa seed của Δ nhỏ hơn 4–40 lần nửa độ rộng CI (CI do số ảnh/cụm quyết định). Chạy thêm seed không làm đổi kết luận nào; mức dịch dự kiến ≤ 0,007 recall, < 0,002 pearson |

## 2. Ghi chú bắt buộc khi trình bày (không đổi số)

- **N1 — Đơn vị false_hot.** false_hot/ảnh chỉ tính trên ảnh có ≥ 1 blob GT nóng (KAIST-N 206/240, 76 cụm). Phải ghi trong Methods.
- **N2 — H6 không phải phép thử.** κ\* = ∞ chốt lúc ≈ 23:31, D28 ghi lúc 23:33, nên kết quả "H6 KHÔNG ĐẠT" đã biết khi đăng ký. E8 trình bày là **kết quả âm, khám phá**: ở mọi κ thử, E8 tăng false_hot mà không tăng recall.
- **N3 — H3 phần lớn đúng do cấu trúc.** Trung bình 50/50 tự giảm một nửa tương phản của blob đơn nguồn. "Lặp lại ở 5 domain" là điều được dự đoán từ phép tính, không phải phát hiện. Phần có giá trị: chỉ 18–51% vật thật đơn nguồn còn sống; nhóm bị mất có z_B′ sát ngưỡng và TG tương phản âm (C4, khám phá).
- **N4 — Chế độ đêm.** Độ sáng RGB trung vị (Y): MSRS 28, M3FD-N 80, FMB 92, KAIST-N 108. Ảnh Y < 40: MSRS gần như toàn bộ, KAIST-N 1/240, FMB 0/175. **Chỉ MSRS (tập phát triển) là đêm tối**; mọi domain xác nhận là đêm có đèn.
- **N5 — TG trên KAIST-N yếu.** Pearson theo ảnh: trung vị 0,24, 13% ảnh âm; không đổi theo độ sáng RGB (tương quan −0,13). B giữ 0,68–0,77 ở mọi mức sáng. Biên lớn của H1, H5 trên KAIST phản ánh TG yếu nhiều hơn giá trị của fusion. Chưa loại trừ lỗi tiền xử lý (xem V1).
- **N6 — Bằng chứng chính cho "khi nào fusion có lợi" là E7 (cùng số lần sinh), không phải H1.** R2-1 so với B′-ens-2: MSRS và FMB-TG7 fusion thắng (pearson +0,112 / +0,027, false_hot −1,48 / −0,83, recall ngang); FMB-TG10 và KAIST-N fusion thua về pearson (−0,100 / −0,135). E7 hiện dựa trên **một cặp seed (42, 43)**.
- **N7 — CHANGELOG.** Các dòng 2026-12-13T23:25:34, 23:28:59, 23:33:14 (TEST_LOG), 2026-12-14T08:39:51 có dấu `|` trong nội dung làm vỡ cột bảng. Nội dung đọc được; không sửa (file chỉ ghi nối).
- **N8 — Nhãn giờ sai** trong TEST_LOG #35–#37 và D29 đã đính chính trong CHANGELOG; giờ trong CHANGELOG là chuẩn.

## 3. Kết luận được đóng băng ở v2

| # | phát biểu | độ chắc ở v2 |
|---|---|---|
| C1 | Khi hai nguồn ngang sức (\|g\| nhỏ), R2 hơn cả hai nguồn và hơn ensemble 2 mẫu của từng nguồn ở cùng chi phí | Trung bình (MSRS là tập phát triển; FMB-TG7 là pipeline độ nhạy) |
| C2 | Khi một nguồn tốt hơn hẳn, R2 kém nguồn đó về pearson | Khá chắc (H4 đăng ký trước, đúng trên KAIST; cùng chiều FMB-TG10), phụ thuộc V1 |
| C3 | Luật vùng/blob (E2a/b/c, E3, E4, E8) không hơn R2 ở domain nào | Chắc |
| C4 | Cơ chế: lọc đồng thuận; cái giá là mất vật thật đơn nguồn sát ngưỡng | Giải thích; một phần đúng do cấu trúc (N3) |

## 4. Nhận định có thể làm đổi kết luận — CHƯA kiểm ở v2

- **V1 — Pipeline TG trên KAIST.** Nếu TG cho kết quả tốt trên ảnh đêm thuộc tập train của nó, hoặc một biến thể tiền xử lý nâng mạnh pearson trên KAIST-N, thì ảnh TG trên KAIST phải sinh lại; KAIST có thể chuyển từ nhóm "một nguồn vượt trội" sang nhóm "ngang sức", ảnh hưởng C1, C2.
- **V2 — Đêm tối.** C1, C2 chưa được xác nhận ngoài MSRS ở đêm tối (N4).
- **V3 — Quy tắc không cần GT.** Chưa có cách quyết định khi nào ghép mà không cần ảnh nhiệt thật; α tối ưu đổi theo domain (KAIST 0,7; FMB-TG10 0,7–0,8; M3FD-N 0,1–0,4; MSRS 0,4).

Mọi kết quả sau v2 được ghi ở v3, không sửa v2.
