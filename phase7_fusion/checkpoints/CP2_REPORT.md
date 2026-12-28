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

## 2. GPU

Hàng đợi `P4\P7\tools\g_cp2_queue.ps1` (PID 8636, bắt đầu 13:51, hạn dừng 18:30) cộng job đuôi `g_cp2_tail.ps1`. Có kiểm `STOP_G3` trước mỗi ảnh, `--skip-existing`, W: ≥ 10 GB. Exit code đọc thật: launcher bị chặn được ghi là −1. Sau mỗi job đều đếm ảnh. Nhật ký: `P4\P7\g_cp2_log.txt`; tiến độ từng ảnh: `P4\P7\gpu_progress_cp2.csv`.

| Job | Nội dung | Thời gian | Kết quả |
|---|---|---|---|
| Tái lập TG | 3 ảnh MSRS s42, `tg_seed_run.py` qua `tg_shim.py` (Python gốc uv 3.10) | 13:51–13:52 | **PASS**, giống từng bit (PSNR 100 dB, 3/3) |
| G1 | TG style 7, FMB, seed 42–51 (D26) → `P4\runs\thermalgen_L2e20_fmb_style7_s<seed>` | 13:52–14:27 | rc 0, 10 × 175/175 ảnh, ~1,15 s/ảnh |
| K1 | VLM cache + TG KAIST-N | — | **bỏ qua**: KAIST không có annotation (§7) |
| G2a | TherA-B v1, seed 44, FMB (DDIM 100, CFG 3,5/1,5, dark init) → `P4\P5\runs\thera_vlm4b_night_darkinit_fmb_s44` | 14:27–15:54 | rc 0, 175/175, ~30,4 s/ảnh |
| K2 | TherA-B KAIST-N | — | bỏ qua (như K1) |
| G2b | TherA-B v1, seed 45, FMB → `…_fmb_s45` | 15:54–17:20 | rc 0, 175/175, ~30,5 s/ảnh |
| Đuôi | TG style 10 (giao thức D23), seed 45, FMB → `P4\runs\thermalgen_L2e20_fmb_s45` | 17:20–17:25 | rc 0, 175/175 |

- **Job đuôi TG10 s45 là phần thêm, ngoài §4.** Ở CP1, TG10 trên FMB chỉ có seed 42–44, nên B s45 không có TG10 cùng seed để ghép cặp (C4). VRAM đầy (7,3/8 GB khi TherA chạy), nên job này chạy sau khi hàng đợi kết thúc (~3,5 phút). Đã ghi CHANGELOG.
- Trạng thái hàng đợi lúc đóng gói: hàng đợi CP2 kết thúc lúc 17:20:36 ("cp2 queue finished"), job đuôi lúc 17:25:14. Từ 17:25 GPU rảnh, không còn tiến trình GPU nào của CP2. Mọi job đăng ký đều chạy xong, trừ K1/K2 (KAIST, bỏ qua). Không có phần nào phải chuyển sang CP3.
- Không có job GPU nào cho M3FD-N (theo CP2) hay KAIST.

## 3. C1 — Cơ chế của R2 trên MSRS (khám phá, D27a; TEST_LOG #33)

Dữ liệu: MSRS clean98, 98 ảnh × 10 seed (42–51), TG và B′ = tone_match(B, TG). Blob nóng theo EVAL-v1 (`hot_blobs` trên ảnh uint8). Blob là "thật" khi z của GT trong blob > 0,25, ngược lại là "giả" (như `false_hot_per_img`). Hai blob cùng loại của TG và B′ được ghép khi phần dilate 3 px của chúng chạm nhau. Các blob ghép nối được gom thành một đơn vị "both". Đơn vị "còn sống" trong ảnh ghép F khi F có blob cùng loại chạm vùng đơn vị. CI 95% bootstrap 2000 theo ảnh (gộp seed trong ảnh). Số liệu: `P4\P7\stats\msrs\mech_*.csv`. Hình: `figures\cp2\mech_survival.png`, `mech_amplitude.png`.

**Kết luận: giả thuyết "R2 là bộ lọc đồng thuận mềm" được ủng hộ.** Phần biên độ thì ngược với phép xấp xỉ ban đầu: z không giảm một nửa.

### a) Phân rã blob nóng: tỉ lệ còn sống

| loại | nhóm | số đơn vị (/ảnh·seed) | R2 | E1 α 0,3 | E1 α 0,7 | E2c-R2 |
|---|---|---|---|---|---|---|
| giả | TG-only | 2.305 (2,35) | **0,33** [0,30; 0,37] | 0,58 | 0,13 | 0,30 |
| giả | B-only | 4.364 (4,45) | **0,32** [0,28; 0,36] | 0,10 | 0,61 | **0,50** [0,47; 0,54] |
| giả | both | 700 (0,71) | **0,80** [0,75; 0,85] | 0,83 | 0,87 | 0,83 |
| thật | TG-only | 2.634 (2,69) | **0,51** [0,46; 0,56] | 0,73 | 0,29 | 0,45 |
| thật | B-only | 4.069 (4,15) | **0,50** [0,47; 0,54] | 0,24 | 0,76 | 0,67 |
| thật | both | 2.220 (2,27) | **0,98** [0,97; 0,99] | 0,98 | 0,98 | 0,98 |

- Trong R2, blob chỉ một nguồn có bị loại nhiều hơn rõ rệt so với blob cả hai nguồn có. Điều này đúng ở cả nhóm giả lẫn nhóm thật.
  - Blob giả: Δ(both − TG-only) = +0,47 [+0,42; +0,51]; Δ(both − B-only) = +0,48 [+0,43; +0,53].
  - Blob thật: Δ(both − TG-only) = +0,47 [+0,42; +0,52]; Δ(both − B-only) = +0,48 [+0,44; +0,51].
- Lọc đồng thuận có chọn lọc: blob thật một nguồn còn sống khoảng 0,50, còn blob giả một nguồn chỉ khoảng 0,33. Blob thật thường mạnh hơn nên vẫn vượt ngưỡng tương đối sau khi bị chia đôi.
- E1 α lệch khỏi 0,5 thì giữ blob đơn nguồn của nguồn được tăng trọng số:
  - α 0,7: B-only giả còn sống 0,61;
  - α 0,3: TG-only giả còn sống 0,58.
  Không có α nào lọc được cả hai phía.
- **E2c-R2 cứu lại blob giả B-only** (0,50 so với 0,32 ở R2), vì nó dán B′ ở cường độ đầy đủ trong mask. Đây là nguồn chính của false_hot tăng thêm +0,68/ảnh của E2c-R2 so với R2 (CP1).
- B′ có nhiều blob giả đơn nguồn gần gấp đôi TG (4,45 so với 2,35 mỗi ảnh·seed). Đồng thời B′ có nhiều blob thật đơn nguồn hơn (4,15 so với 2,69). Đó là lý do recall của B cao nhưng false_hot cũng cao.

### b) Biên độ: các vật TG bỏ sót

Dùng các hàng per_object CP1 (10 seed). Vật được tính khi gt_hot = True và TG pred_hot = False: có 1.074 vật × seed trên 70 ảnh. B bắt được 0,526 trong số đó, R2 bắt được 0,416. Hai số này khớp với CP1.

| tập | n (vật × seed) | trung vị z_R2/z_B′ | độ dốc qua gốc | tỉ lệ z_R2 > 0,25 | z_B′ TB | z_R2 TB | z_TG TB |
|---|---|---|---|---|---|---|---|
| TG bỏ sót, B bắt | 565 | 0,85 [0,80; 0,89] | **0,78** [0,74; 0,83] | **0,77** [0,70; 0,84] | 0,53 | 0,41 | −0,03 |
| TG bỏ sót, B bắt, người | 465 | 0,85 | 0,78 [0,73; 0,83] | 0,78 [0,71; 0,85] | 0,54 | 0,43 | −0,05 |
| TG bỏ sót (tất cả) | 1.074 | 0,84 | 0,79 | 0,42 [0,35; 0,48] | 0,25 | 0,19 | −0,05 |

- **z_R2 không bằng 0,5·z_B′.** Hệ số thực là khoảng 0,78. Khớp tuyến tính cho z_R2 ≈ 0,81·z_B′ + 0,29·z_TG.
  - Lý do: z của vật là tỉ số tương phản / (độ lệch chuẩn vòng + vật). Lấy trung bình hai nguồn làm tương phản giảm một nửa, nhưng nhiễu nền của hai nguồn cũng giảm một phần, vì hai nguồn không tương quan hoàn toàn.
- R2 giữ được 77% số vật mà B′ thu lại (0,416 / 0,526 ≈ 0,79). Khoảng 23% còn lại là các vật có z_B′ chỉ vừa vượt 0,25 (0,25–0,4). Với hệ số 0,78, chúng rơi xuống dưới ngưỡng.
- Vậy khoảng cách 0,416 so với 0,526 đến từ các vật B′ bắt "sát ngưỡng", chứ không phải do biên độ bị chia đôi.

### c) Đèn

Tỉ lệ false hot chạm vùng đèn L (CP1 per_image, 10 seed, CI theo ảnh):

| cấu hình | tỉ lệ trên đèn [CI] | false hot trên đèn / ảnh | false hot / ảnh |
|---|---|---|---|
| TG | 0,25 [0,21; 0,29] | 0,80 | 3,21 |
| B | 0,24 [0,19; 0,28] | 1,26 | 5,36 |
| B′ | 0,24 [0,19; 0,29] | 1,28 | 5,39 |
| R2 | 0,25 [0,20; 0,30] | 0,87 | 3,51 |
| E2b-R2 | 0,16 [0,13; 0,20] | 0,88 | 5,43 |
| E2b-TG | 0,15 [0,12; 0,18] | 0,83 | 5,59 |
| E2c-R2 | 0,21 [0,16; 0,25] | 0,86 | 4,19 |

- **Xác nhận: false hot của B không chủ yếu do đèn.** Chỉ 24% nằm trên đèn, ngang TG (25%).
- E2b (lọc đèn) giảm tỉ lệ trên đèn xuống 15–16%. Nhưng tổng false hot của E2b lại *cao hơn* R2 (5,4 so với 3,5), vì E2b dán blob B′ ở cường độ đầy đủ.
- Tiền đề của E2b ("điểm nóng giả chủ yếu do đèn") không đúng trên MSRS.

## 4. C2 — Biến thể khám phá D27 (R2-sym, E1 α 0,4)

Mọi số trong mục này là **exploratory**. Không biến thể nào được chọn dựa trên kết quả FMB hay M3FD-N. Kiểm định xác nhận (KAIST, D28) không chạy được (§7).

**Nhận xét giải tích, có trước khi xem số.**
- `tone_match` là phép biến đổi tuyến tính theo mean/std. Vì vậy, trước khi làm tròn: R2-sym = μ_ref + (σ_ref/σ_TG)·(R2 − μ_TG). Tức R2-sym là một phép affine tăng của R2.
- Các metric bất biến affine sẽ gần như trùng R2: pearson, blob theo ngưỡng tương đối, z của vật nên cả recall, và false_hot. Chỉ các metric theo cường độ tuyệt đối đổi: PSNR, SSIM, DISTS, LPIPS, mean.
- Hệ quả: R2-sym **không thể** đạt tiêu chí 5(i) so với R2. Nó chỉ có thể sửa tông màu.

**Kết quả.**
- **R2-sym:**
  - Δ so với R2 trên recall, pearson và false_hot bằng khoảng 0 ở mọi domain (|Δ| ≤ 0,003), đúng như dự đoán.
  - DISTS:
    - MSRS: tốt hơn −0,009 [−0,013; −0,006];
    - FMB-TG10: tốt hơn rất rõ, −0,081, và PSNR +3,25 dB, vì TG style 10 rất tối;
    - FMB-TG7: tốt hơn −0,005;
    - M3FD-N: không đổi.
  - Đạt tiêu chí 1–4 ở đúng các domain R2 đạt. Tiêu chí 5: **không** ở mọi domain (trượt (i)).
  - Đọc: lệch tông của B′ do tone-match theo TG là vấn đề *tông tuyệt đối*, không phải vấn đề cấu trúc. Tone-match đối xứng sửa được DISTS/PSNR mà không đổi khả năng phát hiện vật.
- **E1 α 0,4:** kết quả phụ thuộc nguồn nào mạnh hơn trong từng domain.
  - **MSRS:** đạt tiêu chí 5 (false_hot −0,37 [−0,51; −0,23], recall −0,007 [−0,018; +0,003]), như đã thấy ở CP1. Đây là số trong mẫu: α 0,4 được chọn trên chính MSRS, nên lạc quan.
  - **FMB-TG10** (TG yếu, 4 seed B): tệ hơn R2 (recall −0,021 [−0,041; −0,002], pearson −0,045, false_hot +0,50). Ở đây các luật nghiêng về B (α 0,7–0,9) mới đạt tiêu chí 5.
  - **FMB-TG7:** không hơn R2 (recall +0,000 [−0,013; +0,013], false_hot +0,28 [+0,15; +0,41]).
  - **M3FD-N** (TG rò rỉ GT): "đạt" tiêu chí 5 (recall +0,023), vì nghiêng về TG thì có lợi khi TG chép GT. Đây là đối chứng rò rỉ, không phải bằng chứng.
- Kết luận khám phá: không có α cố định nào tốt đồng đều. Điều này khớp α*_LODO ở CP1 (0,1 / 0,7 / 0,1). R2 (α 0,5) vẫn là mốc trung lập hợp lý nhất khi chưa biết nguồn nào mạnh hơn.

### Bảng C2 (exploratory, D27): R2-sym và E1 α 0,4

Δ = biến thể − tham chiếu, CI 95%. Tiêu chí 1–4 (so với TG) và 5 (so với R2) theo D25, chỉ để mô tả.

**MSRS** (seed B: 42 43 44 45 46 47 48 49 50 51; seed TG: 42 43 44 45 46 47 48 49 50 51)

| biến thể | so với | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot | Δ PSNR |
|---|---|---|---|---|---|---|
| R2-sym | TG | +0,169 [0,120; 0,219] | +0,050 [0,036; 0,063] | -0,007 [-0,011; -0,002] | +0,301 [-0,026; 0,644] | +0,46 [0,25; 0,66] |
| R2-sym | R2 | +0,002 [0,000; 0,004] | +0,000 [-0,000; 0,000] | -0,009 [-0,013; -0,006] | -0,002 [-0,034; 0,027] | -0,33 [-0,49; -0,18] |
| R2-sym | B | +0,044 [0,005; 0,084] | +0,132 [0,116; 0,150] | -0,029 [-0,034; -0,025] | -1,848 [-2,294; -1,428] | +2,51 [2,29; 2,74] |
| E1_a0.4 | TG | +0,160 [0,113; 0,208] | +0,055 [0,044; 0,065] | +0,002 [-0,000; 0,005] | -0,069 [-0,326; 0,193] | +0,84 [0,72; 0,96] |
| E1_a0.4 | R2 | -0,007 [-0,018; 0,003] | +0,005 [0,002; 0,009] | -0,001 [-0,001; 0,000] | -0,372 [-0,510; -0,234] | +0,05 [0,01; 0,09] |
| E1_a0.4 | B | +0,035 [-0,007; 0,077] | +0,137 [0,118; 0,158] | -0,020 [-0,027; -0,014] | -2,218 [-2,716; -1,752] | +2,89 [2,54; 3,26] |

Tiêu chí 1–4 / 5(i)(ii): R2-sym ✓✓✓✓ / ✗✓ → không; E1 α 0,4 ✓✓✓✓ / ✓✓ → **hơn R2**.

**FMB-ALL TG10** (seed B: 42 43 44 45; seed TG: 42 43 44 45)

| biến thể | so với | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot | Δ PSNR |
|---|---|---|---|---|---|---|
| R2-sym | TG | +0,180 [0,111; 0,249] | +0,245 [0,219; 0,270] | -0,097 [-0,100; -0,094] | -1,963 [-2,332; -1,586] | +3,49 [3,37; 3,61] |
| R2-sym | R2 | +0,002 [0,000; 0,006] | +0,003 [0,002; 0,004] | -0,081 [-0,085; -0,077] | -0,053 [-0,109; 0,000] | +3,25 [3,13; 3,38] |
| R2-sym | B | -0,002 [-0,037; 0,035] | -0,092 [-0,109; -0,076] | +0,007 [0,002; 0,013] | +0,523 [0,127; 0,949] | -2,84 [-3,17; -2,46] |
| E1_a0.4 | TG | +0,158 [0,096; 0,223] | +0,197 [0,177; 0,216] | -0,013 [-0,015; -0,011] | -1,406 [-1,703; -1,102] | +0,19 [0,18; 0,21] |
| E1_a0.4 | R2 | -0,021 [-0,041; -0,002] | -0,045 [-0,051; -0,039] | +0,003 [0,003; 0,004] | +0,504 [0,359; 0,656] | -0,04 [-0,04; -0,04] |
| E1_a0.4 | B | -0,025 [-0,070; 0,020] | -0,141 [-0,162; -0,118] | +0,091 [0,083; 0,098] | +1,080 [0,621; 1,568] | -6,13 [-6,52; -5,71] |

Tiêu chí 1–4 / 5(i)(ii): R2-sym ✓✓✓✓ / ✗✓ → không; E1 α 0,4 ✓✓✓✓ / ✗✗ → không.

**FMB-ZS TG10** (seed B: 42 43 44 45; seed TG: 42 43 44 45)

| biến thể | so với | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot | Δ PSNR |
|---|---|---|---|---|---|---|
| R2-sym | TG | +0,192 [0,118; 0,271] | +0,254 [0,226; 0,281] | -0,096 [-0,099; -0,092] | -2,099 [-2,562; -1,658] | +3,32 [3,20; 3,44] |
| R2-sym | R2 | +0,003 [0,000; 0,007] | +0,002 [0,002; 0,003] | -0,081 [-0,085; -0,076] | -0,064 [-0,134; 0,002] | +3,09 [2,98; 3,21] |
| R2-sym | B | -0,008 [-0,047; 0,030] | -0,104 [-0,122; -0,086] | +0,005 [-0,001; 0,011] | +0,572 [0,076; 1,032] | -2,45 [-2,82; -2,06] |
| E1_a0.4 | TG | +0,165 [0,099; 0,235] | +0,203 [0,182; 0,224] | -0,012 [-0,014; -0,010] | -1,520 [-1,881; -1,161] | +0,19 [0,17; 0,21] |
| E1_a0.4 | R2 | -0,024 [-0,047; -0,001] | -0,048 [-0,055; -0,042] | +0,003 [0,002; 0,004] | +0,515 [0,349; 0,683] | -0,04 [-0,04; -0,04] |
| E1_a0.4 | B | -0,035 [-0,089; 0,016] | -0,154 [-0,179; -0,130] | +0,089 [0,081; 0,098] | +1,151 [0,609; 1,683] | -5,58 [-5,95; -5,16] |

Tiêu chí 1–4 / 5(i)(ii): R2-sym ✓✓✓✓ / ✗✓ → không; E1 α 0,4 ✓✓✓✓ / ✗✗ → không.

**FMB-ALL TG7** (seed B: 42 43 44 45; seed TG: 42 43 44 45 46 47 48 49 50 51)

| biến thể | so với | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot | Δ PSNR |
|---|---|---|---|---|---|---|
| R2-sym | TG | +0,148 [0,086; 0,207] | +0,050 [0,032; 0,068] | -0,011 [-0,016; -0,006] | -1,551 [-1,861; -1,244] | -0,04 [-0,29; 0,20] |
| R2-sym | R2 | +0,001 [0,000; 0,004] | -0,000 [-0,000; 0,000] | -0,005 [-0,007; -0,003] | -0,004 [-0,029; 0,020] | -0,19 [-0,33; -0,07] |
| R2-sym | B | +0,031 [-0,007; 0,069] | +0,035 [0,021; 0,048] | -0,045 [-0,049; -0,042] | -1,008 [-1,381; -0,654] | +1,40 [1,16; 1,68] |
| E1_a0.4 | TG | +0,147 [0,090; 0,202] | +0,044 [0,032; 0,058] | -0,008 [-0,011; -0,004] | -1,266 [-1,510; -1,033] | +0,25 [0,14; 0,35] |
| E1_a0.4 | R2 | +0,000 [-0,013; 0,013] | -0,005 [-0,010; -0,001] | -0,002 [-0,003; -0,001] | +0,281 [0,148; 0,410] | +0,09 [0,04; 0,14] |
| E1_a0.4 | B | +0,030 [-0,013; 0,073] | +0,030 [0,011; 0,047] | -0,042 [-0,048; -0,037] | -0,723 [-1,123; -0,334] | +1,68 [1,31; 2,11] |

Tiêu chí 1–4 / 5(i)(ii): R2-sym ✓✓✓✓ / ✗✓ → không; E1 α 0,4 ✓✓✓✓ / ✗✓ → không.

**FMB-ZS TG7** (seed B: 42 43 44 45; seed TG: 42 43 44 45 46 47 48 49 50 51)

| biến thể | so với | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot | Δ PSNR |
|---|---|---|---|---|---|---|
| R2-sym | TG | +0,178 [0,112; 0,249] | +0,062 [0,043; 0,084] | -0,019 [-0,024; -0,015] | -1,884 [-2,223; -1,520] | +0,41 [0,24; 0,57] |
| R2-sym | R2 | +0,001 [0,000; 0,004] | -0,000 [-0,000; 0,000] | -0,006 [-0,008; -0,004] | -0,005 [-0,037; 0,027] | -0,04 [-0,15; 0,07] |
| R2-sym | B | +0,018 [-0,022; 0,058] | +0,025 [0,009; 0,039] | -0,046 [-0,050; -0,041] | -0,807 [-1,235; -0,371] | +0,85 [0,63; 1,06] |
| E1_a0.4 | TG | +0,174 [0,115; 0,239] | +0,054 [0,040; 0,070] | -0,013 [-0,016; -0,011] | -1,498 [-1,762; -1,223] | +0,43 [0,34; 0,50] |
| E1_a0.4 | R2 | -0,003 [-0,017; 0,012] | -0,008 [-0,013; -0,003] | -0,001 [-0,002; 0,000] | +0,381 [0,225; 0,537] | -0,03 [-0,05; -0,00] |
| E1_a0.4 | B | +0,014 [-0,033; 0,061] | +0,017 [-0,004; 0,036] | -0,040 [-0,046; -0,034] | -0,421 [-0,852; 0,022] | +0,86 [0,57; 1,18] |

Tiêu chí 1–4 / 5(i)(ii): R2-sym ✓✓✓✓ / ✗✓ → không; E1 α 0,4 ✓✓✓✓ / ✗✗ → không.

**M3FD-N (rò rỉ)** (seed B: 42 43; seed TG: 42 43 44)

| biến thể | so với | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot | Δ PSNR |
|---|---|---|---|---|---|---|
| R2-sym | TG | -0,064 [-0,091; -0,032] | -0,025 [-0,032; -0,018] | +0,032 [0,028; 0,037] | -0,070 [-0,280; 0,139] | -3,38 [-4,23; -2,55] |
| R2-sym | R2 | -0,003 [-0,008; 0,000] | -0,000 [-0,000; -0,000] | +0,001 [-0,000; 0,002] | +0,000 [-0,027; 0,031] | -0,97 [-1,31; -0,65] |
| R2-sym | B | +0,278 [0,184; 0,373] | +0,102 [0,084; 0,122] | -0,033 [-0,039; -0,028] | -3,080 [-3,929; -2,265] | +4,50 [4,33; 4,67] |
| E1_a0.4 | TG | -0,038 [-0,059; -0,014] | -0,013 [-0,018; -0,009] | +0,025 [0,021; 0,029] | -0,170 [-0,356; 0,019] | -1,49 [-1,98; -1,03] |
| E1_a0.4 | R2 | +0,023 [0,005; 0,041] | +0,012 [0,009; 0,014] | -0,007 [-0,008; -0,005] | -0,100 [-0,179; -0,027] | +0,91 [0,81; 1,02] |
| E1_a0.4 | B | +0,304 [0,210; 0,404] | +0,113 [0,094; 0,136] | -0,041 [-0,048; -0,034] | -3,180 [-4,063; -2,349] | +6,39 [5,82; 6,96] |

Tiêu chí 1–4 / 5(i)(ii): R2-sym ✗✗✗✓ / ✗✓ → không; E1 α 0,4 ✗✗✗✓ / ✓✓ → **hơn R2**.

## 5. C3 — FMB với TG style 7 (D26, phân tích độ nhạy; TEST_LOG #32)

TG7 là TG style TARDAL (7), seed 42–51 (G1, 1.750 ảnh). B′ = tone_match(B, TG7). Toàn bộ luật D24 được chạy lại, cộng R2-sym và ensemble. B dùng seed 42–45 (4 seed), ghép cặp với TG7 cùng seed. Mốc chính đã đăng ký vẫn là TG10 (D23); TG7 chỉ là phân tích độ nhạy. Bảng đầy đủ ở dưới và trong `report_tables_cp2.md`.

1. **Style 7 phù hợp với FMB hơn nhiều.** So sánh TG7 với TG10:

   | metric | TG7 | TG10 |
   |---|---|---|
   | pearson | 0,669 | 0,350 |
   | recall người | 0,369 | 0,30 |
   | DISTS | 0,221 | 0,359 |
   | false_hot | 3,30 | 5,10 |

   Với TG7, TG và B gần ngang nhau về pearson: B − TG = +0,015 [−0,015; +0,047]. Với TG10, B hơn TG khoảng +0,34. B vẫn hơn TG7 về recall (+0,118 [+0,032; +0,198]) nhưng kém về DISTS (+0,035). Vì vậy B **không** đạt tiêu chí 1–4 so với TG7.
2. **Khi TG có style phù hợp, R2 hơn cả hai nguồn ở mọi metric pixel/blob** (FMB-ALL, 4 seed B).
   - So với TG7: recall người +0,147 [+0,085; +0,206], pearson +0,050, DISTS −0,006, false_hot −1,55. Đạt tiêu chí 1–4.
   - So với B: pearson +0,035 [+0,021; +0,048], DISTS −0,040 [−0,045; −0,035], false_hot −1,00 [−1,37; −0,65].
   - Recall người so với B: +0,030 [−0,008; +0,067], **chưa có ý nghĩa**. Câu trả lời cho câu hỏi C3 là "có" với pearson/DISTS/false_hot và "chưa chắc" với recall.
   - FMB-ZS cùng hướng. So với B: pearson +0,025, false_hot −0,80, recall +0,016 [−0,023; +0,056]. So với TG7: recall +0,177.
3. **Với TG10 (mốc chính) thì ngược lại:** R2 hơn TG rất xa, nhưng *thua* B về pearson (khoảng −0,10), DISTS (+0,09) và false_hot (+0,6) (§6). Ở đây nguồn mạnh bị nguồn yếu kéo xuống.
4. **Trong pipeline TG7, không luật D24 nào hơn R2 (tiêu chí 5).** Các luật ghép theo vùng (E2/E3/E4) lại tăng false_hot so với R2, giống MSRS. Với TG10, chỉ các luật nghiêng về B (E1 α 0,6–0,8) "hơn R2", và đó là hệ quả của việc TG10 yếu.
5. **E5 / E7 (TG7):**
   - Cùng số mẫu, R2-1 so với TG-ens-2: recall +0,105 [+0,024; +0,180], pearson +0,040, false_hot −0,90.
   - R2-1 so với Bp-ens-2: recall +0,009 [−0,031; +0,053], pearson +0,027, false_hot −0,83.
   - Lợi ích của R2 so với TG không chỉ đến từ việc lấy trung bình hai mẫu.
   - **E5 không hơn R2-K4:** recall −0,037 [−0,073; +0,004], pearson −0,012, false_hot +0,27. Giống MSRS ở CP1.
   - R2-4 so với Bp-ens-4: recall +0,050 [−0,005; +0,101], pearson +0,034, false_hot −1,20.
   - R2-4 so với R2-1: recall +0,050, false_hot −0,53, nhưng DISTS +0,013 (ảnh trung bình nhiều seed bị mờ).

**Đọc chung với C1:** R2 có lợi khi hai nguồn có chất lượng gần ngang nhau và lỗi khác nhau. Khi đó lọc đồng thuận loại nhiều blob giả mà vẫn giữ phần lớn vật thật. Khi một nguồn yếu hẳn (FMB-TG10, M3FD-N), R2 kéo nguồn mạnh xuống. Xem `when_fusion_helps.png`.

### Bảng C3: FMB, TG style 10 (mốc D23) so với TG style 7 (D26, độ nhạy)

mean ± sd theo seed. TG: 3 seed (style 10) / 10 seed (style 7); B: các seed TherA-B có sẵn (cùng ảnh B ở hai pipeline; B′ = tone_match(B, TG) đổi theo TG).

**FMB-ALL**

| cấu hình | pipeline | seed | recall người | pearson | DISTS | false_hot/ảnh | PSNR |
|---|---|---|---|---|---|---|---|
| TG | TG10 | 4 | 0,3059 ± 0,0250 | 0,3485 ± 0,0027 | 0,3591 ± 0,0004 | 5,2266 ± 0,2562 | 11,3144 ± 0,0026 |
| TG | TG7 | 10 | 0,3685 ± 0,0151 | 0,6689 ± 0,0030 | 0,2209 ± 0,0008 | 3,2984 ± 0,1383 | 19,0194 ± 0,0637 |
| B | TG10 | 4 | 0,4886 ± 0,0129 | 0,6857 ± 0,0056 | 0,2548 ± 0,0011 | 2,7402 ± 0,1247 | 17,6388 ± 0,0666 |
| B | TG7 | 4 | 0,4886 ± 0,0129 | 0,6857 ± 0,0056 | 0,2548 ± 0,0011 | 2,7402 ± 0,1247 | 17,6388 ± 0,0666 |
| R2 | TG10 | 4 | 0,4840 ± 0,0284 | 0,5902 ± 0,0051 | 0,3427 ± 0,0003 | 3,3164 ± 0,0504 | 11,5498 ± 0,0053 |
| R2 | TG7 | 4 | 0,5183 ± 0,0202 | 0,7203 ± 0,0038 | 0,2146 ± 0,0006 | 1,7363 ± 0,1062 | 19,2332 ± 0,0282 |
| R2-sym | TG10 | 4 | 0,4863 ± 0,0265 | 0,5935 ± 0,0050 | 0,2621 ± 0,0005 | 3,2637 ± 0,0940 | 14,8029 ± 0,0306 |
| R2-sym | TG7 | 4 | 0,5194 ± 0,0219 | 0,7203 ± 0,0038 | 0,2094 ± 0,0004 | 1,7324 ± 0,1037 | 19,0395 ± 0,0316 |
| E1_a0.4 | TG10 | 4 | 0,4635 ± 0,0243 | 0,5450 ± 0,0044 | 0,3459 ± 0,0003 | 3,8203 ± 0,1527 | 11,5091 ± 0,0048 |
| E1_a0.4 | TG7 | 4 | 0,5183 ± 0,0280 | 0,7153 ± 0,0032 | 0,2127 ± 0,0008 | 2,0176 ± 0,1558 | 19,3224 ± 0,0296 |
| E2c-R2 | TG10 | 4 | 0,4806 ± 0,0280 | 0,5926 ± 0,0048 | 0,3420 ± 0,0003 | 3,8438 ± 0,0779 | 11,5543 ± 0,0060 |
| E2c-R2 | TG7 | 4 | 0,5160 ± 0,0186 | 0,7193 ± 0,0038 | 0,2146 ± 0,0006 | 2,2148 ± 0,0973 | 19,1799 ± 0,0293 |
| E3_p1 | TG10 | 4 | 0,5000 ± 0,0142 | 0,5012 ± 0,0045 | 0,3535 ± 0,0002 | 4,6855 ± 0,2793 | 11,6106 ± 0,0043 |
| E3_p1 | TG7 | 4 | 0,4943 ± 0,0188 | 0,6993 ± 0,0033 | 0,2238 ± 0,0005 | 3,1777 ± 0,2054 | 19,0740 ± 0,0324 |
| E4-R2 | TG10 | 4 | 0,4863 ± 0,0299 | 0,5931 ± 0,0049 | 0,3420 ± 0,0003 | 3,6934 ± 0,0748 | 11,5546 ± 0,0059 |
| E4-R2 | TG7 | 4 | 0,5194 ± 0,0180 | 0,7194 ± 0,0038 | 0,2145 ± 0,0006 | 2,0918 ± 0,0726 | 19,1849 ± 0,0293 |
| R2-2 | TG10 | 1 | 0,5114 | 0,6046 | 0,3471 | 2,9531 | 11,5531 |
| R2-2 | TG7 | 1 | 0,5434 | 0,7286 | 0,2207 | 1,3672 | 19,3241 |
| R2-4 | TG10 | 1 | 0,4977 | 0,6063 | 0,3511 | 2,4453 | 11,5601 |
| R2-4 | TG7 | 1 | 0,5616 | 0,7288 | 0,2279 | 1,0859 | 19,3979 |
| TG-ens-10 | TG7 | 1 | 0,4475 | 0,6895 | 0,2604 | 1,7812 | 19,4807 |
| E5 | TG10 | 1 | 0,4566 | 0,6069 | 0,3589 | 2,2109 | 11,4420 |
| E5 | TG7 | 1 | 0,5251 | 0,7172 | 0,2319 | 1,3594 | 19,2024 |

**FMB-ZS**

| cấu hình | pipeline | seed | recall người | pearson | DISTS | false_hot/ảnh | PSNR |
|---|---|---|---|---|---|---|---|
| TG | TG10 | 4 | 0,2541 ± 0,0265 | 0,2972 ± 0,0030 | 0,3641 ± 0,0005 | 5,6188 ± 0,2221 | 11,2534 ± 0,0074 |
| TG | TG7 | 10 | 0,2897 ± 0,0182 | 0,6153 ± 0,0036 | 0,2370 ± 0,0009 | 4,0495 ± 0,1659 | 17,4185 ± 0,0490 |
| B | TG10 | 4 | 0,4541 ± 0,0108 | 0,6547 ± 0,0070 | 0,2631 ± 0,0012 | 2,9480 ± 0,1929 | 17,0245 ± 0,0863 |
| B | TG7 | 4 | 0,4541 ± 0,0108 | 0,6547 ± 0,0070 | 0,2631 ± 0,0012 | 2,9480 ± 0,1929 | 17,0245 ± 0,0863 |
| R2 | TG10 | 4 | 0,4432 ± 0,0336 | 0,5486 ± 0,0061 | 0,3495 ± 0,0005 | 3,5842 ± 0,0464 | 11,4826 ± 0,0092 |
| R2 | TG7 | 4 | 0,4703 ± 0,0171 | 0,6796 ± 0,0047 | 0,2236 ± 0,0004 | 2,1460 ± 0,1451 | 17,9096 ± 0,0251 |
| R2-sym | TG10 | 4 | 0,4459 ± 0,0314 | 0,5510 ± 0,0061 | 0,2684 ± 0,0008 | 3,5198 ± 0,0707 | 14,5746 ± 0,0323 |
| R2-sym | TG7 | 4 | 0,4716 ± 0,0189 | 0,6795 ± 0,0048 | 0,2174 ± 0,0004 | 2,1411 ± 0,1403 | 17,8717 ± 0,0366 |
| E1_a0.4 | TG10 | 4 | 0,4189 ± 0,0288 | 0,5004 ± 0,0052 | 0,3525 ± 0,0002 | 4,0990 ± 0,2048 | 11,4425 ± 0,0089 |
| E1_a0.4 | TG7 | 4 | 0,4676 ± 0,0298 | 0,6718 ± 0,0039 | 0,2230 ± 0,0005 | 2,5272 ± 0,1919 | 17,8836 ± 0,0271 |
| E2c-R2 | TG10 | 4 | 0,4378 ± 0,0306 | 0,5509 ± 0,0059 | 0,3488 ± 0,0005 | 4,1683 ± 0,0844 | 11,4877 ± 0,0097 |
| E2c-R2 | TG7 | 4 | 0,4703 ± 0,0192 | 0,6792 ± 0,0047 | 0,2233 ± 0,0005 | 2,6411 ± 0,1324 | 17,8990 ± 0,0256 |
| E3_p1 | TG10 | 4 | 0,4635 ± 0,0155 | 0,4592 ± 0,0053 | 0,3585 ± 0,0005 | 4,9802 ± 0,2330 | 11,5461 ± 0,0082 |
| E3_p1 | TG7 | 4 | 0,4351 ± 0,0185 | 0,6539 ± 0,0041 | 0,2336 ± 0,0004 | 3,8144 ± 0,2242 | 17,7394 ± 0,0258 |
| E4-R2 | TG10 | 4 | 0,4446 ± 0,0328 | 0,5514 ± 0,0059 | 0,3489 ± 0,0004 | 4,0025 ± 0,0985 | 11,4880 ± 0,0096 |
| E4-R2 | TG7 | 4 | 0,4743 ± 0,0179 | 0,6793 ± 0,0047 | 0,2233 ± 0,0005 | 2,5124 ± 0,1181 | 17,9010 ± 0,0256 |
| R2-2 | TG10 | 1 | 0,4757 | 0,5637 | 0,3536 | 3,2178 | 11,4826 |
| R2-2 | TG7 | 1 | 0,4973 | 0,6890 | 0,2286 | 1,6931 | 17,9785 |
| R2-4 | TG10 | 1 | 0,4595 | 0,5647 | 0,3572 | 2,6832 | 11,4928 |
| R2-4 | TG7 | 1 | 0,5135 | 0,6887 | 0,2350 | 1,3663 | 18,0291 |
| TG-ens-10 | TG7 | 1 | 0,3730 | 0,6377 | 0,2761 | 2,2178 | 17,7215 |
| E5 | TG10 | 1 | 0,4216 | 0,5638 | 0,3643 | 2,4257 | 11,3790 |
| E5 | TG7 | 1 | 0,4811 | 0,6763 | 0,2380 | 1,6832 | 17,8885 |

**Câu hỏi C3: khi TG có style phù hợp, R2 có hơn cả TG lẫn B không?** (Δ R2 − nguồn, CI 95%)

| tập | pipeline | so với | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot |
|---|---|---|---|---|---|---|
| FMB-ALL | TG10 | TG | +0,178 [0,109; 0,248] | +0,242 [0,216; 0,267] | -0,016 [-0,019; -0,014] | -1,910 [-2,281; -1,531] |
| FMB-ALL | TG10 | B | -0,005 [-0,040; 0,033] | -0,096 [-0,112; -0,079] | +0,088 [0,080; 0,095] | +0,576 [0,172; 1,008] |
| FMB-ALL | TG7 | TG | +0,147 [0,085; 0,206] | +0,050 [0,032; 0,068] | -0,006 [-0,009; -0,002] | -1,547 [-1,854; -1,248] |
| FMB-ALL | TG7 | B | +0,030 [-0,008; 0,067] | +0,035 [0,021; 0,048] | -0,040 [-0,045; -0,035] | -1,004 [-1,373; -0,645] |
| FMB-ZS | TG10 | TG | +0,189 [0,117; 0,269] | +0,251 [0,223; 0,278] | -0,015 [-0,017; -0,012] | -2,035 [-2,500; -1,584] |
| FMB-ZS | TG10 | B | -0,011 [-0,051; 0,028] | -0,106 [-0,124; -0,088] | +0,086 [0,077; 0,095] | +0,636 [0,143; 1,099] |
| FMB-ZS | TG7 | TG | +0,177 [0,111; 0,247] | +0,062 [0,043; 0,084] | -0,013 [-0,016; -0,010] | -1,879 [-2,210; -1,515] |
| FMB-ZS | TG7 | B | +0,016 [-0,023; 0,056] | +0,025 [0,009; 0,039] | -0,040 [-0,045; -0,034] | -0,802 [-1,228; -0,374] |

**Tiêu chí theo pipeline** (số luật D24 đạt; B, R2-sym ghi riêng)

| tập | pipeline | luật đạt 1–4 | luật hơn R2 (tiêu chí 5) | B: 1–4 / 5 | R2-sym: 1–4 / 5 |
|---|---|---|---|---|---|
| FMB-ALL | TG10 | 15/18 | E1_a0.7, E1_a0.8, E1_a0.9 | ✓✓✓✓ / ✓✗ → không | ✓✓✓✓ / ✗✓ → không |
| FMB-ALL | TG7 | 13/18 | không có | ✓✗✗✓ / ✗✗ → không | ✓✓✓✓ / ✗✓ → không |
| FMB-ZS | TG10 | 14/18 | E1_a0.7, E1_a0.8 | ✓✓✓✓ / ✓✓ → **hơn R2** | ✓✓✓✓ / ✗✓ → không |
| FMB-ZS | TG7 | 14/18 | không có | ✓✓✗✓ / ✗✗ → không | ✓✓✓✓ / ✗✓ → không |

**E5 / E7 trên FMB-ALL**

| pipeline | cặp | metric | Δ [CI] | seed |
|---|---|---|---|---|
| TG7 | R2-1 − TG-ens-2 | recall_person | +0,105 [0,024; 0,180] | ens |
| TG7 | R2-1 − TG-ens-2 | pearson | +0,040 [0,021; 0,060] | ens |
| TG7 | R2-1 − Bp-ens-2 | recall_person | +0,009 [-0,031; 0,053] | ens |
| TG7 | R2-1 − Bp-ens-2 | pearson | +0,027 [0,013; 0,041] | ens |
| TG7 | E5 − R2-K4 | recall_person | -0,037 [-0,073; 0,004] | ens |
| TG7 | E5 − R2-K4 | pearson | -0,012 [-0,019; -0,004] | ens |
| TG7 | R2-4 − R2-1 | recall_person | +0,050 [0,009; 0,096] | ens |
| TG7 | R2-4 − R2-1 | pearson | +0,006 [0,003; 0,010] | ens |
| TG7 | R2-4 − TG-ens-4 | recall_person | +0,137 [0,059; 0,212] | ens |
| TG7 | R2-4 − TG-ens-4 | pearson | +0,041 [0,023; 0,061] | ens |
| TG10 | R2-1 − TG-ens-2 | recall_person | +0,146 [0,060; 0,233] | ens |
| TG10 | R2-1 − TG-ens-2 | pearson | +0,228 [0,202; 0,255] | ens |
| TG10 | R2-1 − Bp-ens-2 | recall_person | -0,041 [-0,084; 0,000] | ens |
| TG10 | R2-1 − Bp-ens-2 | pearson | -0,100 [-0,118; -0,081] | ens |
| TG10 | E5 − R2-K4 | recall_person | -0,041 [-0,090; 0,008] | ens |
| TG10 | E5 − R2-K4 | pearson | +0,001 [-0,016; 0,015] | ens |
| TG10 | R2-4 − R2-1 | recall_person | +0,027 [-0,005; 0,065] | ens |
| TG10 | R2-4 − R2-1 | pearson | +0,013 [0,008; 0,018] | ens |
| TG10 | R2-4 − TG-ens-4 | recall_person | +0,151 [0,066; 0,232] | ens |
| TG10 | R2-4 − TG-ens-4 | pearson | +0,235 [0,207; 0,262] | ens |

## 6. C4 — FMB sau khi thêm seed TherA-B (TEST_LOG #34)

**Dữ liệu.**
- Seed TherA-B trên FMB: 42, 43 (CP1), 44 (G2a) và 45 (G2b), tổng **4 seed**.
- TG10 được ghép cặp theo seed: s42–44 từ CP1, s45 từ job đuôi. TG7 có đủ s42–51.

Mọi bảng FMB đã tính lại theo D25:
- mean ± sd theo seed;
- CI bootstrap 2000 theo ảnh, trên metric đã trung bình qua các seed chung;
- tiêu chí 1–5;
- Holm (họ D24 so với R2).

File: `P4\P7\stats_cp2\fmb*\`. Phân tích theo tập seed: `stats_cp2\fmb_seedsets.csv`; bảng đầy đủ ở bên dưới.

**Câu hỏi "B so với R2" với mốc chính TG10** (Δ = B − R2):

| tập | seed B | Δ recall người [CI] | Δ pearson | Δ DISTS | Δ false_hot [CI] | B hơn R2 (tiêu chí 5)? |
|---|---|---|---|---|---|---|
| FMB-ALL | 42 | +0,027 [−0,022; +0,076] | +0,095 | −0,088 | −0,68 [−1,21; −0,20] | **có** (CP1) |
| FMB-ALL | 42–43 | −0,014 [−0,057; +0,029] | +0,096 | −0,089 | −0,54 [−0,99; −0,10] | không: (ii) trượt |
| FMB-ALL | 42–44 | −0,003 [−0,044; +0,034] | +0,096 | −0,088 | −0,60 [−1,02; −0,20] | không: (ii) trượt |
| FMB-ALL | 42–45 | +0,005 [**−0,033**; +0,040] | +0,096 | −0,088 | −0,58 [−1,01; −0,17] | **không**: (ii) trượt sát ngưỡng |
| FMB-ZS | 42–45 | +0,011 [**−0,028**; +0,051] | +0,106 | −0,086 | −0,64 [−1,10; −0,14] | **có**: (ii) đạt sát ngưỡng |

**Kết luận C4.**
- **"B hơn R2" trên FMB-TG10 nằm đúng ở biên tiêu chí 5(ii) và không ổn định.**
  - B hơn R2 rõ và ổn định ở pearson (+0,10), DISTS (−0,09) và false_hot (−0,6). Vì vậy (i) luôn đạt.
  - Δrecall người luôn quanh 0. Cận dưới CI dao động quanh −0,03 tùy tập seed và tập ảnh: FMB-ALL −0,033 (trượt), FMB-ZS −0,028 (đạt).
  - Thêm seed không làm kết luận ổn định hơn, vì phân bố Δrecall vốn ở sát ngưỡng.
  - Phát biểu đúng: trên FMB-TG10, B và R2 ngang nhau về recall. B tốt hơn về chất lượng ảnh và false_hot, vì TG10 yếu kéo R2 xuống.
- **Với TG7, B không hơn R2 ở mọi số seed.** R2 hơn B về pearson, DISTS và false_hot (§5).
- **R2 so với TG10 ổn định theo số seed:**
  - recall người +0,196 / +0,194 / +0,189 / +0,178 với 1/2/3/4 seed, CI đều loại 0;
  - R2 vẫn đạt tiêu chí 1–4 trên FMB-ALL và FMB-ZS.
- **Luật D24 so với R2 (TG10, 4 seed):**
  - Chỉ các E1 nghiêng về B đạt tiêu chí 5: α 0,7, 0,8, 0,9 (FMB-ALL); α 0,7, 0,8 (FMB-ZS). Chúng đạt nhờ false_hot giảm.
  - Mọi luật ghép theo vùng (E2/E3/E4) đều *tăng* false_hot so với R2 (Holm p < 0,05), giống MSRS. Ví dụ E2c-R2: +0,53/ảnh.
- **E5 / E7 (TG10, 4 seed):**
  - E5 so với R2-K4: recall −0,041 [−0,090; +0,008], pearson +0,001. E5 không hơn R2-K4, giống MSRS và FMB-TG7.
  - R2-4 so với TG-ens-4: recall +0,151, pearson +0,235.
  - R2-4 so với R2-1: recall +0,027 [−0,005; +0,065].

### Bảng C4: FMB, câu hỏi "B so với R2" khi thêm seed TherA-B

Δ = B − R2 (CI 95%, metric trung bình qua các seed B dùng; TG ghép theo cặp seed). Tiêu chí 5 cho B: (i) Δrecall ≥ +0,02 với CI > 0, hoặc Δfalse_hot ≤ −0,3 với CI < 0; (ii) cận dưới Δpearson ≥ −0,01, ΔDISTS ≤ +0,005, cận dưới Δrecall ≥ −0,03.

**FMB-ALL TG10**

| seed B | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot | 5(i) | 5(ii) | B hơn R2? |
|---|---|---|---|---|---|---|---|
| 42 | +0,027 [-0,022; 0,076] | +0,095 [0,078; 0,111] | -0,088 [-0,096; -0,079] | -0,680 [-1,211; -0,195] | ✓ | ✓ | **có** |
| 42 43 | -0,014 [-0,057; 0,029] | +0,096 [0,079; 0,112] | -0,089 [-0,097; -0,080] | -0,539 [-0,988; -0,101] | ✓ | ✗ | không |
| 42 43 44 | -0,003 [-0,044; 0,034] | +0,096 [0,079; 0,112] | -0,088 [-0,096; -0,080] | -0,604 [-1,018; -0,198] | ✓ | ✗ | không |
| 42 43 44 45 | +0,005 [-0,033; 0,040] | +0,096 [0,079; 0,112] | -0,088 [-0,095; -0,080] | -0,576 [-1,008; -0,172] | ✓ | ✗ | không |

**FMB-ZS TG10**

| seed B | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot | 5(i) | 5(ii) | B hơn R2? |
|---|---|---|---|---|---|---|---|
| 42 | +0,032 [-0,017; 0,084] | +0,105 [0,087; 0,123] | -0,087 [-0,096; -0,077] | -0,723 [-1,287; -0,168] | ✓ | ✓ | **có** |
| 42 43 | -0,011 [-0,055; 0,034] | +0,107 [0,089; 0,125] | -0,088 [-0,097; -0,078] | -0,554 [-1,035; -0,045] | ✓ | ✗ | không |
| 42 43 44 | +0,000 [-0,041; 0,040] | +0,106 [0,089; 0,125] | -0,087 [-0,095; -0,078] | -0,644 [-1,099; -0,145] | ✓ | ✗ | không |
| 42 43 44 45 | +0,011 [-0,028; 0,051] | +0,106 [0,088; 0,124] | -0,086 [-0,095; -0,077] | -0,636 [-1,099; -0,143] | ✓ | ✓ | **có** |

**FMB-ALL TG7**

| seed B | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot | 5(i) | 5(ii) | B hơn R2? |
|---|---|---|---|---|---|---|---|
| 42 | -0,014 [-0,060; 0,027] | -0,035 [-0,048; -0,021] | +0,039 [0,034; 0,044] | +1,031 [0,641; 1,438] | ✗ | ✗ | không |
| 42 43 | -0,037 [-0,079; 0,004] | -0,033 [-0,047; -0,020] | +0,039 [0,034; 0,044] | +1,055 [0,707; 1,418] | ✗ | ✗ | không |
| 42 43 44 | -0,038 [-0,078; 0,001] | -0,034 [-0,047; -0,020] | +0,040 [0,035; 0,045] | +1,010 [0,664; 1,354] | ✗ | ✗ | không |
| 42 43 44 45 | -0,030 [-0,067; 0,008] | -0,035 [-0,048; -0,021] | +0,040 [0,035; 0,045] | +1,004 [0,645; 1,373] | ✗ | ✗ | không |

**FMB-ZS TG7**

| seed B | Δ recall người | Δ pearson | Δ DISTS | Δ false_hot | 5(i) | 5(ii) | B hơn R2? |
|---|---|---|---|---|---|---|---|
| 42 | -0,005 [-0,056; 0,040] | -0,025 [-0,039; -0,009] | +0,038 [0,032; 0,044] | +0,832 [0,386; 1,277] | ✗ | ✗ | không |
| 42 43 | -0,024 [-0,069; 0,019] | -0,023 [-0,038; -0,008] | +0,038 [0,033; 0,044] | +0,916 [0,505; 1,332] | ✗ | ✗ | không |
| 42 43 44 | -0,025 [-0,066; 0,016] | -0,024 [-0,038; -0,008] | +0,039 [0,034; 0,045] | +0,835 [0,426; 1,248] | ✗ | ✗ | không |
| 42 43 44 45 | -0,016 [-0,056; 0,023] | -0,025 [-0,039; -0,009] | +0,040 [0,034; 0,045] | +0,802 [0,374; 1,228] | ✗ | ✗ | không |

**R2 so với TG khi thêm seed** (recall người, Δ [CI])

| tập | 1 seed B | 2 seed B | 3 seed B | 4 seed B |
|---|---|---|---|---|
| FMB-ALL TG10 | +0,196 [0,117; 0,277] | +0,194 [0,121; 0,268] | +0,189 [0,115; 0,263] | +0,178 [0,109; 0,248] |
| FMB-ZS TG10 | +0,205 [0,120; 0,294] | +0,205 [0,127; 0,288] | +0,198 [0,122; 0,282] | +0,189 [0,117; 0,269] |
| FMB-ALL TG7 | +0,137 [0,061; 0,210] | +0,142 [0,073; 0,208] | +0,149 [0,085; 0,210] | +0,147 [0,085; 0,206] |
| FMB-ZS TG7 | +0,173 [0,095; 0,259] | +0,170 [0,098; 0,249] | +0,178 [0,112; 0,251] | +0,177 [0,111; 0,247] |

**FMB-ALL TG10 (mốc D23), mean ± sd theo seed với mọi seed hiện có**

| cấu hình | seed | recall người | recall xe | pearson | DISTS | false_hot/ảnh | PSNR |
|---|---|---|---|---|---|---|---|
| TG | 4 | 0,3059 ± 0,0250 | 0,1591 ± 0,0394 | 0,3485 ± 0,0027 | 0,3591 ± 0,0004 | 5,2266 ± 0,2562 | 11,3144 ± 0,0026 |
| B | 4 | 0,4886 ± 0,0129 | 0,3750 ± 0,0245 | 0,6857 ± 0,0056 | 0,2548 ± 0,0011 | 2,7402 ± 0,1247 | 17,6388 ± 0,0666 |
| Bp | 4 | 0,4897 ± 0,0131 | 0,3778 ± 0,0252 | 0,6814 ± 0,0060 | 0,3408 ± 0,0007 | 3,1113 ± 0,0745 | 11,6941 ± 0,0067 |
| R2 | 4 | 0,4840 ± 0,0284 | 0,3011 ± 0,0353 | 0,5902 ± 0,0051 | 0,3427 ± 0,0003 | 3,3164 ± 0,0504 | 11,5498 ± 0,0053 |
| R2-sym | 4 | 0,4863 ± 0,0265 | 0,3011 ± 0,0353 | 0,5935 ± 0,0050 | 0,2621 ± 0,0005 | 3,2637 ± 0,0940 | 14,8029 ± 0,0306 |
| E1_a0.3 | 4 | 0,4361 ± 0,0142 | 0,2443 ± 0,0388 | 0,4957 ± 0,0038 | 0,3494 ± 0,0002 | 4,2227 ± 0,1703 | 11,4649 ± 0,0042 |
| E1_a0.4 | 4 | 0,4635 ± 0,0243 | 0,2756 ± 0,0520 | 0,5450 ± 0,0044 | 0,3459 ± 0,0003 | 3,8203 ± 0,1527 | 11,5091 ± 0,0048 |
| E1_a0.6 | 4 | 0,4977 ± 0,0179 | 0,3352 ± 0,0218 | 0,6276 ± 0,0057 | 0,3401 ± 0,0002 | 3,0566 ± 0,0882 | 11,5866 ± 0,0057 |
| E1_a0.7 | 4 | 0,4966 ± 0,0168 | 0,3551 ± 0,0194 | 0,6549 ± 0,0060 | 0,3385 ± 0,0004 | 2,8770 ± 0,0400 | 11,6196 ± 0,0061 |
| E1_a0.8 | 4 | 0,4886 ± 0,0179 | 0,3608 ± 0,0194 | 0,6720 ± 0,0062 | 0,3383 ± 0,0007 | 2,6543 ± 0,0462 | 11,6484 ± 0,0063 |
| E2a-R2 | 4 | 0,4817 ± 0,0302 | 0,3097 ± 0,0269 | 0,5937 ± 0,0048 | 0,3419 ± 0,0003 | 3,9922 ± 0,0702 | 11,5549 ± 0,0061 |
| E2b-R2 | 4 | 0,4897 ± 0,0292 | 0,3125 ± 0,0301 | 0,5948 ± 0,0044 | 0,3407 ± 0,0003 | 4,5859 ± 0,0473 | 11,5668 ± 0,0065 |
| E2c-R2 | 4 | 0,4806 ± 0,0280 | 0,3097 ± 0,0269 | 0,5926 ± 0,0048 | 0,3420 ± 0,0003 | 3,8438 ± 0,0779 | 11,5543 ± 0,0060 |
| E2c-TG | 4 | 0,3436 ± 0,0322 | 0,1818 ± 0,0245 | 0,3564 ± 0,0021 | 0,3583 ± 0,0003 | 5,5742 ± 0,3081 | 11,3280 ± 0,0033 |
| E3_p1 | 4 | 0,5000 ± 0,0142 | 0,2443 ± 0,0218 | 0,5012 ± 0,0045 | 0,3535 ± 0,0002 | 4,6855 ± 0,2793 | 11,6106 ± 0,0043 |
| E3_pinf | 4 | 0,4954 ± 0,0109 | 0,2472 ± 0,0299 | 0,4931 ± 0,0045 | 0,3551 ± 0,0002 | 4,9375 ± 0,2220 | 11,6156 ± 0,0045 |
| E4-R2 | 4 | 0,4863 ± 0,0299 | 0,3125 ± 0,0301 | 0,5931 ± 0,0049 | 0,3420 ± 0,0003 | 3,6934 ± 0,0748 | 11,5546 ± 0,0059 |
| E4-TG | 4 | 0,3436 ± 0,0338 | 0,1790 ± 0,0375 | 0,3569 ± 0,0022 | 0,3582 ± 0,0002 | 5,3613 ± 0,2794 | 11,3288 ± 0,0032 |

Tiêu chí 1–4 đạt: B, Bp, E1_a0.1, E1_a0.2, E1_a0.3, E1_a0.4, E1_a0.6, E1_a0.7, E1_a0.8, E1_a0.9, E2a-R2, E2b-TG, E2b-R2, E2c-R2, E3_p1, E3_pinf, E4-R2, R2, R2-sym.

Tiêu chí 5 (hơn R2): E1_a0.7, E1_a0.8, E1_a0.9.

Holm (họ D24, so với R2, p_holm < 0,05): E1_a0.1 (recall_person, Δ -0,128, p_holm 0,000); E1_a0.2 (recall_person, Δ -0,081, p_holm 0,000); E1_a0.3 (recall_person, Δ -0,048, p_holm 0,000); E2a-TG (recall_person, Δ -0,142, p_holm 0,000); E2c-TG (recall_person, Δ -0,140, p_holm 0,000); E4-TG (recall_person, Δ -0,140, p_holm 0,000); E1_a0.1 (false_hot_per_img, Δ +1,654, p_holm 0,000); E1_a0.2 (false_hot_per_img, Δ +1,309, p_holm 0,000); E1_a0.3 (false_hot_per_img, Δ +0,906, p_holm 0,000); E1_a0.4 (false_hot_per_img, Δ +0,504, p_holm 0,000); E1_a0.6 (false_hot_per_img, Δ -0,260, p_holm 0,000); E1_a0.7 (false_hot_per_img, Δ -0,439, p_holm 0,002); E1_a0.8 (false_hot_per_img, Δ -0,662, p_holm 0,000); E1_a0.9 (false_hot_per_img, Δ -0,514, p_holm 0,007); E2a-TG (false_hot_per_img, Δ +2,416, p_holm 0,000); E2a-R2 (false_hot_per_img, Δ +0,676, p_holm 0,000); E2b-TG (false_hot_per_img, Δ +2,896, p_holm 0,000); E2b-R2 (false_hot_per_img, Δ +1,270, p_holm 0,000); E2c-TG (false_hot_per_img, Δ +2,258, p_holm 0,000); E2c-R2 (false_hot_per_img, Δ +0,527, p_holm 0,000); E3_p1 (false_hot_per_img, Δ +1,369, p_holm 0,000); E3_pinf (false_hot_per_img, Δ +1,621, p_holm 0,000); E4-TG (false_hot_per_img, Δ +2,045, p_holm 0,000); E4-R2 (false_hot_per_img, Δ +0,377, p_holm 0,000).

## 7. KAIST

Công tắc: KAIST_ANNOT_SEARCH = CÓ, KAIST_DOWNLOAD = CÓ. Lúc 13:52–13:53 tôi liệt kê cây file của hai nguồn được phép, chỉ tên và kích thước qua API, ẩn danh, không tải nội dung. Chi tiết ở `P4\P7\kaist_annot_search.md`; danh sách đầy đủ ở `audit\cp2\`.

| Nguồn | Revision | Số mục | Annotation test? |
|---|---|---|---|
| HF `richidubey/KAIST-Multispectral-Pedestrian-Detection-Dataset` | 32b66ff | 23.251 | **Không**: chỉ có `kaist_train/set00–05` (ảnh) và README; không có file .txt/.json/.xml/.mat nào. Card ghi license MIT. |
| GitHub `SoonminHwang/rgbt-ped-detection` | master @ f238a61 | 58 | **Không**: chỉ có mã MATLAB, PDF và model; `data/` chỉ chứa README và script tải từ NAS/OneDrive. Không có bộ "improved test annotations" (Liu et al., 2016). |
| (đối chiếu) mirror pin koifisharriet @ e0b3fec (listing CP1) | e0b3fec | — | **Không**: chỉ có ảnh `kaist_test`. |

**Quyết định (theo §6, phương án an toàn):**
- Không tìm được annotation, nên **bỏ qua KAIST**: không tải gì, không ghi D28, không ghi TEST_LOG #35, không chạy K1/K2.
- Hàng đợi GPU tự bỏ qua K1/K2 (không có cờ `KAIST_READY`) và dồn giờ cho G2b.
- Không mở thêm nguồn ngoài danh sách (NAS/OneDrive trong script tải, hay repo bên thứ ba có bộ nhãn Liu 2016), vì công tắc chỉ cho phép hai nguồn trên.

Hệ quả: kiểm định xác nhận cho R2-sym và E1 α 0,4 (D27b/c) chưa có. Mọi kết quả C2 vẫn là khám phá.

## 8. Trực quan

Xem `VISUAL_SUMMARY_CP2.md` (trong zip; bản gốc ở `P4\P7\`). Có 7 hình ở `P4\P7\figures\cp2\`, mỗi hình kèm 2–3 dòng đọc hình:
- `mech_survival.png`, `mech_amplitude.png`, `mech_example.png`: C1;
- `montage_fmb_tg7.png`: C3;
- `forest_alldomains.png`, `alpha_curve_all.png`, `when_fusion_helps.png`: C5.

Bảng số đầy đủ cho mọi domain/pipeline: `report_tables_cp2.md`.

## 9. CHANGELOG và sai lệch so với prompt

CHANGELOG đầy đủ ở `P4\P7\CHANGELOG.md`, các dòng từ 13:50 ngày 13/12. Tóm tắt:

- **Code mới** (`P4\P7\tools\`, không sửa script cũ nào):
  - `cp2_common.py`, `cp2_phase0.py`: trạng thái `CP2_STATE.json`, `env_cp2.txt`.
  - `g_cp2_queue.ps1`, `tg_run_cp2.py` (bản sao của `tg_run_cp1.py`, thêm `--job`): hàng đợi GPU.
  - `k_annot_search.py`: liệt kê cây file KAIST.
  - `cp2_eval.py`, `cp2_worker.ps1`: evaluator R2-sym / FMB-TG7 / ens; dùng lại hàm của `cp1_eval.py` qua import.
  - `cp2_mech.py`: C1.
  - `cp2_stats.py`: D25, dùng lại `cp1_stats.py`; chỉ thay hàm đọc dữ liệu lúc chạy, không sửa file.
  - `cp2_tables.py`, `cp2_parts.py`: bảng.
  - `cp2_figs.py`: hình.
  - `cp2_pack.py`: đóng gói.
- **Ghi nối thêm:** D26, D27 vào `P4\P6\DECISIONS.md` (13:50, trước mọi việc khác); TEST_LOG #32–#34 vào `P4\P6\TEST_LOG.md` (13:55, trước khi đánh giá). D28 và #35 không ghi vì KAIST bị bỏ qua.
- **Thư mục mới:**
  - `P4\runs\thermalgen_L2e20_fmb_style7_s42…s51`;
  - `P4\P5\runs\thera_vlm4b_night_darkinit_fmb_s44` (và `_s45` nếu G2b chạy);
  - `P4\P7\eval_cp2\`, `P4\P7\stats_cp2\`, `P4\P7\stats\msrs\mech_*`, `P4\P7\figures\cp2\`, `P4\P7\repro\cp2\`, `P4\P7\report_parts_cp2\`, `audit\cp2\`.
- **Không xóa, di chuyển hay ghi đè file có sẵn nào.**
  - Thư mục tái lập TG đặt ở `repro\cp2\`, vì `repro_check.py` ghi `<cha>\repro_check.json` và không được ghi đè file của CP1.
  - Mọi thư mục tạm của phiên (self-test trong scratchpad) đã xóa.

**Sai lệch so với prompt:**

1. **Bắt đầu lúc 13:50** thay vì 14:00, sớm 10 phút. Pha 0 vẫn đủ: WU tạm dừng đến 01/01/2027, không có cờ chờ khởi động lại, GPU rảnh, manifest 58/58 + 1/1.
2. **KAIST bỏ qua:** không có annotation test trong hai nguồn được phép (§7). Không chạy K1/K2, không ghi D28 và TEST_LOG #35. GPU dồn cho G2b.
3. **Liệt kê GitHub** dùng API `git/trees?recursive=1` (cùng loại thông tin với API contents: tên và kích thước). Không tải file nào.
4. **Self-test evaluator** (2 ảnh FMB-TG7 s42 + 2 ảnh MSRS s42) chạy *trước* khi ghi TEST_LOG #32/#33, chỉ để kiểm code. Output nằm trong scratchpad, đã xóa, không dùng.
5. **E1 α 0,4 không đánh giá lại** trên MSRS/FMB-TG10/M3FD-N: CP1 đã đánh giá nó (thuộc lưới α của D24), nên C2 dùng hàng CP1. Chỉ R2-sym được tính mới. Trên FMB-TG7 và FMB s44+, α 0,4 được tính cùng toàn bộ luật.
6. **R2-sym là affine của R2** (nhận xét giải tích, §4). Vẫn chạy và báo đầy đủ như đăng ký.
7. **Định nghĩa vận hành của C1** (prompt không nói chi tiết):
   - "còn sống" = ảnh ghép có blob *cùng loại* (giả/thật) chạm vùng đơn vị đã dilate 3 px;
   - đơn vị "both" = nhóm liên thông các blob TG và B′ ghép được;
   - (b) dùng z của B′ (affine của B, z gần như trùng; B pred_hot vẫn lấy từ B);
   - (c) "trên đèn" = blob chạm vùng L (như `false_hot_on_lamp` của EVAL-v1).
8. **Worker CPU của CP1 ghi exit code rỗng** (không cache handle tiến trình). Đã sửa trong `cp2_worker.ps1`; các worker R2-sym và C1 đầu phiên (W1–W5) vẫn chạy bản cũ nên log ghi "exit" rỗng. Kết quả của chúng đã được kiểm qua số ảnh và số đơn vị trong output.
9. **Hai hình minh họa ngoài danh sách §5** (`montage_fmb_tg7.png`, `mech_example.png`). Ảnh chọn theo quy tắc cố định, ảnh ghép chỉ trong bộ nhớ, thu nhỏ.
10. **Job GPU thêm: TG10 seed 45 trên FMB** (job đuôi, 17:20–17:25), để B s45 có TG10 cùng seed (C4). Không có trong bảng §4. Giao thức D23 giữ nguyên.
11. **Đánh giá tăng dần** (`cp2_watch.ps1`) và worker chạy ngược chiều cho s44/s45, để kịp giờ. Tôi đã dừng một tiến trình watcher của chính phiên (PID 23152) vì nó làm lại ảnh đã xong. Đã kiểm độ phủ: 175/175 ảnh × 23 cấu hình ở mọi seed và pipeline, hàng per_object khớp.
12. **cp2_stats bỏ seed B chưa đủ ảnh.** Phát hiện lúc 16:10: thống kê FMB-TG7 đã lấy seed 45 khi mới có 27/175 ảnh. Đã sửa trước khi dùng số nào; mọi số trong báo cáo đều tính với seed đủ ảnh.

## 10. Đề xuất cho CP3 (chỉ đề xuất, chưa làm gì)

1. **KAIST cần quyết định của người dùng về nguồn annotation.** Hai nguồn được phép không có annotation test. Các lựa chọn:
   - (a) cho phép tải bộ "improved test annotations" (Liu et al., 2016) từ một repo cụ thể do người dùng chọn;
   - (b) cho phép nguồn NAS/OneDrive trong script của SoonminHwang;
   - (c) bỏ KAIST, tìm domain xác nhận khác chưa chạm.
   Đây là cách duy nhất để có kiểm định xác nhận cho R2-sym, E1 α 0,4 và H1–H3 (D28 chưa ghi).
2. **Đăng ký trước một pipeline FMB với TG7 làm mốc chính cho domain mới tiếp theo** (style theo hệ camera, có căn cứ trước khi xem kết quả). Không đổi mốc FMB đã đăng ký (D23); D26 vẫn chỉ là độ nhạy.
3. **R2-sym thay R2 khi báo cáo chất lượng ảnh (DISTS/PSNR)?** R2-sym chỉ khác R2 ở tông tuyệt đối (§4). Có thể đăng ký trước "R2-sym là dạng hiển thị của R2". Phát hiện vật không đổi.
4. **Lọc đồng thuận rõ ràng (khám phá).** C1 cho thấy R2 loại blob đơn nguồn gần như theo một cơ chế. Một biến thể có chủ đích, ví dụ giữ B′ đầy đủ chỉ ở blob "both" và trung bình ở chỗ khác, có thể tách được blob thật và blob giả đơn nguồn tốt hơn. Phải đăng ký trước trên MSRS và kiểm trên domain chưa chạm.
5. **Vật sát ngưỡng:** khoảng 23% vật TG bỏ sót mà B bắt được bị R2 đẩy xuống dưới 0,25 (z_R2 ≈ 0,78·z_B′). Có thể phân tích thêm (khám phá) xem các vật này có đặc điểm chung không (kích thước, khoảng cách đèn).
6. **Thêm seed TherA-B cho FMB đến 4–6** để E5 chạy được trên cả hai pipeline và CI theo seed chặt hơn. G2b chạy được hay không: xem §2.
7. **M3FD-N:** giữ vai trò đối chứng rò rỉ. Không sinh thêm seed (theo CP2).
