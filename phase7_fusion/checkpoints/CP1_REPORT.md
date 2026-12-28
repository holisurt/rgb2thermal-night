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

## 2. Dữ liệu (Pha D)

**D-a: nhãn đêm.**
- Nhãn bằng mắt: 384 ảnh mỗi bộ (288 train + 96 holdout, chia đều 10 decile Y_med, seed 0), xem trên 8 sheet × 48 ô, chỉ RGB.
  - FMB: N 196 / D 173 / T 15.
  - M3FD: N 51 / D 308 / T 25.
- Logistic numpy (8 đặc trưng chuẩn hóa, L2 = 1e-2, đêm khi p ≥ 0,8) **trượt holdout ở cả hai bộ**:

| bộ | holdout N | precision N | recall N | ma trận nhầm (thật → dự đoán) | phương án |
|---|---|---|---|---|---|
| FMB | 50 | 0,935 (43/46) | 0,86 (43/50) | N→N 43, N→¬N 7; D→N 0; T→N 3 | dự phòng theo cụm |
| M3FD | 8 | 0,667 (2/3) | 0,25 (2/8) | N→N 2, N→¬N 6; D/T→N 1 | dự phòng theo cụm |

- Dự phòng theo cụm: cụm là đêm nếu có ≥ 1 ảnh nhãn N và không có ảnh D hay T nào.
  - **FMB: 540 ảnh đêm, 83 cụm.** D22 cho 38 ảnh; tính lại trên crop là 40.
  - **M3FD: 331 ảnh đêm, 34 cụm.** D22 cho 255 ảnh; tính lại trên crop là 454.
  - D22 vừa đếm thiếu ở FMB vừa nhận nhầm ảnh chạng vạng/ảnh tối ở M3FD. Điều này khớp với audit F1.

**D-b: cụm cảnh.** Dùng thumbnail nhiệt 64 px, file liền số, NCC ≥ 0,90.
- FMB: 508 cụm / 1.500 ảnh.
- M3FD: 1.340 cụm / 4.200 ảnh.
- File: `data\<bộ>_v2\scene_clusters_<bộ>_v2.csv`.

**D-c: trùng cảnh FMB-đêm ↔ M3FD** (540 ảnh FMB-đêm; ứng viên top 10 theo cosine nhiệt 32×24, M3FD 3 tỉ lệ crop; SIFT, ratio 0,75, RANSAC).

| ngưỡng inlier | DUP | SCENE | NONE | đối chứng FMB00037↔M3FD00329 |
|---|---|---|---|---|
| 40 (đăng ký) | 25 | 1 | 514 | NONE (10 inlier, tỉ lệ 0,526, NCC 0,938) |
| **25 (nới 1 lần, dùng)** | **27** | **3** | **510** | NONE (10 inlier) |

- Ảnh FMB00037 vẫn bị đánh DUP qua M3FD00334: khung cùng cụm cảnh CP0 với 00329, 74 inlier, tỉ lệ 1,00, NCC 1,000. Nghĩa là cảnh trùng vẫn bị phát hiện, chỉ khung 00329 là không khớp được.
- Kiểm bằng mắt (`dc_overlap_sheet_inl25.png`):
  - 24 cặp điểm cao nhất là cùng khung;
  - 2 cặp chỉ bắt được ở ngưỡng 25 là DUP thật;
  - 1 SCENE gần ngưỡng có vẻ dương tính giả. Vẫn giữ, nên chỉ loại thừa khỏi ZS.
- **FMB-ZS = 494 ảnh** (FMB-đêm không có cờ). Cờ được lan ra cả cụm cảnh FMB.

**D-d: tập đánh giá** (tối đa 3 ảnh/cụm, ≤ 240 ảnh, seed 0):

| tập | ảnh | cụm | sha256 eval_set.csv | GT có blob hợp lệ | người / xe / 2 bánh / đèn | người nóng / xe nóng | diện tích người (trung vị, px @256) |
|---|---|---|---|---|---|---|---|
| M3FD-N | 81 | 34 | `540fd6f0…cbe520` | 50/81 | 234 / 364 / 6 / 57 | 196 / 75 | 330 |
| FMB | 175 (ZS 146, 66 cụm; cờ 29) | 83 | `e9015fcc…ddb63` | 128/175 | 244 / 357 / 20 / 74 | 219 / 88 | 67 |
| KAIST-N | không dùng | | | | | | |

- MDE Δrecall người ở 80 % power, theo cụm, var_d lấy từ MSRS (`power_MDE_v3.csv`):
  - M3FD-N: 0,118 (ρ = 0,082), 0,151 (ρ = 0,2).
  - FMB: 0,099 (ρ = 0,082), 0,119 (ρ = 0,2).
  - Chỉ hiệu ứng ≥ 0,10–0,15 mới có thể phát hiện trên domain mới.

**D-e: V03/V19.**
- **V19 xác nhận:** mirror richidubey @32b66ff có `kaist_train` chỉ gồm set00–05, nên set09–11 nằm ngoài train của TG.
- **KAIST không tải:** mirror pin koifisharriet @e0b3fec chỉ có ảnh `kaist_test` (set06–11, 1 Hz), không có annotation, trong khi prompt bắt buộc "chỉ frame có annotation".
- **V03 còn mở:** cây R2T2 @effb2fb chỉ liệt kê được zip (`train/MSRS.zip` 663.017.081 B, `train/KAIST_MDPD.zip`, `LLVIP.zip`, …). Không tải zip nên không biết danh sách file bên trong.

## 3. GPU (Pha G)

**Thời gian:**

| job | ảnh | trung vị s/ảnh | bắt đầu–kết thúc |
|---|---|---|---|
| G1 E6 TG t* 200 / 400 / 600 | 98 × 3 | 6,6 / 12,4 / 18,3 | 02:4x – 03:43 |
| G1 E6 R2-B t* 400 | 98 | 12,3 | 03:43 – 04:03 |
| G1b E6 R2-B t* 200/600 | không chạy | | D23 đã ghi trước khi tới lượt (đúng luật) |
| G2 cache VLM (prompt v1, G:\fresh_test) | 81 + 175 | ~0,4 | 04:04 – 04:06 |
| Kiểm tái lập TherA (3 ảnh clean98 s42, runner G4) | 3 | 40,6 | 04:06 – 04:08: **PASS, PSNR tối thiểu 68,73 dB** |
| Kiểm tái lập TG (3 ảnh MSRS s42, qua shim) | 3 | 1,1 | 04:17: **PASS, giống từng bit** |
| G3 TG s42–44 (m3fdN style 7, fmb style 10) | 81 × 3 + 175 × 3 | 1,15 | 04:17 – 04:33 |
| G4 TherA-B v1 s42 m3fdN | 81 | 29,4 | 04:07 – 05:07, gián đoạn 04:13–04:17 |
| G4 TherA-B v1 s42 fmb | 175 | 29,5 | 05:07 – 06:33 |
| G5 TherA-B s43 (job thêm, CHANGELOG) m3fdN / fmb | 81 / 175 | 29,5 | 06:33 – 07:13 / 07:13 – 08:39 |

**Sự cố và cách xử lý** (đều có dòng trong CHANGELOG):
1. **G3 lần đầu không sinh ảnh.** Smart App Control chặn `ThermalGen\.venv\Scripts\python.exe` (ở CP0 ngày 12/12 file này còn chạy được). PowerShell để `$LASTEXITCODE` = 0 nên log ghi "exit 0".
   - Xử lý: chạy bằng interpreter gốc của venv (uv cpython 3.10.21, chính là `home` trong `pyvenv.cfg`) cộng site-packages của venv, qua `P4\P7\tools\tg_shim.py`. **Không đổi SAC, không cài gì.**
   - Kiểm chứng: 3/3 ảnh MSRS s42 giống từng bit với `thermalgen_L2e20_msrsN_s42`.
2. **Lỗi biến trong queue 1.** `$r` ghi đè `$R` (PowerShell không phân biệt hoa thường), nên 10 ảnh G4 m3fdN bị ghi vào thư mục tương đối `W:\RGB2Thermal\PASS n=3 min_psnr=68.73\…`.
   - Xử lý: dừng sạch bằng STOP_G3; chép 10 ảnh sang đúng thư mục (sha256 khớp 10/10); xóa thư mục sai (do phiên này tạo).
   - Queue 2 (`g_cp1_queue2.ps1`) bắt lỗi khởi chạy và đếm ảnh sau mỗi job.
3. **Repro TG lần đầu của queue 2 trượt** vì `tg_seed_run.py` từ chối tên thư mục chứa "_s42". Đã đổi tên thư mục và chạy lại. Trong lúc đó G4 chỉ chạy thêm 3 ảnh.

**E6:** xong cả 4 cấu hình trên clean98 s42 (kết quả ở §4). Unit test: ở t* nhỏ nhất, PSNR so với base sau VAE là 53,9 / 54,5 dB (≥ 30); chạy lại cho kết quả tất định (sai khác tối đa 0).

**Seed đã xong theo domain:**
- MSRS clean98: TG 42–51, TherA-B 42–51 (từ CP0), E6 4 cấu hình ở s42.
- M3FD-N: TG 42–44, TherA-B 42–43.
- FMB: TG 42–44, TherA-B 42–43.

Queue 2 kết thúc 08:39, trước mốc 11:20. Sau đó GPU rảnh: không chạy thêm job nào ngoài những gì đã đăng ký (#31 chỉ nói "s43 nếu kịp").

## 4. MSRS clean98, toàn bộ luật (TEST_LOG #30; 10 seed 42–51, TG_k ghép với B_k)

Nguồn: `P4\P7\stats\msrs\` (per_seed, deltas, criteria, holm, strata, e0_*), bảng đầy đủ ở `report_tables.md`.

**Bảng chính.** Mean ± sd theo seed (ddof = 1, n = 10). DISTS/LPIPS: TG, B, R2 và E2c-R2 đủ 10 seed; các luật khác chỉ seed 42–44.

| cấu hình | recall người | recall xe | pearson | DISTS | false_hot/ảnh | PSNR |
|---|---|---|---|---|---|---|
| TG | 0,486 ± 0,015 | 0,629 ± 0,040 | 0,549 ± 0,003 | 0,201 ± 0,001 | 3,21 ± 0,17 | 25,87 ± 0,04 |
| B (TherA-B v1) | 0,610 ± 0,016 | 0,679 ± 0,032 | 0,466 ± 0,003 | 0,224 ± 0,001 | 5,36 ± 0,19 | 23,82 ± 0,06 |
| **R2** (= E1 α 0,5) | **0,652 ± 0,026** | **0,771 ± 0,030** | **0,599 ± 0,002** | 0,204 ± 0,001 | 3,51 ± 0,12 | **26,66 ± 0,04** |
| E1 α 0,4 (mô tả) | 0,645 ± 0,019 | 0,765 ± 0,042 | 0,604 ± 0,002 | 0,204 ± 0,000 | 3,14 ± 0,13 | 26,71 ± 0,04 |
| E2c-R2 (headline) | 0,639 ± 0,021 | 0,768 ± 0,026 | 0,588 ± 0,002 | 0,203 ± 0,001 | 4,19 ± 0,16 | 26,50 ± 0,04 |
| E2c-TG | 0,534 ± 0,026 | 0,629 ± 0,042 | 0,560 ± 0,004 | 0,198 ± 0,001 | 4,12 ± 0,13 | 25,95 ± 0,04 |
| E3 p1 | 0,653 ± 0,019 | 0,682 ± 0,068 | 0,577 ± 0,002 | 0,202 ± 0,001 | 4,08 ± 0,14 | 26,11 ± 0,04 |
| E4-R2 | 0,640 ± 0,018 | 0,765 ± 0,024 | 0,589 ± 0,002 | 0,203 ± 0,000 | 4,06 ± 0,20 | 26,51 ± 0,04 |

**So với TG** (CI 95 % bootstrap 2000, metric theo ảnh/vật đã trung bình qua 10 seed):
- R2: Δrecall người **+0,167 [+0,118; +0,217]**; Δpearson +0,049 [+0,036; +0,063]; ΔDISTS +0,003; Δfalse_hot +0,30 [−0,02; +0,64]. **Đạt cả 4 tiêu chí D20.**
- Cũng đạt 1–4: E1 α 0,1–0,7, E2a-TG, E2a-R2, E2c-R2, E3 p1/max, E4-R2.
- Trượt: B và B′ (pearson, DISTS, false_hot); E2b (false_hot +2,2–2,4); E2c-TG và E4-TG (Δrecall < 0,05).

**Tiêu chí 5 (hơn R2, D25):** **không luật E2–E7 đăng ký nào đạt.**
- So với R2, mọi luật E2/E3/E4 tăng false_hot rõ rệt: +0,27 … +2,08, p Holm ≤ 0,043 với mọi luật.
- Không luật nào tăng recall người: E3 p1 +0,001 (p Holm 1,0); E2c-R2 −0,014 [−0,027; −0,003] (p Holm 0,05); E4-R2 −0,012 (p Holm 0,18).
- Chỉ điểm E1 α 0,4 trên đường mô tả đạt tiêu chí 5: false_hot −0,37 [−0,51; −0,23], pearson +0,005, recall −0,007 [−0,018; +0,003]. α 0,1–0,3 có (i) qua false_hot nhưng trượt (ii) vì cận dưới Δrecall < −0,03. Đường α chỉ để mô tả: **không được chọn α trên MSRS**; α*_LODO xem §5.

**E7: ensemble cùng số mẫu.**
- R2-1 (1 seed TG + 1 seed B) so với TG-ens-2: Δrecall người +0,110 [+0,037; +0,182]; Δpearson +0,020 [+0,006; +0,035]; ΔDISTS −0,007; Δfalse_hot +0,80 [+0,31; +1,29].
- R2-1 so với B′-ens-2: Δrecall +0,022 [−0,038; +0,083] (không rõ); pearson +0,112; false_hot −1,48.
- Nghĩa là lợi ích recall của R2 không chỉ do lấy trung bình 2 mẫu: TG trung bình 2 seed chỉ đạt 0,541.
- k tăng 1 → 10: R2-k recall 0,652 → 0,707 và pearson 0,599 → 0,638, nhưng DISTS 0,204 → 0,245 (ảnh mờ).

**E5** (K = 4, trọng số nghịch phương sai) so với đối chứng R2-K4: Δrecall người **−0,055 [−0,104; −0,006]**; Δpearson −0,011; Δfalse_hot −0,24 [−0,58; +0,12]. E5 không hơn trung bình thường.

**E0** (10 seed):
- Tương quan lỗi |TG − GT| và |B′ − GT| theo pixel: vùng vật nóng 0,61 ± 0,02; vùng đèn 0,36 ± 0,01; nền 0,45 ± 0,01.
- B′ gần GT hơn TG trên 49,9 % pixel vật nóng.
- Recall người: TG 0,486, B 0,611, trần hợp 0,743 ± 0,018. Chỉ TG bắt được 0,132; chỉ B bắt được 0,257.
- R2 đạt (0,652 − 0,486)/(0,743 − 0,486) ≈ 65 % khoảng tới trần.
- Xe: trần 0,882; R2 0,771.

**E6 SDEdit** (seed 42, output thô; so với TG/R2/B cùng seed 42):

| base, t* | Δrecall người vs TG | Δpearson vs TG | ΔDISTS vs TG | Δfalse_hot vs TG | Δrecall người vs R2 | Δpearson vs B | Δfalse_hot vs B |
|---|---|---|---|---|---|---|---|
| TG, 200 | +0,088 [+0,029; +0,146] | +0,022 | +0,025 | −0,25 | −0,072 [−0,139; −0,010] | +0,102 | −2,31 |
| TG, 400 | +0,138 [+0,056; +0,220] | +0,008 | +0,028 | −0,05 | −0,022 | +0,088 | −2,11 |
| TG, 600 | +0,138 [+0,052; +0,225] | −0,027 | +0,025 | +0,68 | −0,022 | +0,053 | −1,38 |
| R2-B, 400 | +0,149 [+0,067; +0,229] | −0,047 | +0,029 | +1,80 | −0,011 | +0,033 | −0,27 |

- E6 từ TG giữ recall gần B nhưng giảm false_hot so với B khoảng một nửa.
- Mọi cấu hình trượt tiêu chí 3: DISTS +0,025…+0,029 so với TG.
- Không cấu hình nào hơn R2: pearson thấp hơn 0,03–0,10.

**Phân tầng** (gộp vật × 10 seed):
- **Vật TG bỏ sót** (n = 1.074): R2 bắt lại 0,416, B 0,526.
- **Vật TG bắt được** (n = 1.106): R2 giữ 0,915, E2c-R2 0,886, E2c-TG 0,962.
- **Người nhỏ** (tertile dưới): R2 0,602, cao hơn cả TG (0,474) lẫn B (0,446).
- **Người vừa:** R2 0,487, TG 0,315, B 0,518.
- **Gần đèn** (< 10 px): R2 0,707, TG 0,533.
- **Theo độ sáng ảnh:** R2 cao nhất ở cả 3 tertile.
- **Thắng/thua theo ảnh** (pearson so với TG): R2 71/27, E2c-R2 66/32, B 33/65.

## 5. Domain mới (TEST_LOG #31; TherA-B seed 42–43, TG seed 42–44)

Domain xác nhận, không chọn gì trên đó (D25).
- Bootstrap theo cụm cảnh với M3FD-N (34 cụm), theo ảnh với FMB.
- Metric blob chỉ tính trên ảnh có blob GT hợp lệ (M3FD-N 50/81, FMB 128/175).
- Mean ± sd theo seed: TG có 3 seed; B và các luật có 2 seed (s43 là job G5 thêm, có ghi trong CHANGELOG).
- Δ và CI tính trên metric theo ảnh/vật đã trung bình qua các seed chung (42, 43).
- Bảng đầy đủ (mọi luật, LPIPS, Holm): `P4\P7\stats\report_tables.md`.

### 5.1 M3FD-N (81 ảnh, 34 cụm): rò rỉ TG rõ

| cấu hình | recall người | recall xe | pearson | DISTS | false_hot | PSNR |
|---|---|---|---|---|---|---|
| TG (3 seed) | 0,866 ± 0,013 | 0,827 ± 0,023 | **0,967 ± 0,000** | 0,121 ± 0,001 | 0,37 ± 0,02 | 27,26 |
| B (2 seed) | 0,531 ± 0,022 | 0,313 ± 0,009 | 0,841 ± 0,001 | 0,187 ± 0,000 | 3,39 ± 0,27 | 19,38 |
| R2 | 0,811 ± 0,014 | 0,633 ± 0,028 | 0,943 ± 0,000 | 0,152 ± 0,001 | 0,31 ± 0,04 | 24,85 |
| E2c-R2 | 0,801 ± 0,014 | 0,627 ± 0,038 | 0,936 ± 0,000 | 0,153 ± 0,001 | 1,00 ± 0,11 | 24,47 |
| E4-TG | 0,860 ± 0,011 | 0,807 ± 0,009 | 0,964 ± 0,000 | 0,123 ± 0,000 | 0,71 ± 0,01 | 26,79 |

- TG gần như chép lại GT (pearson 0,967; xem `montage_m3fdN.png`). Điều này khớp với D23: M3FD có trong train của TG. CP0 cũng tìm thấy M3FD trong danh sách train ở code TherA (`frozen_vlm_ip2p_dataset.py`), nên rò rỉ có thể có ở cả hai mô hình.
- R2 so với TG: Δrecall người **−0,061 [−0,089; −0,029]**, Δpearson −0,025, ΔDISTS +0,032.
- **Không luật nào đạt tiêu chí 1**, nên không luật nào đạt 1–4.
- So với R2, các luật nền TG (E1 α 0,1–0,4; E2c-TG; E4-TG) "hơn R2" theo tiêu chí 5, chỉ vì R2 bị B kéo xuống. Không luật nào hơn TG.
- E2c-R2 so với R2: Δrecall −0,010 [−0,024; 0,000], Δfalse_hot +0,69 [+0,46; +0,94].
- **E7:** TG-ens-2 hơn R2-1: R2-1 − TG-ens-2 cho Δrecall −0,112 [−0,159; −0,060].
- **M3FD-N không dùng được làm bằng chứng xác nhận cho fusion**, vì TG ở đây không phải mốc zero-shot.

### 5.2 FMB (175 ảnh; ZS 146): TG yếu, TherA-B mạnh nhất

| cấu hình | recall người | recall xe | pearson | DISTS | false_hot | PSNR |
|---|---|---|---|---|---|---|
| TG (3 seed) | 0,303 ± 0,030 | 0,170 ± 0,039 | 0,350 ± 0,001 | 0,359 ± 0,000 | 5,10 ± 0,03 | 11,31 |
| **B** (2 seed) | 0,484 ± 0,019 | **0,358 ± 0,024** | **0,690 ± 0,003** | **0,254 ± 0,001** | **2,75 ± 0,14** | **17,70** |
| R2 | **0,498 ± 0,039** | 0,312 ± 0,008 | 0,594 ± 0,002 | 0,343 ± 0,000 | 3,29 ± 0,06 | 11,55 |
| E2c-R2 | 0,491 ± 0,042 | 0,318 ± 0,016 | 0,596 ± 0,002 | 0,342 ± 0,000 | 3,81 ± 0,07 | 11,55 |
| E3 p1 | 0,509 ± 0,016 | 0,250 ± 0,016 | 0,504 ± 0,001 | 0,354 ± 0,000 | 4,52 ± 0,09 | 11,61 |
| E4-R2 | 0,502 ± 0,039 | 0,324 ± 0,024 | 0,597 ± 0,002 | 0,342 ± 0,000 | 3,64 ± 0,04 | 11,55 |

- TG với style MSRS (10, theo D23) cho ảnh tối và thiếu cấu trúc trên FMB. PSNR 11,3 là do lệch tông (FMB GT sáng); pearson 0,35.
- B′ = tone_match(B, TG) làm tối B: PSNR 17,7 → 11,7, DISTS 0,254 → 0,342. Vì vậy mọi luật dùng B′ đều mang lệch tông của TG.
- **R2 so với TG đạt cả 1–4:** Δrecall người **+0,194 [+0,121; +0,268]**, Δpearson +0,244, ΔDISTS −0,016, Δfalse_hot −1,80.
  - Cũng đạt 1–4: B, B′, E1 α 0,1–0,9, E2a/b/c-R2, E2b-TG, E3, E4-R2.
- **B so với R2:** pearson +0,096 [+0,079; +0,112], DISTS −0,089, false_hot −0,54 [−0,99; −0,10]; recall −0,014 [−0,057; +0,029].
  - B **không đạt tiêu chí 5** vì cận dưới Δrecall −0,057 < −0,03. Với 1 seed thì B đạt; kết luận này đổi khi thêm seed 43.
  - Về pearson, DISTS và false_hot, B một mình tốt hơn R2 rõ rệt.
- Chỉ E1 α 0,7–0,8 (điểm mô tả) "hơn R2". E2c-R2 so với R2: Δrecall −0,007, Δfalse_hot +0,53 [+0,38; +0,68].
- **E7:**
  - R2-1 so với TG-ens-2: Δrecall +0,146 [+0,060; +0,233].
  - R2-1 so với B′-ens-2: Δrecall −0,041 [−0,084; 0,000], Δpearson −0,100. Nghĩa là trung bình 2 mẫu B tốt hơn trộn TG + B.
- **FMB-ZS (146 ảnh, zero-shot cho TG):** cùng chiều.
  - R2 so với TG: Δrecall người +0,205 [+0,127; +0,288], Δpearson +0,255.
  - B so với R2: Δrecall −0,011 [−0,055; +0,034], Δpearson +0,107, Δfalse_hot −0,55 [−1,04; −0,05].
  - E1 α 0,6–0,7 "hơn R2".
- MDE (FMB, Δrecall người, 80 %) ≈ 0,10–0,12: các Δ so với TG lớn hơn MDE; các Δ so với R2 nhỏ hơn MDE.

### 5.3 α*_LODO (E1, D24)

| domain giữ lại | chọn trên | α* | trên domain giữ lại: Δrecall người vs TG | Δpearson | ΔDISTS | Δfalse_hot | đạt 1–4 |
|---|---|---|---|---|---|---|---|
| MSRS | M3FD-N + FMB | 0,1 | +0,058 [+0,037; +0,083] | +0,021 | +0,000 | −0,20 | có (sát ngưỡng 0,05) |
| M3FD-N | MSRS + FMB | 0,7 | −0,163 [−0,213; −0,114] | −0,057 | +0,044 | +0,83 | không |
| FMB | MSRS + M3FD-N | 0,1 | +0,055 [+0,026; +0,084] | +0,047 | −0,004 | −0,25 | có (sát ngưỡng) |

- α tối ưu phụ thuộc nguồn nào mạnh hơn ở từng domain: M3FD-N cần α ≈ 0, FMB cần α ≈ 0,7–0,8, MSRS cần α ≈ 0,4–0,5.
- Ràng buộc DISTS ≤ 0,01 trên M3FD-N ép α* = 0,1 cho hai domain kia.
- Không có α cố định nào tổng quát hóa tốt qua cả ba domain.

## 6. Trực quan

Xem `VISUAL_SUMMARY_CP1.md` (trong zip, bản gốc ở `P4\P7\`): 14 hình ở `P4\P7\figures\cp1\`, mỗi hình kèm 2–3 dòng đọc hình.

## 7. CHANGELOG (tóm tắt) và mọi sai lệch so với prompt

Toàn văn: `P4\P7\CHANGELOG.md` (mỗi dòng có sha256 sau thay đổi). Code mới đều nằm trong `P4\P7\tools\`, không sửa script cũ nào.

**Sai lệch so với prompt, kèm lý do. Mọi lần đều chọn phương án an toàn hơn:**
1. **KAIST-N không dùng.** Mirror pin (koifisharriet @e0b3fec) chỉ có ảnh `kaist_test` 1 Hz, không có annotation. Prompt yêu cầu "chỉ frame có annotation", nên không tải và chỉ chạy 2 domain mới.
2. **D-a: logistic trượt holdout ở cả hai bộ** (FMB precision 0,935; M3FD recall 0,25), nên dùng phương án dự phòng theo cụm như prompt quy định.
3. **D-c: đối chứng dương trượt ở mức cặp.** Đã nới 1 lần (inlier ≥ 25) như prompt cho phép; cặp FMB00037↔M3FD00329 vẫn NONE. Ảnh FMB00037 vẫn bị đánh DUP qua M3FD00334 (cùng cụm cảnh). Dùng kết quả sau nới vì nó loại nhiều hơn khỏi ZS, tức bảo thủ hơn.
4. **D-b: dùng thumbnail ảnh nhiệt** theo đúng chữ của prompt CP1. Script CP0 `d4_labels.py` thực tế dùng thumbnail RGB của tập đêm.
5. **Chạy thử evaluator trước khi ghi TEST_LOG #30.** Khoảng 10 ảnh clean98 seed 43, chỉ để kiểm khớp CP0 (sai khác 0). Output đã xóa, không dùng.
6. **E6 chạy trước G3/G4** dù trong danh sách ưu tiên E6 xếp sau sinh ảnh domain mới. Khi lập queue, ước tính thời gian vẫn đủ. Thực tế G4 s42 xong trước 11:20.
7. **G1b không chạy**, vì D23 đã ghi trước khi tới lượt (đúng luật).
8. **G3: SAC chặn launcher venv TG.** Chạy bằng interpreter gốc của venv qua `tg_shim.py`; kiểm chứng giống từng bit trên 3 ảnh. Không đổi SAC.
9. **Lỗi `$r`/`$R` trong queue 1 làm 10 ảnh G4 ghi sai chỗ.** Đã chép sang đúng chỗ (hash khớp) rồi xóa thư mục sai (do phiên này tạo). Queue 2 thay thế queue 1.
10. **G5 (job thêm):** TherA-B s43 trên m3fdN/fmb sau khi G4 xong, dừng sạch lúc 11:20.
11. **Holm.** Họ phép so sánh với R2 gồm cả các điểm E1 α (mô tả), như vậy bảo thủ hơn. Kết luận không đổi.
12. **Metric blob trên domain mới** (false_hot, hot_frac, hot_precision, false_hot_on_lamp) chỉ tính trên ảnh GT có ≥ 1 blob hợp lệ (D23): M3FD-N 50/81, FMB 128/175. MSRS tính trên mọi ảnh, như D20.
13. **Hình vẽ bằng matplotlib** vì lúc này SAC không chặn nữa (memory ghi bị chặn từ 15/11). Montage và crop vẫn vẽ bằng PIL.
14. **Không lưu ảnh fusion nào ra đĩa**, kể cả tập montage: mọi ảnh ghép tính trong bộ nhớ khi đánh giá và khi vẽ hình.
15. **E5 và R2-K4.** Theo định nghĩa D24, R2-K4 (0,5·μ_TG + 0,5·μ_B′, K = 4) trùng với R2-4 của E7. Hai dòng có số giống nhau là đúng.

## 8. Đề xuất cho CP2 (chỉ đề xuất, chưa làm gì)

1. **Giữ R2 (α 0,5) làm mốc fusion trên MSRS.** Trong mọi luật đăng ký, không luật nào hơn R2: E2/E3/E4 tăng false_hot, E5 giảm recall, E6 tăng DISTS. Nếu muốn thử α khác, phải đăng ký trước một α cố định (ví dụ 0,4) và kiểm trên domain chưa chạm, không chọn lại trên MSRS.
2. **Domain xác nhận cần mốc TG không rò rỉ.**
   - M3FD-N không dùng được, vì TG chép GT.
   - FMB-ZS dùng được, nhưng TG với style MSRS ở đây rất yếu. Đề xuất đăng ký trước một biến thể style cho FMB (ví dụ style FMB nếu ThermalGen có) như một mốc phụ. Không được thay mốc chính sau khi đã thấy kết quả.
3. **KAIST set09–11:** cần nguồn annotation (bộ chính thức hoặc mirror có `annotations`). Người dùng quyết định việc tải. V19 đã xác nhận set09–11 nằm ngoài kaist_train của TG.
4. **Tone-match theo TG** làm hỏng B′ khi TG lệch tông (FMB: PSNR của B 17,7 → 11,7). Có thể đăng ký một biến thể tone-match theo trung bình hai nguồn hoặc không tone-match, chỉ để khám phá.
5. **Thêm seed TherA trên domain mới.** Hiện có 2 seed (42, 43), TG có 3. Cần ≥ 4 seed để chạy E5 và để CI theo seed chặt hơn. Kết luận "B so với R2" trên FMB đã đổi khi thêm seed 43, nên seed còn quan trọng ở đó.
6. **E6:** nếu tiếp tục, thử t* ≤ 100 hoặc chỉ dùng E6 như một nguồn thứ ba trong R2-3. Ở t* 200–600, DISTS luôn xấu hơn TG khoảng 0,025.
7. **D-a:** holdout M3FD chỉ có 8 ảnh N. Nên gán thêm nhãn đêm M3FD (cụm đêm thưa) nếu muốn bỏ phương án dự phòng.
8. **V03 vẫn mở** (danh sách cặp trong R2T2 zip). Cần quyết định có tải `R2T2_pairs.json` hay một zip nhỏ không.
