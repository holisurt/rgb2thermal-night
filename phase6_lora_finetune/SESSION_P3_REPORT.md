# P6 — SESSION P3 REPORT

## Tóm tắt 1 trang (tự sinh lúc đóng gói, ngôn ngữ dễ hiểu)

Mọi so sánh dưới đây là **cặp theo từng ảnh** trên val30 (30 ảnh đêm dùng để chọn checkpoint), cùng seed, cùng cách sinh (DDIM100, CFG 3.5/1.5, khởi tạo tối). "Tốt hơn rõ / kém hơn rõ" = khoảng tin cậy 95% không chứa 0; còn lại là "không khác biệt rõ". Cột "gợi ý" dùng đúng tiêu chí đã dùng cho E1 ở D7; **quyết định giữ/bỏ là của người dùng**.

**I1 (chỉ inference, không train).** Lấy model B0 đã fine-tune (bước 6000) và thay palette NIGHT cố định bằng mô tả VLM riêng cho từng ảnh (cache VLM night) lúc sinh ảnh. Hỏi: mô tả riêng từng ảnh có giúp model đã fine-tune không, dù lúc train nó chỉ thấy palette?

- So với B0@6000 (palette NIGHT): tương quan nhiệt độ (pearson): không khác biệt rõ (Δ +0.020 [-0.010, +0.059]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.021 [-0.022, +0.062]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ -0.008 [-0.069, +0.055]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ +0.033 [-0.767, +0.767]); độ giống cấu trúc/texture (DISTS): tốt hơn rõ (Δ -0.009 [-0.017, -0.003]).
- So với VLM night + khởi tạo tối trên model gốc (chưa fine-tune): tương quan nhiệt độ (pearson): tốt hơn rõ (Δ +0.065 [+0.031, +0.098]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.043 [-0.013, +0.106]); độ chính xác vùng nóng (hot_precision): tốt hơn rõ (Δ +0.090 [+0.013, +0.168]); số vùng nóng giả/ảnh: tốt hơn rõ (Δ -2.467 [-3.667, -1.300]); độ giống cấu trúc/texture (DISTS): không khác biệt rõ (Δ +0.001 [-0.008, +0.011]).
- **gợi ý: KHÔNG GIỮ** (pearson và hot_frac không tốt hơn rõ) (so với B0@6000).

**E6 (train với mô tả VLM từng ảnh).** Train LoRA 4000 bước với mô tả VLM riêng cho từng ảnh train (517 ảnh) thay vì một palette chung. Hỏi: điều kiện theo từng ảnh lúc train có tốt hơn B0 cùng số bước, và hơn việc chỉ cắm VLM lúc inference (I1)?

- So với B0 cùng 4000 bước: tương quan nhiệt độ (pearson): không khác biệt rõ (Δ +0.015 [-0.022, +0.061]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.020 [-0.027, +0.069]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ +0.014 [-0.054, +0.087]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ -0.133 [-1.033, +0.733]); độ giống cấu trúc/texture (DISTS): không khác biệt rõ (Δ -0.000 [-0.008, +0.007]).
- So với I1 (chỉ cắm VLM lúc inference): tương quan nhiệt độ (pearson): không khác biệt rõ (Δ -0.019 [-0.037, +0.001]); tỉ lệ vật nóng được tô nóng (hot_frac): kém hơn rõ (Δ -0.052 [-0.108, -0.000]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ -0.040 [-0.111, +0.029]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ +0.100 [-0.533, +0.733]); độ giống cấu trúc/texture (DISTS): kém hơn rõ (Δ +0.007 [+0.001, +0.012]).
- So với VLM night + khởi tạo tối trên model gốc: tương quan nhiệt độ (pearson): tốt hơn rõ (Δ +0.046 [+0.015, +0.077]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ -0.009 [-0.071, +0.050]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ +0.051 [-0.012, +0.114]); số vùng nóng giả/ảnh: tốt hơn rõ (Δ -2.367 [-3.667, -1.100]); độ giống cấu trúc/texture (DISTS): kém hơn rõ (Δ +0.008 [+0.001, +0.016]).
- **gợi ý: KHÔNG GIỮ** (pearson và hot_frac không tốt hơn rõ) (so với B0@4000).

**E3a (learning rate thấp 5e-5).** Giống B0 nhưng learning rate nhỏ hơn 2 lần. Hỏi: B0 có đang học quá nhanh/quá mạnh không?

- So với B0 cùng 4000 bước: tương quan nhiệt độ (pearson): kém hơn rõ (Δ -0.030 [-0.053, -0.006]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ -0.022 [-0.080, +0.034]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ -0.010 [-0.075, +0.049]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ +0.400 [-0.333, +1.267]); độ giống cấu trúc/texture (DISTS): không khác biệt rõ (Δ +0.006 [-0.001, +0.014]).
- **gợi ý: KHÔNG GIỮ** (pearson và hot_frac không tốt hơn rõ; kém hơn rõ ở pearson) (so với B0@4000).

**E3b (learning rate cao 2e-4).** Giống B0 nhưng learning rate lớn hơn 2 lần. Hỏi: B0 có đang học quá chậm không?

- So với B0 cùng 4000 bước: tương quan nhiệt độ (pearson): tốt hơn rõ (Δ +0.016 [+0.005, +0.028]); tỉ lệ vật nóng được tô nóng (hot_frac): không khác biệt rõ (Δ +0.030 [-0.001, +0.064]); độ chính xác vùng nóng (hot_precision): không khác biệt rõ (Δ +0.042 [-0.013, +0.096]); số vùng nóng giả/ảnh: không khác biệt rõ (Δ -0.067 [-0.700, +0.633]); độ giống cấu trúc/texture (DISTS): không khác biệt rõ (Δ -0.001 [-0.006, +0.004]).
- **gợi ý: GIỮ** (pearson/hot_frac tốt hơn rõ, không metric chính nào kém hơn rõ) (so với B0@4000).

**E2 (DoRA).** Thay LoRA thường bằng DoRA (tách độ lớn/hướng của trọng số). Hỏi: cách cập nhật này có tốt hơn LoRA ở cùng số bước?

- Kết quả: chưa có đánh giá ở bước 4000 (train dừng ở bước 1500/4000 khi hết giờ). Không kết luận.

**Đã quyết trước (D6, D7, nhắc lại):** E1 (min-SNR) không giữ. E7 (zero-terminal-SNR + v-pred) không giữ như thành phần, báo như kết quả riêng. E7 + "khởi tạo tối" bị loại khỏi mọi bảng.

**Theo vật thể trên night152 (chỉ báo cáo, không dùng để chọn; B0 = bước 6000):**

- night152, person: B0 vs ThermalGen: recall 0.60 vs 0.51 (tốt hơn rõ); vs VLM night + dk: recall 0.60 vs 0.58 (không khác biệt rõ); FP rate không khác biệt rõ với cả hai (person chỉ có 6–8 vật thể không nóng ở GT nên FP rate gần như không đo được).
- night152, car: B0 vs ThermalGen: recall 0.37 vs 0.63 (kém hơn rõ); vs VLM night + dk: recall 0.37 vs 0.66 (kém hơn rõ); FP rate không khác biệt rõ với cả hai.
- night152-clean, person: B0 vs ThermalGen: recall 0.62 vs 0.49 (tốt hơn rõ); vs VLM night + dk: recall 0.62 vs 0.60 (không khác biệt rõ); FP rate không khác biệt rõ với cả hai (person chỉ có 6–8 vật thể không nóng ở GT nên FP rate gần như không đo được).
- night152-clean, car: B0 vs ThermalGen: recall 0.38 vs 0.62 (không khác biệt rõ); vs VLM night + dk: recall 0.38 vs 0.71 (kém hơn rõ); FP rate không khác biệt rõ với cả hai.

Ghi chú: ThermalGen đã thấy MSRS-train (rò rỉ khung kề); night152-clean bỏ 54 ảnh gần trùng với train.

---
## Phần viết tay (phiên 3, 2026-11-13 02:25 → 10:00)

Nhãn: [M] = đo được, [H] = suy luận. Phần "Tóm tắt 1 trang" ở trên và phần "AUTO" ở dưới do `pack_p6.py` sinh lúc dừng.

### 1. Quyết định áp dụng
D6–D9 của người dùng ghi vào `P6\DECISIONS.md` (bảng "Quyết định sau phiên 2"). Ảnh hưởng tới code:
- **D6**: `p6_paired.py` không còn bảng E7 + khởi tạo tối. `runs\E7\select_aux.csv` vẫn nằm trên đĩa, không báo cáo.
- **D8**: bảng night152 @ 480 px (mean và paired) chỉ còn PSNR/SSIM/LPIPS/DISTS/KID/pearson. val30 (select/monitor) vốn ở 256 px.
- **D9**: phiên này không sinh ảnh night152 nào. Job CPU mới `p6_objects_paired.py` cho Δrecall/ΔFP-rate paired (TEST_LOG #17).
- **D7**: "Tóm tắt 1 trang" dùng cùng tiêu chí với E1 để **gợi ý** giữ/bỏ. Người dùng là người quyết.

### 2. Hàng đợi phiên 3
- **Khởi động** 02:29: `run_p6.ps1 -Until "2026-11-13T10:00" -Stages "I1,E6,E3a,E3b,E2" -Session P3` (process độc lập; PID trong `P6\logs\queue_pid.txt`). GPU dừng nhận việc mới lúc 09:54.
- **ETA lúc 02:35** [H] (s/bước đo ở phiên 1–2: B0 1.34, smoke E6 1.23, E3a 1.33, E3b 1.24, E2 2.00):
  - I1: 30 ảnh × ~30 s + eval → khoảng 02:48.
  - E6: trích cache 517 ảnh (~0.36 s/ảnh + nạp model ~30 s) → khoảng 02:53. Train 4000 bước + monitor + val → khoảng 04:45. Select 4000 → khoảng 05:05.
  - E3a → khoảng 07:15. E3b → khoảng 09:25.
  - E2 (DoRA, ~2 s/bước): chỉ còn chỗ cho khoảng 500 bước trước 09:54. Dừng ở checkpoint, resume ở phiên sau.
- **Chính sách giữ nguyên** (D2/D3): monitor val12 mỗi 1000 bước; select val30 chỉ ở 4000; không eval EMA.

### 3. Thiết kế từng thí nghiệm mới
- **I1** (`P6\inf\I1`): B0 step 6000, `--cache-dir P5\vlm_cache\night` (cache VLM night của val30, 4-bit, prompt night của 2c), `--init-mean` (khởi tạo tối), DDIM100, CFG 3.5/1.5, seed 42, fp32. Đây đúng protocol của `thera_vlm4b_night_darkinit_val30N_s42` (model gốc), chỉ khác là có LoRA B0. Eval chung một lần `diag_eval_v2` với 4 model: I1, B0_s6000 (`runs\B0\gen\select_6000`), VLM night + dk (gốc), NIGHT + dk (gốc).
  - Lưu ý khi đọc [H]: B0 chỉ được train với token palette NIGHT. Ở I1, LoRA gặp điều kiện chưa từng thấy (lệch phân phối điều kiện). Nếu I1 kém B0@6000 thì chưa kết luận được "VLM vô ích". E6 mới là phép thử đúng.
- **E6** (`runs\E6`): `--cond-cache-dir P6\vlm_cache\train_night` (517 ảnh). Val loss dùng cache val30 `P5\vlm_cache\night`. Monitor/select sinh ảnh bằng `--cache-dir P5\vlm_cache\night` + khởi tạo tối.
  - Trích cache: `extract_vlm_cache.py --skip-existing` (mới). Mỗi file cũ được tính lại trong bộ nhớ và so sha256 của tensor fp16. Khớp thì giữ, lệch thì ghi đè. Kết quả ghi trong `_extract_config.json["reuse_check"]`; config smoke gốc giữ ở `_extract_config_prev.json`.
  - Thử trước trên bản sao (3 ảnh, 2 file smoke) [M]: cả 2 file smoke khớp sha256 (max|Δ| = 0). Lần chạy lại resume đúng, không tính lại gì.
  - E6 chỉ train khi cache đủ 517/517 (`complete = true`).
  - Val loss E6 dùng cùng nhiễu/target với B0 nhưng điều kiện khác. So sánh theo dải t chỉ cho biết model khử nhiễu dễ hơn hay khó hơn với điều kiện của chính nó [H].
- **E3a / E3b**: chỉ đổi `--lr` (5e-5 / 2e-4). Cosine schedule và warmup giữ như B0.
- **E2**: `--use-dora`.

### 4. CPU: so sánh paired theo vật thể (D9), xong 02:31 [M]
`P6\cpu\objects_paired\summary.md`. Script chỉ đọc lại `cpu\objects_v2_b0\per_object_v2.csv` (cùng vật thể, 256 px, nóng = z > 0.25 so với vành 15×15), không sinh ảnh. Δ = B0 s6000 − tham chiếu trên **cùng vật thể**. CI dùng cluster bootstrap theo ảnh (2000 lần).
- **person, recall**: B0 cao hơn ThermalGen rõ ở cả night152 (+0.095 [+0.022, +0.167]) và clean (+0.127 [+0.030, +0.222]). So với VLM night + dk thì không khác biệt rõ (+0.02).
- **car, recall**: B0 thấp hơn VLM night + dk rõ (night152 −0.293 [−0.450, −0.140]; clean −0.324 [−0.500, −0.156]). So với ThermalGen: night152 thấp hơn rõ (−0.268), clean có CI chạm 0 (−0.235 [−0.450, +0.000]).
- **FP rate**: không có cặp nào khác biệt rõ. Person chỉ có 8 (clean: 6) vật thể không nóng ở GT, nên FP rate của person gần như không đo được. Chỉ đọc FP rate của car (n = 51 / 32).
- Đọc [H]: lợi thế của B0 về pearson/false_hot trên toàn ảnh không đến từ xe. B0 tô nóng người tốt hơn nhưng bỏ sót xe đang nóng nhiều hơn hẳn VLM night + dk. Đây là điểm cần theo dõi ở E6: E6 có thể lấy lại recall xe nhờ mô tả theo từng ảnh.

### 5. Vận hành
- **Trạng thái**: `P6\status.json` (5 phút). Mốc: `P6\logs\p6_phases.txt`. Cảnh báo: `P6\logs\warnings.txt`. Trình duyệt (msedge) đang mở: chỉ cảnh báo, không dừng (quy tắc P6).
- **Resume phiên sau**: `powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\run_p6.ps1 -Until "<yyyy-MM-ddTHH:mm>" -Stages "<còn lại>" -Session P4`. Stage có `.DONE` sẽ bỏ qua; train resume từ `ckpt\state.pt`; cache E6 resume.
- **Hủy**: `taskkill /PID <queue_pid.txt> /T /F`.
- **Code đổi ở phiên 3** (thay đổi chỉ thêm vào; bản phiên 2 của pack giữ ở `pack_p6_P2.py`):
  - `run_p6.ps1`: thêm stage `I1`, bước `E6-Cache` trước khi train E6.
  - `extract_vlm_cache.py`: thêm `--skip-existing` (kiểm hash, resume, ghi config mỗi 50 ảnh).
  - `p6_paired.py`: thêm I1 và các so sánh phụ của E6 (− I1, − VLM gốc); D6; D8.
  - `plot_runs.py`: thêm `compare_bands_B0_E3a_E3b_E6` (+ .csv).
  - `pack_p6.py`: thêm "Tóm tắt 1 trang", mục I1, bảng dải t, bảng vật thể paired, mục cache E6. Report phiên ≥ 3 bỏ các mục cũ (C1, smoke, §8, R1), xem `SESSION_P2_REPORT.md`.
  - File mới: `p6_objects_paired.py`.


---
## AUTO: trạng thái lúc đóng gói (2026-11-13 09:51)

```json
{
    "updated":  "2026-11-13T09:47:22",
    "until":  "2026-11-13T10:00",
    "stages":  "I1,E6,E3a,E3b,E2",
    "stage":  "E2",
    "phase":  "train",
    "phase_info":  {
                       "steps":  4000,
                       "until":  "2026-11-13T10:00",
                       "s_per_step":  1.8835085085085088,
                       "phase":  "train",
                       "since":  "2026-11-13T09:28:53",
                       "from":  1000,
                       "stage":  "E2",
                       "to":  1500
                   },
    "train_step":  1500,
    "train_loss_raw":  "0.108984",
    "s_per_step":  "1.868",
    "eta_segment_end":  "2026-11-13T09:47:22",
    "vram_total_now_MiB":  4268,
    "vram_total_peak_MiB":  7205,
    "py_shared_now_MiB":  78,
    "py_shared_peak_MiB":  142,
    "warnings":  [
                     "2026-11-12T04:15:44 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T04:17:46 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:17:18 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:19:20 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:21:21 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:23:23 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:25:25 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:27:26 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:29:28 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                     "2026-11-12T05:31:30 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)"
                 ],
    "done":  [
                 "B0",
                 "E1",
                 "E3a",
                 "E3b",
                 "E6",
                 "E7",
                 "smoke"
             ]
}

```

### Tiến độ từng stage

- **B0**: bước 8000/8000, DONE; s/bước (đoạn cuối) 1.343; GPU tổng max khi train 4337.0 MiB; torch reserved 3148 MiB; clip_frac 0.0

monitor.csv (B0):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.485931 | 0.584303 | 0.492559 | 4.916667 | 0.230021 | 21.359199 | 0.581757 | 18.855419 |
| 2000 | 0.524567 | 0.685937 | 0.634537 | 3.666667 | 0.231785 | 22.298685 | 0.563721 | 18.435178 |
| 3000 | 0.506092 | 0.610074 | 0.587144 | 4.416667 | 0.232210 | 20.744828 | 0.563973 | 22.933370 |
| 4000 | 0.508747 | 0.614922 | 0.612521 | 3.500000 | 0.228857 | 21.351972 | 0.612183 | 22.410280 |
| 5000 | 0.508994 | 0.647660 | 0.607669 | 3.833333 | 0.227581 | 21.534626 | 0.615582 | 19.928686 |
| 6000 | 0.521338 | 0.671965 | 0.682250 | 3.333333 | 0.230952 | 21.307532 | 0.599504 | 21.153965 |
| 7000 | 0.522516 | 0.628810 | 0.678526 | 3.166667 | 0.226708 | 21.595314 | 0.604716 | 21.236560 |
| 8000 | 0.520986 | 0.646668 | 0.674050 | 3.250000 | 0.227468 | 21.466107 | 0.602745 | 21.424361 |

select.csv (B0):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000 | lora | 0.470724 | 0.549462 | 0.615139 | 3.833333 | 0.238728 | 23.325057 | 0.571727 | 16.092222 | 0.034945 |
| 4000 | lora | 0.466697 | 0.519960 | 0.578516 | 3.700000 | 0.230812 | 22.704822 | 0.621388 | 19.908058 | 0.015447 |
| 6000 | lora | 0.480856 | 0.571481 | 0.640065 | 3.433333 | 0.233313 | 22.544392 | 0.609129 | 18.989611 | 0.017074 |
| 8000 | lora | 0.480930 | 0.550886 | 0.651899 | 3.166667 | 0.232751 | 22.661479 | 0.613551 | 19.276354 | 0.018248 |
| 8000 | ema | 0.482114 | 0.554934 | 0.651503 | 3.100000 | 0.232219 | 22.709980 | 0.614731 | 19.150179 | 0.018185 |

val_loss.csv (B0, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656086 | 0.258483 | 0.060519 | 0.002670 |
| 1000 | 0.158654 | 0.158654 | 0.637382 | 0.239779 | 0.055512 | 0.002405 |
| 2000 | 0.158005 | 0.158005 | 0.635523 | 0.238547 | 0.055281 | 0.002406 |
| 3000 | 0.157711 | 0.157711 | 0.634674 | 0.238123 | 0.055091 | 0.002383 |
| 4000 | 0.157556 | 0.157556 | 0.634210 | 0.237891 | 0.055002 | 0.002394 |
| 5000 | 0.157308 | 0.157308 | 0.633754 | 0.237331 | 0.054873 | 0.002381 |
| 6000 | 0.157220 | 0.157220 | 0.633429 | 0.237232 | 0.054833 | 0.002372 |
| 7000 | 0.157189 | 0.157189 | 0.633290 | 0.237166 | 0.054829 | 0.002373 |
| 8000 | 0.157144 | 0.157144 | 0.633228 | 0.237072 | 0.054796 | 0.002370 |

- **E1**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.291; GPU tổng max khi train 4337.0 MiB; torch reserved 3148 MiB; clip_frac 0.0

monitor.csv (E1):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.493791 | 0.595464 | 0.459527 | 5.333333 | 0.228559 | 21.604797 | 0.573272 | 17.717598 |
| 2000 | 0.527309 | 0.657528 | 0.690940 | 2.500000 | 0.227687 | 22.315334 | 0.581797 | 18.868919 |
| 3000 | 0.511433 | 0.562455 | 0.625845 | 3.750000 | 0.231007 | 21.370073 | 0.583442 | 21.836182 |
| 4000 | 0.511014 | 0.614125 | 0.695271 | 2.750000 | 0.230263 | 21.888501 | 0.584960 | 19.551414 |

select.csv (E1):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000 | lora | 0.473067 | 0.559527 | 0.625207 | 3.166667 | 0.234448 | 23.520389 | 0.591834 | 16.489102 | 0.030519 |
| 4000 | lora | 0.468846 | 0.538462 | 0.618001 | 3.433333 | 0.231621 | 23.375333 | 0.597765 | 16.894967 | 0.021971 |

val_loss.csv (E1, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656086 | 0.258483 | 0.060519 | 0.002670 |
| 1000 | 0.158731 | 0.158731 | 0.638401 | 0.239707 | 0.055448 | 0.002404 |
| 2000 | 0.158236 | 0.158236 | 0.637024 | 0.238773 | 0.055301 | 0.002401 |
| 3000 | 0.157924 | 0.157924 | 0.636318 | 0.238222 | 0.055096 | 0.002388 |
| 4000 | 0.157855 | 0.157855 | 0.636181 | 0.238110 | 0.055042 | 0.002383 |

- **E2**: bước 1500/4000, chưa xong; s/bước (đoạn cuối) 1.883; GPU tổng max khi train 4347.0 MiB; torch reserved 3160 MiB; clip_frac 0.0

monitor.csv (E2):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.476411 | 0.547100 | 0.446170 | 6.083333 | 0.231980 | 21.383151 | 0.577510 | 18.121847 |
| 1500 | 0.507886 | 0.632117 | 0.605300 | 3.583333 | 0.227635 | 21.550481 | 0.588998 | 19.455803 |

select.csv (E2):

_(none)_

val_loss.csv (E2, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656087 | 0.258484 | 0.060519 | 0.002670 |
| 1000 | 0.158644 | 0.158644 | 0.637304 | 0.239758 | 0.055522 | 0.002410 |

- **E3a**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.208; GPU tổng max khi train 4337.0 MiB; torch reserved 3150 MiB; clip_frac 0.0

monitor.csv (E3a):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.449749 | 0.522051 | 0.464214 | 5.583333 | 0.244886 | 21.190342 | 0.557892 | 16.925814 |
| 2000 | 0.497521 | 0.562425 | 0.536111 | 4.916667 | 0.233516 | 22.309414 | 0.591633 | 17.152917 |
| 3000 | 0.484505 | 0.629141 | 0.572239 | 4.666667 | 0.233005 | 21.819540 | 0.583855 | 19.300262 |
| 4000 | 0.479624 | 0.612772 | 0.576463 | 4.416667 | 0.235266 | 21.983232 | 0.570495 | 17.763079 |

select.csv (E3a):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora | 0.436246 | 0.497476 | 0.568177 | 4.100000 | 0.237306 | 23.243089 | 0.580696 | 15.360766 | 0.023378 |

val_loss.csv (E3a, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656086 | 0.258483 | 0.060519 | 0.002670 |
| 1000 | 0.158945 | 0.158945 | 0.638247 | 0.240289 | 0.055633 | 0.002417 |
| 2000 | 0.158474 | 0.158474 | 0.636912 | 0.239424 | 0.055477 | 0.002409 |
| 3000 | 0.158187 | 0.158187 | 0.636072 | 0.238904 | 0.055361 | 0.002406 |
| 4000 | 0.158145 | 0.158145 | 0.636006 | 0.238829 | 0.055327 | 0.002403 |

- **E3b**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.206; GPU tổng max khi train 4337.0 MiB; torch reserved 3150 MiB; clip_frac 0.0

monitor.csv (E3b):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.480843 | 0.568678 | 0.546414 | 4.500000 | 0.229163 | 21.508106 | 0.589608 | 18.364173 |
| 2000 | 0.521253 | 0.695609 | 0.624415 | 2.666667 | 0.233702 | 22.203505 | 0.575750 | 19.500910 |
| 3000 | 0.514030 | 0.606602 | 0.633082 | 3.833333 | 0.229373 | 21.271664 | 0.594644 | 22.123136 |
| 4000 | 0.518843 | 0.633853 | 0.630722 | 3.833333 | 0.228429 | 21.879877 | 0.602392 | 20.186911 |

select.csv (E3b):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora | 0.482906 | 0.549669 | 0.620991 | 3.633333 | 0.229783 | 23.242545 | 0.614694 | 18.079338 | 0.021343 |

val_loss.csv (E3b, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656086 | 0.258483 | 0.060519 | 0.002670 |
| 1000 | 0.158356 | 0.158356 | 0.636379 | 0.239305 | 0.055374 | 0.002402 |
| 2000 | 0.157633 | 0.157633 | 0.634537 | 0.237893 | 0.055058 | 0.002393 |
| 3000 | 0.157357 | 0.157357 | 0.633668 | 0.237520 | 0.054889 | 0.002375 |
| 4000 | 0.157226 | 0.157226 | 0.633501 | 0.237253 | 0.054793 | 0.002369 |

- **E6**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.214; GPU tổng max khi train 4867.0 MiB; torch reserved 3678 MiB; clip_frac 0.0

monitor.csv (E6):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.505621 | 0.562951 | 0.503000 | 5.250000 | 0.231862 | 20.470666 | 0.574317 | 20.279491 |
| 2000 | 0.559939 | 0.630163 | 0.640476 | 3.250000 | 0.228706 | 21.987380 | 0.567902 | 19.623536 |
| 3000 | 0.556558 | 0.615147 | 0.625302 | 3.666667 | 0.228371 | 21.275157 | 0.572923 | 21.731453 |
| 4000 | 0.558054 | 0.615147 | 0.633260 | 3.583333 | 0.225919 | 21.746205 | 0.567070 | 20.155005 |

select.csv (E6):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora | 0.481338 | 0.540090 | 0.592172 | 3.566667 | 0.230729 | 22.912403 | 0.600193 | 17.485005 | 0.018899 |

val_loss.csv (E6, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167388 | 0.167388 | 0.656086 | 0.257334 | 0.059961 | 0.002596 |
| 1000 | 0.158452 | 0.158452 | 0.637208 | 0.239361 | 0.055324 | 0.002378 |
| 2000 | 0.157845 | 0.157845 | 0.635556 | 0.238277 | 0.055078 | 0.002372 |
| 3000 | 0.157587 | 0.157587 | 0.634763 | 0.237841 | 0.054946 | 0.002363 |
| 4000 | 0.157534 | 0.157534 | 0.634708 | 0.237742 | 0.054900 | 0.002356 |

- **E7**: bước 4000/4000, DONE; s/bước (đoạn cuối) 1.535; GPU tổng max khi train 4575.0 MiB; torch reserved 3316 MiB; clip_frac 0.098

monitor.csv (E7):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.335791 | 0.580921 | 0.352542 | 4.333333 | 0.332162 | 11.213154 | 0.273377 | 72.751198 |
| 2000 | 0.478910 | 0.642564 | 0.557484 | 4.333333 | 0.250801 | 17.685663 | 0.557680 | 34.474651 |
| 3000 | 0.522070 | 0.660060 | 0.578608 | 3.250000 | 0.254518 | 17.844584 | 0.528309 | 37.270107 |
| 4000 | 0.524028 | 0.619386 | 0.546501 | 3.750000 | 0.244555 | 18.856584 | 0.555192 | 34.706468 |

select.csv (E7):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora | 0.453848 | 0.519682 | 0.551144 | 4.066667 | 0.248138 | 20.057105 | 0.554154 | 30.748257 | 0.015037 |

val_loss.csv (E7, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 1.503191 | 0.340752 | 0.742276 | 0.889737 | 1.648077 | 2.300368 |
| 1000 | 0.344722 | 0.154411 | 0.662284 | 0.359792 | 0.267222 | 0.301593 |
| 2000 | 0.334905 | 0.151887 | 0.659703 | 0.350367 | 0.257822 | 0.291346 |
| 3000 | 0.331392 | 0.151088 | 0.657424 | 0.348058 | 0.255665 | 0.280754 |
| 4000 | 0.330588 | 0.151014 | 0.657328 | 0.348003 | 0.254858 | 0.278533 |

### I1: val30, trung bình (256 px; DDIM100, CFG 3.5/1.5, khởi tạo tối)

| model | pearson | hot_frac | hot_precision | false_hot/img | DISTS | LPIPS | PSNR | SSIM | mean_int | KID |
|---|---|---|---|---|---|---|---|---|---|---|
| I1 | 0.5007 | 0.5925 | 0.6321 | 3.4667 | 0.2240 | 0.2993 | 22.8064 | 0.6302 | 20.9376 | 0.0109 |
| B0_s6000 | 0.4809 | 0.5715 | 0.6401 | 3.4333 | 0.2333 | 0.3065 | 22.5444 | 0.6091 | 18.9896 | 0.0171 |
| TherA_VLM4b_ | 0.4357 | 0.5492 | 0.5417 | 5.9333 | 0.2225 | 0.2842 | 23.7579 | 0.6149 | 14.2939 | 0.0102 |
| TherA_NIGHT_ | 0.3401 | 0.4869 | 0.4829 | 7.5333 | 0.2487 | 0.3329 | 22.2629 | 0.5826 | 18.7428 | 0.0502 |
| BL_RGBgray | 0.0858 | 0.3571 | 0.4415 | 6.1000 | 0.2833 | 0.4464 | 17.4704 | 0.4728 | 27.7161 | 0.0581 |
| BL_RGBgray_i | -0.0858 | 0.3005 | nan | 0.0000 | 0.4440 | 0.8259 | 1.6119 | 0.0845 | 227.2839 | 0.1739 |
| BL_GTmean | nan | 0.0000 | nan | 0.0000 | 0.6297 | 0.6078 | 24.2789 | 0.6820 | 19.0000 | 0.6499 |

### Bảng paired tự động (D4, D5)

#### D4: val30 paired per-image (n = 30; DDIM100, CFG 3.5/1.5, dark init trừ E7 = protocol E7)

Δ = A − B trên từng ảnh; CI bootstrap theo ảnh. 'better/worse' chỉ khi CI không chứa 0. Không dùng để chọn gì ngoài luật đã định.

**B0@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1266 | [+0.0824, +0.1664] | 0.93 | better |
| hot_frac | 30 | +0.0331 | [-0.0397, +0.1095] | 0.37 | CI contains 0 |
| hot_precision | 30 | +0.0956 | [-0.0028, +0.1894] | 0.63 | CI contains 0 |
| false_hot_per_img | 30 | -3.8333 | [-5.6333, -2.0333] | 0.20 | better |
| dists | 30 | -0.0179 | [-0.0285, -0.0059] | 0.23 | better |
| lpips | 30 | -0.0268 | [-0.0430, -0.0080] | 0.17 | better |
| psnr | 30 | +0.4420 | [-0.2257, +1.1009] | 0.60 | CI contains 0 |
| ssim | 30 | +0.0388 | [+0.0181, +0.0599] | 0.77 | better |
| mean_int | 30 | +1.1652 | [-0.0607, +2.3992] | 0.57 |  |

**B0@6000 (ckpt chọn, D1) − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1408 | [+0.1041, +0.1757] | 0.93 | better |
| hot_frac | 30 | +0.0846 | [+0.0168, +0.1576] | 0.47 | better |
| hot_precision | 30 | +0.1571 | [+0.0768, +0.2387] | 0.73 | better |
| false_hot_per_img | 30 | -4.1000 | [-5.7008, -2.5000] | 0.20 | better |
| dists | 30 | -0.0154 | [-0.0242, -0.0054] | 0.23 | better |
| lpips | 30 | -0.0264 | [-0.0412, -0.0109] | 0.20 | better |
| psnr | 30 | +0.2815 | [-0.3797, +0.9221] | 0.53 | CI contains 0 |
| ssim | 30 | +0.0265 | [+0.0048, +0.0481] | 0.70 | better |
| mean_int | 30 | +0.2468 | [-0.9769, +1.4973] | 0.43 |  |

### I1 (chỉ inference): B0 step 6000 + cache VLM night per-image + khởi tạo tối, val30

**I1 − B0@6000 (palette NIGHT)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0198 | [-0.0095, +0.0585] | 0.60 | CI contains 0 |
| hot_frac | 30 | +0.0210 | [-0.0221, +0.0623] | 0.33 | CI contains 0 |
| hot_precision | 30 | -0.0080 | [-0.0691, +0.0551] | 0.40 | CI contains 0 |
| false_hot_per_img | 30 | +0.0333 | [-0.7667, +0.7667] | 0.37 | CI contains 0 |
| dists | 30 | -0.0093 | [-0.0169, -0.0026] | 0.23 | better |
| lpips | 30 | -0.0072 | [-0.0166, +0.0015] | 0.40 | CI contains 0 |
| psnr | 30 | +0.2620 | [-0.1999, +0.7527] | 0.63 | CI contains 0 |
| ssim | 30 | +0.0210 | [+0.0046, +0.0364] | 0.77 | better |
| mean_int | 30 | +1.9479 | [+0.9370, +2.9277] | 0.73 |  |

**I1 − VLM night + dk (model gốc)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0650 | [+0.0309, +0.0978] | 0.87 | better |
| hot_frac | 30 | +0.0433 | [-0.0134, +0.1061] | 0.40 | CI contains 0 |
| hot_precision | 30 | +0.0904 | [+0.0127, +0.1682] | 0.70 | better |
| false_hot_per_img | 30 | -2.4667 | [-3.6667, -1.3000] | 0.20 | better |
| dists | 30 | +0.0015 | [-0.0078, +0.0108] | 0.53 | CI contains 0 |
| lpips | 30 | +0.0151 | [+0.0023, +0.0285] | 0.60 | worse |
| psnr | 30 | -0.9515 | [-1.6955, -0.2322] | 0.37 | worse |
| ssim | 30 | +0.0153 | [-0.0091, +0.0384] | 0.67 | CI contains 0 |
| mean_int | 30 | +6.6436 | [+5.1797, +8.0412] | 0.93 |  |

**I1 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1606 | [+0.1195, +0.2040] | 0.93 | better |
| hot_frac | 30 | +0.1056 | [+0.0448, +0.1653] | 0.57 | better |
| hot_precision | 30 | +0.1492 | [+0.0655, +0.2308] | 0.70 | better |
| false_hot_per_img | 30 | -4.0667 | [-5.6342, -2.4333] | 0.17 | better |
| dists | 30 | -0.0247 | [-0.0341, -0.0153] | 0.20 | better |
| lpips | 30 | -0.0336 | [-0.0486, -0.0162] | 0.23 | better |
| psnr | 30 | +0.5436 | [+0.0271, +1.0552] | 0.63 | better |
| ssim | 30 | +0.0476 | [+0.0276, +0.0664] | 0.83 | better |
| mean_int | 30 | +2.1947 | [+0.7836, +3.6401] | 0.60 |  |

### E1

**E1@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0021 | [-0.0133, +0.0206] | 0.33 | CI contains 0 |
| hot_frac | 30 | +0.0185 | [-0.0268, +0.0643] | 0.33 | CI contains 0 |
| hot_precision | 30 | +0.0395 | [-0.0257, +0.1034] | 0.43 | CI contains 0 |
| false_hot_per_img | 30 | -0.2667 | [-0.8675, +0.4000] | 0.20 | CI contains 0 |
| dists | 30 | +0.0008 | [-0.0054, +0.0067] | 0.57 | CI contains 0 |
| lpips | 30 | -0.0050 | [-0.0122, +0.0025] | 0.37 | CI contains 0 |
| psnr | 30 | +0.6705 | [+0.2825, +1.0809] | 0.67 | better |
| ssim | 30 | -0.0236 | [-0.0392, -0.0086] | 0.33 | worse |
| mean_int | 30 | -3.0131 | [-3.6184, -2.3729] | 0.03 |  |

**E1@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1288 | [+0.0926, +0.1631] | 0.90 | better |
| hot_frac | 30 | +0.0516 | [-0.0141, +0.1230] | 0.47 | CI contains 0 |
| hot_precision | 30 | +0.1351 | [+0.0420, +0.2238] | 0.67 | better |
| false_hot_per_img | 30 | -4.1000 | [-5.9000, -2.3000] | 0.20 | better |
| dists | 30 | -0.0171 | [-0.0270, -0.0057] | 0.27 | better |
| lpips | 30 | -0.0317 | [-0.0475, -0.0141] | 0.17 | better |
| psnr | 30 | +1.1125 | [+0.5386, +1.7304] | 0.73 | better |
| ssim | 30 | +0.0152 | [-0.0105, +0.0417] | 0.63 | CI contains 0 |
| mean_int | 30 | -1.8479 | [-2.9773, -0.7556] | 0.30 |  |

_E2: chưa có select 4000._

### E3a

**E3a@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0305 | [-0.0527, -0.0062] | 0.30 | worse |
| hot_frac | 30 | -0.0225 | [-0.0796, +0.0337] | 0.30 | CI contains 0 |
| hot_precision | 30 | -0.0103 | [-0.0754, +0.0487] | 0.53 | CI contains 0 |
| false_hot_per_img | 30 | +0.4000 | [-0.3333, +1.2667] | 0.37 | CI contains 0 |
| dists | 30 | +0.0065 | [-0.0012, +0.0138] | 0.60 | CI contains 0 |
| lpips | 30 | -0.0075 | [-0.0202, +0.0041] | 0.47 | CI contains 0 |
| psnr | 30 | +0.5383 | [+0.0453, +1.0964] | 0.60 | better |
| ssim | 30 | -0.0407 | [-0.0595, -0.0207] | 0.23 | worse |
| mean_int | 30 | -4.5473 | [-5.3035, -3.7496] | 0.03 |  |

**E3a@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0962 | [+0.0635, +0.1285] | 0.90 | better |
| hot_frac | 30 | +0.0106 | [-0.0591, +0.0805] | 0.33 | CI contains 0 |
| hot_precision | 30 | +0.0852 | [-0.0105, +0.1762] | 0.57 | CI contains 0 |
| false_hot_per_img | 30 | -3.4333 | [-5.1667, -1.7000] | 0.23 | better |
| dists | 30 | -0.0114 | [-0.0209, -0.0004] | 0.33 | better |
| lpips | 30 | -0.0343 | [-0.0498, -0.0178] | 0.17 | better |
| psnr | 30 | +0.9802 | [+0.3367, +1.6480] | 0.63 | better |
| ssim | 30 | -0.0019 | [-0.0302, +0.0277] | 0.57 | CI contains 0 |
| mean_int | 30 | -3.3821 | [-4.4433, -2.3529] | 0.13 |  |

### E3b

**E3b@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0162 | [+0.0048, +0.0283] | 0.67 | better |
| hot_frac | 30 | +0.0297 | [-0.0008, +0.0639] | 0.27 | CI contains 0 |
| hot_precision | 30 | +0.0425 | [-0.0125, +0.0955] | 0.53 | CI contains 0 |
| false_hot_per_img | 30 | -0.0667 | [-0.7000, +0.6333] | 0.37 | CI contains 0 |
| dists | 30 | -0.0010 | [-0.0057, +0.0037] | 0.50 | CI contains 0 |
| lpips | 30 | -0.0069 | [-0.0133, -0.0005] | 0.33 | better |
| psnr | 30 | +0.5377 | [+0.2709, +0.8083] | 0.80 | better |
| ssim | 30 | -0.0067 | [-0.0185, +0.0047] | 0.50 | CI contains 0 |
| mean_int | 30 | -1.8287 | [-2.5379, -1.1344] | 0.10 |  |

**E3b@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1428 | [+0.1045, +0.1795] | 0.90 | better |
| hot_frac | 30 | +0.0628 | [-0.0006, +0.1277] | 0.47 | CI contains 0 |
| hot_precision | 30 | +0.1380 | [+0.0457, +0.2212] | 0.70 | better |
| false_hot_per_img | 30 | -3.9000 | [-5.6333, -2.1000] | 0.23 | better |
| dists | 30 | -0.0189 | [-0.0280, -0.0089] | 0.23 | better |
| lpips | 30 | -0.0336 | [-0.0489, -0.0170] | 0.17 | better |
| psnr | 30 | +0.9797 | [+0.4171, +1.5103] | 0.73 | better |
| ssim | 30 | +0.0321 | [+0.0108, +0.0552] | 0.70 | better |
| mean_int | 30 | -0.6635 | [-1.6630, +0.3785] | 0.43 |  |

### E6

**E6@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0146 | [-0.0224, +0.0607] | 0.47 | CI contains 0 |
| hot_frac | 30 | +0.0201 | [-0.0268, +0.0685] | 0.30 | CI contains 0 |
| hot_precision | 30 | +0.0137 | [-0.0544, +0.0874] | 0.47 | CI contains 0 |
| false_hot_per_img | 30 | -0.1333 | [-1.0333, +0.7333] | 0.43 | CI contains 0 |
| dists | 30 | -0.0001 | [-0.0077, +0.0072] | 0.53 | CI contains 0 |
| lpips | 30 | -0.0088 | [-0.0173, -0.0011] | 0.47 | better |
| psnr | 30 | +0.2076 | [-0.4408, +0.8178] | 0.53 | CI contains 0 |
| ssim | 30 | -0.0212 | [-0.0386, -0.0043] | 0.33 | worse |
| mean_int | 30 | -2.4231 | [-3.5182, -1.2335] | 0.27 |  |

**E6@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1412 | [+0.1031, +0.1827] | 0.93 | better |
| hot_frac | 30 | +0.0532 | [-0.0161, +0.1216] | 0.40 | CI contains 0 |
| hot_precision | 30 | +0.1092 | [+0.0309, +0.1836] | 0.67 | better |
| false_hot_per_img | 30 | -3.9667 | [-5.5000, -2.4333] | 0.20 | better |
| dists | 30 | -0.0180 | [-0.0250, -0.0101] | 0.27 | better |
| lpips | 30 | -0.0355 | [-0.0515, -0.0173] | 0.17 | better |
| psnr | 30 | +0.6495 | [+0.0673, +1.2139] | 0.70 | better |
| ssim | 30 | +0.0176 | [-0.0091, +0.0434] | 0.63 | CI contains 0 |
| mean_int | 30 | -1.2578 | [-2.5393, +0.0843] | 0.30 |  |

**E6@4000 − I1**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0193 | [-0.0370, +0.0005] | 0.23 | CI contains 0 |
| hot_frac | 30 | -0.0524 | [-0.1077, -0.0004] | 0.10 | worse |
| hot_precision | 30 | -0.0399 | [-0.1105, +0.0293] | 0.40 | CI contains 0 |
| false_hot_per_img | 30 | +0.1000 | [-0.5333, +0.7333] | 0.40 | CI contains 0 |
| dists | 30 | +0.0068 | [+0.0009, +0.0125] | 0.63 | worse |
| lpips | 30 | -0.0019 | [-0.0129, +0.0081] | 0.50 | CI contains 0 |
| psnr | 30 | +0.1060 | [-0.3387, +0.5940] | 0.47 | CI contains 0 |
| ssim | 30 | -0.0300 | [-0.0527, -0.0066] | 0.33 | worse |
| mean_int | 30 | -3.4525 | [-4.3899, -2.4517] | 0.10 |  |

**E6@4000 − VLM night + dk (model gốc)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0457 | [+0.0151, +0.0772] | 0.80 | better |
| hot_frac | 30 | -0.0091 | [-0.0708, +0.0504] | 0.30 | CI contains 0 |
| hot_precision | 30 | +0.0505 | [-0.0115, +0.1142] | 0.57 | CI contains 0 |
| false_hot_per_img | 30 | -2.3667 | [-3.6667, -1.1000] | 0.20 | better |
| dists | 30 | +0.0082 | [+0.0007, +0.0156] | 0.60 | worse |
| lpips | 30 | +0.0132 | [+0.0026, +0.0250] | 0.70 | worse |
| psnr | 30 | -0.8455 | [-1.4167, -0.3065] | 0.30 | worse |
| ssim | 30 | -0.0147 | [-0.0310, +0.0019] | 0.37 | CI contains 0 |
| mean_int | 30 | +3.1911 | [+1.8258, +4.6065] | 0.77 |  |

### E7

**E7@4000 − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0128 | [-0.0444, +0.0249] | 0.37 | CI contains 0 |
| hot_frac | 30 | -0.0003 | [-0.0467, +0.0487] | 0.20 | CI contains 0 |
| hot_precision | 28 | -0.0261 | [-0.1035, +0.0561] | 0.36 | CI contains 0 |
| false_hot_per_img | 30 | +0.3667 | [-0.7000, +1.5000] | 0.40 | CI contains 0 |
| dists | 30 | +0.0173 | [+0.0050, +0.0295] | 0.77 | worse |
| lpips | 30 | +0.0290 | [+0.0101, +0.0472] | 0.73 | worse |
| psnr | 30 | -2.6477 | [-3.6268, -1.7549] | 0.17 | worse |
| ssim | 30 | -0.0672 | [-0.1010, -0.0344] | 0.23 | worse |
| mean_int | 30 | +10.8402 | [+7.0697, +15.6288] | 0.97 |  |

**E7@4000 − model gốc (NIGHT + dk)**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.1138 | [+0.0709, +0.1568] | 0.87 | better |
| hot_frac | 30 | +0.0328 | [-0.0384, +0.1020] | 0.43 | CI contains 0 |
| hot_precision | 28 | +0.0694 | [-0.0170, +0.1561] | 0.61 | CI contains 0 |
| false_hot_per_img | 30 | -3.4667 | [-5.1333, -1.7667] | 0.30 | better |
| dists | 30 | -0.0005 | [-0.0103, +0.0097] | 0.43 | CI contains 0 |
| lpips | 30 | +0.0022 | [-0.0186, +0.0246] | 0.53 | CI contains 0 |
| psnr | 30 | -2.2058 | [-3.2156, -1.2441] | 0.30 | worse |
| ssim | 30 | -0.0284 | [-0.0647, +0.0073] | 0.43 | CI contains 0 |
| mean_int | 30 | +12.0054 | [+7.8239, +17.3133] | 0.93 |  |


#### D5: night152 và night152-clean (report; KHÔNG chọn gì theo night152)

### night152 @ 256 px (n = 152)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| B0_s6000 | 22.262 | 0.6035 | 0.3096 | 0.2360 | 0.0217 | 0.4734 | 0.5801 | 0.6055 | 4.26 |
| ThermalGen | 25.801 | 0.7345 | 0.2401 | 0.1948 | 0.0107 | 0.5681 | 0.5852 | 0.6305 | 3.25 |
| TherA_NIGHT_darkinit | 21.378 | 0.5465 | 0.3550 | 0.2578 | 0.0480 | 0.3246 | 0.4471 | 0.5214 | 6.94 |
| TherA_VLM4b_night_darkinit | 23.572 | 0.6076 | 0.2963 | 0.2250 | 0.0171 | 0.4502 | 0.5778 | 0.5681 | 5.83 |

**night152 @ 256: B0 s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.1489 | [+0.1263, +0.1734] | 0.91 | better |
| hot_frac | 152 | +0.1330 | [+0.1006, +0.1662] | 0.64 | better |
| hot_precision | 147 | +0.0855 | [+0.0489, +0.1230] | 0.71 | better |
| false_hot_per_img | 152 | -2.6842 | [-3.3686, -2.0395] | 0.24 | better |
| dists | 152 | -0.0218 | [-0.0275, -0.0165] | 0.25 | better |
| lpips | 152 | -0.0454 | [-0.0569, -0.0353] | 0.18 | better |
| psnr | 152 | +0.8843 | [+0.3932, +1.4064] | 0.61 | better |
| ssim | 152 | +0.0569 | [+0.0428, +0.0722] | 0.75 | better |
| mean_int | 152 | -3.3003 | [-5.3366, -1.5342] | 0.44 |  |

**night152 @ 256: B0 s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0233 | [+0.0061, +0.0397] | 0.66 | better |
| hot_frac | 152 | +0.0022 | [-0.0308, +0.0359] | 0.38 | CI contains 0 |
| hot_precision | 152 | +0.0374 | [-0.0024, +0.0772] | 0.57 | CI contains 0 |
| false_hot_per_img | 152 | -1.5724 | [-2.1451, -0.9998] | 0.29 | better |
| dists | 152 | +0.0110 | [+0.0068, +0.0155] | 0.65 | worse |
| lpips | 152 | +0.0133 | [+0.0064, +0.0200] | 0.61 | worse |
| psnr | 152 | -1.3103 | [-1.6555, -0.9987] | 0.28 | worse |
| ssim | 152 | -0.0041 | [-0.0139, +0.0056] | 0.51 | CI contains 0 |
| mean_int | 152 | +3.5119 | [+2.7235, +4.3253] | 0.75 |  |

**night152 @ 256: B0 s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0947 | [-0.1224, -0.0659] | 0.29 | worse |
| hot_frac | 152 | -0.0051 | [-0.0511, +0.0367] | 0.40 | CI contains 0 |
| hot_precision | 152 | -0.0250 | [-0.0661, +0.0177] | 0.42 | CI contains 0 |
| false_hot_per_img | 152 | +1.0066 | [+0.5132, +1.4804] | 0.59 | worse |
| dists | 152 | +0.0412 | [+0.0341, +0.0485] | 0.79 | worse |
| lpips | 152 | +0.0695 | [+0.0596, +0.0797] | 0.85 | worse |
| psnr | 152 | -3.5391 | [-3.9862, -3.1185] | 0.07 | worse |
| ssim | 152 | -0.1310 | [-0.1438, -0.1186] | 0.03 | worse |
| mean_int | 152 | +2.3310 | [+1.3140, +3.3609] | 0.68 |  |

### night152-clean @ 256 px (n = 98)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| B0_s6000 | 22.386 | 0.6134 | 0.3087 | 0.2362 | 0.0220 | 0.4846 | 0.5581 | 0.6185 | 3.96 |
| ThermalGen | 25.869 | 0.7280 | 0.2470 | 0.2007 | 0.0101 | 0.5463 | 0.5454 | 0.5970 | 3.53 |
| TherA_NIGHT_darkinit | 21.439 | 0.5551 | 0.3570 | 0.2586 | 0.0480 | 0.3215 | 0.4275 | 0.5163 | 6.90 |
| TherA_VLM4b_night_darkinit | 23.823 | 0.6186 | 0.2926 | 0.2233 | 0.0170 | 0.4661 | 0.5768 | 0.5759 | 5.59 |

**night152-clean @ 256: B0 s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.1630 | [+0.1314, +0.1982] | 0.91 | better |
| hot_frac | 98 | +0.1305 | [+0.0874, +0.1763] | 0.61 | better |
| hot_precision | 94 | +0.1011 | [+0.0487, +0.1492] | 0.76 | better |
| false_hot_per_img | 98 | -2.9388 | [-3.7962, -2.1122] | 0.24 | better |
| dists | 98 | -0.0223 | [-0.0301, -0.0154] | 0.30 | better |
| lpips | 98 | -0.0483 | [-0.0639, -0.0352] | 0.20 | better |
| psnr | 98 | +0.9472 | [+0.2783, +1.6738] | 0.60 | better |
| ssim | 98 | +0.0582 | [+0.0397, +0.0784] | 0.73 | better |
| mean_int | 98 | -4.0053 | [-6.5875, -1.6156] | 0.40 |  |

**night152-clean @ 256: B0 s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0185 | [-0.0047, +0.0408] | 0.66 | CI contains 0 |
| hot_frac | 98 | -0.0187 | [-0.0620, +0.0243] | 0.34 | CI contains 0 |
| hot_precision | 98 | +0.0426 | [-0.0033, +0.0885] | 0.58 | CI contains 0 |
| false_hot_per_img | 98 | -1.6327 | [-2.3367, -0.9184] | 0.30 | better |
| dists | 98 | +0.0129 | [+0.0071, +0.0185] | 0.66 | worse |
| lpips | 98 | +0.0161 | [+0.0072, +0.0251] | 0.65 | worse |
| psnr | 98 | -1.4367 | [-1.8633, -1.0237] | 0.24 | worse |
| ssim | 98 | -0.0053 | [-0.0174, +0.0076] | 0.50 | CI contains 0 |
| mean_int | 98 | +3.4978 | [+2.5302, +4.4732] | 0.74 |  |

**night152-clean @ 256: B0 s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0618 | [-0.0943, -0.0279] | 0.37 | worse |
| hot_frac | 98 | +0.0127 | [-0.0424, +0.0665] | 0.41 | CI contains 0 |
| hot_precision | 98 | +0.0215 | [-0.0267, +0.0704] | 0.46 | CI contains 0 |
| false_hot_per_img | 98 | +0.4286 | [-0.1329, +1.0306] | 0.50 | CI contains 0 |
| dists | 98 | +0.0355 | [+0.0266, +0.0444] | 0.77 | worse |
| lpips | 98 | +0.0617 | [+0.0491, +0.0741] | 0.83 | worse |
| psnr | 98 | -3.4825 | [-4.0509, -2.9152] | 0.09 | worse |
| ssim | 98 | -0.1147 | [-0.1295, -0.0999] | 0.04 | worse |
| mean_int | 98 | +3.0407 | [+1.9026, +4.2023] | 0.67 |  |

### night152 @ 480 px (n = 152) — D8: không báo metric vật nóng ở 480 px

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |
|---|---|---|---|---|---|---|
| B0_s6000 | 22.162 | 0.6210 | 0.3542 | 0.2398 | 0.0224 | 0.4668 |
| ThermalGen | 25.720 | 0.7491 | 0.3402 | 0.2147 | 0.0190 | 0.5640 |
| TherA_NIGHT_darkinit | 21.243 | 0.5634 | 0.4191 | 0.2607 | 0.0475 | 0.3174 |
| TherA_VLM4b_night_darkinit | 23.426 | 0.6233 | 0.3487 | 0.2298 | 0.0174 | 0.4412 |

**night152 @ 480: B0 s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.1494 | [+0.1272, +0.1735] | 0.91 | better |
| dists | 152 | -0.0209 | [-0.0266, -0.0156] | 0.27 | better |
| lpips | 152 | -0.0649 | [-0.0768, -0.0536] | 0.12 | better |
| psnr | 152 | +0.9193 | [+0.4359, +1.4333] | 0.64 | better |
| ssim | 152 | +0.0576 | [+0.0438, +0.0724] | 0.76 | better |
| mean_int | 152 | -3.3027 | [-5.3393, -1.5367] | 0.44 |  |

**night152 @ 480: B0 s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0256 | [+0.0084, +0.0419] | 0.67 | better |
| dists | 152 | +0.0100 | [+0.0056, +0.0145] | 0.61 | worse |
| lpips | 152 | +0.0055 | [-0.0023, +0.0133] | 0.53 | CI contains 0 |
| psnr | 152 | -1.2639 | [-1.6050, -0.9585] | 0.29 | worse |
| ssim | 152 | -0.0024 | [-0.0116, +0.0068] | 0.51 | CI contains 0 |
| mean_int | 152 | +3.5103 | [+2.7216, +4.3236] | 0.75 |  |

**night152 @ 480: B0 s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0971 | [-0.1245, -0.0687] | 0.28 | worse |
| dists | 152 | +0.0251 | [+0.0182, +0.0320] | 0.70 | worse |
| lpips | 152 | +0.0139 | [+0.0029, +0.0253] | 0.55 | worse |
| psnr | 152 | -3.5581 | [-4.0033, -3.1402] | 0.07 | worse |
| ssim | 152 | -0.1281 | [-0.1398, -0.1170] | 0.03 | worse |
| mean_int | 152 | +2.3209 | [+1.3041, +3.3505] | 0.68 |  |

### night152-clean @ 480 px (n = 98) — D8: không báo metric vật nóng ở 480 px

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson |
|---|---|---|---|---|---|---|
| B0_s6000 | 22.291 | 0.6322 | 0.3508 | 0.2396 | 0.0226 | 0.4781 |
| ThermalGen | 25.794 | 0.7471 | 0.3422 | 0.2195 | 0.0182 | 0.5425 |
| TherA_NIGHT_darkinit | 21.307 | 0.5735 | 0.4186 | 0.2617 | 0.0468 | 0.3147 |
| TherA_VLM4b_night_darkinit | 23.680 | 0.6356 | 0.3433 | 0.2279 | 0.0172 | 0.4575 |

**night152-clean @ 480: B0 s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.1634 | [+0.1323, +0.1980] | 0.91 | better |
| dists | 98 | -0.0220 | [-0.0297, -0.0150] | 0.29 | better |
| lpips | 98 | -0.0678 | [-0.0841, -0.0535] | 0.12 | better |
| psnr | 98 | +0.9832 | [+0.3206, +1.7037] | 0.61 | better |
| ssim | 98 | +0.0587 | [+0.0411, +0.0778] | 0.74 | better |
| mean_int | 98 | -4.0079 | [-6.5901, -1.6191] | 0.40 |  |

**night152-clean @ 480: B0 s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0207 | [-0.0023, +0.0428] | 0.66 | CI contains 0 |
| dists | 98 | +0.0118 | [+0.0057, +0.0174] | 0.63 | worse |
| lpips | 98 | +0.0075 | [-0.0023, +0.0170] | 0.54 | CI contains 0 |
| psnr | 98 | -1.3889 | [-1.8099, -0.9815] | 0.24 | worse |
| ssim | 98 | -0.0034 | [-0.0145, +0.0078] | 0.49 | CI contains 0 |
| mean_int | 98 | +3.4962 | [+2.5284, +4.4715] | 0.74 |  |

**night152-clean @ 480: B0 s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0643 | [-0.0967, -0.0307] | 0.35 | worse |
| dists | 98 | +0.0201 | [+0.0111, +0.0287] | 0.65 | worse |
| lpips | 98 | +0.0086 | [-0.0051, +0.0228] | 0.50 | CI contains 0 |
| psnr | 98 | -3.5031 | [-4.0758, -2.9415] | 0.09 | worse |
| ssim | 98 | -0.1149 | [-0.1286, -0.1007] | 0.04 | worse |
| mean_int | 98 | +3.0304 | [+1.8918, +4.1923] | 0.67 |  |


### Val loss theo dải t ở bước 4000: B0 / E3a / E3b / E6 (nhiễu cố định, val30)

Giá trị tuyệt đối theo dải (band b = t ∈ [100b, 100b+99]) và tỉ số so với B0 cùng bước (< 1 = loss thấp hơn B0). E6: cùng nhiễu/target nhưng điều kiện là cache VLM từng ảnh. Hình: `figures/compare_bands_B0_E3a_E3b_E6.png`.

| run | step | val_loss | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| B0 | 4000 | 0.157556 | 0.634210 | 0.237891 | 0.055002 | 0.002394 |
| E3a | 4000 | 0.158145 | 0.636006 | 0.238829 | 0.055327 | 0.002403 |
| E3b | 4000 | 0.157226 | 0.633501 | 0.237253 | 0.054793 | 0.002369 |
| E6 | 4000 | 0.157534 | 0.634708 | 0.237742 | 0.054900 | 0.002356 |

| run | b0 | b1 | b2 | b3 | b4 | b5 | b6 | b7 | b8 | b9 |
|---|---|---|---|---|---|---|---|---|---|---|
| B0 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| E3a | 1.0028 | 1.0038 | 1.0039 | 1.0045 | 1.0048 | 1.0059 | 1.0072 | 1.0077 | 1.0061 | 1.0038 |
| E3b | 0.9989 | 0.9977 | 0.9973 | 0.9974 | 0.9969 | 0.9962 | 0.9960 | 0.9950 | 0.9938 | 0.9896 |
| E6 | 1.0008 | 1.0001 | 0.9994 | 0.9991 | 0.9979 | 0.9981 | 0.9991 | 0.9953 | 0.9926 | 0.9841 |

### D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_b0/per_object_v2.csv`.

#### night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | B0_s6000 − ThermalGen | recall | 295 | 0.600 | 0.505 | +0.095 | [+0.022, +0.167] | 68/40 | better |
| person | B0_s6000 − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | B0_s6000 − TherA_VLM4b_night_darkinit | recall | 295 | 0.600 | 0.580 | +0.020 | [-0.035, +0.080] | 38/32 | CI contains 0 |
| person | B0_s6000 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.375 | 0.250 | +0.125 | [-0.250, +0.625] | 2/1 | CI contains 0 (n = 8: không ổn định) |
| car | B0_s6000 − ThermalGen | recall | 41 | 0.366 | 0.634 | -0.268 | [-0.452, -0.073] | 8/19 | worse |
| car | B0_s6000 − ThermalGen | FP rate | 51 | 0.235 | 0.216 | +0.020 | [-0.119, +0.156] | 7/6 | CI contains 0 |
| car | B0_s6000 − TherA_VLM4b_night_darkinit | recall | 41 | 0.366 | 0.659 | -0.293 | [-0.450, -0.140] | 2/14 | worse |
| car | B0_s6000 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.235 | 0.176 | +0.059 | [-0.065, +0.184] | 6/3 | CI contains 0 |

#### night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | B0_s6000 − ThermalGen | recall | 181 | 0.619 | 0.492 | +0.127 | [+0.030, +0.222] | 49/26 | better |
| person | B0_s6000 − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | B0_s6000 − TherA_VLM4b_night_darkinit | recall | 181 | 0.619 | 0.597 | +0.022 | [-0.054, +0.094] | 24/20 | CI contains 0 |
| person | B0_s6000 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [-0.385, +0.667] | 1/1 | CI contains 0 (n = 6: không ổn định) |
| car | B0_s6000 − ThermalGen | recall | 34 | 0.382 | 0.618 | -0.235 | [-0.450, +0.000] | 8/16 | CI contains 0 |
| car | B0_s6000 − ThermalGen | FP rate | 32 | 0.312 | 0.281 | +0.031 | [-0.172, +0.207] | 5/4 | CI contains 0 |
| car | B0_s6000 − TherA_VLM4b_night_darkinit | recall | 34 | 0.382 | 0.706 | -0.324 | [-0.500, -0.156] | 2/13 | worse |
| car | B0_s6000 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.312 | 0.219 | +0.094 | [-0.095, +0.276] | 5/2 | CI contains 0 |


### E6: trích cache VLM train_night

- ảnh: 517, xong: True, mới: 509, dùng lại (sha256 khớp): 8, ghi đè (sha256 lệch): 0; L = [627]; peak reserved 6096 MiB; cos đuôi text vs NIGHT 0.2915568938568897

### C2 (objects_v2_b0)

#### Per-object v2 (TP/FP/FN/TN of the hot state) night152 (256 px, objects >= 15 px, hot = z > 0.25)

GT hot = object hotter than its 15x15 ring in GT (z_GT > 0.25); pred hot likewise in the prediction. Positive = GT hot.
acc = (TP+TN)/n; precision = TP/(TP+FP); recall = TP/(TP+FN) (= old hit rate restricted to GT-hot objects); F1.
95% CI = cluster bootstrap over images (1000x). bike has very few GT-hot objects -> precision/recall/F1 unstable.

##### night152 (n img = 152)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 92 | 41 | 26 | 11 | 15 | 40 | 0.717 | 0.703 | 0.634 | 0.667 [0.535, 0.782] |
| car | TherA_NIGHT | 92 | 41 | 16 | 7 | 25 | 44 | 0.652 | 0.696 | 0.390 | 0.500 [0.321, 0.659] |
| car | TherA_NIGHT_darkinit | 92 | 41 | 23 | 15 | 18 | 36 | 0.641 | 0.605 | 0.561 | 0.582 [0.451, 0.690] |
| car | TherA_VLM4b_night_darkinit | 92 | 41 | 27 | 9 | 14 | 42 | 0.750 | 0.750 | 0.659 | 0.701 [0.585, 0.800] |
| car | B0_s6000 | 92 | 41 | 15 | 12 | 26 | 39 | 0.587 | 0.556 | 0.366 | 0.441 [0.328, 0.551] |
| person | ThermalGen | 303 | 295 | 149 | 2 | 146 | 6 | 0.512 | 0.987 | 0.505 | 0.668 [0.617, 0.716] |
| person | TherA_NIGHT | 303 | 295 | 84 | 2 | 211 | 6 | 0.297 | 0.977 | 0.285 | 0.441 [0.367, 0.507] |
| person | TherA_NIGHT_darkinit | 303 | 295 | 114 | 2 | 181 | 6 | 0.396 | 0.983 | 0.386 | 0.555 [0.487, 0.616] |
| person | TherA_VLM4b_night_darkinit | 303 | 295 | 171 | 2 | 124 | 6 | 0.584 | 0.988 | 0.580 | 0.731 [0.683, 0.776] |
| person | B0_s6000 | 303 | 295 | 177 | 3 | 118 | 5 | 0.601 | 0.983 | 0.600 | 0.745 [0.693, 0.797] |
| bike | ThermalGen | 67 | 5 | 2 | 9 | 3 | 53 | 0.821 | 0.182 | 0.400 | 0.250 [0.000, 0.534] |
| bike | TherA_NIGHT | 67 | 5 | 3 | 4 | 2 | 58 | 0.910 | 0.429 | 0.600 | 0.500 [0.000, 0.834] |
| bike | TherA_NIGHT_darkinit | 67 | 5 | 3 | 9 | 2 | 53 | 0.836 | 0.250 | 0.600 | 0.353 [0.000, 0.667] |
| bike | TherA_VLM4b_night_darkinit | 67 | 5 | 3 | 12 | 2 | 50 | 0.791 | 0.200 | 0.600 | 0.300 [0.000, 0.522] |
| bike | B0_s6000 | 67 | 5 | 3 | 16 | 2 | 46 | 0.731 | 0.158 | 0.600 | 0.250 [0.000, 0.534] |

##### night152-clean (n img = 98)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 66 | 34 | 21 | 9 | 13 | 23 | 0.667 | 0.700 | 0.618 | 0.656 [0.500, 0.791] |
| car | TherA_NIGHT | 66 | 34 | 15 | 3 | 19 | 29 | 0.667 | 0.833 | 0.441 | 0.577 [0.383, 0.733] |
| car | TherA_NIGHT_darkinit | 66 | 34 | 20 | 9 | 14 | 23 | 0.652 | 0.690 | 0.588 | 0.635 [0.492, 0.764] |
| car | TherA_VLM4b_night_darkinit | 66 | 34 | 24 | 7 | 10 | 25 | 0.742 | 0.774 | 0.706 | 0.738 [0.621, 0.842] |
| car | B0_s6000 | 66 | 34 | 13 | 10 | 21 | 22 | 0.530 | 0.565 | 0.382 | 0.456 [0.320, 0.577] |
| person | ThermalGen | 187 | 181 | 89 | 0 | 92 | 6 | 0.508 | 1.000 | 0.492 | 0.659 [0.589, 0.720] |
| person | TherA_NIGHT | 187 | 181 | 48 | 1 | 133 | 5 | 0.283 | 0.980 | 0.265 | 0.417 [0.328, 0.498] |
| person | TherA_NIGHT_darkinit | 187 | 181 | 64 | 1 | 117 | 5 | 0.369 | 0.985 | 0.354 | 0.520 [0.437, 0.601] |
| person | TherA_VLM4b_night_darkinit | 187 | 181 | 108 | 1 | 73 | 5 | 0.604 | 0.991 | 0.597 | 0.745 [0.694, 0.791] |
| person | B0_s6000 | 187 | 181 | 112 | 1 | 69 | 5 | 0.626 | 0.991 | 0.619 | 0.762 [0.699, 0.816] |
| bike | ThermalGen | 39 | 3 | 1 | 5 | 2 | 31 | 0.821 | 0.167 | 0.333 | 0.222 [0.000, 0.571] |
| bike | TherA_NIGHT | 39 | 3 | 2 | 2 | 1 | 34 | 0.923 | 0.500 | 0.667 | 0.571 [0.000, 1.000] |
| bike | TherA_NIGHT_darkinit | 39 | 3 | 2 | 5 | 1 | 31 | 0.846 | 0.286 | 0.667 | 0.400 [0.000, 0.750] |
| bike | TherA_VLM4b_night_darkinit | 39 | 3 | 2 | 7 | 1 | 29 | 0.795 | 0.222 | 0.667 | 0.333 [0.000, 0.667] |
| bike | B0_s6000 | 39 | 3 | 1 | 8 | 2 | 28 | 0.744 | 0.111 | 0.333 | 0.167 [0.000, 0.462] |


### VRAM (log 5 s của hàng đợi; trong pha train Get-Counter mỗi 60 s)

```
{
 "samples": 4975,
 "total_peak_MiB": 7205,
 "py_shared_peak_MiB": 142,
 "n_shared_gt128": 7
}
```

### Cảnh báo / sự cố (warnings.txt)

```
2026-11-12T04:03:35 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:05:37 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:07:38 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:09:40 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:11:41 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:13:43 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:15:44 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T04:17:46 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:17:18 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:19:20 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:21:21 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:23:23 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:25:25 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:27:26 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:29:28 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)
2026-11-12T05:31:30 shared GPU memory 142 MiB > 128 MiB for > 2 min (phase select)

```

### p6_phases.txt (60 dòng cuối)

```
2026-11-13 06:47:35 E3a best = step 4000 lora (val30 pearson 0.4362, hot_frac 0.4975)
2026-11-13 06:47:35 === stage E3b (lr 2e-4, 4000 steps)
2026-11-13 06:47:35 WARN browser running before train E3b (msedgex7) - continuing (warn-only rule)
2026-11-13 06:47:35 start train E3b 0->1000 / 4000 (--lr 2e-4)
2026-11-13 07:12:10 end   train E3b ->1000: 1.201 s/step, torch reserved 3,148 MiB, gpu used max 4,335 MiB, loss first/last50 0.1561/0.1476
2026-11-13 07:12:10 WARN browser running before gen E3b mon (msedgex7) - continuing (warn-only rule)
2026-11-13 07:12:10 start gen E3b mon step_1000.pt -> W:\RGB2Thermal\P4\P6\runs\E3b\gen\monitor_1000
2026-11-13 07:13:56 end   gen E3b mon: 12 img, 107 s
2026-11-13 07:13:56 start eval E3b mon -> W:\RGB2Thermal\P4\P6\runs\E3b\eval\monitor_1000
2026-11-13 07:14:05 end   eval E3b mon
2026-11-13 07:14:05 WARN browser running before train E3b (msedgex7) - continuing (warn-only rule)
2026-11-13 07:14:05 start train E3b 1000->2000 / 4000 (--lr 2e-4)
2026-11-13 07:37:47 end   train E3b ->2000: 1.204 s/step, torch reserved 3,148 MiB, gpu used max 4,335 MiB, loss first/last50 0.1561/0.1503
2026-11-13 07:37:47 WARN browser running before gen E3b mon (msedgex7) - continuing (warn-only rule)
2026-11-13 07:37:47 start gen E3b mon step_2000.pt -> W:\RGB2Thermal\P4\P6\runs\E3b\gen\monitor_2000
2026-11-13 07:39:32 end   gen E3b mon: 12 img, 105 s
2026-11-13 07:39:32 start eval E3b mon -> W:\RGB2Thermal\P4\P6\runs\E3b\eval\monitor_2000
2026-11-13 07:39:40 end   eval E3b mon
2026-11-13 07:39:40 WARN browser running before train E3b (msedgex7) - continuing (warn-only rule)
2026-11-13 07:39:40 start train E3b 2000->3000 / 4000 (--lr 2e-4)
2026-11-13 08:03:22 end   train E3b ->3000: 1.205 s/step, torch reserved 3,148 MiB, gpu used max 4,335 MiB, loss first/last50 0.1561/0.1476
2026-11-13 08:03:22 WARN browser running before gen E3b mon (msedgex7) - continuing (warn-only rule)
2026-11-13 08:03:22 start gen E3b mon step_3000.pt -> W:\RGB2Thermal\P4\P6\runs\E3b\gen\monitor_3000
2026-11-13 08:05:07 end   gen E3b mon: 12 img, 105 s
2026-11-13 08:05:07 start eval E3b mon -> W:\RGB2Thermal\P4\P6\runs\E3b\eval\monitor_3000
2026-11-13 08:05:15 end   eval E3b mon
2026-11-13 08:05:15 WARN browser running before train E3b (msedgex7) - continuing (warn-only rule)
2026-11-13 08:05:15 start train E3b 3000->4000 / 4000 (--lr 2e-4)
2026-11-13 08:29:02 end   train E3b ->4000: 1.206 s/step, torch reserved 3,150 MiB, gpu used max 4,337 MiB, loss first/last50 0.1561/0.1513
2026-11-13 08:29:02 WARN browser running before gen E3b mon (msedgex7) - continuing (warn-only rule)
2026-11-13 08:29:03 start gen E3b mon step_4000.pt -> W:\RGB2Thermal\P4\P6\runs\E3b\gen\monitor_4000
2026-11-13 08:30:49 end   gen E3b mon: 12 img, 106 s
2026-11-13 08:30:49 start eval E3b mon -> W:\RGB2Thermal\P4\P6\runs\E3b\eval\monitor_4000
2026-11-13 08:30:57 end   eval E3b mon
2026-11-13 08:30:57 WARN browser running before gen E3b sel (msedgex7) - continuing (warn-only rule)
2026-11-13 08:30:57 start gen E3b sel step_4000.pt -> W:\RGB2Thermal\P4\P6\runs\E3b\gen\select_4000
2026-11-13 08:46:28 end   gen E3b sel: 30 img, 931 s
2026-11-13 08:46:28 start eval E3b sel -> W:\RGB2Thermal\P4\P6\runs\E3b\eval\select_4000
2026-11-13 08:46:50 end   eval E3b sel
2026-11-13 08:46:50 E3b best = step 4000 lora (val30 pearson 0.4829, hot_frac 0.5497)
2026-11-13 08:46:50 === stage E2 (DoRA, 4000 steps)
2026-11-13 08:46:50 WARN browser running before train E2 (msedgex7) - continuing (warn-only rule)
2026-11-13 08:46:50 start train E2 0->1000 / 4000 (--use-dora)
2026-11-13 09:25:45 end   train E2 ->1000: 1.884 s/step, torch reserved 3,160 MiB, gpu used max 4,347 MiB, loss first/last50 0.1572/0.1479
2026-11-13 09:25:45 WARN browser running before gen E2 mon (msedgex7) - continuing (warn-only rule)
2026-11-13 09:25:45 start gen E2 mon step_1000.pt -> W:\RGB2Thermal\P4\P6\runs\E2\gen\monitor_1000
2026-11-13 09:28:44 end   gen E2 mon: 12 img, 180 s
2026-11-13 09:28:44 start eval E2 mon -> W:\RGB2Thermal\P4\P6\runs\E2\eval\monitor_1000
2026-11-13 09:28:53 end   eval E2 mon
2026-11-13 09:28:53 WARN browser running before train E2 (msedgex7) - continuing (warn-only rule)
2026-11-13 09:28:53 start train E2 1000->1500 / 4000 (--use-dora)
2026-11-13 09:47:36 end   train E2 ->1500: 1.883 s/step, torch reserved 3,160 MiB, gpu used max 4,347 MiB, loss first/last50 0.1572/0.1512
2026-11-13 09:47:36 deadline: E2 stopped at checkpoint 1500
2026-11-13 09:47:36 WARN browser running before gen E2 mon (msedgex7) - continuing (warn-only rule)
2026-11-13 09:47:36 start gen E2 mon step_1500.pt -> W:\RGB2Thermal\P4\P6\runs\E2\gen\monitor_1500
2026-11-13 09:50:34 end   gen E2 mon: 12 img, 179 s
2026-11-13 09:50:34 start eval E2 mon -> W:\RGB2Thermal\P4\P6\runs\E2\eval\monitor_1500
2026-11-13 09:50:42 end   eval E2 mon
2026-11-13 09:50:43 stage E2 not finished (deadline)
2026-11-13 09:50:43 start pack
```

### Hình

- `figures/B0_dW.png` (+ .pdf)
- `figures/B0_gradnorm_lr.png` (+ .pdf)
- `figures/B0_monitor.png` (+ .pdf)
- `figures/B0_train_bands.png` (+ .pdf)
- `figures/B0_train_loss.png` (+ .pdf)
- `figures/B0_val_loss.png` (+ .pdf)
- `figures/compare_bands_B0_E1_E7.png` (+ .pdf)
- `figures/compare_bands_B0_E3a_E3b_E6.png` (+ .pdf)
- `figures/compare_runs.png` (+ .pdf)
- `figures/E1_dW.png` (+ .pdf)
- `figures/E1_gradnorm_lr.png` (+ .pdf)
- `figures/E1_monitor.png` (+ .pdf)
- `figures/E1_train_bands.png` (+ .pdf)
- `figures/E1_train_loss.png` (+ .pdf)
- `figures/E1_val_loss.png` (+ .pdf)
- `figures/E2_dW.png` (+ .pdf)
- `figures/E2_gradnorm_lr.png` (+ .pdf)
- `figures/E2_monitor.png` (+ .pdf)
- `figures/E2_train_bands.png` (+ .pdf)
- `figures/E2_train_loss.png` (+ .pdf)
- `figures/E2_val_loss.png` (+ .pdf)
- `figures/E3a_dW.png` (+ .pdf)
- `figures/E3a_gradnorm_lr.png` (+ .pdf)
- `figures/E3a_monitor.png` (+ .pdf)
- `figures/E3a_train_bands.png` (+ .pdf)
- `figures/E3a_train_loss.png` (+ .pdf)
- `figures/E3a_val_loss.png` (+ .pdf)
- `figures/E3b_dW.png` (+ .pdf)
- `figures/E3b_gradnorm_lr.png` (+ .pdf)
- `figures/E3b_monitor.png` (+ .pdf)
- `figures/E3b_train_bands.png` (+ .pdf)
- `figures/E3b_train_loss.png` (+ .pdf)
- `figures/E3b_val_loss.png` (+ .pdf)
- `figures/E6_dW.png` (+ .pdf)
- `figures/E6_gradnorm_lr.png` (+ .pdf)
- `figures/E6_monitor.png` (+ .pdf)
- `figures/E6_train_bands.png` (+ .pdf)
- `figures/E6_train_loss.png` (+ .pdf)
- `figures/E6_val_loss.png` (+ .pdf)
- `figures/E7_dW.png` (+ .pdf)
- `figures/E7_gradnorm_lr.png` (+ .pdf)
- `figures/E7_monitor.png` (+ .pdf)
- `figures/E7_train_bands.png` (+ .pdf)
- `figures/E7_train_loss.png` (+ .pdf)
- `figures/E7_val_loss.png` (+ .pdf)