# P2c REPORT: hot_precision / false_hot_per_img, và thực hiện quyết định P2b §5

Ngày 2026-10-29. Nhãn: [M] = đo được, [H] = suy luận. Toàn bộ phần metric chạy trên CPU và **chỉ eval lại output đã có, không sinh ảnh mới** (TEST_LOG #12).

## 0. Tóm tắt
- **Metric mới đã có trong `diag_eval_v2.py`, các cột cũ giữ nguyên.**
  - Dùng GT làm ảnh sinh: hot_precision = **0.998** (1330/1333 blob).
  - Code mới so với code cũ trên cùng input, chạy đơn luồng: diff = **0** trên mọi cột cũ.
- **Kết quả night152** [M]:
  - VLM4b night + darkinit (dk) so với NIGHT + dk: hot_precision **+0.051** [+0.018, +0.084], false_hot **−1.11** blob/ảnh [−1.76, −0.46]. Cache VLM vừa bắt đúng nhiều điểm nóng hơn (hot_frac +0.131) vừa sinh ít điểm nóng giả hơn.
  - So với ThermalGen: hot_precision **−0.062** [−0.105, −0.017], false_hot **+2.58** blob/ảnh [+1.97, +3.15].
  - Nghĩa là hot_frac ngang ThermalGen (−0.007, CI chứa 0) **không** có nghĩa là ngang về điểm nóng. VLM4b night + dk bắt được tỉ lệ blob GT tương đương ThermalGen, nhưng đặt nhiều điểm nóng giả hơn: khoảng 5.8 so với 3.3 blob mỗi ảnh. Độ chính xác gộp là 0.56 so với 0.63.
- **Đếm thủ công trên strip:**
  - 01004N, VLM4b night + dk: **12 blob giả**. Trong đó có người bị sinh thêm cạnh người đi xe đạp (đã phóng to xác nhận viền đỏ), nên yêu cầu ≥ 1 đạt.
  - Hướng khớp, nhưng metric đếm **nhiều hơn mắt**: nó tính cả đốm đèn nhỏ, và một vật thể lệch vài px so với GT cũng bị tính là giả (mục 5).
- **Quyết định P2b §5:**
  - S8 đã khởi động ở chế độ chờ (PID 29216, chạy sau S7).
  - z̄ cố định, tông lệch ghi là hạn chế đã biết.
  - Fusion dừng sau S5.

## 1. Quyết định P2b §5 và trạng thái
| # | Quyết định | Đã làm |
|---|---|---|
| 1 | S8: best LoRA + cache VLM4b night + dk | `thera_pid_kit\run_s8.ps1` + `pack_s8.py` (mới). `run_weekend.ps1` không sửa, PID 956 không đụng. Dry-run đạt. **Đang chờ S7**, chi tiết ở mục 6 |
| 2 | z̄ cố định cho mọi biến thể, không tune | Ghi vào P2b §5 và mục 8 dưới đây |
| 3 | Fusion dừng sau S5 | Ghi vào P2b §5. S5 của hàng đợi vẫn chạy như đã hẹn, không thêm cấu hình |
| 4 | Metric hot_precision / false_hot_per_img | Mục 2–5 |

## 2. Định nghĩa (`diag_eval_v2.py`, hàm `prec_cols`)
- **Blob nóng của ảnh sinh:** dùng đúng hàm `hot_blobs` của blob GT, áp lên chính ảnh sinh: ngưỡng ≥ max(p98.5, mean + 3σ) của ảnh sinh, diện tích ≥ 15 px ở 256 px.
- **Blob "thật":** tại vùng blob, GT nổi hơn vòng 15×15 xung quanh với z > 0.25. Dùng đúng hàm `hot_z` của hot_frac, chỉ đổi vai pred và GT, nên hai metric đối xứng nhau.
- `hot_precision` = tỉ lệ blob thật trong mỗi ảnh. Ảnh không có blob sinh thì NaN và bị bỏ khỏi trung bình, giống hot_frac. Thêm `hot_precision_pooled` = tổng blob thật / tổng blob, tính trên cả tập.
- `false_hot_per_img` = số blob không thật trong mỗi ảnh. Bằng 0 nếu ảnh không có blob, và bằng 0 nếu ảnh sinh phẳng (khi đó ngưỡng sẽ chọn cả ảnh nên coi như không có blob). Thấp hơn là tốt hơn (đã thêm vào LOWER_BETTER).
- **Các thay đổi khác:**
  - Thêm cột per-image `n_hot_pred`, `n_hot_pred_real`.
  - Hai metric mới được thêm vào PAIR_METRICS, ở cuối danh sách.
  - `summary.md` có thêm một bảng P2c.
  - Mọi cột cũ, bảng cũ và thứ tự tính toán (gồm seed của KID) **không đổi**.

## 3. Kiểm chứng [M]
| Kiểm tra | Kết quả |
|---|---|
| GT làm ảnh sinh (`results\night152_hotprec_sanityGT`) | hot_precision **0.998** [0.996, 1.000], pooled 0.9977 (1330/1333), false_hot 0.020/ảnh. Ba blob "không thật" nằm ở 00032N, 00722N và 01049N: vòng 15×15 của chúng chạm vào vùng nóng bên cạnh. Con số này **trùng** hot_frac của GT trên chính nó (0.998), đúng như kỳ vọng vì khi pred = GT thì hai metric là một |
| Code mới so với code cũ, cùng input, CPU 8 luồng (152 ảnh, 8 entry) | Mọi cột cũ trùng, trừ `dists_hist`: max \|d\| = 6e-8 per-image, 1e-8 ở summary (KID / dists_hist) |
| Như trên nhưng **đơn luồng**, 20 ảnh, 5 entry | **diff = 0** trên mọi cột cũ (100 dòng, 146 mục summary). Như vậy lệch 6e-8 ở trên là nhiễu số thực của PyTorch khi CPU chạy đa luồng, có trong cả code cũ, không do thay đổi |
| So với run CUDA cũ (`night152_darkinit`, `night152_darkinit_2c`) | Lệch giữa CPU và CUDA: per-image ≤ 8e-5 (LPIPS / DISTS / MS-SSIM); summary lệch lớn nhất 6e-4 ở KID của baseline BL_GTmean, và ≤ 1e-4 ở KID các model. Không đổi kết luận nào |
| Strip overlay so với evaluator | Số blob và số blob giả của 4 ảnh × 5 model trùng `per_image.csv` (0/20 lệch) |

File: `P5\hotprec\diff_old_columns.json`, `diff_old_columns_1thread_sub20.json`.

## 4. night152 (`results\night152_hotprec`, n = 152, 256 px, GT mean_int 19.4, 1333 blob GT) [M]
| model | hot_precision | false_hot / ảnh | pooled | blob sinh | ảnh không có blob | hot_frac | pearson | DISTS | mef1_stretch | mean_int |
|---|---|---|---|---|---|---|---|---|---|---|
| ThermalGen | **0.631** [0.593, 0.667] | **3.25** [2.88, 3.63] | 0.630 | 1336 | 0 | 0.585 | 0.568 | 0.195 | 0.640 | 17.0 |
| TherA NIGHT (std) | 0.536 [0.436, 0.640] | 1.35 [0.85, 1.90]* | 0.507 | 416 | **109** | 0.380 | 0.068 | 0.362 | 0.552 | 78.4 |
| TherA NIGHT + dk | 0.521 [0.491, 0.553] | 6.94 [6.28, 7.57] | 0.512 | 2161 | 5 | 0.447 | 0.325 | 0.258 | 0.590 | 22.6 |
| **TherA VLM4b night + dk** | 0.568 [0.537, 0.600] | 5.83 [5.29, 6.36] | 0.560 | 2015 | 0 | 0.578 | 0.450 | 0.225 | 0.635 | 15.8 |
| TherA RAINY (std) | 0.376 [0.349, 0.407] | 7.45 [6.95, 7.95] | 0.396 | 1875 | 1 | 0.437 | 0.192 | 0.374 | 0.479 | 81.7 |
| BL RGB gray | 0.495 | 5.27 | 0.502 | 1609 | 2 | 0.322 | 0.103 | 0.294 | 0.418 | 30.1 |

| pair (paired bootstrap 95% CI) | hot_precision | false_hot / ảnh | hot_frac | pearson | DISTS | mef1_stretch |
|---|---|---|---|---|---|---|
| VLM4b night dk − NIGHT dk | **+0.051** [+0.018, +0.084] | **−1.11** [−1.76, −0.46] | +0.131 [+0.099, +0.166] | +0.126 [+0.102, +0.150] | −0.033 [−0.038, −0.028] | +0.045 [+0.035, +0.055] |
| VLM4b night dk − ThermalGen | **−0.062** [−0.105, −0.017] | **+2.58** [+1.97, +3.15] | −0.007 [−0.052, +0.037] | −0.118 [−0.146, −0.090] | +0.030 [+0.024, +0.037] | −0.005 [−0.020, +0.010] |
| NIGHT dk − ThermalGen | −0.109 [−0.153, −0.064] | +3.69 [+2.95, +4.40] | −0.138 [−0.183, −0.096] | −0.244 [−0.273, −0.214] | +0.063 [+0.056, +0.070] | −0.050 [−0.068, −0.033] |

**Cách đọc**
- Cache VLM giúp ở cả hai phía: bắt đúng nhiều blob GT hơn (hot_frac) **và** đặt ít điểm nóng giả hơn (precision, false_hot).
- So với ThermalGen thì còn kém rõ về điểm nóng giả, dù hot_frac ngang nhau. Đây là thông tin hot_frac một mình không cho thấy.
- Bảng đầy đủ (gồm baseline): `P5\hotprec\hotprec_night152.md`.

**Lưu ý khi đọc**
- \* **Model sáng / bạc màu (TherA NIGHT std, RAINY, mean_int khoảng 80):** ngưỡng mean + 3σ rất cao nên có ít blob. TherA NIGHT std không có blob nào trên 109/152 ảnh. Vì vậy false_hot thấp **không** có nghĩa là tốt, và precision của nó chỉ tính trên 43 ảnh. Chỉ so precision và false_hot giữa các model **cùng mức tông**: các biến thể dk (mean 16–23) với ThermalGen (17).
- **Ngưỡng là tương đối theo chính ảnh sinh** (luôn có khoảng 1.5% điểm ảnh sáng nhất). Metric đo "model đặt vùng sáng nhất của nó ở đâu", không đo nhiệt độ tuyệt đối. Ảnh mà GT không có vật nóng vẫn có blob sinh (01114N).
- **"Thật" là tiêu chí cục bộ, tương đối:** GT ấm hơn vòng quanh là đủ, kể cả khi chỗ đó không phải blob nóng của GT (cửa sổ, biển hiệu). Ngược lại, vật thể đúng nhưng **lệch vài px** hoặc blob sinh phủ cả nền giữa hai người thì bị tính là giả (00838N).
- Cặp hot_precision chỉ tính trên ảnh mà cả hai model đều có blob. Riêng VLM4b night dk − ThermalGen thì cả hai có blob trên mọi ảnh.
- Hằng số kích thước (15 px, vòng 15×15) là của định nghĩa 256 px, giống hot_frac.

## 5. Đếm thủ công trên strip 4 ảnh (`P5\hotprec\strip_hotprec_night152.png`)
Tôi đếm bằng mắt trên `P5\darkinit\strip_night152_darkinit.png` **trước khi** xem số của metric. Sau đó mới vẽ overlay (xanh = blob thật, đỏ = blob giả, F = số giả / tổng số blob) để đối chiếu.

| ảnh | mắt (VLM4b night + dk) | metric VLM4b night + dk: giả / tổng | khớp? |
|---|---|---|---|
| 00024N | Không có vật thể giả: 2 người khớp GT | 2 / 11: hai đốm đèn nhỏ (đèn đường trên cao lệch vài px khỏi blob đèn của GT, và một đốm đèn ở chân trời). Hai người được tô xanh | Khớp về vật thể; metric đếm thêm 2 đốm đèn |
| 00838N | Người bên trái khớp GT; cụm người sinh ra ở vị trí xe (bên phải) có vẻ giả | 8 / 13: cụm người bên trái bị tô **đỏ** (blob sinh lệch hoặc rộng hơn 3 người mảnh của GT); cụm bên phải lẫn đỏ và xanh | Một phần: bên trái metric khắt khe hơn mắt |
| 01004N | **≥ 1 giả**: một người thừa cạnh người đi xe đạp, cộng đèn xe (GT có xe tải ở chỗ khác) | **12 / 18**: người thừa **đỏ** (đã phóng to xác nhận), người đi xe đạp xanh, đèn và cản xe đỏ, thêm đèn đường và mép tòa nhà đỏ | **Đạt yêu cầu ≥ 1** |
| 01114N | GT gần như không có điểm nóng, nên mọi blob sinh đều đáng nghi | 9 / 19: 10 blob "thật" vì GT ở đó ấm hơn vòng quanh (cửa sổ, khối nhà) | Metric dễ dãi hơn mắt (tiêu chí tương đối) |

Số giả / tổng của mọi model trên 4 ảnh (`P5\hotprec\strip_counts.csv`):

| ảnh | ThermalGen | TherA NIGHT | NIGHT dk | VLM4b night dk | RAINY |
|---|---|---|---|---|---|
| 00024N | 4/8 | 3/10 | 2/11 | 2/11 | 1/9 |
| 00838N | 7/13 | 0/0 | 4/24 | 8/13 | 6/13 |
| 01004N | 1/5 | 0/1 | 8/14 | **12/18** | 7/13 |
| 01114N | 2/7 | 0/0 | 9/23 | 9/19 | 6/10 |

**Kết luận về độ tin của metric** [H]
- Metric bắt đúng loại lỗi cần bắt: người thừa ở 01004N bị tính giả, và ảnh có vật thể sinh thêm có false_hot cao.
- Nhưng **số tuyệt đối không phải "số vật thể giả"**. Metric đếm thêm đốm đèn nhỏ và nhạy với lệch vị trí. Trên 4 ảnh này, với VLM4b night + dk, metric cho tổng 31 blob giả, trong khi mắt thấy khoảng 3–4 vật thể giả. Nên dùng metric để **so tương đối giữa các model cùng tông**, như các cặp paired ở mục 4.

## 6. S8: trạng thái
- **Script `run_s8.ps1`:**
  - Chờ dòng `end   S7 package` trong `P5\logs\weekend_phases.txt`, kiểm tra mỗi 10 phút. Khi thấy thì đợi thêm 2 phút để `run_weekend` kết thúc hẳn.
  - Đọc `weekend_status.json` → overall_best → `best.json` và kiểm tra hai file khớp ckpt (không chọn lại).
  - **val30:** LoRA + cache `P5\vlm_cache\night` + dk, so với LoRA + palette NIGHT + dk (output có sẵn của S1/S2/S3), cộng 2 base để tham chiếu → `results\val30_s8` và `decision_s8.json`.
  - **Luật:** cận dưới CI của pearson **hoặc** hot_frac > 0 (cặp LoRA_vlm4bnight_dk − LoRA_dk) thì chạy night152 với cache `night_night152` → `results\night152_s8`, và tự ghi dòng `S8-…` vào TEST_LOG.
  - `pack_s8.py` → `P5\S8_RESULTS.md` + `P4\handoff_P5_S8.zip` (≤ 30 MB).
  - Eval S8 dùng `diag_eval_v2.py` mới, nên có luôn hot_precision và false_hot.
- **Dry-run** (`-DryRun`, LoRA smoke S1 50 bước, 3 ảnh mỗi tập, không ghi TEST_LOG, 09:28–09:37) [M]:
  - Toàn chuỗi đạt: chọn best, 4 lần inference (torch peak 5380 MiB), 2 lần eval, quyết định, zip 22 file.
  - Ba ảnh night152 bị chạm được ghi ở TEST_LOG #13.
  - Output 17.5 MB đã xóa; giữ `logs\s8_dryrun_phases.txt` và `logs\s8_dryrun_S8_RESULTS.md`.
- **Đang chạy:** PID **29216**, khởi động 09:39, log `P5\logs\s8_phases.txt` (đang ghi "waiting (weekend last line: … waiting until 10/30/2026 19:00)").
- **ETA** [H]: S7 xong khoảng thứ 7 08:30.
  - val30 cache, 30 ảnh, khoảng 16 phút + eval → quyết định lúc **khoảng 08:50**.
  - Nếu chạy night152: khoảng 80 phút (152 × khoảng 30 s) + eval → xong khoảng **10:15 thứ 7**.
  - Output palette + dk của LoRA (val30 và night152) đã có từ hàng đợi nên được bỏ qua.
- **Rủi ro:**
  - Nếu hàng đợi lỗi trước S7, S8 tiếp tục chờ (ghi dòng cuối mới của weekend log mỗi khi nó đổi).
  - Nếu máy khởi động lại, cả PID 956 và 29216 đều mất; chạy lại hai lệnh, cả hai script đều resume được.
  - Muốn hủy S8: `Stop-Process -Id 29216`.

## 7. File
| File | Nội dung |
|---|---|
| `thera_pid_kit\diag_eval_v2.py` | Thêm `prec_cols`, `PREC_METRICS`, bảng P2c; cột cũ không đổi |
| `thera_pid_kit\hotprec_check.py` (mới) | `diff` (so mọi cột với eval tham chiếu) và `strip` (overlay blob sinh xanh/đỏ, cộng số đếm) |
| `thera_pid_kit\run_s8.ps1`, `pack_s8.py` (mới) | S8 |
| `results\night152_hotprec\` | Eval lại 5 model + baseline (summary.json/md, per_image.csv) |
| `results\night152_hotprec_sanityGT\` | GT làm ảnh sinh |
| `P5\hotprec\` | `hotprec_night152.md` (bảng), `strip_hotprec_night152.png`, `strip_counts.csv`, `diff_old_columns*.json`, log eval |

## 8. Hạn chế đã biết
- **Tông của VLM4b night + dk lệch tối:** mean_int **15.8** so với GT **19.4** trên night152 (14.3 so với 18.8 trên val30).
  - z̄ (train_night, tính cho palette NIGHT) được **giữ cố định cho mọi biến thể theo quyết định**, không tune. Mọi số của cấu hình này (và của S8 nếu chạy) mang theo độ lệch đó.
  - Các metric bất biến với tông (pearson, hot_frac, hot_precision) ít bị ảnh hưởng hơn PSNR, KID và mean_gap [H].
- Metric cạnh (c_lost, c_kept) vẫn phụ thuộc tông (P2b §4).
