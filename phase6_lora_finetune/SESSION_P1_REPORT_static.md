# P6 â€” SESSION P1 REPORT (2026-11-12 00:24 â†’ 08:30)

NhÃ£n: [M] = Ä‘o Ä‘Æ°á»£c, [H] = suy luáº­n. Pháº§n "AUTO" á»Ÿ cuá»‘i Ä‘Æ°á»£c `pack_p6.py` sinh tá»± Ä‘á»™ng lÃºc dá»«ng.

## 0. Sá»± cá»‘ Ä‘áº§u phiÃªn. Cáº£ hai Ä‘á»u áº£nh hÆ°á»Ÿng tá»›i káº¿ hoáº¡ch
1. **HÃ ng Ä‘á»£i cuá»‘i tuáº§n P5 chÆ°a bao giá» cháº¡y** [M].
   - `weekend_phases.txt` chá»‰ cÃ³ dÃ²ng "waiting until 10/30 19:00", `s8_phases.txt` cÅ©ng chá»‰ cÃ³ dÃ²ng "waiting".
   - MÃ¡y khá»Ÿi Ä‘á»™ng láº¡i ngÃ y 11/11 03:31 (KB5132061).
   - KhÃ´ng cÃ³ `WEEKEND_RESULTS.md`, `S8_RESULTS.md`, `weekend_status.json`, `best.json`, `P2d_REPORT.md`. `P5\lora` trá»‘ng.
   - Há»‡ quáº£:
     - **RUNS.csv** ghi S1/S2/S3/S8 lÃ  NOT RUN. Chá»‰ cÃ³ sá»‘ smoke 50 bÆ°á»›c.
     - **B0 khÃ´ng thá»ƒ lÃ  "overall_best theo val30"**. ÄÃ£ chá»n B0 = cáº¥u hÃ¬nh S1 (máº·c Ä‘á»‹nh v1, 8000 bÆ°á»›c) theo luáº­t dá»± phÃ²ng "Ã­t nÃºm váº·n nháº¥t", khÃ´ng dÃ¹ng metric nÃ o. Xem `B0_DEFINITION.md`. **Cáº§n báº¡n xÃ¡c nháº­n hoáº·c Ä‘á»•i B0 á»Ÿ phiÃªn 2.**
     - **Há»“i quy (a)** khÃ´ng cÃ³ "log S1 200 bÆ°á»›c" Ä‘á»ƒ so. ÄÃ£ so vá»›i log smoke S1 50 bÆ°á»›c, vÃ  vá»›i v1 cháº¡y láº¡i 200 bÆ°á»›c (xem Â§2).
2. **PyTorch cá»§a venv TherA khÃ´ng import Ä‘Æ°á»£c** [M].
   - Smart App Control (Enforce) cháº·n `torch\lib\cufft64_11.dll`.
   - NguyÃªn nhÃ¢n: file nÃ y **láº­t Ä‘Ãºng 1 bit** (byte 52 176 633). SHA-256 khÃ´ng khá»›p RECORD cá»§a wheel. ÄÃ£ kiá»ƒm tra 24 878 file trong `site-packages` theo RECORD, **chá»‰ file nÃ y há»ng**.
   - ÄÃ£ khÃ´i phá»¥c báº±ng báº£n Ä‘Ãºng hash RECORD (`F4FEA922â€¦`, láº¥y tá»« `vlm_venv`, cÃ¹ng torch 2.11.0+cu128). Báº£n há»ng giá»¯ á»Ÿ `TherA\.venv\cufft64_11.dll.bitflip_bak_20261112`. **KhÃ´ng Ä‘á»¥ng vÃ o cáº¥u hÃ¬nh báº£o máº­t.**
   - **Khuyáº¿n nghá»‹:** lá»—i láº­t bit trÃªn file Ä‘Ã£ náº±m yÃªn trÃªn Ä‘Ä©a gá»£i Ã½ lá»—i RAM hoáº·c á»• W:. NÃªn cháº¡y `chkdsk W: /scan` vÃ  Windows Memory Diagnostic. Trá»ng sá»‘ TherA khÃ´ng cÃ³ hash tham chiáº¿u; kiá»ƒm tra giÃ¡n tiáº¿p: val Îµ-MSE bÆ°á»›c 0 = 0.156485 vÃ  loss bÆ°á»›c 1 = 0.102805, trÃ¹ng tuyá»‡t Ä‘á»‘i vá»›i P5 (10/29).
3. ÄÃ£ cÃ i thÃªm `tensorboard 2.21.0` vÃ  `matplotlib 3.11.2` vÃ o venv TherA. `pip --dry-run` xÃ¡c nháº­n chá»‰ thÃªm gÃ³i má»›i, khÃ´ng nÃ¢ng cáº¥p gÃ³i nÃ o.

## 1. Code má»›i (khÃ´ng sá»­a v1 / core)
| file | ná»™i dung |
|---|---|
| `train_thera_lora_v2.py` | Trainer v2. Máº·c Ä‘á»‹nh = v1 (cÃ¹ng lá»i gá»i `core.add_lora`, luá»“ng máº«u, thá»© tá»± rÃºt RNG, optimizer, lr lambda, scaler, clip). Cá» má»›i: `--min-snr-gamma`, `--input-perturbation`, `--ema-decay` (0.999), `--cond-cache-dir`, `--zt-snr`, `--prediction-type`, `--lora-conv`, `--use-dora`, `--lora-rank/--lora-alpha`, `--init-seed`, `--ckpt-subdir`. Log: `train_log.csv` (loss thÃ´ / cÃ³ trá»ng sá»‘ / EMA / Îµ-tÆ°Æ¡ng Ä‘Æ°Æ¡ng, lr, grad-norm trÆ°á»›c clip, clipped, clip_frac, found_inf, scale, s/bÆ°á»›c, GPU tá»•ng qua `mem_get_info`, torch peak, shared tá»« log 5 s, t cá»§a 4 micro-step), `train_bands.csv` (10 dáº£i t, cá»­a sá»• 50 bÆ°á»›c), `lora_norms.csv` (â€–Î”Wâ€–_F theo khá»‘i, má»—i 100 bÆ°á»›c), `val_loss.csv`, `val.csv` (val cÅ© cá»§a v1, má»—i 500), TensorBoard `tb/`, `config.json` (má»i hyperparameter, SHA-256 code, version thÆ° viá»‡n, SHA-256 danh sÃ¡ch split, SHA-256 file nhiá»…u val). |
| `P6\val_noise_fixed.pt` | **File nhiá»…u val dÃ¹ng chung cho má»i run:** 30 áº£nh Ã— 20 (t, Îµ), 2 t má»—i dáº£i trong 10 dáº£i, seed 20261112. Latent TIR = mode(). |
| `thera_infer_lora.py` | Chá»‰ thÃªm cá», Ä‘Æ°á»ng cÅ© khÃ´ng Ä‘á»•i: `--unet-fp16` (monitor), `--e7` (DDIM `rescale_betas_zero_snr`, `trailing`, v_prediction, khá»Ÿi táº¡o chuáº©n, guidance rescale Ï† = 0.7 Ã¡p lÃªn Ä‘áº§u ra CFG vá»›i std tham chiáº¿u = nhÃ¡nh full-cond, khÃ´ng clamp), `--names`, `--deadline` (khÃ´ng báº¯t Ä‘áº§u áº£nh khÃ´ng ká»‹p xong), Ä‘á»c `use_dora` tá»« json. |
| `p6_post.py` | Táº¡o val12, ghi `monitor.csv`/`select.csv`, lÆ°á»›i 6 áº£nh (RGB / GT / dá»± Ä‘oÃ¡n), luáº­t chá»n ckpt â†’ `best.json`. |
| `run_p6.ps1` | HÃ ng Ä‘á»£i (Â§7). |
| `p6_smoke_summary.py`, `p6_registry.py`, `pack_p6.py`, `plot_runs.py`, `p6_cpu.py`, `p6_det_run.py` | Smoke gate, RUNS.csv, Ä‘Ã³ng gÃ³i, hÃ¬nh paper, viá»‡c CPU Â§8, wrapper táº¥t Ä‘á»‹nh cho há»“i quy. |

**val12** = cÃ¡c áº£nh val30 á»Ÿ chá»‰ sá»‘ `round(linspace(0, 29, 12))`: 00003N, 00708N, 00759N, 00839N, 00913N, 00966N, 01042N, 01093N, 01172N, 01248N, 01299N, 01375N. LÆ°á»›i 6 áº£nh = má»—i áº£nh thá»© hai cá»§a val12.

Tham chiáº¿u (model gá»‘c + khá»Ÿi táº¡o tá»‘i, DDIM100 fp32, output P5 cÃ³ sáºµn) trÃªn val12: pearson 0.381, hot_frac 0.556, DISTS 0.246, mean_int 21.0. Monitor dÃ¹ng DDIM50 fp16 nÃªn khÃ´ng trÃ¹ng tuyá»‡t Ä‘á»‘i vá»›i sá»‘ nÃ y.

## 2. Káº¿t quáº£ kiá»ƒm tra (6aâ€“6c)
### 6a. Há»“i quy v2 vá»›i v1: **Äáº T (kÃ¨m ghi chÃº)**, chi tiáº¿t á»Ÿ `regress\REGRESSION.md`
- TiÃªu chÃ­ â‰¤ 1e-6 **khÃ´ng kháº£ thi**: v1 cháº¡y hai láº§n (ká»ƒ cáº£ vá»›i cudnn.deterministic, use_deterministic_algorithms, SDPA math) Ä‘Ã£ lá»‡ch 5.9e-5 sau 30 bÆ°á»›c.
- BÆ°á»›c 1 trÃ¹ng tuyá»‡t Ä‘á»‘i. lr trÃ¹ng tá»«ng bÆ°á»›c.
- v2â†”v1: 2.9e-5 (cháº¿ Ä‘á»™ táº¥t Ä‘á»‹nh, 30 bÆ°á»›c) vÃ  2.8e-4 (cháº¿ Ä‘á»™ thÆ°á»ng, 200 bÆ°á»›c). v1â†”smoke P5: 2.7e-4 (50 bÆ°á»›c).
- Tá»©c lÃ  v2 náº±m trong ná»n nhiá»…u cá»§a v1.

### Hiá»‡u nÄƒng: hai nguá»“n lÃ m cháº­m train (phÃ¡t hiá»‡n trong smoke) [M]
| Ä‘iá»u kiá»‡n | s/bÆ°á»›c (cáº¥u hÃ¬nh nhÆ° B0) |
|---|---|
| khÃ´ng log GPU, khÃ´ng job CPU (há»“i quy) | 1.22 |
| log GPU 5 s cÃ³ `Get-Counter` (E3a smoke) | 1.33 (+8%) |
| log GPU nháº¹ khi train (`Get-Counter` 60 s; E3b smoke, cÃ¹ng chi phÃ­ tÃ­nh) | **1.24** |
| log 5 s + job eval CPU 4 luá»“ng song song (smoke B0/E1) | 1.65â€“1.69 (+35%) |

- Job eval CPU cÅ©ng lÃ m cháº­m sinh áº£nh: 12 áº£nh máº¥t 147 s khi job CPU cháº¡y, 111 s khi khÃ´ng.
- ÄÃ£ xá»­ lÃ½:
  1. Khá»Ÿi Ä‘á»™ng láº¡i hÃ ng Ä‘á»£i lÃºc 01:15 vá»›i log nháº¹ trong pha train. Trong má»i pha sinh áº£nh/eval váº«n log 5 s nhÆ° yÃªu cáº§u. Smoke resume, khÃ´ng máº¥t gÃ¬.
  2. Job eval CPU night152 (Â§8, pháº§n 1) cháº¡y **1 luá»“ng, Æ°u tiÃªn IDLE**, báº¯t Ä‘áº§u 5.5 phÃºt sau khi B0 khá»Ÿi Ä‘á»™ng. áº¢nh hÆ°á»Ÿng tá»›i B0 Ä‘Æ°á»£c Ä‘o á»Ÿ Ä‘oáº¡n Ä‘áº§u (xem pháº§n AUTO).
- Sá»‘ s/bÆ°á»›c trong smoke cá»§a B0, E1, E2 **bá»‹ nhiá»…m** bá»Ÿi job CPU. Tá»‘c Ä‘á»™ tháº­t cá»§a cáº¥u hÃ¬nh B0 xem á»Ÿ E3b hoáº·c run B0. E2 (DoRA) ~2.0 s/bÆ°á»›c khi bá»‹ nhiá»…m, nÃªn Æ°á»›c tÃ­nh sáº¡ch ~1.5 [H].

### 6b. Smoke 50 bÆ°á»›c + 1 láº§n eval val12: **cáº£ 9 cáº¥u hÃ¬nh Äáº T, khÃ´ng SKIP** (báº£ng Ä‘áº§y Ä‘á»§ á»Ÿ pháº§n AUTO vÃ  `smoke\smoke_table.md`)
- **VRAM tá»•ng (nvidia-smi, gá»“m cáº£ desktop vÃ  trÃ¬nh duyá»‡t):**
  - Train 4.5â€“4.7 GB vá»›i má»i cáº¥u hÃ¬nh. E7 cao nháº¥t: 4678 MiB.
  - Sinh áº£nh val12 (fp16): 6.92â€“6.98 GB.
  - TrÃ­ch VLM 4-bit (E6): **7459 MiB**, lÃ  Ä‘á»‰nh cao nháº¥t, váº«n dÆ°á»›i cá»•ng 7885 MiB (7.7 GiB).
  - Shared â‰¤ 82 MiB á»Ÿ má»i pha. KhÃ´ng cÃ³ cáº£nh bÃ¡o shared > 128 MiB.
  - B0/E1/E2 cháº¡y dÆ°á»›i phiÃªn hÃ ng Ä‘á»£i Ä‘áº§u nÃªn Ä‘Æ°á»£c tÃ­nh láº¡i tá»« `logs\gpu_p6_20261112_005002.csv`: train 4.53 GB (máº«u 7459 MiB á»Ÿ giÃ¢y Ä‘áº§u cá»§a cá»­a sá»• B0 lÃ  Ä‘uÃ´i cá»§a láº§n trÃ­ch VLM), sinh áº£nh 6.92â€“6.95 GB.
- **s/bÆ°á»›c sáº¡ch:**
  - B0-tÆ°Æ¡ng Ä‘Æ°Æ¡ng 1.24 (E3a/E3b), E4 (r32) 1.24, E5 1.24, E6 1.23, E7 (zt-snr + v + LoRA conv) 1.50.
  - E1 vÃ  E2 bá»‹ nhiá»…m job CPU (xem trÃªn).
- **Sinh áº£nh val12:** fp16, DDIM50, khoáº£ng 8.1 s/áº£nh (E7 9.7). Má»—i láº§n monitor tá»‘n khoáº£ng 2.5â€“3 phÃºt gá»“m náº¡p model vÃ  eval.
- **ÄÆ°á»ng Ä‘i Ä‘áº·c thÃ¹ Ä‘á»u cháº¡y:**
  - DoRA: loss bÆ°á»›c 1â€“30 trÃ¹ng B0, Ä‘Ãºng vÃ¬ DoRA khá»Ÿi táº¡o báº±ng model gá»‘c.
  - E6: 8 cache train_night trÃ­ch báº±ng vlm_venv 4-bit, Ä‘Ãºng prompt night cá»§a 2c, L = 627. Val dÃ¹ng cache VLM cá»§a val30, val loss bÆ°á»›c 0 lÃ  0.16739 so vá»›i 0.16792 khi dÃ¹ng palette.
  - E7: val v-MSE bÆ°á»›c 0 = 1.503 (Îµ tÆ°Æ¡ng Ä‘Æ°Æ¡ng 0.341), xuá»‘ng 1.111 á»Ÿ bÆ°á»›c 50. Model gá»‘c lÃ  Îµ-pred nÃªn lÃºc Ä‘áº§u Ä‘áº§u ra v sai nhiá»u, Ä‘Ãºng nhÆ° dá»± Ä‘oÃ¡n. Chuyá»ƒn sang v-pred lÃ  má»™t thay Ä‘á»•i objective lá»›n [H].
- **val12 sau 50 bÆ°á»›c:**
  - Gáº§n nhÆ° trÃ¹ng model gá»‘c (pearson ~0.384, hot_frac ~0.555) vá»›i B0, E1, E2, E5.
  - E3b (lr 2e-4) Ä‘Ã£ lá»‡ch: pearson 0.326, hot_frac 0.346.
  - E6 cao hÆ¡n (pearson 0.508): á»Ÿ Ä‘Ã¢y chá»§ yáº¿u lÃ  hiá»‡u á»©ng cá»§a cache VLM lÃºc inference, khÃ´ng pháº£i cá»§a train 8 áº£nh [H].
  - n = 12 sau 50 bÆ°á»›c, **khÃ´ng dÃ¹ng Ä‘á»ƒ chá»n gÃ¬**.
- Output smoke (ckpt, áº£nh) **chÆ°a xÃ³a** á»Ÿ thá»i Ä‘iá»ƒm viáº¿t. Sáº½ xÃ³a khi Ä‘Ã³ng gÃ³i, chá»‰ giá»¯ csv/json; xem pháº§n AUTO.

### 6c. E7 inference: **Äáº T**
- 3 áº£nh val30, fp32, DDIM100, CFG 3.5/1.5, khá»Ÿi táº¡o chuáº©n, guidance rescale 0.7.
- KhÃ´ng áº£nh nÃ o Ä‘en hay tráº¯ng toÃ n bá»™: mean 25.8 / 27.9 / 27.0, std 24.6 / 13.6 / 13.6, dáº£i [0..1, 218..235].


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
