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

## 2. GPU

**Hàng đợi.** File `P4\P7\tools\g_cp3_queue.ps1` (một tiến trình, PID 28164).
- Trước mỗi ảnh kiểm cờ STOP; dùng `--skip-existing`.
- Dừng sạch lúc 13:45; sau mỗi job đếm ảnh và đọc mã thoát thật.
- TG chạy qua `tg_shim.py`, TherA chạy trong venv gốc. Không có launcher nào bị SAC chặn.

**Kiểm tái lập đầu phiên (23:10–23:12):**
- TG MSRS s42: PSNR **100 dB**, giống từng bit (ngưỡng 99);
- TherA clean98 s42: min PSNR **68,73 dB** (ngưỡng 60).

**Thứ tự đã chạy:**
- **F1** TherA-B FMB s46 (23:12–00:39).
- **F1b** TG10 FMB s46–51: job thêm, xem §9 #2 (00:39–01:01).
- **K1** VLM cache KAIST-N 240/240 (01:01–01:03), rồi TG style 14 s42–51 (01:03–01:51).
- **K2** TherA-B KAIST-N s42, s43, s44, s45, mỗi seed ~1 giờ 58 phút (01:51–09:44).
- **F2** TherA-B FMB s47 (09:44–11:10), s48 (11:10–12:36), rồi s49 (12:36–13:44): dừng sạch theo hạn 13:45 ở 138/175 ảnh (rc 4 = dừng theo hạn), **không dùng** vì chưa đủ ảnh.

Mọi job hoàn tất đều rc 0 và đủ ảnh; job duy nhất không đủ ảnh là F2 s49, bị dừng theo hạn. Tổng thời gian sinh ảnh là 14,45 GPU-giờ trong 14,6 giờ wall-clock (23:10–13:44), tức GPU gần như không nghỉ. Lúc 13:46: GPU 0%, không còn tiến trình python nào của CP3. Số đếm từng job như bảng dưới.

| job | domain | seed | ảnh xong | khác (skip/lỗi) | GPU-giờ | s/ảnh |
|---|---|---|---|---|---|---|
| REPRO | msrs_clean98 | 42 | 3 | 0 | 0.03 | 33.0 |
| F1_TherA-B | fmb | 46 | 175 | 0 | 1.44 | 29.6 |
| F1b_TG10 | fmb | 46 | 175 | 0 | 0.06 | 1.2 |
| F1b_TG10 | fmb | 47 | 175 | 0 | 0.06 | 1.2 |
| F1b_TG10 | fmb | 48 | 175 | 0 | 0.06 | 1.2 |
| F1b_TG10 | fmb | 49 | 175 | 0 | 0.06 | 1.2 |
| F1b_TG10 | fmb | 50 | 175 | 0 | 0.06 | 1.2 |
| F1b_TG10 | fmb | 51 | 175 | 0 | 0.06 | 1.2 |
| K1_TG14 | kaistN | 42 | 240 | 0 | 0.08 | 1.2 |
| K1_TG14 | kaistN | 43 | 240 | 0 | 0.08 | 1.2 |
| K1_TG14 | kaistN | 44 | 240 | 0 | 0.08 | 1.2 |
| K1_TG14 | kaistN | 45 | 240 | 0 | 0.08 | 1.2 |
| K1_TG14 | kaistN | 46 | 240 | 0 | 0.08 | 1.1 |
| K1_TG14 | kaistN | 47 | 240 | 0 | 0.08 | 1.2 |
| K1_TG14 | kaistN | 48 | 240 | 0 | 0.08 | 1.2 |
| K1_TG14 | kaistN | 49 | 240 | 0 | 0.08 | 1.2 |
| K1_TG14 | kaistN | 50 | 240 | 0 | 0.08 | 1.2 |
| K1_TG14 | kaistN | 51 | 240 | 0 | 0.08 | 1.2 |
| K2_TherA-B | kaistN | 42 | 240 | 0 | 1.97 | 29.6 |
| K2_TherA-B | kaistN | 43 | 240 | 0 | 1.97 | 29.5 |
| K2_TherA-B | kaistN | 44 | 240 | 0 | 1.97 | 29.5 |
| K2_TherA-B | kaistN | 45 | 240 | 0 | 1.96 | 29.4 |
| F2_TherA-B | fmb | 47 | 175 | 0 | 1.43 | 29.5 |
| F2_TherA-B | fmb | 48 | 175 | 0 | 1.43 | 29.5 |
| F2_TherA-B | fmb | 49 | 138 | 0 | 1.13 | 29.5 |

Nguồn: `gpu_progress_cp3.csv` (một dòng/ảnh). Dòng rc và số ảnh đếm sau mỗi job: `g_cp3_log.txt` (dòng `[cp3q]`).

## 3. KAIST-N: dữ liệu và giả thuyết H1–H6

### 3.1 Dữ liệu (D28)

| bước | kết quả |
|---|---|
| Liệt kê repo MLPD qua GitHub API | `sejong-rcv/MLPD-Multi-Label-Pedestrian-Detection` @ 8e583929a97b…, 56 mục. Có `evaluation_script/KAIST_annotation.json` và `src/imageSets/test-all-20.txt`. Không cần dùng MS-DETR. |
| Tải | **Chỉ 2 file**, tổng 1,64 MB (≤ 20 MB). Nguồn, commit và SHA256 ở `audit\cp3\downloads.csv` và `checkpoints\DATA_PROVENANCE.md`. |
| Kiểm annotation | **2.252 ảnh test, 797 ảnh đêm** (set09–11), đúng con số yêu cầu. 4.254 hộp, mọi hộp đều là category `person`, kèm cờ `ignore` (864) và `occlusion`. Trường `info_improved` ghi rõ: **improved annotation, Liu et al., BMVC 2016** (denny1108) cho test-all-20 set06–11. |
| Ghép với mirror pin koifisharriet @ e0b3fec736a3… | **797/797** frame đêm có đủ `visible` + `lwir` trong `kaist_test` (1 Hz, tên khớp `setXX_VYYY_IZZZZZ`). |
| Chọn tập (quy tắc ghi CHANGELOG **trước** khi lọc) | Mọi frame đêm đều được nhận (419/797 có ≥ 1 người không bị ignore). Cụm 10 s = (set, video, frame // 200): 82 cụm. Lấy ≤ 3 ảnh/cụm (seed 0) được 244 ảnh, bỏ ngẫu nhiên còn **240 ảnh / 82 cụm**. |
| Tải frame | Chỉ 240 cặp đã chọn: 480 file, **104 MB** (≤ 1 GB), lưu ở `G:\RGB2Thermal_dl\KAIST\koif`. |
| Tập đánh giá `data\KAIST_v2` | crop [64,0,576,512]. `eval_set.csv` có SHA256 ảnh/nhãn; SHA256 của chính file là c8043171…6582e. Có thêm `label_stats.csv`, `power_MDE.csv` và `names.txt`. |
| Nhãn | person = hộp `ignore = 0`: **277 người, 202 người nóng** (z_GT > 0,25), 121 ảnh có người. 100 hộp `ignore = 1` (people / person? / khó) bị loại. Không có cyclist, xe hay đèn, nên KAIST **không có recall xe**. |
| Lực thống kê | MDE Δrecall người (80%, α 0,05) = 0,105 (ρ 0,082) / 0,127 (ρ 0,2). Lớn hơn MSRS (0,096) một chút. |
| Kiểm bằng mắt | `figures/cp3/kaist_contact.png` (24 frame = selection[::10], RGB | IR | IR + hộp). Ảnh RGB và LWIR căn chỉnh đúng; hộp nằm đúng người; vài hộp bị crop cắt ở mép. |

D28, D29 và TEST_LOG #35–#37 được ghi lúc 23:24–23:33 ngày 13/12. Thời điểm này **trước** khi sinh bất kỳ ảnh KAIST nào (cờ `KAIST_READY` đặt ngay sau đó) và trước lần đánh giá đầu tiên.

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

### 3.3 Kết luận H1–H6

| H | kết luận | số liệu (Δ [CI 95%], bootstrap theo cụm) |
|---|---|---|
| H1 | **ĐẠT** | tiêu chí 1–4 = True/True/True/True; Δrecall người +0.145 [+0.087; +0.197], Δpearson +0.362 [+0.334; +0.390], ΔDISTS -0.044 [-0.047; -0.041], Δfalse_hot +0.620 [+0.437; +0.807] |
| H2 | **ĐẠT** | luật đạt tiêu chí 5: không có; Δfalse_hot(E2c-R2 − R2) +0.136 [+0.087; +0.186] |
| H3 | **ĐẠT** | both − TG-only +0.602 [+0.450; +0.713]; both − B-only +0.511 [+0.354; +0.622]; gộp +0.527 [+0.371; +0.636] (bootstrap theo cụm, seed 42 43 44 45) |
| H4 | **ĐẠT** | g = pearson(B) − pearson(TG) = +0.490 [+0.444; +0.538]; nguồn tốt hơn = B; pearson(R2) − pearson(B) = -0.128 [-0.149; -0.108]; |g| > 0,10 → dự đoán R2 < nguồn tốt hơn |
| H5 | **ĐẠT** | recall người R2-1 − TG-ens-2 = +0.124 [+0.068; +0.176]; thêm: R2-1 − B′-ens-2 = -0.030 [-0.077; +0.022] |
| H6 | **KHÔNG ĐẠT** | κ* = ∞ (D29: không κ nào thỏa ràng buộc trên MSRS) → E8 ≡ R2 giống từng bit → không thể đạt tiêu chí 5. Khám phá E8_k3: tiêu chí 5 (i) False (ii) True; Δrecall người +0.002 [+0.000; +0.009], Δfalse_hot +0.260 [+0.199; +0.323] |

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

## 4. E8 "phục hồi có cổng" (D29; TEST_LOG #37)

**Cài đặt.** File `e8_cp3.py`, dùng nguyên các hàm D24.
- Blob của TG và B′ lấy bằng `hot_blobs_rule`.
- Một blob là "đơn nguồn" khi bản dilate 3 px của nó không chạm blob nào của nguồn kia (cùng cách ghép như C1-CP2).
- Cổng: median z_S ≥ κ, với z_S = `zloc` (σ 8).
- Ảnh ghép: F = m_B·B′ + m_TG·TG + (1 − m_B − m_TG)·R2, với m_S = softmask. Chỗ hai mặt nạ cùng > 0 thì giữ R2.
- Unit test (`tests_e8_cp3.json`): **PASS**. κ = ∞ cho ra R2 giống từng bit trên 3 ảnh; m_TG + m_B ≤ 1; hai mặt nạ không chồng nhau; blob chung của hai nguồn không bị coi là đơn nguồn; blob đơn nguồn được dán đủ cường độ (ca tổng hợp).

### 4.1 Dò κ trên MSRS (chọn trên seed 42–46, báo thêm trên 47–51)

| κ | Δrecall người (s42–46) | Δfalse_hot (s42–46) | Δpearson (s42–46) | Δrecall (s47–51) | Δfalse_hot (s47–51) | thỏa ràng buộc? |
|---|---|---|---|---|---|---|
| 0,5 | −0,000 [−0,014; +0,013] | +1,96 [+1,66; +2,27] | −0,026 | −0,002 | +1,92 | không |
| 0,75 | −0,000 | +1,96 | −0,025 | −0,003 | +1,95 | không |
| 1,0 | −0,000 | +2,06 | −0,024 | −0,002 | +1,96 | không |
| 1,25 | +0,002 | +1,95 | −0,021 | −0,001 | +1,86 | không |
| 1,5 | +0,001 | +1,72 | −0,017 | −0,001 | +1,57 | không |
| 2,0 | −0,001 | +0,95 [+0,78; +1,12] | −0,009 | −0,003 | +0,85 | không |
| 3,0 | +0,002 [+0,000; +0,005] | +0,11 [+0,07; +0,16] | −0,0015 | +0,006 [+0,001; +0,011] | +0,07 [+0,04; +0,10] | không (Δfalse_hot > 0) |

Δ = E8_κ − R2 (metric nhẹ, CI bootstrap theo ảnh). Nguồn: `stats_cp3/msrs_e8/kappa_grid.csv`.

**κ\* = ∞.** Không κ nào trong lưới thỏa ràng buộc đã đăng ký: Δfalse_hot ≤ 0 và Δpearson ≥ −0,005.
- Ở mọi κ, E8 **tăng** false_hot. Recall người gần như không đổi (|Δ| ≤ 0,006).
- Tôi chọn phương án an toàn: giữ đúng quy tắc, không nới ràng buộc sau khi xem số. Nên κ\* = ∞, tức E8 ≡ R2. Quyết định này ghi CHANGELOG và RUN_STATUS lúc 23:31, trước khi E8 chạy trên domain nào khác.
- Hệ quả: **H6 KHÔNG ĐẠT theo cấu trúc**, vì ảnh giống hệt R2 thì không thể "hơn R2".
- Bổ sung, ghi rõ là **khám phá**: E8 với κ = 3, giá trị vi phạm ít nhất trong lưới, được chạy trên mọi domain và có Holm riêng (họ "D29 exploratory").

**Vì sao E8 không có lợi** (đọc cùng §6):
- Blob đơn nguồn có z cao thường là blob **giả** (đèn, cửa kính, mặt đường nóng mà chỉ một mô hình vẽ ra). Dán chúng ở cường độ đầy đủ đúng là bỏ đi tác dụng lọc đồng thuận của R2.
- Vật thật mà R2 làm mất lại là vật **sát ngưỡng** (z_B′ ≈ 0,34). Cổng z ≥ κ không chạm tới chúng.
- Giả thiết của prompt ("vật thật đơn nguồn thường mạnh hơn vật giả đơn nguồn") không đủ để tách hai nhóm này bằng một ngưỡng z.

### 4.2 E8 κ = 3 (khám phá) trên mọi domain, so với R2

| domain / pipeline | seed B | Δrecall người | Δfalse_hot | Δpearson | ΔDISTS | tiêu chí 5 (i)/(ii) |
|---|---|---|---|---|---|---|
| MSRS | 10 | +0,004 [+0,001; +0,008] | +0,092 [+0,063; +0,121] | -0,001 [-0,002; -0,001] | -0,000 [-0,000; -0,000] | ✗ / ✓ → không |
| FMB-ALL · TG10 | 7 | +0,001 [-0,003; +0,005] | +0,155 [+0,116; +0,196] | -0,001 [-0,001; -0,000] | -0,000 [-0,000; -0,000] | ✗ / ✓ → không |
| FMB-ZS · TG10 | 7 | +0,000 [-0,002; +0,002] | +0,151 [+0,103; +0,199] | -0,001 [-0,001; -0,000] | -0,000 [-0,000; -0,000] | ✗ / ✓ → không |
| FMB-ALL · TG7 | 7 | -0,001 [-0,004; +0,001] | +0,230 [+0,183; +0,281] | -0,001 [-0,001; -0,000] | -0,000 [-0,000; -0,000] | ✗ / ✓ → không |
| FMB-ZS · TG7 | 7 | -0,002 [-0,005; +0,000] | +0,270 [+0,212; +0,331] | -0,001 [-0,001; -0,000] | -0,000 [-0,000; -0,000] | ✗ / ✓ → không |
| M3FD-N | 2 | +0,000 [+0,000; +0,000] | +0,040 [+0,000; +0,116] | -0,000 [-0,000; -0,000] | -0,000 [-0,000; +0,000] | ✗ / ✓ → không |
| KAIST-N | 4 | +0,002 [+0,000; +0,009] | +0,260 [+0,199; +0,323] | -0,000 [-0,001; -0,000] | -0,000 [-0,000; +0,000] | ✗ / ✓ → không |

Δ = E8_k3 − R2, CI 95% (bootstrap theo ảnh; theo cụm ở M3FD-N và KAIST-N). Họ Holm riêng "D29 exploratory".

**Đọc.**
- E8_k3 **không hơn R2 ở domain nào**. Tiêu chí 5 (i) trượt ở cả 7 domain/pipeline; (ii) đạt, nghĩa là E8 không làm hỏng pearson, DISTS hay recall.
- Δfalse_hot luôn **dương**: +0,04 (M3FD-N) đến +0,27 (FMB-ZS TG7) blob/ảnh (KAIST-N +0,26). Δrecall người ≤ +0,004.
- Kết luận cho bài báo: phục hồi blob đơn nguồn theo cổng biên độ chỉ đổi thêm blob giả lấy gần như không recall. Điều này khớp với cơ chế ở §5 và §6.
- Số đầy đủ (mọi metric, p Holm của họ "D29 exploratory"): `final/T3_rules_vs_R2.csv`.

## 5. Cơ chế đồng thuận mềm trên nhiều domain (C3; TEST_LOG #36)

**Cách đo.** Dùng đúng cách ghép blob của C1-CP2 (`cp3_mech.py`).
- Mỗi blob nóng của TG hoặc B′ (`hot_blobs_rule`) được gán vào một trong ba nhóm: **TG-only**, **B′-only**, **both** (hai nguồn có blob chạm nhau sau khi dilate 3 px).
- Mỗi blob được gán nhãn **thật** (chạm vùng nóng của GT) hoặc **giả**.
- Sau đó đo tỉ lệ blob còn sống trong ảnh R2.
- M3FD-N và KAIST-N bootstrap theo cụm cảnh; MSRS và FMB bootstrap theo ảnh.

| domain / pipeline | seed B | loại blob | TG-only | B′-only | both | both − TG-only | both − B′-only |
|---|---|---|---|---|---|---|---|
| MSRS | 10 | giả | 0,33 [0,30; 0,37] | 0,32 [0,28; 0,36] | 0,80 [0,75; 0,85] | +0,47 [+0,42; +0,51] | +0,48 [+0,43; +0,53] |
| MSRS | 10 | thật | 0,51 [0,46; 0,56] | 0,50 [0,47; 0,54] | 0,98 [0,97; 0,99] | +0,47 [+0,42; +0,52] | +0,48 [+0,44; +0,51] |
| FMB-ALL · TG10 | 7 | giả | 0,43 [0,41; 0,46] | 0,12 [0,09; 0,15] | 0,85 [0,82; 0,89] | +0,42 [+0,38; +0,46] | +0,73 [+0,69; +0,77] |
| FMB-ALL · TG10 | 7 | thật | 0,42 [0,37; 0,45] | 0,18 [0,14; 0,21] | 0,92 [0,88; 0,94] | +0,50 [+0,46; +0,55] | +0,74 [+0,70; +0,78] |
| FMB-ALL · TG7 | 7 | giả | 0,23 [0,20; 0,26] | 0,11 [0,09; 0,14] | 0,75 [0,70; 0,80] | +0,52 [+0,47; +0,57] | +0,64 [+0,58; +0,69] |
| FMB-ALL · TG7 | 7 | thật | 0,27 [0,23; 0,31] | 0,22 [0,16; 0,29] | 0,89 [0,85; 0,92] | +0,62 [+0,57; +0,67] | +0,67 [+0,60; +0,74] |
| M3FD-N | 2 | giả | 0,08 [0,00; 0,30] | 0,07 [0,04; 0,10] | 0,42 [0,17; 0,75] | +0,34 [+0,00; +0,66] | +0,35 [+0,11; +0,66] |
| M3FD-N | 2 | thật | 0,18 [0,10; 0,29] | 0,37 [0,26; 0,47] | 0,94 [0,91; 0,97] | +0,76 [+0,65; +0,84] | +0,57 [+0,49; +0,67] |
| KAIST-N | 4 | giả | 0,20 [0,15; 0,24] | 0,29 [0,26; 0,32] | 0,80 [0,64; 0,90] | +0,60 [+0,45; +0,71] | +0,51 [+0,35; +0,62] |
| KAIST-N | 4 | thật | 0,21 [0,14; 0,28] | 0,31 [0,27; 0,34] | 0,88 [0,71; 1,00] | +0,67 [+0,49; +0,82] | +0,57 [+0,40; +0,71] |

Tỉ lệ còn sống trong R2 (blob giả: vẫn là blob giả; blob thật: vẫn được giữ), CI 95% bootstrap theo ảnh (cụm cho KAIST-N, M3FD-N).

**Đọc.**
- Cơ chế "đồng thuận mềm" của R2 **lặp lại ở cả 5 domain/pipeline**: blob giả mà chỉ một nguồn vẽ bị trung bình 50/50 làm mờ dưới ngưỡng, còn blob mà cả hai nguồn cùng vẽ thì còn lại.
  - both − đơn nguồn, blob giả: MSRS +0,47/+0,48; FMB-TG10 +0,42/+0,73; FMB-TG7 +0,52/+0,64; KAIST-N +0,60/+0,51; M3FD-N +0,34/+0,35 (CI rộng: 2 seed B, 34 cụm cảnh).
  - Ở mọi domain, CI dưới đều > 0.
- Cùng cơ chế đó cũng lọc mất **vật thật đơn nguồn**: chỉ 18–51% vật thật đơn nguồn còn sống, so với 88–98% ở nhóm "both". Đây chính là chi phí recall đo ở §6. Lọc đồng thuận không phân biệt thật hay giả; nó chỉ phân biệt "một nguồn" hay "hai nguồn".
- Hệ quả cho bài báo: lợi ích của R2 về false_hot và chi phí về vật sát ngưỡng là **hai mặt của cùng một cơ chế**. Vì thế các luật dán vùng hay dán blob (E2, E8) không thể lấy lại recall mà không mang theo blob giả.
- Hình: `final/figs/F_mechanism.png`. Bảng: `final/T5_mechanism.csv` (cả E1 α 0,3/0,7, E2c-R2, E8_k3).

## 6. Vật sát ngưỡng (C4, khám phá; TEST_LOG #37)

**Tập xét.** MSRS clean98, 10 seed. Lấy các vật (người, xe, xe hai bánh) có GT nóng mà TG bỏ sót nhưng B bắt được: **565 cặp vật × seed** trên 98 ảnh. Trong số này, R2 làm rơi xuống dưới ngưỡng (z_R2 ≤ 0,25) **129** cặp (23%) và giữ **436** cặp (77%), khớp con số 77% của CP2.

| đặc trưng | bị rơi: trung vị | được giữ: trung vị | Δ trung vị (rơi − giữ) [CI 95%] | AUC (rơi > giữ) |
|---|---|---|---|---|
| diện tích (px ở 256²) | 151 | 208 | −57 [−115; +63] | 0,49 |
| khoảng cách tới vùng đèn (px) | 7 | 5 | +2 [−6; +13] | 0,50 |
| độ sáng RGB (Y trung bình) | 25,6 | 31,6 | −6,1 [−9,1; +0,0] | 0,42 |
| z của B′ | 0,336 | 0,510 | **−0,174 [−0,300; −0,090]** | **0,21** |
| z của TG | −0,176 | +0,072 | **−0,248 [−0,293; −0,169]** | **0,24** |
| z của GT | 0,795 | 1,003 | −0,208 [−0,404; +0,036] | 0,38 |

CI: bootstrap 2000 (seed 0) theo ảnh. AUC = P(giá trị của vật bị rơi > giá trị của vật được giữ); 0,5 nghĩa là không phân biệt được.

**Đọc.**
- Kích thước, khoảng cách tới đèn và độ sáng ảnh **không** phân biệt vật bị rơi với vật được giữ (AUC 0,42–0,50, CI của Δ chứa 0).
- Hai yếu tố phân biệt rõ là **biên độ trong hai nguồn**. Vật bị rơi có z_B′ thấp hơn (0,34 so với 0,51, tức sát ngưỡng 0,25). Ở chính vật đó, TG lại "lạnh hơn nền" (z_TG −0,18 so với +0,07). Phép trung bình 0,5·TG + 0,5·B′ kéo z xuống dưới ngưỡng khi B′ chỉ vừa vượt ngưỡng và TG có tương phản âm.
- Hệ quả cho thiết kế luật: muốn cứu nhóm này phải cho B′ thắng ở chỗ TG có tương phản âm. E8 không làm được việc đó: E8 chỉ dán blob đơn nguồn có median z ≥ κ, mà vật sát ngưỡng lại có z thấp, nên E8 không chạm tới chúng. Đổi lại, E8 dán thêm blob giả đơn nguồn có z cao (§4). Đây là gợi ý, chưa được kiểm định.

Hình `figures/cp3/nearthr_msrs.png` (+ PDF). Bảng `stats_cp3/msrs_nearthr/nearthr_table.csv`; điểm `nearthr_points.csv`.

## 7. Bảng T1–T6 (tóm tắt)

Bản đầy đủ: `P4\P7\final\TABLES_FINAL.md` và `T1_datasets.csv` … `T6_hypotheses.csv` (trong zip, thư mục `final/`).

**T1 — dữ liệu**

| domain / pipeline | vai trò | ảnh | đơn vị bootstrap | người nóng | xe nóng | seed TG / B | MDE |
|---|---|---|---|---|---|---|---|
| MSRS | phát triển (development) | 98 | 98 ảnh | 181 | 34 | 10 / 10 | 0.096 |
| FMB-ALL · TG10 | mốc đã đăng ký D23 | 175 | 175 ảnh | 219 | 88 | 7 / 7 | 0.099 / 0.119 |
| FMB-ZS · TG10 | mốc D23, tập con zero-shot | 146 | 146 ảnh | 185 | 65 | 7 / 7 | n/a (tập con) |
| FMB-ALL · TG7 | độ nhạy D26 | 175 | 175 ảnh | 219 | 88 | 10 / 7 | 0.099 / 0.119 |
| FMB-ZS · TG7 | độ nhạy D26, tập con zero-shot | 146 | 146 ảnh | 185 | 65 | 10 / 7 | n/a (tập con) |
| M3FD-N | đối chứng rò rỉ | 81 | 34 cụm cảnh | 196 | 75 | 3 / 2 | 0.118 / 0.151 |
| KAIST-N | xác nhận D28 (chưa chạm) | 240 | 82 cụm 10 s | 202 | 0 | 10 / 4 | 0.105 / 0.127 |

**T2 — mốc chính (mean ± sd theo seed)**

| domain / pipeline | cấu hình | recall người | pearson | DISTS | false_hot/ảnh | PSNR |
|---|---|---|---|---|---|---|
| MSRS | TG | 0,486 ± 0,015 | 0,549 ± 0,003 | 0,201 ± 0,001 | 3,207 ± 0,171 | 25,87 ± 0,04 |
| MSRS | B (TherA-B) | 0,610 ± 0,016 | 0,466 ± 0,003 | 0,224 ± 0,001 | 5,356 ± 0,189 | 23,82 ± 0,06 |
| MSRS | R2 | 0,652 ± 0,026 | 0,599 ± 0,002 | 0,204 ± 0,001 | 3,510 ± 0,115 | 26,66 ± 0,04 |
| MSRS | E2c-R2 | 0,639 ± 0,021 | 0,588 ± 0,002 | 0,203 ± 0,001 | 4,191 ± 0,157 | 26,50 ± 0,04 |
| MSRS | E8 κ=3 (khám phá) | 0,656 ± 0,024 | 0,597 ± 0,002 | 0,204 ± 0,001 | 3,602 ± 0,112 | 26,64 ± 0,04 |
| FMB-ALL · TG10 | TG | 0,295 ± 0,023 | 0,348 ± 0,002 | 0,359 ± 0,000 | 5,260 ± 0,209 | 11,32 ± 0,01 |
| FMB-ALL · TG10 | B (TherA-B) | 0,485 ± 0,017 | 0,687 ± 0,004 | 0,254 ± 0,001 | 2,786 ± 0,107 | 17,65 ± 0,05 |
| FMB-ALL · TG10 | R2 | 0,483 ± 0,021 | 0,591 ± 0,004 | 0,342 ± 0,000 | 3,291 ± 0,056 | 11,56 ± 0,02 |
| FMB-ALL · TG10 | E2c-R2 | 0,483 ± 0,022 | 0,593 ± 0,004 | 0,342 ± 0,000 | 3,857 ± 0,062 | 11,57 ± 0,02 |
| FMB-ALL · TG10 | E8 κ=3 (khám phá) | 0,484 ± 0,023 | 0,590 ± 0,004 | 0,342 ± 0,000 | 3,446 ± 0,081 | 11,56 ± 0,02 |
| FMB-ZS · TG10 | TG | 0,242 ± 0,025 | 0,296 ± 0,003 | 0,364 ± 0,001 | 5,665 ± 0,205 | 11,26 ± 0,01 |
| FMB-ZS · TG10 | B (TherA-B) | 0,447 ± 0,020 | 0,656 ± 0,005 | 0,262 ± 0,001 | 3,011 ± 0,158 | 17,04 ± 0,07 |
| FMB-ZS · TG10 | R2 | 0,442 ± 0,025 | 0,549 ± 0,004 | 0,349 ± 0,000 | 3,559 ± 0,080 | 11,49 ± 0,01 |
| FMB-ZS · TG10 | E2c-R2 | 0,439 ± 0,024 | 0,552 ± 0,004 | 0,349 ± 0,000 | 4,178 ± 0,065 | 11,50 ± 0,01 |
| FMB-ZS · TG10 | E8 κ=3 (khám phá) | 0,442 ± 0,025 | 0,549 ± 0,004 | 0,349 ± 0,000 | 3,710 ± 0,095 | 11,49 ± 0,01 |
| FMB-ALL · TG7 | TG | 0,368 ± 0,015 | 0,669 ± 0,003 | 0,221 ± 0,001 | 3,298 ± 0,138 | 19,02 ± 0,06 |
| FMB-ALL · TG7 | B (TherA-B) | 0,485 ± 0,017 | 0,687 ± 0,004 | 0,254 ± 0,001 | 2,786 ± 0,107 | 17,65 ± 0,05 |
| FMB-ALL · TG7 | R2 | 0,506 ± 0,025 | 0,720 ± 0,003 | 0,215 ± 0,001 | 1,660 ± 0,128 | 19,21 ± 0,04 |
| FMB-ALL · TG7 | E2c-R2 | 0,506 ± 0,021 | 0,719 ± 0,003 | 0,215 ± 0,001 | 2,142 ± 0,128 | 19,16 ± 0,03 |
| FMB-ALL · TG7 | E8 κ=3 (khám phá) | 0,504 ± 0,027 | 0,720 ± 0,003 | 0,215 ± 0,001 | 1,890 ± 0,139 | 19,20 ± 0,04 |
| FMB-ZS · TG7 | TG | 0,290 ± 0,018 | 0,615 ± 0,004 | 0,237 ± 0,001 | 4,050 ± 0,166 | 17,42 ± 0,05 |
| FMB-ZS · TG7 | B (TherA-B) | 0,447 ± 0,020 | 0,656 ± 0,005 | 0,262 ± 0,001 | 3,011 ± 0,158 | 17,04 ± 0,07 |
| FMB-ZS · TG7 | R2 | 0,453 ± 0,029 | 0,680 ± 0,003 | 0,224 ± 0,000 | 2,048 ± 0,169 | 17,89 ± 0,03 |
| FMB-ZS · TG7 | E2c-R2 | 0,454 ± 0,028 | 0,679 ± 0,003 | 0,223 ± 0,000 | 2,540 ± 0,179 | 17,88 ± 0,03 |
| FMB-ZS · TG7 | E8 κ=3 (khám phá) | 0,451 ± 0,032 | 0,679 ± 0,004 | 0,224 ± 0,000 | 2,318 ± 0,181 | 17,89 ± 0,03 |
| M3FD-N | TG | 0,866 ± 0,013 | 0,967 ± 0,000 | 0,121 ± 0,001 | 0,367 ± 0,023 | 27,26 ± 0,03 |
| M3FD-N | B (TherA-B) | 0,531 ± 0,022 | 0,841 ± 0,001 | 0,187 ± 0,000 | 3,390 ± 0,269 | 19,38 ± 0,06 |
| M3FD-N | R2 | 0,811 ± 0,014 | 0,943 ± 0,000 | 0,152 ± 0,001 | 0,310 ± 0,042 | 24,85 ± 0,00 |
| M3FD-N | E2c-R2 | 0,801 ± 0,014 | 0,936 ± 0,000 | 0,153 ± 0,001 | 1,000 ± 0,113 | 24,47 ± 0,00 |
| M3FD-N | E8 κ=3 (khám phá) | 0,811 ± 0,014 | 0,942 ± 0,000 | 0,152 ± 0,001 | 0,350 ± 0,042 | 24,84 ± 0,01 |
| KAIST-N | TG | 0,197 ± 0,021 | 0,237 ± 0,002 | 0,307 ± 0,000 | 0,630 ± 0,040 | 14,76 ± 0,03 |
| KAIST-N | B (TherA-B) | 0,361 ± 0,018 | 0,728 ± 0,004 | 0,193 ± 0,001 | 3,126 ± 0,071 | 27,35 ± 0,04 |
| KAIST-N | R2 | 0,334 ± 0,029 | 0,599 ± 0,003 | 0,263 ± 0,000 | 1,251 ± 0,058 | 15,41 ± 0,04 |
| KAIST-N | E2c-R2 | 0,335 ± 0,030 | 0,599 ± 0,003 | 0,263 ± 0,000 | 1,387 ± 0,094 | 15,40 ± 0,04 |
| KAIST-N | E8 κ=3 (khám phá) | 0,337 ± 0,032 | 0,599 ± 0,003 | 0,263 ± 0,000 | 1,511 ± 0,064 | 15,40 ± 0,04 |

**T3 — luật hơn R2 theo tiêu chí 5** (mọi domain; đầy đủ Δ, CI, p Holm trong T3_rules_vs_R2.csv)

- MSRS: E1_a0.4
- FMB-ALL · TG10: E1_a0.7, E1_a0.8
- FMB-ZS · TG10: B, E1_a0.6, E1_a0.7, E1_a0.8
- FMB-ALL · TG7: không có
- FMB-ZS · TG7: không có
- M3FD-N: E1_a0.1, E1_a0.2, E1_a0.3, E1_a0.4, E2c-TG, E4-TG
- KAIST-N: E1_a0.7

**T4 — đối chứng E5/E6/E7**, **T5 — cơ chế**, **T6 — giả thuyết KAIST**: xem §3, §5 và TABLES_FINAL.md.

**Ghi chú T3.**
- Các mục "hơn R2" chỉ là **E1 α** (quét trọng số D24) và, ở M3FD-N, các luật nền TG. Không có luật vùng hay luật blob nào hơn R2 ở domain nào; E1 không thuộc tập luật của H2.
- Hướng α luôn đi về **nguồn tốt hơn** của domain đó:
  - KAIST-N: α 0,7 (về phía B);
  - FMB-TG10: α 0,7–0,8;
  - M3FD-N: α 0,1–0,4 (về phía TG).
- Đây là cùng thông điệp với F_when: trọng số 50/50 chỉ tối ưu khi hai nguồn ngang nhau. Muốn chọn α thì phải biết domain nào có nguồn tốt hơn, và điều đó không quan sát được khi không có GT.
- MSRS (development) cũng có E1 α 0,4.

**Đóng băng nháp (§6.3).** Thư mục `W:\RGB2Thermal\FROZEN\v2_draft\` gồm:
- `FROZEN_LEDGER_v2_draft.md`: mọi số của T1–T6 kèm file nguồn và tên trường; tiêu đề D20–D29; tóm tắt TEST_LOG #28–#37.
- `raw\`: 104 bản sao CSV/JSON/MD, giữ cùng đường dẫn tương đối.
- `MANIFEST.sha256`: 105 dòng; SHA256 của chính file manifest là 039c4960…df4ab4.
- Toàn bộ thư mục đã `attrib +R /S` (chỉ đọc).

Đây là **bản nháp**: kiểm xong mới đổi tên thành v2. Bản này không chứa ảnh hay dữ liệu gốc.

## 8. Hình (bản cuối CP3)

Mọi hình ở `P4\P7\final\figs\`, mỗi hình có PNG 300 dpi và PDF (vector). Cả bộ dùng một bảng màu (categorical, thứ tự cố định: màu theo domain, không theo hạng), chữ ≥ 7,5 pt, nhãn tiếng Anh. Tôi đã kiểm từng hình bằng mắt sau khi có số KAIST cuối; các lỗi bố cục đã sửa được ghi trong CHANGELOG.

| hình | nội dung | ghi chú |
|---|---|---|
| **F_qual** | hàng MSRS, FMB-TG7, KAIST-N, M3FD-N × cột RGB, GT, TG, B, R2, E8 | ảnh chọn theo luật cố định: seed 42, ngẫu nhiên seed 0 trong số ảnh có ≥ 1 người nóng (`F_qual_picks.json`). Thang hiển thị = p1–p99 của GT theo hàng. Cột E8 là **κ = 3 (khám phá)** vì κ\* = ∞ cho cột giống hệt R2 |
| **F_seeds** | recall người, pearson, false_hot theo từng seed: TG, B, R2 × 5 domain | chấm = 1 seed; đen = mean ± sd |
| **F_forest** | Δ so với TG (recall, pearson, false_hot, DISTS) của B, R2, E2c-R2, E8_k3 × 7 domain/pipeline | CI bootstrap theo ảnh hoặc cụm |
| **F_mechanism** | tỉ lệ sống trong R2 của blob giả và thật, theo nhóm TG-only / B′-only / both × 5 domain | §5 |
| **F_when** | trục x: g = B − TG (pearson, recall); trục y: R2 − nguồn tốt hơn | **KAIST-N là ngôi sao "prediction test"**. Đã sửa chú giải che điểm M3FD-N |
| **F_alpha** | E1(α) với α 0…1 × 4 metric × 5 domain | đã chuyển chú giải xuống dưới (trước đó đè lên đường) |
| **F_ens** | E7 trên MSRS: TG-ens-k, B′-ens-k, R2 của ensemble k, k = 1, 2, 4, 10 | |
| (C4) `figures/cp3/nearthr_msrs` | vật sát ngưỡng: bị rơi và được giữ | §6 |
| (D28) `figures/cp3/kaist_contact.png` | contact sheet kiểm tra căn chỉnh và nhãn KAIST | §3.1 |

## 9. CHANGELOG và mọi lệch so với prompt

Toàn bộ thay đổi, mỗi dòng một thay đổi kèm SHA256 sau thay đổi, nằm ở `P4\P7\CHANGELOG.md` (trong zip). Mốc thời gian trong CHANGELOG là **chuẩn**. Bảng dưới liệt kê mọi lệch.

| # | lệch | lý do / phương án an toàn | ảnh hưởng |
|---|---|---|---|
| 1 | Bắt đầu 13/12 23:08 thay vì 14/12 01:00 | prompt dán lúc 23:07 và người dùng duyệt nguồn MLPD lúc đó; bắt đầu sớm cho thêm ~2 giờ GPU | không đổi giao thức |
| 2 | Thêm job GPU **F1b**: TG style 10 FMB s46–51 (~22 phút) | CP2 chỉ có TG10 FMB s42–45; B s46+ cần TG cùng seed để ghép cặp theo D23 | FMB-TG10 dùng được mọi seed B mới |
| 3 | KAIST: chỉ tải **240** cặp frame đã chọn (104 MB), không tải đủ 797 frame đêm | ít dữ liệu hơn mức cho phép (≤ 1 GB); quy tắc chọn được ghi trước khi lọc | không |
| 4 | KAIST: hộp `ignore = 1` (100 hộp) **bị loại** khỏi nhãn person, không tính là âm hay dương | theo quy ước đánh giá KAIST/MLPD; ghi D28 trước khi sinh ảnh | recall chỉ tính trên người rõ |
| 5 | **κ\* = ∞** (không κ nào thỏa ràng buộc): E8 ≡ R2, H6 KHÔNG ĐẠT theo cấu trúc; thêm **E8_k3** làm phân tích **khám phá**, với họ Holm riêng | giữ đúng ràng buộc đã đăng ký, không nới sau khi xem số | §4 |
| 6 | Nhãn giờ trong TEST_LOG #35–#37 ("23:5x", "23:55") và D29 ("chốt 23:35") **không chính xác**. Giờ thật: #37 ≈ 23:24; #35, #36, D28, D29 ≈ 23:33; κ\* chốt ≈ 23:31 | file chỉ được ghi nối, nên không sửa tại chỗ; đính chính ghi ở CHANGELOG | thứ tự "đăng ký trước khi đánh giá" vẫn đúng: lần sinh ảnh KAIST đầu tiên lúc 01:03 |
| 7 | Bộ điều phối CPU **`cp3_auto.ps1`** tự đánh giá mỗi seed ngay khi đủ ảnh (≤ 5 tiến trình 1 luồng, IDLE; dừng 14:05) | prompt yêu cầu đánh giá song song với GPU; tránh phải chờ thủ công | không |
| 8 | `cp3_stats.py` **loại cặp (cấu hình, seed) chưa đủ ảnh**, ngoài việc loại seed B chưa đủ | lần chạy thử đầu gặp E8_k3 FMB-TG7 s46 có 51 ảnh vì B s46 chưa xong | đúng nguyên tắc "chỉ dùng seed đủ ảnh" |
| 9 | Cột E8 trong **F_qual** hiển thị **κ = 3** (khám phá), vì κ\* = ∞ sẽ cho cột giống hệt R2 | chú thích hình ghi rõ | chỉ ảnh minh họa |
| 10 | E8_k3 chạy bổ sung trên **M3FD-N s42–43** bằng tay (cp3_auto không có job M3FD-N) | báo cáo E8 trên mọi domain | thêm 1 dòng trong §4.2 |
| 11 | `DATA_PROVENANCE.md` được **ghi nối thêm** mục KAIST CP3 (không sửa phần cũ) | prompt §3 yêu cầu ghi nguồn tải | không |
| 12 | Chạy lại ensemble E7 của FMB-TG10 vào `eval_cp3` (TG10 nay đủ 10 seed). Thêm vào `cp3_stats.py` bước khử trùng lặp, trong đó thư mục sau thắng | có TG-ens-10 cho T4; tránh đếm hai lần | số cũ không đổi: `cp1_stats` vốn đã lập chỉ mục theo cùng khóa, dòng sau thắng |
| 13 | `cp3_auto.ps1` dừng sớm lúc 13:23 bằng cờ STOP_EVAL (hạn gốc 14:05) | mọi seed đủ ảnh đã đánh giá xong | không |
| 14 | Hai chỗ trình bày trong hình: chú giải F_when và F_alpha chuyển ra ngoài vùng vẽ | kiểm bằng mắt thấy chú giải che dữ liệu | không đổi số |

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
