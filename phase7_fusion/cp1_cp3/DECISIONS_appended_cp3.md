# Phần ghi nối thêm vào P4\P6\DECISIONS.md ở CP3

## D28 — KAIST-N, domain xác nhận chưa chạm (13–14/12/2026)

- **Dữ liệu:**
  - annotation test từ `sejong-rcv/MLPD-Multi-Label-Pedestrian-Detection@8e583929a97b9f959634efa69174435ad0252a57`, file `evaluation_script/KAIST_annotation.json` (sha256 07f525a4…d9a525d; 2.252 ảnh, 4.254 hộp, `info_improved`: **improved annotation, Liu et al., BMVC 2016** cho test-all-20 set06–11) và danh sách `src/imageSets/test-all-20.txt` (sha256 3964851…eecbe3b6f; 2.252 dòng). Chỉ hai file này được tải (1,64 MB).
  - frame từ mirror koifisharriet/KAIST-Multispectral-Pedestrian-Benchmark @e0b3fec736a317101174e1e84d076095eae7be14 (`kaist_test`, 1 Hz): 797/797 frame đêm khớp tên; chỉ tải 240 cặp đã chọn (480 file, 104 MB).
  - đêm = set09–11 (797 frame); **mọi frame đêm đều được nhận** (quy tắc ghi CHANGELOG trước khi lọc);
  - cụm 10 s = (set, video, frame // 200) ở 20 fps (82 cụm), tối đa 3 ảnh/cụm, ≤ 240 ảnh, seed 0 → **240 ảnh, 82 cụm**, eval_set.csv sha256 c804317174961703e0d7074a8422afb769b10729e2f85d968d8fa355d3c6582e.
  - crop [64,0,576,512]; person = hộp `ignore == 0` (277 người, 202 người nóng z_GT > 0,25, 121 ảnh có người); hộp `ignore == 1` (người khó / people / person? theo bộ improved, 100 hộp) bị loại; cyclist → two_wheeler (không có trong file); KAIST không có nhãn xe và đèn → không có recall xe.
  - MDE Δrecall người (80%, α 0,05): 0,105 (ρ 0,082) / 0,127 (ρ 0,2).
- **Pipeline:**
  - TG style KAIST (14), CFG 2, NFE 20, seed 42–51;
  - TherA-B v1 (prompt v1, z̄ của MSRS, DDIM 100, CFG 3.5/1.5), seed 42–45;
  - tone-match và mọi luật theo D24; R2-sym và α 0,4 theo D27; E8 theo D29 với κ* chốt trên MSRS.
- **Giả thuyết đăng ký trước:**
  - **H1:** R2 đạt tiêu chí 1–4 so với TG.
  - **H2:** không luật vùng/trọng số nào (E2a/b/c, E3, E4, cả nền TG lẫn R2) đạt tiêu chí 5 so với R2; và E2c-R2 có Δfalse_hot so với R2 > 0.
  - **H3:** trong R2, tỉ lệ còn sống của blob giả "both" lớn hơn của blob giả đơn nguồn ít nhất 0,2 (CI loại 0).
  - **H4:** gọi g = pearson(B) − pearson(TG) trên KAIST. Nếu |g| ≤ 0,10 thì pearson(R2) > max(pearson(TG), pearson(B)) với CI loại 0. Nếu |g| > 0,10 thì pearson(R2) < pearson của nguồn tốt hơn.
  - **H5:** với cùng số mẫu, recall người của R2-1 lớn hơn TG-ens-2 (CI > 0).
  - **H6 (E8):** E8 với κ* đạt tiêu chí 5 so với R2. Hướng không xác định trước.
- **Thống kê:** theo D25, bootstrap 2000 seed 0 theo cụm 10 s; quy tắc ĐẠT / KHÔNG ĐẠT / KHÔNG KẾT LUẬN cho từng H ghi ở TEST_LOG #35 (trước khi đánh giá).

## D29 — Luật E8 "phục hồi có cổng" (13–14/12/2026)

- **Định nghĩa:** như prompt CP3, mục C1 (code `P4\P7\tools\e8_cp3.py`): blob theo `fusion_rules.hot_blobs_rule`; đơn nguồn = dilate 3 px (ellipse 7×7) không chạm blob nào của nguồn kia; cổng = median z_S (`fusion_rules.zloc`) ≥ κ; m_S = softmask; chỗ hai mặt nạ cùng > 0 → giữ R2; F = m_B·B′ + m_TG·TG + (1 − m_B − m_TG)·R2. Unit test κ = ∞ → R2 giống từng bit: PASS.
- **Dò κ:** chỉ trên MSRS seed 42–46, lưới {0,5; 0,75; 1,0; 1,25; 1,5; 2,0; 3,0}. Mục tiêu: max Δrecall người so với R2, với ràng buộc Δfalse_hot ≤ 0 và Δpearson ≥ −0,005. Báo thêm trên seed 47–51.
- **Áp dụng:** κ* = **∞** (chốt 13/12 23:35, ghi CHANGELOG và RUN_STATUS trước khi áp lên domain khác): **không κ nào trong lưới thỏa ràng buộc** — mọi κ làm tăng false_hot so với R2 (κ = 3: +0,114 [+0,073; +0,157]; κ ≤ 2: +0,95 đến +2,06), Δrecall người trong [−0,001; +0,002]. Vì vậy E8(κ*) ≡ R2 và H6 KHÔNG ĐẠT theo cấu trúc (tiêu chí 5 đòi khác R2). **Khám phá thêm (không phải H6):** E8 với κ = 3,0 (κ vi phạm ít nhất) được chạy trên FMB (khám phá) và KAIST (khám phá), nhãn "E8_k3 (khám phá)".
