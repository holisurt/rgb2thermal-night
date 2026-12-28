# CP5 · V2 — Kiểm kết luận trên đêm tối thật (LLVIP-N)

Kết quả mới, nhãn **v3**. Quy tắc theo D33 và TEST_LOG #41, ghi nối lúc 00:40, trước khi tải dữ liệu và trước mọi lần sinh ảnh. Bootstrap 2000 lần, seed 0, theo cụm.

## 1. Tóm tắt (8 dòng)

1. **H9 ĐẠT.** g = pearson(B) − pearson(TG) = +0,234 [+0,158; +0,319], tức |g| > 0,10. Nguồn tốt hơn là B, và R2 kém B: pearson(R2) − pearson(B) = −0,058 [−0,096; −0,022].
2. **H10 ĐẠT.** pearson(R2-1) − pearson(B′-ens-2), cặp 42–43, = −0,075 [−0,116; −0,039]. Khi hai nguồn lệch xa nhau, fusion không thắng việc ensemble nguồn tốt.
3. **H11 ĐẠT.** Không luật nào trong 10 luật E2a/b/c, E3, E4 (nền TG hoặc R2) đạt tiêu chí 5 so với R2.
4. **H12 ĐẠT.** Spearman(a1, Δ_img) = +0,689 [+0,538; +0,795] trên 120 ảnh, 64 cụm. Tín hiệu không cần GT vẫn đúng hướng trên LLVIP.
5. **H8 (kiểm trên V2) KHÔNG ĐẠT.** G_τ* hơn R2 về pearson và hơn B về false_hot, nhưng thua R2 về recall người: −0,114 [−0,202; −0,036], vượt ngưỡng −0,03.
6. **TG trên LLVIP yếu, dù đã thấy LLVIP lúc train (D33).** pearson TG = 0,133, B = 0,369. TG vẽ thừa người nóng và cho nền tối giả.
7. **R2 vẫn giữ lợi thế về recall người:** 0,737, so với TG 0,644 và B 0,535. R2 − B = +0,202 [+0,100; +0,309]. Đổi lại pearson của R2 thấp hơn B.
8. Kết luận không đổi trên tầng tối (Y < 40, 61 ảnh): H9 ĐẠT. Cũng không đổi khi dùng TG style MSRS (độ nhạy): H9 ĐẠT. Theo quy tắc #41, cả bốn giả thuyết V2 đều đạt.

## 2. Dữ liệu

| mục | giá trị |
|---|---|
| nguồn | LLVIP, bản test, lấy từ mirror HF `jsonhash/LLVIP` ghim commit `ac1fd33a…`; sha256 LFS của zip `b3b55475…8b45` |
| tải | đọc mục lục zip, rồi tải lẻ riêng các file test (744 MB); sha từng file ở `audit/cp5/llvip_files.csv` |
| tập | 3463 cặp test, 7 cảnh (19–24, 26), 73 cụm (cụm = cảnh × frame//50) |
| chọn ảnh | seed 0, ≤ 3 ảnh mỗi cụm (217 ảnh), lấy 120 ảnh trong 64 cụm |
| xử lý | crop [128, 0, 1152, 1024], đánh giá ở 256 px |
| người | 242 người trong crop (275 hộp XML); 57 người nóng (z_GT > 0,25); 115 ảnh có người |
| độ sáng Y | min 12,5 · p10 15,0 · trung vị 37,1 · p90 92,3 · max 115; 61 ảnh có Y < 40 |
| MDE | pearson 0,173 (ρ 0,082) và 0,186 (ρ 0,2) |
| kiểm mắt | contact sheet 24 ảnh `figs/llvip_contact.png`: căn chỉnh tốt, hộp đúng chỗ. Cảnh 26 sáng hơn (chỉ ghi nhận) |
| bằng chứng | `eval_set.csv` sha256 3dee1f91…1447 |

## 3. Mức tuyệt đối

Ngoặc vuông là CI 95 %, bootstrap theo cụm. TG có 10 seed; B, B′ và các luật fusion có seed 42–43.

| nguồn | pearson ↑ | recall người ↑ | DISTS ↓ | false_hot/ảnh ↓ |
|---|---|---|---|---|
| TG (style LLVIP) | 0,133 [0,072; 0,197] | 0,644 [0,572; 0,713] | 0,321 | 5,98 |
| B (TherA-B v1) | **0,369** [0,301; 0,433] | 0,535 [0,394; 0,670] | **0,271** | 5,98 |
| B′ | 0,364 | 0,544 | 0,263 | 6,19 |
| R2 | 0,311 [0,254; 0,372] | **0,737** [0,648; 0,814] | 0,278 | **5,52** |
| R2-sym | 0,315 | 0,737 | 0,278 | 5,42 |
| E8_k3 (khám phá) | 0,311 | 0,737 | 0,278 | 5,63 |
| TG10 (style MSRS, độ nhạy) | −0,065 [−0,102; −0,030] | 0,465 | 0,419 | 5,73 |
| R2 dùng TG10 | 0,215 | 0,711 | 0,390 | 6,23 |

Hiệu ghép cặp trên seed chung 42–43:

| hiệu | pearson | recall người | false_hot/ảnh |
|---|---|---|---|
| R2 − TG | +0,177 [+0,133; +0,222] | +0,088 [0,000; +0,176] | −0,56 [−1,69; +0,52] |
| R2 − B | −0,058 [−0,096; −0,022] | +0,202 [+0,100; +0,309] | −0,46 [−1,21; +0,28] |

So với TG, R2 không đạt tiêu chí 1, vì CI dưới của recall bằng 0. Ba luật đạt đủ tiêu chí 1–4 so với TG nhưng không đạt tiêu chí 5 so với R2: E1 α 0,2–0,4, E2a-TG và E4-TG.

## 4. H9–H12 (#41)

| giả thuyết | kết luận | số |
|---|---|---|
| H9 | **ĐẠT** | g = +0,234 [+0,158; +0,319] → nhánh \|g\| > 0,10; R2 − B = −0,058 [−0,096; −0,022] |
| H10 | **ĐẠT** | S = B; R2-1 (trung bình 2 cách gán) − B′-ens-2 = −0,075 [−0,116; −0,039] |
| H11 | **ĐẠT** | 0/10 luật đạt tiêu chí 5; Δfalse_hot(E2c-R2 − R2) = +0,021 [−0,354; +0,413] |
| H12 | **ĐẠT** | ρ = +0,689 [+0,538; +0,795] |
| H9, tầng Y < 40 (chỉ báo) | ĐẠT | 61 ảnh, 34 cụm; g = +0,243 [+0,105; +0,376]; R2 − B = −0,075 [−0,135; −0,015] |
| H9 với TG10 (độ nhạy) | ĐẠT | g = +0,434 [+0,354; +0,509]; R2 − B = −0,154 [−0,184; −0,122] |

**Cơ chế C3 (chỉ báo).** Một đốm có mặt ở cả hai nguồn sống sót qua R2 nhiều hơn đốm chỉ có ở một nguồn. Mức tăng là +0,47 [+0,39; +0,54] với đốm thật và +0,54 [+0,49; +0,60] với đốm giả. Nghĩa là sự đồng thuận giữ lại cả đốm giả.

## 5. E7, cặp (42, 43)

R2-1 lấy theo D32 (= R2 của seed 42). Theo #41 H10, R2-1 là trung bình hai cách gán seed; các số của cách đó nằm trong `v2/v2_e7.csv`.

| hiệu | recall người | pearson | DISTS | false_hot/ảnh |
|---|---|---|---|---|
| R2-1 − TG-ens-2 | −0,053 [−0,167; +0,048] | **+0,166** [+0,122; +0,214] | −0,046 [−0,056; −0,037] | −0,50 [−1,77; +1,04] |
| R2-1 − B′-ens-2 | **+0,158** [+0,042; +0,277] | **−0,075** [−0,119; −0,034] | +0,018 [+0,012; +0,025] | −0,17 [−1,29; +0,86] |

## 6. V3 với τ* = 0,2224 cố định (nhãn "kiểm trên V2")

Cổng G chọn R2 ở 46 % số ảnh, còn lại chọn B.

| hiệu | pearson | false_hot/ảnh | recall người |
|---|---|---|---|
| G − R2 | +0,057 [+0,026; +0,089] ✓ | 0,00 [−0,60; +0,65] | −0,114 [−0,202; −0,036] ✗ |
| G − B | −0,001 [−0,016; +0,013] | −0,46 [−0,89; −0,10] ✓ | +0,088 [+0,017; +0,173] |

Trên LLVIP-N, recall của R2 (0,737) cao hơn B (0,535), nên nguồn "tốt hơn" về recall là R2. G thua R2 về recall quá 0,03, vì thế **H8 KHÔNG ĐẠT**. Kết luận này giống CP4a trên KAIST-N.

## 7. Hình

- `figs/llvip_contact.png`: 24 ảnh RGB/GT kèm hộp người, đã xem bằng mắt.
- `figs/F_qual_llvip.png` và `.pdf`: một hàng gồm RGB, GT, TG, B, R2, E8_k3. Ảnh 210244, seed 42, chọn ngẫu nhiên với seed 0 trong 46 ảnh có ít nhất một người nóng. Trên hình, TG sinh thêm người nóng không có thật; B giữ cấu trúc cảnh tốt hơn.

## 8. Lệch so với prompt

1. Link LLVIP chính thức chỉ có Google Drive/Baidu, nên tôi dùng mirror HF ghim commit, ghi ở `audit/cp5/downloads.csv` và DATA_PROVENANCE. Tôi tải riêng từng file test bằng HTTP Range, không tải cả zip 4,0 GB.
2. TG chạy trên crop đã đăng ký. Bản val của chính ThermalGen thì nén cả khung hình. Đây có thể là một phần lý do TG yếu trên LLVIP; tôi chỉ ghi nhận, không chỉnh.
3. Pha 2 GPU (G1 FMB s49) bắt đầu ngay khi các job GPU Pha V xong, chạy song song với đánh giá CPU và đóng gói V2, để GPU không bỏ trống. Đã ghi ở CHANGELOG.
4. Mức tuyệt đối của TG dùng 10 seed. Mọi hiệu so với fusion chỉ dùng seed chung 42–43.

Tệp số liệu: `v2/v2_hypotheses.csv`, `v2/v2_e7.csv`, `v2/v2_levels.csv`, `v2/v2_verdict.json`, `stats/llvipN*/`, `stats/mech/llvipN/`.
