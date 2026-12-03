# P6 — SESSION P1 REPORT (2026-11-12 00:24 → 08:30)

Nhãn: [M] = đo được, [H] = suy luận. Phần "AUTO" ở cuối được `pack_p6.py` sinh tự động lúc dừng.

## 0. Sự cố đầu phiên. Cả hai đều ảnh hưởng tới kế hoạch
1. **Hàng đợi cuối tuần P5 chưa bao giờ chạy** [M].
   - `weekend_phases.txt` chỉ có dòng "waiting until 10/30 19:00", `s8_phases.txt` cũng chỉ có dòng "waiting".
   - Máy khởi động lại ngày 11/11 03:31 (KB5132061).
   - Không có `WEEKEND_RESULTS.md`, `S8_RESULTS.md`, `weekend_status.json`, `best.json`, `P2d_REPORT.md`. `P5\lora` trống.
   - Hệ quả:
     - **RUNS.csv** ghi S1/S2/S3/S8 là NOT RUN. Chỉ có số smoke 50 bước.
     - **B0 không thể là "overall_best theo val30"**. Đã chọn B0 = cấu hình S1 (mặc định v1, 8000 bước) theo luật dự phòng "ít núm vặn nhất", không dùng metric nào. Xem `B0_DEFINITION.md`. **Cần bạn xác nhận hoặc đổi B0 ở phiên 2.**
     - **Hồi quy (a)** không có "log S1 200 bước" để so. Đã so với log smoke S1 50 bước, và với v1 chạy lại 200 bước (xem §2).
2. **PyTorch của venv TherA không import được** [M].
   - Smart App Control (Enforce) chặn `torch\lib\cufft64_11.dll`.
   - Nguyên nhân: file này **lật đúng 1 bit** (byte 52 176 633). SHA-256 không khớp RECORD của wheel. Đã kiểm tra 24 878 file trong `site-packages` theo RECORD, **chỉ file này hỏng**.
   - Đã khôi phục bằng bản đúng hash RECORD (`F4FEA922…`, lấy từ `vlm_venv`, cùng torch 2.11.0+cu128). Bản hỏng giữ ở `TherA\.venv\cufft64_11.dll.bitflip_bak_20261112`. **Không đụng vào cấu hình bảo mật.**
   - **Khuyến nghị:** lỗi lật bit trên file đã nằm yên trên đĩa gợi ý lỗi RAM hoặc ổ W:. Nên chạy `chkdsk W: /scan` và Windows Memory Diagnostic. Trọng số TherA không có hash tham chiếu; kiểm tra gián tiếp: val ε-MSE bước 0 = 0.156485 và loss bước 1 = 0.102805, trùng tuyệt đối với P5 (10/29).
3. Đã cài thêm `tensorboard 2.21.0` và `matplotlib 3.11.2` vào venv TherA. `pip --dry-run` xác nhận chỉ thêm gói mới, không nâng cấp gói nào.

## 1. Code mới (không sửa v1 / core)
| file | nội dung |
|---|---|
| `train_thera_lora_v2.py` | Trainer v2. Mặc định = v1 (cùng lời gọi `core.add_lora`, luồng mẫu, thứ tự rút RNG, optimizer, lr lambda, scaler, clip). Cờ mới: `--min-snr-gamma`, `--input-perturbation`, `--ema-decay` (0.999), `--cond-cache-dir`, `--zt-snr`, `--prediction-type`, `--lora-conv`, `--use-dora`, `--lora-rank/--lora-alpha`, `--init-seed`, `--ckpt-subdir`. Log: `train_log.csv` (loss thô / có trọng số / EMA / ε-tương đương, lr, grad-norm trước clip, clipped, clip_frac, found_inf, scale, s/bước, GPU tổng qua `mem_get_info`, torch peak, shared từ log 5 s, t của 4 micro-step), `train_bands.csv` (10 dải t, cửa sổ 50 bước), `lora_norms.csv` (‖ΔW‖_F theo khối, mỗi 100 bước), `val_loss.csv`, `val.csv` (val cũ của v1, mỗi 500), TensorBoard `tb/`, `config.json` (mọi hyperparameter, SHA-256 code, version thư viện, SHA-256 danh sách split, SHA-256 file nhiễu val). |
| `P6\val_noise_fixed.pt` | **File nhiễu val dùng chung cho mọi run:** 30 ảnh × 20 (t, ε), 2 t mỗi dải trong 10 dải, seed 20261112. Latent TIR = mode(). |
| `thera_infer_lora.py` | Chỉ thêm cờ, đường cũ không đổi: `--unet-fp16` (monitor), `--e7` (DDIM `rescale_betas_zero_snr`, `trailing`, v_prediction, khởi tạo chuẩn, guidance rescale φ = 0.7 áp lên đầu ra CFG với std tham chiếu = nhánh full-cond, không clamp), `--names`, `--deadline` (không bắt đầu ảnh không kịp xong), đọc `use_dora` từ json. |
| `p6_post.py` | Tạo val12, ghi `monitor.csv`/`select.csv`, lưới 6 ảnh (RGB / GT / dự đoán), luật chọn ckpt → `best.json`. |
| `run_p6.ps1` | Hàng đợi (§7). |
| `p6_smoke_summary.py`, `p6_registry.py`, `pack_p6.py`, `plot_runs.py`, `p6_cpu.py`, `p6_det_run.py` | Smoke gate, RUNS.csv, đóng gói, hình paper, việc CPU §8, wrapper tất định cho hồi quy. |

**val12** = các ảnh val30 ở chỉ số `round(linspace(0, 29, 12))`: 00003N, 00708N, 00759N, 00839N, 00913N, 00966N, 01042N, 01093N, 01172N, 01248N, 01299N, 01375N. Lưới 6 ảnh = mỗi ảnh thứ hai của val12.

Tham chiếu (model gốc + khởi tạo tối, DDIM100 fp32, output P5 có sẵn) trên val12: pearson 0.381, hot_frac 0.556, DISTS 0.246, mean_int 21.0. Monitor dùng DDIM50 fp16 nên không trùng tuyệt đối với số này.

## 2. Kết quả kiểm tra (6a–6c)
### 6a. Hồi quy v2 với v1: **ĐẠT (kèm ghi chú)**, chi tiết ở `regress\REGRESSION.md`
- Tiêu chí ≤ 1e-6 **không khả thi**: v1 chạy hai lần (kể cả với cudnn.deterministic, use_deterministic_algorithms, SDPA math) đã lệch 5.9e-5 sau 30 bước.
- Bước 1 trùng tuyệt đối. lr trùng từng bước.
- v2↔v1: 2.9e-5 (chế độ tất định, 30 bước) và 2.8e-4 (chế độ thường, 200 bước). v1↔smoke P5: 2.7e-4 (50 bước).
- Tức là v2 nằm trong nền nhiễu của v1.

### Hiệu năng: hai nguồn làm chậm train (phát hiện trong smoke) [M]
| điều kiện | s/bước (cấu hình như B0) |
|---|---|
| không log GPU, không job CPU (hồi quy) | 1.22 |
| log GPU 5 s có `Get-Counter` (E3a smoke) | 1.33 (+8%) |
| log GPU nhẹ khi train (`Get-Counter` 60 s; E3b smoke, cùng chi phí tính) | **1.24** |
| log 5 s + job eval CPU 4 luồng song song (smoke B0/E1) | 1.65–1.69 (+35%) |

- Job eval CPU cũng làm chậm sinh ảnh: 12 ảnh mất 147 s khi job CPU chạy, 111 s khi không.
- Đã xử lý:
  1. Khởi động lại hàng đợi lúc 01:15 với log nhẹ trong pha train. Trong mọi pha sinh ảnh/eval vẫn log 5 s như yêu cầu. Smoke resume, không mất gì.
  2. Job eval CPU night152 (§8, phần 1) chạy **1 luồng, ưu tiên IDLE**, bắt đầu 5.5 phút sau khi B0 khởi động. Ảnh hưởng tới B0 được đo ở đoạn đầu (xem phần AUTO).
- Số s/bước trong smoke của B0, E1, E2 **bị nhiễm** bởi job CPU. Tốc độ thật của cấu hình B0 xem ở E3b hoặc run B0. E2 (DoRA) ~2.0 s/bước khi bị nhiễm, nên ước tính sạch ~1.5 [H].

### 6b. Smoke 50 bước + 1 lần eval val12: **cả 9 cấu hình ĐẠT, không SKIP** (bảng đầy đủ ở phần AUTO và `smoke\smoke_table.md`)
- **VRAM tổng (nvidia-smi, gồm cả desktop và trình duyệt):**
  - Train 4.5–4.7 GB với mọi cấu hình. E7 cao nhất: 4678 MiB.
  - Sinh ảnh val12 (fp16): 6.92–6.98 GB.
  - Trích VLM 4-bit (E6): **7459 MiB**, là đỉnh cao nhất, vẫn dưới cổng 7885 MiB (7.7 GiB).
  - Shared ≤ 82 MiB ở mọi pha. Không có cảnh báo shared > 128 MiB.
  - B0/E1/E2 chạy dưới phiên hàng đợi đầu nên được tính lại từ `logs\gpu_p6_20261112_005002.csv`: train 4.53 GB (mẫu 7459 MiB ở giây đầu của cửa sổ B0 là đuôi của lần trích VLM), sinh ảnh 6.92–6.95 GB.
- **s/bước sạch:**
  - B0-tương đương 1.24 (E3a/E3b), E4 (r32) 1.24, E5 1.24, E6 1.23, E7 (zt-snr + v + LoRA conv) 1.50.
  - E1 và E2 bị nhiễm job CPU (xem trên).
- **Sinh ảnh val12:** fp16, DDIM50, khoảng 8.1 s/ảnh (E7 9.7). Mỗi lần monitor tốn khoảng 2.5–3 phút gồm nạp model và eval.
- **Đường đi đặc thù đều chạy:**
  - DoRA: loss bước 1–30 trùng B0, đúng vì DoRA khởi tạo bằng model gốc.
  - E6: 8 cache train_night trích bằng vlm_venv 4-bit, đúng prompt night của 2c, L = 627. Val dùng cache VLM của val30, val loss bước 0 là 0.16739 so với 0.16792 khi dùng palette.
  - E7: val v-MSE bước 0 = 1.503 (ε tương đương 0.341), xuống 1.111 ở bước 50. Model gốc là ε-pred nên lúc đầu đầu ra v sai nhiều, đúng như dự đoán. Chuyển sang v-pred là một thay đổi objective lớn [H].
- **val12 sau 50 bước:**
  - Gần như trùng model gốc (pearson ~0.384, hot_frac ~0.555) với B0, E1, E2, E5.
  - E3b (lr 2e-4) đã lệch: pearson 0.326, hot_frac 0.346.
  - E6 cao hơn (pearson 0.508): ở đây chủ yếu là hiệu ứng của cache VLM lúc inference, không phải của train 8 ảnh [H].
  - n = 12 sau 50 bước, **không dùng để chọn gì**.
- Output smoke (ckpt, ảnh) **chưa xóa** ở thời điểm viết. Sẽ xóa khi đóng gói, chỉ giữ csv/json; xem phần AUTO.

### 6c. E7 inference: **ĐẠT**
- 3 ảnh val30, fp32, DDIM100, CFG 3.5/1.5, khởi tạo chuẩn, guidance rescale 0.7.
- Không ảnh nào đen hay trắng toàn bộ: mean 25.8 / 27.9 / 27.0, std 24.6 / 13.6 / 13.6, dải [0..1, 218..235].


## 3. Hàng đợi phiên 1
- **Khởi động:**
  - 00:50 với `-Stages "SMOKE,B0,E1" -Until "2026-11-12T08:30"`.
  - Khởi động lại 01:15 vì sửa bộ log nhẹ (§2); smoke resume.
  - Chạy dưới dạng process độc lập, tạo qua `Win32_Process.Create`, không thuộc phiên Claude Code.
- **Mốc:** smoke xong 01:45. **B0 bắt đầu 01:45:15.** Bước 1000 lúc 02:13 (1.354 s/bước, 27.8 phút/đoạn kể cả val và nạp model), monitor lúc 02:15.
- **ETA ước tính lúc 02:20** [H]:
  - Mỗi đoạn train 1000 bước ~28 phút, monitor ~2.5 phút, select val30 ~17 phút.
  - B0 xong (8000 bước + 4 select + EMA) **khoảng 07:15**.
  - E1 bắt đầu ngay sau đó, dự kiến được khoảng 2000 bước trước 08:24 (dừng ở checkpoint 500 gần nhất; select 2000 chỉ chạy nếu kịp).
  - Đóng gói 08:24–08:30.
- **Giờ dừng:**
  - GPU ngừng nhận việc mới lúc 08:24 (dự trữ 6 phút để đóng gói).
  - Train chỉ chạy tới checkpoint 500 bước gần nhất còn kịp.
  - Sinh ảnh dừng sau ảnh hiện tại (`--deadline`); phiên sau resume bằng `--skip-existing`.

## 4. CPU song song (§8), kết quả sơ bộ. Không chọn gì theo các số này (TEST_LOG #14)
- **Eval lại night152 ở 256/480 px:** chạy 1 luồng, IDLE (job 4 luồng làm train chậm 35%, xem §2). Kết quả nằm ở phần AUTO nếu xong trước lúc đóng gói, nếu không thì ở `P6\cpu\night152_*`.
- **Theo vật thể** (`cpu\objects`, 256 px):
  - Người: tỉ lệ vật thể ấm hơn vòng 15×15 là ThermalGen 0.50, TherA NIGHT 0.28, NIGHT + khởi tạo tối 0.38, **VLM night + khởi tạo tối 0.57**. GT 0.97.
  - Xe: 0.40 / 0.25 / 0.41 / 0.39 (GT 0.45).
  - CI bootstrap theo vật thể, lạc quan vì các vật thể trong cùng ảnh không độc lập.
- **Gần trùng** (`cpu\neardup`):
  - 152 ảnh test so với 1083 ảnh RGB train/val30 của MSRS.
  - pHash Hamming min: trung vị 16; 3 ảnh ≤ 4; 10 ảnh ≤ 8.
  - SSIM tốt nhất: trung vị 0.589; **2 ảnh > 0.9** (00686N ↔ train 00687N: 0.935; 00746N ↔ 00745N: 0.900); 4 ảnh > 0.8; 25 ảnh > 0.7.
  - **54/152 ảnh test có ảnh giống nhất trong train cách ±3 khung hình**: MSRS cắt từ video, nên train và test chứa các khung hình kề nhau.
  - Ảnh hưởng: số night152 của **mọi** model đã train trên MSRS-train (ThermalGen, LoRA TherA của P6) có thể lạc quan ở một phần nhỏ ảnh. Đề xuất báo cáo thêm night152 bỏ các ảnh có SSIM > 0.8 (hoặc ±3 khung) như một phân tích độ nhạy [H].

## 5. Cần bạn quyết ở phiên 2
1. **B0**: chấp nhận "S1 kéo dài 8000 bước" (lựa chọn dự phòng, `B0_DEFINITION.md`), hay định nghĩa lại?
2. **R1 / R2**: không tự quyết. Số pearson/hot_frac val30 của B0 ở 2000/4000/6000/8000 và tiêu chí hội tụ ở phần AUTO.
   - Sơ bộ: val loss giảm 5.5% ở 1000 bước đầu và gần như phẳng từ bước 750, nên có thể "hội tụ" theo tiêu chí < 1%/1000 bước ngay ở bước 2000.
3. Phân tích độ nhạy với rò rỉ khung hình kề (§4).
4. Kiểm tra phần cứng: lật bit (§0).

## 6. Vận hành
- **Trạng thái:** `P4\P6\status.json` (cập nhật mỗi 5 phút: stage, bước, ETA đoạn, VRAM, cảnh báo). Log mốc: `P6\logs\p6_phases.txt`. Cảnh báo: `P6\logs\warnings.txt`.
- **Resume / chạy tiếp** (mọi stage có `.DONE`, train resume từ `ckpt\state.pt`, sinh ảnh `--skip-existing`):
  `powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\run_p6.ps1 -Until "<yyyy-MM-ddTHH:mm>" -Stages "B0,E1"`
- **Hủy:** `taskkill /PID <pid trong P6\logs\queue_pid.txt> /T /F`. Lệnh này dừng cả cây: PowerShell, job log GPU, python. Sau khi hủy, chạy lại lệnh resume là tiếp tục từ checkpoint 500 gần nhất.


---
## AUTO: trạng thái lúc đóng gói (2026-11-12 08:10)

```json
{
    "updated":  "2026-11-12T08:08:32",
    "until":  "2026-11-12T08:30",
    "stages":  "SMOKE,B0,E1",
    "stage":  "E1",
    "phase":  "select",
    "phase_info":  {
                       "weights":  "lora",
                       "until":  "2026-11-12T08:30",
                       "step":  2000,
                       "phase":  "select",
                       "since":  "2026-11-12T07:54:54",
                       "stage":  "E1"
                   },
    "train_step":  2000,
    "train_loss_raw":  "0.301060",
    "s_per_step":  "1.275",
    "vram_total_now_MiB":  6595,
    "vram_total_peak_MiB":  7285,
    "py_shared_now_MiB":  78,
    "py_shared_peak_MiB":  142,
    "warnings":  [
                     {
                         "value":  "2026-11-12T04:15:44 shared GPU memory 142 MiB \u003e 128 MiB for \u003e 2 min (phase select)",
                         "PSPath":  "W:\\RGB2Thermal\\P4\\P6\\logs\\warnings.txt",
                         "PSParentPath":  "W:\\RGB2Thermal\\P4\\P6\\logs",
                         "PSChildName":  "warnings.txt",
                         "PSDrive":  {
                                         "CurrentLocation":  "RGB2Thermal\\P4\\thera_pid_kit",
                                         "Name":  "W",
                                         "Provider":  {
                                                          "ImplementingType":  {
                                                                                   "Module":  "System.Management.Automation.dll",
                                                                                   "Assembly":  "System.Management.Automation, Version=3.0.0.0, Culture=neutral, PublicKeyToken=31bf3856ad364e35",
                                                                                   "TypeHandle":  "System.RuntimeTypeHandle",
                                                                                   "DeclaringMethod":  null,
                                                                                   "BaseType":  "System.Management.Automation.Provider.NavigationCmdletProvider",
                                                                                   "UnderlyingSystemType":  "Microsoft.PowerShell.Commands.FileSystemProvider",
                                                                                   "FullName":  "Microsoft.PowerShell.Commands.FileSystemProvider",
                                                                                   "AssemblyQualifiedName":  "Microsoft.PowerShell.Commands.FileSystemProvider, System.Management.Automation, Version=3.0.0.0, Culture=neutral, PublicKeyToken=31bf3856ad364e35",
                                                                                   "Namespace":  "Microsoft.PowerShell.Commands",
                                                                                   "GUID":  "b4755d19-b6a7-38dc-ae06-4167f801062f",
                                                        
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

- **E1**: bước 2000/4000, chưa xong; s/bước (đoạn cuối) 1.292; GPU tổng max khi train 4337.0 MiB; torch reserved 3150 MiB; clip_frac 0.0

monitor.csv (E1):

| step | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.493791 | 0.595464 | 0.459527 | 5.333333 | 0.228559 | 21.604797 | 0.573272 | 17.717598 |
| 2000 | 0.527309 | 0.657528 | 0.690940 | 2.500000 | 0.227687 | 22.315334 | 0.581797 | 18.868919 |

select.csv (E1):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000 | lora | 0.473067 | 0.559527 | 0.625207 | 3.166667 | 0.234448 | 23.520389 | 0.591834 | 16.489102 | 0.030519 |

val_loss.csv (E1, các mốc 1000):

| step | val_loss | val_eps_mse | band0 | band2 | band5 | band9 |
|---|---|---|---|---|---|---|
| 0 | 0.167922 | 0.167922 | 0.656086 | 0.258483 | 0.060519 | 0.002670 |
| 1000 | 0.158731 | 0.158731 | 0.638401 | 0.239707 | 0.055448 | 0.002404 |
| 2000 | 0.158236 | 0.158236 | 0.637024 | 0.238773 | 0.055301 | 0.002401 |

### Số liệu cho R1 (KHÔNG tự quyết)

B0, val30 (DDIM100, CFG 3.5/1.5, dark init):

| step | weights | pearson | hot_frac |
|---|---|---|---|
| 2000 | lora | 0.470724 | 0.549462 |
| 4000 | lora | 0.466697 | 0.51996 |
| 6000 | lora | 0.480856 | 0.571481 |
| 8000 | lora | 0.48093 | 0.550886 |
| 8000 | ema | 0.482114 | 0.554934 |

Val loss (nhiễu cố định) mỗi 1000 bước, giảm tương đối; tiêu chí hội tụ = giảm < 1%/1000 bước:

| step | val_loss | rel_drop |
|---|---|---|
| 1000 | 0.158654 | 5.52% |
| 2000 | 0.158005 | 0.41% |
| 3000 | 0.157711 | 0.19% |
| 4000 | 0.157556 | 0.10% |
| 5000 | 0.157308 | 0.16% |
| 6000 | 0.15722 | 0.06% |
| 7000 | 0.157189 | 0.02% |
| 8000 | 0.157144 | 0.03% |

Bước đầu tiên đạt tiêu chí: **2000**

### Smoke (6b/6c) — bảng tự động

| cfg | s/step | train total peak MiB | gen total peak MiB | shared peak MiB | torch reserved | val loss 0 -> 50 | val12 pearson | hot_frac | DISTS | mean_int | s/img val12 | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B0 | 1.676 | - | - | - | 3148 | 0.16792 -> 0.16440 | 0.3838 | 0.5555 | 0.2334 | 17.690 | 11.1 | PASS |
| E1 | 1.651 | - | - | - | 3148 | 0.16792 -> 0.16450 | 0.3846 | 0.5548 | 0.2327 | 17.690 | 8.5 | PASS |
| E2 | 2.004 | - | - | - | 3160 | 0.16792 -> 0.16438 | 0.3866 | 0.5607 | 0.2326 | 17.305 | 14.9 | PASS |
| E3a | 1.326 | 1653 | 6952 | 78 | 2842 | 0.16792 | 0.3856 | 0.5305 | 0.2393 | 19.343 | 8.1 | PASS |
| E3b | 1.238 | 4554 | 6966 | 78 | 3148 | 0.16792 -> 0.16258 | 0.3262 | 0.3457 | 0.2395 | 15.961 | 8.1 | PASS |
| E4 | 1.243 | 4620 | 6972 | 78 | 3214 | 0.16792 -> 0.16385 | 0.3836 | 0.4551 | 0.2313 | 16.698 | 8.2 | PASS |
| E5 | 1.241 | 4554 | 6966 | 78 | 3148 | 0.16792 -> 0.16449 | 0.3850 | 0.5607 | 0.2326 | 17.321 | 8.2 | PASS |
| E6 | 1.231 | 4590 | 6966 | 78 | 3184 | 0.16739 -> 0.16453 | 0.5078 | 0.5778 | 0.2117 | 13.887 | 8.2 | PASS |
| E7 | 1.499 | 4678 | 6982 | 78 | 3272 | 1.50319 -> 1.11081 | 0.2654 | 0.4560 | 0.2593 | 31.594 | 9.7 | PASS |

6c (E7, 3 val30 images, fp32 DDIM100, standard init, rescale 0.7): **PASS** - 00003N.png mean 25.8 std 24.6 [1,235]; 00029N.png mean 27.9 std 13.6 [0,218]; 00679N.png mean 27.0 std 13.6 [0,227]

### VRAM (log 5 s của hàng đợi; trong pha train Get-Counter mỗi 60 s)

```
{
 "samples": 4563,
 "total_peak_MiB": 7285,
 "py_shared_peak_MiB": 142,
 "n_shared_gt128": 356
}
```

### §8 CPU song song (TEST_LOG #14)

night152 @ 256 px (n = 152):

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac |
|---|---|---|---|---|---|---|---|
| ThermalGen | 25.8010 | 0.7345 | 0.2401 | 0.1948 | 0.0107 | 0.5681 | 0.5852 |
| TherA_NIGHT | 10.5568 | 0.2297 | 0.5879 | 0.3624 | 0.1036 | 0.0675 | 0.3800 |
| TherA_NIGHT_ | 21.3776 | 0.5465 | 0.3550 | 0.2578 | 0.0479 | 0.3246 | 0.4471 |
| TherA_VLM4b_ | 23.5722 | 0.6076 | 0.2963 | 0.2250 | 0.0171 | 0.4502 | 0.5778 |
| BL_GTblur_s4 | 34.5714 | 0.9076 | 0.3627 | 0.3033 | 0.0721 | 0.9401 | 0.9903 |
| BL_RGBgray | 16.8860 | 0.4617 | 0.4592 | 0.2942 | 0.0589 | 0.1026 | 0.3217 |
| BL_RGBgray_i | 1.7218 | 0.0891 | 0.8250 | 0.4458 | 0.1628 | -0.1026 | 0.2913 |
| BL_GTmean | 24.3411 | 0.6877 | 0.6171 | 0.6245 | 0.6434 | nan | 0.0000 |

night152 @ 480 px (n = 152):

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac |
|---|---|---|---|---|---|---|---|
| ThermalGen | 25.7202 | 0.7491 | 0.3402 | 0.2147 | 0.0190 | 0.5640 | 0.5069 |
| TherA_NIGHT | 10.5338 | 0.2623 | 0.6625 | 0.3661 | 0.1015 | 0.0662 | 0.3450 |
| TherA_NIGHT_ | 21.2428 | 0.5634 | 0.4191 | 0.2607 | 0.0474 | 0.3174 | 0.3910 |
| TherA_VLM4b_ | 23.4259 | 0.6233 | 0.3487 | 0.2298 | 0.0173 | 0.4412 | 0.4947 |
| BL_GTblur_s4 | 33.9973 | 0.8819 | 0.4648 | 0.3161 | 0.0885 | 0.9319 | 0.9729 |
| BL_RGBgray | 16.8405 | 0.5056 | 0.5047 | 0.2999 | 0.0586 | 0.1012 | 0.3013 |
| BL_RGBgray_i | 1.7205 | 0.1029 | 0.8809 | 0.4501 | 0.1650 | -0.1012 | 0.2795 |
| BL_GTmean | 24.2731 | 0.7104 | 0.6063 | 0.6249 | 0.6653 | nan | 0.0000 |

#### Per-object metrics night152 (256 px, MSRS Segmentation_labels, C1 crop) — objects >= 15 px

hit = object locally hotter than its 15x15 ring in the prediction (z > 0.25, hot_frac rule); GT hit rate shown as reference.
CI = bootstrap over objects (objects of one image are not independent -> CI optimistic).

| class | n obj | GT hit | model | hit rate | MAE in obj | abs dz |
|---|---|---|---|---|---|---|
| car | 92 | 0.446 | ThermalGen | 0.402 [0.293, 0.500] | 24.066 [19.635, 29.010] | 0.259 [0.221, 0.299] |
| car | 92 | 0.446 | TherA_NIGHT | 0.250 [0.163, 0.348] | 57.657 [52.529, 62.797] | 0.389 [0.322, 0.456] |
| car | 92 | 0.446 | TherA_NIGHT_darkinit | 0.413 [0.315, 0.522] | 43.946 [36.137, 51.679] | 0.391 [0.326, 0.457] |
| car | 92 | 0.446 | TherA_VLM4b_night_darkinit | 0.391 [0.293, 0.500] | 33.926 [27.276, 41.049] | 0.309 [0.257, 0.364] |
| person | 303 | 0.974 | ThermalGen | 0.498 [0.439, 0.558] | 62.301 [58.198, 66.645] | 0.837 [0.776, 0.899] |
| person | 303 | 0.974 | TherA_NIGHT | 0.284 [0.228, 0.337] | 62.208 [59.105, 65.512] | 1.021 [0.966, 1.080] |
| person | 303 | 0.974 | TherA_NIGHT_darkinit | 0.383 [0.330, 0.439] | 70.298 [66.336, 74.436] | 0.938 [0.883, 0.996] |
| person | 303 | 0.974 | TherA_VLM4b_night_darkinit | 0.571 [0.515, 0.627] | 67.668 [63.754, 72.208] | 0.771 [0.709, 0.835] |
| bike | 67 | 0.075 | ThermalGen | 0.164 [0.090, 0.254] | 18.035 [13.813, 22.854] | 0.264 [0.203, 0.335] |
| bike | 67 | 0.075 | TherA_NIGHT | 0.104 [0.045, 0.179] | 48.144 [42.561, 53.655] | 0.305 [0.244, 0.372] |
| bike | 67 | 0.075 | TherA_NIGHT_darkinit | 0.179 [0.090, 0.269] | 22.904 [19.035, 26.924] | 0.320 [0.252, 0.401] |
| bike | 67 | 0.075 | TherA_VLM4b_night_darkinit | 0.224 [0.134, 0.328] | 21.672 [17.877, 26.058] | 0.324 [0.264, 0.392] |

#### Near-duplicate check: night152 RGB vs MSRS-train C1 RGB (1083 images: train_night + train_day + val30)

- pHash min Hamming: median 16, min 2, #<=4: 3, #<=8: 10
- best SSIM (gray 256, among 5 nearest by pHash): median 0.589, max 0.935, #>0.9: 2, #>0.8: 4, #>0.7: 25

| test | min Hamming | best SSIM | train match |
|---|---|---|---|
| 00686N | 4 | 0.935 | train_night/00687N |
| 00746N | 4 | 0.900 | train_night/00745N |
| 00894N | 2 | 0.850 | train_night/00895N |
| 00959N | 10 | 0.802 | train_night/00957N |
| 00862N | 12 | 0.798 | train_night/00861N |
| 00778N | 8 | 0.794 | train_night/00779N |
| 01028N | 10 | 0.794 | train_night/01029N |
| 00790N | 14 | 0.787 | train_night/00789N |
| 00955N | 10 | 0.771 | train_night/00958N |
| 00874N | 8 | 0.767 | train_night/00871N |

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
2026-11-12 05:13:57 end   gen B0 mon: 12 img, 109 s
2026-11-12 05:13:57 start eval B0 mon -> W:\RGB2Thermal\P4\P6\runs\B0\eval\monitor_6000
2026-11-12 05:14:05 end   eval B0 mon
2026-11-12 05:14:05 WARN browser running before gen B0 sel (chromex18,msedgex7) - continuing (warn-only rule)
2026-11-12 05:14:05 start gen B0 sel step_6000.pt -> W:\RGB2Thermal\P4\P6\runs\B0\gen\select_6000
2026-11-12 05:32:47 end   gen B0 sel: 30 img, 1,122 s
2026-11-12 05:32:47 start eval B0 sel -> W:\RGB2Thermal\P4\P6\runs\B0\eval\select_6000
2026-11-12 05:33:09 end   eval B0 sel
2026-11-12 05:33:09 WARN browser running before train B0 (chromex19,msedgex7) - continuing (warn-only rule)
2026-11-12 05:33:09 start train B0 6000->7000 / 8000 ()
2026-11-12 05:58:27 end   train B0 ->7000: 1.350 s/step, torch reserved 3,148 MiB, gpu used max 4,337 MiB, loss first/last50 0.1573/0.1422
2026-11-12 05:58:27 WARN browser running before gen B0 mon (chromex19,msedgex7) - continuing (warn-only rule)
2026-11-12 05:58:27 start gen B0 mon step_7000.pt -> W:\RGB2Thermal\P4\P6\runs\B0\gen\monitor_7000
2026-11-12 06:00:16 end   gen B0 mon: 12 img, 109 s
2026-11-12 06:00:16 start eval B0 mon -> W:\RGB2Thermal\P4\P6\runs\B0\eval\monitor_7000
2026-11-12 06:00:24 end   eval B0 mon
2026-11-12 06:00:25 WARN browser running before train B0 (chromex18,msedgex7) - continuing (warn-only rule)
2026-11-12 06:00:25 start train B0 7000->8000 / 8000 ()
2026-11-12 06:25:41 end   train B0 ->8000: 1.343 s/step, torch reserved 3,148 MiB, gpu used max 4,337 MiB, loss first/last50 0.1573/0.1691
2026-11-12 06:25:41 WARN browser running before gen B0 mon (chromex18,msedgex7) - continuing (warn-only rule)
2026-11-12 06:25:41 start gen B0 mon step_8000.pt -> W:\RGB2Thermal\P4\P6\runs\B0\gen\monitor_8000
2026-11-12 06:27:30 end   gen B0 mon: 12 img, 109 s
2026-11-12 06:27:30 start eval B0 mon -> W:\RGB2Thermal\P4\P6\runs\B0\eval\monitor_8000
2026-11-12 06:27:38 end   eval B0 mon
2026-11-12 06:27:38 WARN browser running before gen B0 sel (chromex18,msedgex7) - continuing (warn-only rule)
2026-11-12 06:27:38 start gen B0 sel step_8000.pt -> W:\RGB2Thermal\P4\P6\runs\B0\gen\select_8000
2026-11-12 06:43:12 end   gen B0 sel: 30 img, 933 s
2026-11-12 06:43:12 start eval B0 sel -> W:\RGB2Thermal\P4\P6\runs\B0\eval\select_8000
2026-11-12 06:43:34 end   eval B0 sel
2026-11-12 06:43:34 WARN browser running before gen B0 sel (chromex19,msedgex7) - continuing (warn-only rule)
2026-11-12 06:43:34 start gen B0 sel step_8000_ema.pt -> W:\RGB2Thermal\P4\P6\runs\B0\gen\select_8000_ema
2026-11-12 06:59:06 end   gen B0 sel: 30 img, 932 s
2026-11-12 06:59:06 start eval B0 sel -> W:\RGB2Thermal\P4\P6\runs\B0\eval\select_8000_ema
2026-11-12 06:59:29 end   eval B0 sel
2026-11-12 06:59:29 B0 best = step 6000 lora (val30 pearson 0.4809, hot_frac 0.5715)
2026-11-12 06:59:29 === stage E1 (min-SNR weighting gamma 5, 4000 steps)
2026-11-12 06:59:29 WARN browser running before train E1 (chromex18,msedgex7) - continuing (warn-only rule)
2026-11-12 06:59:29 start train E1 0->1000 / 4000 (--min-snr-gamma 5)
2026-11-12 07:25:44 end   train E1 ->1000: 1.292 s/step, torch reserved 3,148 MiB, gpu used max 4,335 MiB, loss first/last50 0.1572/0.1479
2026-11-12 07:25:44 WARN browser running before gen E1 mon (chromex18,msedgex7) - continuing (warn-only rule)
2026-11-12 07:25:44 start gen E1 mon step_1000.pt -> W:\RGB2Thermal\P4\P6\runs\E1\gen\monitor_1000
2026-11-12 07:27:34 end   gen E1 mon: 12 img, 110 s
2026-11-12 07:27:34 start eval E1 mon -> W:\RGB2Thermal\P4\P6\runs\E1\eval\monitor_1000
2026-11-12 07:27:42 end   eval E1 mon
2026-11-12 07:27:42 WARN browser running before train E1 (chromex18,msedgex7) - continuing (warn-only rule)
2026-11-12 07:27:42 start train E1 1000->2000 / 4000 (--min-snr-gamma 5)
2026-11-12 07:52:57 end   train E1 ->2000: 1.292 s/step, torch reserved 3,150 MiB, gpu used max 4,337 MiB, loss first/last50 0.1572/0.1508
2026-11-12 07:52:57 WARN browser running before gen E1 mon (chromex19,msedgex7) - continuing (warn-only rule)
2026-11-12 07:52:57 start gen E1 mon step_2000.pt -> W:\RGB2Thermal\P4\P6\runs\E1\gen\monitor_2000
2026-11-12 07:54:46 end   gen E1 mon: 12 img, 109 s
2026-11-12 07:54:46 start eval E1 mon -> W:\RGB2Thermal\P4\P6\runs\E1\eval\monitor_2000
2026-11-12 07:54:54 end   eval E1 mon
2026-11-12 07:54:54 WARN browser running before gen E1 sel (chromex18,msedgex7) - continuing (warn-only rule)
2026-11-12 07:54:54 start gen E1 sel step_2000.pt -> W:\RGB2Thermal\P4\P6\runs\E1\gen\select_2000
2026-11-12 08:10:26 end   gen E1 sel: 30 img, 932 s
2026-11-12 08:10:26 start eval E1 sel -> W:\RGB2Thermal\P4\P6\runs\E1\eval\select_2000
2026-11-12 08:10:48 end   eval E1 sel
2026-11-12 08:10:49 deadline: E1 stays at step 2000 (no 500-step segment fits, 791 s left)
2026-11-12 08:10:49 stage E1 not finished (deadline)
2026-11-12 08:10:49 start pack
```

### Hình

- `figures/B0_dW.png` (+ .pdf)
- `figures/B0_gradnorm_lr.png` (+ .pdf)
- `figures/B0_monitor.png` (+ .pdf)
- `figures/B0_train_bands.png` (+ .pdf)
- `figures/B0_train_loss.png` (+ .pdf)
- `figures/B0_val_loss.png` (+ .pdf)
- `figures/compare_runs.png` (+ .pdf)
- `figures/E1_dW.png` (+ .pdf)
- `figures/E1_gradnorm_lr.png` (+ .pdf)
- `figures/E1_monitor.png` (+ .pdf)
- `figures/E1_train_bands.png` (+ .pdf)
- `figures/E1_train_loss.png` (+ .pdf)
- `figures/E1_val_loss.png` (+ .pdf)
