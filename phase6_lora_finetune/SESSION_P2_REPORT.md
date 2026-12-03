# P6 — SESSION P2 REPORT (2026-11-12 11:17 → 17:00)

Nhãn: [M] = đo được, [H] = suy luận. Phần "AUTO" ở cuối được `pack_p6.py` sinh tự động lúc dừng (bảng paired D4/D5, monitor/select, C1/C2, hình).

## 0. Quyết định áp dụng
D1–D5 của người dùng ghi trong `P6\DECISIONS.md`. Tóm tắt: B0 = S1 8000 bước, ckpt chọn = step 6000; ablation N = 4000, select chỉ ở 4000, không eval EMA; so sánh Ei@4000 − B0@4000 paired per-image, kèm Ei − model gốc; mọi bảng night152 báo thêm night152-clean (n = 98).

## 1. Phát hiện / sự cố đầu phiên
1. **Hàng đợi phiên 1 kết thúc đúng hạn lúc 08:11** [M]. B0 DONE (best = step 6000, val30 pearson 0.4809). E1 dừng ở bước 2000 vì không còn chỗ cho đoạn 500 bước. GPU rảnh 08:11 → 11:22 (giữa hai phiên).
2. **E7 + "khởi tạo tối" theo nghĩa đen là phép đồng nhất** [M]. Scheduler của E7 (`rescale_betas_zero_snr`, `trailing`) có ᾱ = 0 đúng tuyệt đối tại t = 999, nên `sqrt(ᾱ)·z̄ + sqrt(1−ᾱ)·ε = ε`: trùng hệt khởi tạo chuẩn. Đã dùng biến thể có nghĩa: x_T giống hệt protocol B0 (ᾱ0 của schedule gốc tại t = 991, DDIM100: 0.00513), sau đó chạy sampler E7 (`thera_infer_lora.py --e7-dark-init`, đã thử trên 1 ảnh). Kết quả nằm trong `runs\E7\select_aux.csv`, không dùng cho luật chọn.
3. **Lỗi trong `run_p6.ps1` của phiên 1** [M]: `status.json` phình lên 4.5 MB vì cảnh báo bị serialize thành object PowerShell. Đã sửa (ép sang chuỗi). Bản phiên 1 giữ ở `run_p6_P1.ps1`.
4. **`SESSION_P1_REPORT.md` bị lỗi mã hóa ở §0–§2** (UTF-8 bị mã hóa hai lần trong file static của phiên 1) [M]. Không sửa file cũ. Bản đọc được: `P6\SESSION_P1_REPORT_v2.md`, khôi phục tự động 68 dòng, nội dung không đổi.

## 2. C1: hash weight so với HuggingFace — **ĐẠT, 0 file lệch** [M]
- `p6_c1_hashes.py`: dùng `HfApi.model_info(files_metadata=True)` tại đúng commit đã tải (lấy từ `.cache/huggingface/download/*.metadata` hoặc snapshot của hub cache).
- So sánh: file LFS theo sha256 với `lfs.sha256`; file nhỏ theo git blob sha1 với `blob_id`.
- 4 repo, 46 file có mặt (21 LFS), **0 lệch**:
  - `donkeymouse/TherA` @ f06978ac: model.pt, unet_ema.pt, merged_models (unet, adapter), palettes ×4, VAE ×4, TherA_VLM (adapter, non_lora_trainables), scheduler.pt.
  - `xjh19972/ThermalGen-L-2` @ a57367b4: model.safetensors.
  - `liuhaotian/llava-v1.5-7b` @ 4481d270 (F:\RGB2Thermal_P5\weights): 2 shard + mm_projector + tokenizer.
  - `openai/clip-vit-large-patch14-336` @ ce19dc91 (hub cache): pytorch_model.bin.
- Không tải lại gì. Chi tiết: `P6\c1_hashes\summary.md`, `hashes.csv`.
- Ý nghĩa: lỗi lật bit của phiên 1 (cufft DLL) không lan sang weight nào. Nguy cơ RAM/ổ đĩa vẫn còn, nên vẫn khuyến nghị chkdsk và kiểm tra RAM.

## 3. C2: metric theo vật thể v2 (TP/FP/FN/TN trạng thái nóng), 4 model cũ [M] (TEST_LOG #15)
`P6\cpu\objects_v2\summary.md`. Trích F1 [95% CI, bootstrap theo ảnh]:

| lớp | ThermalGen | TherA NIGHT | NIGHT + dk | VLM night + dk |
|---|---|---|---|---|
| person, night152 | 0.668 [0.613, 0.717] | 0.441 | 0.555 | **0.731** [0.685, 0.778] |
| person, clean | 0.659 | 0.417 | 0.520 | **0.745** |
| car, night152 | 0.667 | 0.500 | 0.582 | **0.701** |
| car, clean | 0.656 | 0.577 | 0.635 | **0.738** |

Đọc kết quả [H]:
- **person:** 295/303 vật thể nóng ở GT, nên precision gần như bằng tỉ lệ nền (~0.98) và không mang thông tin. Recall và F1 mới phân biệt được model.
- **bike:** chỉ 5 vật thể nóng ở GT, nên precision/recall/F1 không ổn định (CI rộng [0, 0.8]); không kết luận.
- B0 sẽ được thêm sau B0_N152: hàng đợi tự chạy `p6_objects_v2.py --with-b0` (1 luồng, IDLE) → `cpu\objects_v2_b0`.

## 4. night152-clean, sơ bộ từ eval CPU phiên 1 (chưa có B0) [M]
Pearson ở 256 px, night152 (n = 152) → night152-clean (n = 98):

| model | night152 | clean |
|---|---|---|
| ThermalGen | 0.568 | 0.546 |
| TherA NIGHT + dk | 0.325 | 0.322 |
| VLM night + dk | 0.450 | 0.466 |

- ThermalGen giảm ở tập clean. Điều này khớp với giả thuyết rò rỉ khung hình kề: ThermalGen đã thấy MSRS-train. Chưa có CI cho phép so sánh không ghép cặp này [H].
- Bảng đầy đủ và paired B0 − mỗi model ở phần AUTO (D5).

## 5. Hàng đợi phiên 2
- **Khởi động:** 11:22, `run_p6.ps1 -Until "2026-11-12T17:00" -Stages "E1,E7,B0_N152,E2" -Session P2`. Process độc lập, PID trong `P6\logs\queue_pid.txt`.
- **ETA ước tính lúc 11:30** [H]:
  - E1: 2000 → 4000, monitor 3000/4000, select 4000. Xong khoảng 12:30.
  - E7: 4000 bước × ~1.50 s, cộng val/monitor. Train xong khoảng 14:40; select 4000 (chuẩn) cùng aux khởi tạo tối khoảng 15:15.
  - B0_N152: 152 ảnh × ~31 s ≈ 80 phút, sau đó 4 lần eval GPU (256/480 × full/clean). Khoảng 16:45. Nếu E7 chậm hơn ước tính thì gen dừng ở ảnh hiện tại và phiên sau resume bằng `--skip-existing`.
  - E2 (DoRA): gần như chắc chắn **không còn chỗ** trước 16:54 (cần ≥ 1 đoạn 500 bước ~12 phút). Sẽ chạy ở phiên 3.
  - Đóng gói 16:54–17:00.
- **Chính sách:** monitor val12 mỗi 1000 bước; select val30 chỉ ở 4000; không eval EMA (D2, D3). Phiên 1 có sẵn select 2000 của E1 thì vẫn giữ.

## 6. Vận hành
- **Trạng thái:** `P4\P6\status.json` (5 phút). Mốc: `P6\logs\p6_phases.txt`. Cảnh báo: `P6\logs\warnings.txt`.
- **Resume:** `powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\run_p6.ps1 -Until "<yyyy-MM-ddTHH:mm>" -Stages "E7,B0_N152,E2" -Session P3`. Stage đã `.DONE` sẽ được bỏ qua; train resume từ `ckpt\state.pt`.
- **Hủy:** `taskkill /PID <queue_pid.txt> /T /F`.
- **Code mới / đổi ở phiên 2** (bản phiên 1 giữ dạng `*_P1.*`):
  - `run_p6.ps1`: thêm stage B0_N152, chính sách D2/D3, select aux cho E7, `-Session`, `-WaitPid`, sửa status.
  - `thera_infer_lora.py`: thêm `--e7-dark-init`.
  - `p6_post.py`: tag darkinit ghi vào `select_aux.csv`.
  - `pack_p6.py`: thêm paired D4/D5, C1, C2, de-dup zip.
  - `plot_runs.py`: thêm hình `compare_bands_B0_E1_E7`.
  - File mới: `p6_paired.py`, `p6_c1_hashes.py`, `p6_objects_v2.py`.


---
## AUTO: trạng thái lúc đóng gói (2026-11-12 16:44)

```json
{
    "updated":  "2026-11-12T16:41:37",
    "until":  "2026-11-12T17:00",
    "stages":  "E1,E7,B0_N152,E2",
    "stage":  "B0_N152",
    "phase":  "eval_night152",
    "phase_info":  {
                       "phase":  "eval_night152",
                       "until":  "2026-11-12T17:00",
                       "since":  "2026-11-12T16:33:32",
                       "stage":  "B0_N152"
                   },
    "vram_total_now_MiB":  1807,
    "vram_total_peak_MiB":  6987,
    "py_shared_now_MiB":  78,
    "py_shared_peak_MiB":  78,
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

- **E2**: bước 0/?, chưa xong; s/bước (đoạn cuối) nan; GPU tổng max khi train None MiB; torch reserved 0 MiB; clip_frac None

monitor.csv (E2):

_(none)_

select.csv (E2):

_(none)_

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

### Số liệu R1 của B0 (đã quyết ở D2: N = 4000, xem DECISIONS.md)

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

select_aux.csv (E7, ablation phụ, KHÔNG dùng cho luật chọn):

| step | weights | pearson | hot_frac | hot_precision | false_hot_per_img | dists | psnr | ssim | mean_int | kid |
|---|---|---|---|---|---|---|---|---|---|---|
| 4000 | lora_darkini | 0.455726 | 0.527643 | 0.561241 | 3.800000 | 0.277649 | 23.490824 | 0.441074 | 8.955668 | 0.032356 |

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

**E7@4000 khởi tạo tối (aux) − E7@4000 khởi tạo chuẩn**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | +0.0019 | [-0.0337, +0.0351] | 0.50 | CI contains 0 |
| hot_frac | 30 | +0.0080 | [-0.0359, +0.0509] | 0.23 | CI contains 0 |
| hot_precision | 28 | -0.0047 | [-0.0825, +0.0760] | 0.54 | CI contains 0 |
| false_hot_per_img | 30 | -0.2667 | [-1.3342, +0.8000] | 0.43 | CI contains 0 |
| dists | 30 | +0.0295 | [+0.0023, +0.0573] | 0.57 | worse |
| lpips | 30 | -0.0217 | [-0.0588, +0.0156] | 0.40 | CI contains 0 |
| psnr | 30 | +3.4337 | [+1.9183, +4.9811] | 0.70 | better |
| ssim | 30 | -0.1131 | [-0.1794, -0.0440] | 0.27 | worse |
| mean_int | 30 | -21.7926 | [-27.0908, -17.6078] | 0.00 |  |

**E7@4000 khởi tạo tối (aux) − B0@4000**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 30 | -0.0110 | [-0.0443, +0.0273] | 0.30 | CI contains 0 |
| hot_frac | 30 | +0.0077 | [-0.0510, +0.0688] | 0.33 | CI contains 0 |
| hot_precision | 30 | -0.0173 | [-0.0932, +0.0543] | 0.53 | CI contains 0 |
| false_hot_per_img | 30 | +0.1000 | [-0.8000, +1.0008] | 0.43 | CI contains 0 |
| dists | 30 | +0.0468 | [+0.0249, +0.0688] | 0.80 | worse |
| lpips | 30 | +0.0074 | [-0.0170, +0.0322] | 0.60 | CI contains 0 |
| psnr | 30 | +0.7860 | [-0.1826, +1.7867] | 0.57 | CI contains 0 |
| ssim | 30 | -0.1803 | [-0.2251, -0.1321] | 0.13 | worse |
| mean_int | 30 | -10.9524 | [-12.6731, -9.4643] | 0.00 |  |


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

### night152 @ 480 px (n = 152)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| B0_s6000 | 22.162 | 0.6210 | 0.3542 | 0.2398 | 0.0224 | 0.4668 | 0.4916 | 0.5221 | 9.21 |
| ThermalGen | 25.720 | 0.7491 | 0.3402 | 0.2147 | 0.0190 | 0.5640 | 0.5069 | 0.5602 | 5.78 |
| TherA_NIGHT_darkinit | 21.243 | 0.5634 | 0.4191 | 0.2607 | 0.0475 | 0.3174 | 0.3910 | 0.4139 | 19.66 |
| TherA_VLM4b_night_darkinit | 23.426 | 0.6233 | 0.3487 | 0.2298 | 0.0174 | 0.4412 | 0.4947 | 0.4736 | 14.33 |

**night152 @ 480: B0 s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.1494 | [+0.1272, +0.1735] | 0.91 | better |
| hot_frac | 152 | +0.1006 | [+0.0750, +0.1269] | 0.64 | better |
| hot_precision | 149 | +0.1073 | [+0.0789, +0.1375] | 0.75 | better |
| false_hot_per_img | 152 | -10.4539 | [-12.1120, -8.7696] | 0.14 | better |
| dists | 152 | -0.0209 | [-0.0266, -0.0156] | 0.27 | better |
| lpips | 152 | -0.0649 | [-0.0768, -0.0536] | 0.12 | better |
| psnr | 152 | +0.9193 | [+0.4359, +1.4333] | 0.64 | better |
| ssim | 152 | +0.0576 | [+0.0438, +0.0724] | 0.76 | better |
| mean_int | 152 | -3.3027 | [-5.3393, -1.5367] | 0.44 |  |

**night152 @ 480: B0 s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | +0.0256 | [+0.0084, +0.0419] | 0.67 | better |
| hot_frac | 152 | -0.0031 | [-0.0316, +0.0233] | 0.38 | CI contains 0 |
| hot_precision | 152 | +0.0485 | [+0.0194, +0.0802] | 0.62 | better |
| false_hot_per_img | 152 | -5.1184 | [-6.1844, -3.9868] | 0.21 | better |
| dists | 152 | +0.0100 | [+0.0056, +0.0145] | 0.61 | worse |
| lpips | 152 | +0.0055 | [-0.0023, +0.0133] | 0.53 | CI contains 0 |
| psnr | 152 | -1.2639 | [-1.6050, -0.9585] | 0.29 | worse |
| ssim | 152 | -0.0024 | [-0.0116, +0.0068] | 0.51 | CI contains 0 |
| mean_int | 152 | +3.5103 | [+2.7216, +4.3236] | 0.75 |  |

**night152 @ 480: B0 s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 152 | -0.0971 | [-0.1245, -0.0687] | 0.28 | worse |
| hot_frac | 152 | -0.0154 | [-0.0525, +0.0179] | 0.41 | CI contains 0 |
| hot_precision | 152 | -0.0381 | [-0.0746, -0.0035] | 0.38 | worse |
| false_hot_per_img | 152 | +3.4276 | [+2.6446, +4.2303] | 0.72 | worse |
| dists | 152 | +0.0251 | [+0.0182, +0.0320] | 0.70 | worse |
| lpips | 152 | +0.0139 | [+0.0029, +0.0253] | 0.55 | worse |
| psnr | 152 | -3.5581 | [-4.0033, -3.1402] | 0.07 | worse |
| ssim | 152 | -0.1281 | [-0.1398, -0.1170] | 0.03 | worse |
| mean_int | 152 | +2.3209 | [+1.3041, +3.3505] | 0.68 |  |

### night152-clean @ 480 px (n = 98)

| model | PSNR | SSIM | LPIPS | DISTS | KID | pearson | hot_frac | hot_precision | false_hot/img |
|---|---|---|---|---|---|---|---|---|---|
| B0_s6000 | 22.291 | 0.6322 | 0.3508 | 0.2396 | 0.0226 | 0.4781 | 0.4720 | 0.5195 | 8.80 |
| ThermalGen | 25.794 | 0.7471 | 0.3422 | 0.2195 | 0.0182 | 0.5425 | 0.4651 | 0.5244 | 6.23 |
| TherA_NIGHT_darkinit | 21.307 | 0.5735 | 0.4186 | 0.2617 | 0.0468 | 0.3147 | 0.3799 | 0.4113 | 19.27 |
| TherA_VLM4b_night_darkinit | 23.680 | 0.6356 | 0.3433 | 0.2279 | 0.0172 | 0.4575 | 0.5010 | 0.4731 | 13.76 |

**night152-clean @ 480: B0 s6000 − TherA_NIGHT_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.1634 | [+0.1323, +0.1980] | 0.91 | better |
| hot_frac | 98 | +0.0921 | [+0.0616, +0.1243] | 0.64 | better |
| hot_precision | 95 | +0.1067 | [+0.0678, +0.1434] | 0.75 | better |
| false_hot_per_img | 98 | -10.4694 | [-12.6837, -8.2653] | 0.16 | better |
| dists | 98 | -0.0220 | [-0.0297, -0.0150] | 0.29 | better |
| lpips | 98 | -0.0678 | [-0.0841, -0.0535] | 0.12 | better |
| psnr | 98 | +0.9832 | [+0.3206, +1.7037] | 0.61 | better |
| ssim | 98 | +0.0587 | [+0.0411, +0.0778] | 0.74 | better |
| mean_int | 98 | -4.0079 | [-6.5901, -1.6191] | 0.40 |  |

**night152-clean @ 480: B0 s6000 − TherA_VLM4b_night_darkinit**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | +0.0207 | [-0.0023, +0.0428] | 0.66 | CI contains 0 |
| hot_frac | 98 | -0.0290 | [-0.0679, +0.0074] | 0.30 | CI contains 0 |
| hot_precision | 98 | +0.0464 | [+0.0067, +0.0842] | 0.61 | better |
| false_hot_per_img | 98 | -4.9592 | [-6.2247, -3.6735] | 0.22 | better |
| dists | 98 | +0.0118 | [+0.0057, +0.0174] | 0.63 | worse |
| lpips | 98 | +0.0075 | [-0.0023, +0.0170] | 0.54 | CI contains 0 |
| psnr | 98 | -1.3889 | [-1.8099, -0.9815] | 0.24 | worse |
| ssim | 98 | -0.0034 | [-0.0145, +0.0078] | 0.49 | CI contains 0 |
| mean_int | 98 | +3.4962 | [+2.5284, +4.4715] | 0.74 |  |

**night152-clean @ 480: B0 s6000 − ThermalGen**

| metric | n | mean Δ | 95% CI | frac Δ>0 | đọc (theo hướng tốt của metric) |
|---|---|---|---|---|---|
| pearson | 98 | -0.0643 | [-0.0967, -0.0307] | 0.35 | worse |
| hot_frac | 98 | +0.0070 | [-0.0314, +0.0480] | 0.43 | CI contains 0 |
| hot_precision | 98 | -0.0048 | [-0.0474, +0.0393] | 0.42 | CI contains 0 |
| false_hot_per_img | 98 | +2.5612 | [+1.5918, +3.4798] | 0.66 | worse |
| dists | 98 | +0.0201 | [+0.0111, +0.0287] | 0.65 | worse |
| lpips | 98 | +0.0086 | [-0.0051, +0.0228] | 0.50 | CI contains 0 |
| psnr | 98 | -3.5031 | [-4.0758, -2.9415] | 0.09 | worse |
| ssim | 98 | -0.1149 | [-0.1286, -0.1007] | 0.04 | worse |
| mean_int | 98 | +3.0304 | [+1.8918, +4.1923] | 0.67 |  |


### C1: local weights vs HuggingFace published hashes

Checked 46 local files present in the 4 repos (21 LFS by sha256, 25 small files by git blob sha1). **Mismatches: 0**. Nothing was re-downloaded.

| target | repo | local revision | hub revision checked |
|---|---|---|---|
| TherA weights | donkeymouse/TherA | f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8 | f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8 |
| ThermalGen L/2 | xjh19972/ThermalGen-L-2 | a57367b490e6dd0eacbd415cd8594b601ca259fe | a57367b490e6dd0eacbd415cd8594b601ca259fe |
| LLaVA-1.5-7B base (vlm_venv) | liuhaotian/llava-v1.5-7b | 4481d270cc22fd5c4d1bb5df129622006ccd9234 | 4481d270cc22fd5c4d1bb5df129622006ccd9234 |
| CLIP ViT-L/14-336 (vlm_venv) | openai/clip-vit-large-patch14-336 | ce19dc912ca5cd21c8a653c79e251e808ccabcd1 | ce19dc912ca5cd21c8a653c79e251e808ccabcd1 |

| target | file | kind | size | match | sha256 (hub, first 16) |
|---|---|---|---|---|---|
| TherA weights | TherA_VLM/adapter_model.safetensors | lfs | 639692768 | OK | 21f96c50decc0f76 |
| TherA weights | TherA_VLM/non_lora_trainables.bin | lfs | 41961648 | OK | 979863c78fadcd4e |
| TherA weights | merged_models/adapter/diffusion_pytorch_model.safetensors | lfs | 915681856 | OK | 1f40a5f5b7af3ceb |
| TherA weights | merged_models/unet/diffusion_pytorch_model.safetensors | lfs | 3438167536 | OK | ef1ec228433e129b |
| TherA weights | model.pt | lfs | 4354051686 | OK | d2a7eb5ff9e68b06 |
| TherA weights | palettes/CLOUDY.pt | lfs | 4875435 | OK | e7232c7abce01f7a |
| TherA weights | palettes/NIGHT.pt | lfs | 4883543 | OK | 1f026fc28d34da83 |
| TherA weights | palettes/RAINY.pt | lfs | 4875435 | OK | 9720d68f05b95376 |
| TherA weights | palettes/SUNNY.pt | lfs | 4883543 | OK | 12ec1ad8495a790a |
| TherA weights | scheduler.pt | lfs | 1064 | OK | 7f4ebf0271e96020 |
| TherA weights | stable-diffusion/vae/diffusion_pytorch_model.bin | lfs | 334707217 | OK | 1b134cded8eb78b1 |
| TherA weights | stable-diffusion/vae/diffusion_pytorch_model.fp16.bin | lfs | 167405651 | OK | b7643b3e40b9f128 |
| TherA weights | stable-diffusion/vae/diffusion_pytorch_model.fp16.safetensors | lfs | 167335342 | OK | 4fbcf0ebe55a0984 |
| TherA weights | stable-diffusion/vae/diffusion_pytorch_model.safetensors | lfs | 334643276 | OK | a2b5134f4dbc140d |
| TherA weights | unet_ema.pt | lfs | 3438412104 | OK | aee6d9d8a23be2a7 |
| ThermalGen L/2 | model.safetensors | lfs | 3206042112 | OK | fe205a8c2e62f941 |
| LLaVA-1.5-7B base (vlm_venv) | mm_projector.bin | lfs | 41961085 | OK | be33a3b477e09183 |
| LLaVA-1.5-7B base (vlm_venv) | pytorch_model-00001-of-00002.bin | lfs | 9976634558 | OK | 492fdfa63cf31409 |
| LLaVA-1.5-7B base (vlm_venv) | pytorch_model-00002-of-00002.bin | lfs | 3542276251 | OK | c0eb94eb3fa578a4 |
| LLaVA-1.5-7B base (vlm_venv) | tokenizer.model | lfs | 499723 | OK | 9e556afd44213b6b |
| CLIP ViT-L/14-336 (vlm_venv) | pytorch_model.bin | lfs | 1711974081 | OK | c6032c2e0caae3dc |

LFS files of the repo not present locally (not used): openai/clip-vit-large-patch14-336:tf_model.h5

### C2 (objects_v2)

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
| person | ThermalGen | 303 | 295 | 149 | 2 | 146 | 6 | 0.512 | 0.987 | 0.505 | 0.668 [0.613, 0.717] |
| person | TherA_NIGHT | 303 | 295 | 84 | 2 | 211 | 6 | 0.297 | 0.977 | 0.285 | 0.441 [0.369, 0.508] |
| person | TherA_NIGHT_darkinit | 303 | 295 | 114 | 2 | 181 | 6 | 0.396 | 0.983 | 0.386 | 0.555 [0.482, 0.620] |
| person | TherA_VLM4b_night_darkinit | 303 | 295 | 171 | 2 | 124 | 6 | 0.584 | 0.988 | 0.580 | 0.731 [0.685, 0.778] |
| bike | ThermalGen | 67 | 5 | 2 | 9 | 3 | 53 | 0.821 | 0.182 | 0.400 | 0.250 [0.000, 0.526] |
| bike | TherA_NIGHT | 67 | 5 | 3 | 4 | 2 | 58 | 0.910 | 0.429 | 0.600 | 0.500 [0.000, 0.800] |
| bike | TherA_NIGHT_darkinit | 67 | 5 | 3 | 9 | 2 | 53 | 0.836 | 0.250 | 0.600 | 0.353 [0.000, 0.667] |
| bike | TherA_VLM4b_night_darkinit | 67 | 5 | 3 | 12 | 2 | 50 | 0.791 | 0.200 | 0.600 | 0.300 [0.000, 0.522] |

##### night152-clean (n img = 98)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 66 | 34 | 21 | 9 | 13 | 23 | 0.667 | 0.700 | 0.618 | 0.656 [0.507, 0.781] |
| car | TherA_NIGHT | 66 | 34 | 15 | 3 | 19 | 29 | 0.667 | 0.833 | 0.441 | 0.577 [0.381, 0.727] |
| car | TherA_NIGHT_darkinit | 66 | 34 | 20 | 9 | 14 | 23 | 0.652 | 0.690 | 0.588 | 0.635 [0.491, 0.754] |
| car | TherA_VLM4b_night_darkinit | 66 | 34 | 24 | 7 | 10 | 25 | 0.742 | 0.774 | 0.706 | 0.738 [0.615, 0.845] |
| person | ThermalGen | 187 | 181 | 89 | 0 | 92 | 6 | 0.508 | 1.000 | 0.492 | 0.659 [0.591, 0.722] |
| person | TherA_NIGHT | 187 | 181 | 48 | 1 | 133 | 5 | 0.283 | 0.980 | 0.265 | 0.417 [0.327, 0.500] |
| person | TherA_NIGHT_darkinit | 187 | 181 | 64 | 1 | 117 | 5 | 0.369 | 0.985 | 0.354 | 0.520 [0.426, 0.604] |
| person | TherA_VLM4b_night_darkinit | 187 | 181 | 108 | 1 | 73 | 5 | 0.604 | 0.991 | 0.597 | 0.745 [0.694, 0.794] |
| bike | ThermalGen | 39 | 3 | 1 | 5 | 2 | 31 | 0.821 | 0.167 | 0.333 | 0.222 [0.000, 0.600] |
| bike | TherA_NIGHT | 39 | 3 | 2 | 2 | 1 | 34 | 0.923 | 0.500 | 0.667 | 0.571 [0.000, 1.000] |
| bike | TherA_NIGHT_darkinit | 39 | 3 | 2 | 5 | 1 | 31 | 0.846 | 0.286 | 0.667 | 0.400 [0.000, 0.750] |
| bike | TherA_VLM4b_night_darkinit | 39 | 3 | 2 | 7 | 1 | 29 | 0.795 | 0.222 | 0.667 | 0.333 [0.000, 0.625] |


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
 "samples": 3475,
 "total_peak_MiB": 6987,
 "py_shared_peak_MiB": 78,
 "n_shared_gt128": 0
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
2026-11-12 12:33:05 WARN browser running before train E7 (chromex12,msedgex7) - continuing (warn-only rule)
2026-11-12 12:33:05 start train E7 0->1000 / 4000 (--zt-snr --prediction-type v_prediction --lora-conv)
2026-11-12 13:03:35 end   train E7 ->1000: 1.537 s/step, torch reserved 3,388 MiB, gpu used max 4,575 MiB, loss first/last50 1.4319/0.3517
2026-11-12 13:03:35 WARN browser running before gen E7 mon (chromex12,msedgex7) - continuing (warn-only rule)
2026-11-12 13:03:35 start gen E7 mon step_1000.pt -> W:\RGB2Thermal\P4\P6\runs\E7\gen\monitor_1000
2026-11-12 13:05:42 end   gen E7 mon: 12 img, 127 s
2026-11-12 13:05:42 start eval E7 mon -> W:\RGB2Thermal\P4\P6\runs\E7\eval\monitor_1000
2026-11-12 13:05:50 end   eval E7 mon
2026-11-12 13:05:50 WARN browser running before train E7 (chromex11,msedgex7) - continuing (warn-only rule)
2026-11-12 13:05:50 start train E7 1000->2000 / 4000 (--zt-snr --prediction-type v_prediction --lora-conv)
2026-11-12 13:35:21 end   train E7 ->2000: 1.536 s/step, torch reserved 3,316 MiB, gpu used max 4,575 MiB, loss first/last50 1.4319/0.3375
2026-11-12 13:35:21 WARN browser running before gen E7 mon (chromex11,msedgex7) - continuing (warn-only rule)
2026-11-12 13:35:21 start gen E7 mon step_2000.pt -> W:\RGB2Thermal\P4\P6\runs\E7\gen\monitor_2000
2026-11-12 13:37:28 end   gen E7 mon: 12 img, 127 s
2026-11-12 13:37:28 start eval E7 mon -> W:\RGB2Thermal\P4\P6\runs\E7\eval\monitor_2000
2026-11-12 13:37:36 end   eval E7 mon
2026-11-12 13:37:37 WARN browser running before train E7 (chromex11,msedgex7) - continuing (warn-only rule)
2026-11-12 13:37:37 start train E7 2000->3000 / 4000 (--zt-snr --prediction-type v_prediction --lora-conv)
2026-11-12 14:07:08 end   train E7 ->3000: 1.536 s/step, torch reserved 3,316 MiB, gpu used max 4,575 MiB, loss first/last50 1.4319/0.3314
2026-11-12 14:07:08 WARN browser running before gen E7 mon (chromex11,msedgex7) - continuing (warn-only rule)
2026-11-12 14:07:08 start gen E7 mon step_3000.pt -> W:\RGB2Thermal\P4\P6\runs\E7\gen\monitor_3000
2026-11-12 14:09:15 end   gen E7 mon: 12 img, 127 s
2026-11-12 14:09:15 start eval E7 mon -> W:\RGB2Thermal\P4\P6\runs\E7\eval\monitor_3000
2026-11-12 14:09:23 end   eval E7 mon
2026-11-12 14:09:23 WARN browser running before train E7 (chromex11,msedgex7) - continuing (warn-only rule)
2026-11-12 14:09:23 start train E7 3000->4000 / 4000 (--zt-snr --prediction-type v_prediction --lora-conv)
2026-11-12 14:38:49 end   train E7 ->4000: 1.535 s/step, torch reserved 3,316 MiB, gpu used max 4,575 MiB, loss first/last50 1.4319/0.3363
2026-11-12 14:38:49 WARN browser running before gen E7 mon (chromex11,msedgex7) - continuing (warn-only rule)
2026-11-12 14:38:49 start gen E7 mon step_4000.pt -> W:\RGB2Thermal\P4\P6\runs\E7\gen\monitor_4000
2026-11-12 14:40:56 end   gen E7 mon: 12 img, 128 s
2026-11-12 14:40:56 start eval E7 mon -> W:\RGB2Thermal\P4\P6\runs\E7\eval\monitor_4000
2026-11-12 14:41:04 end   eval E7 mon
2026-11-12 14:41:05 WARN browser running before gen E7 sel (chromex11,msedgex7) - continuing (warn-only rule)
2026-11-12 14:41:05 start gen E7 sel step_4000.pt -> W:\RGB2Thermal\P4\P6\runs\E7\gen\select_4000
2026-11-12 14:57:57 end   gen E7 sel: 30 img, 1,012 s
2026-11-12 14:57:57 start eval E7 sel -> W:\RGB2Thermal\P4\P6\runs\E7\eval\select_4000
2026-11-12 14:58:20 end   eval E7 sel
2026-11-12 14:58:20 WARN browser running before gen E7 sel (chromex12,msedgex7) - continuing (warn-only rule)
2026-11-12 14:58:20 start gen E7 sel step_4000.pt -> W:\RGB2Thermal\P4\P6\runs\E7\gen\select_4000_darkinit
2026-11-12 15:15:12 end   gen E7 sel: 30 img, 1,012 s
2026-11-12 15:15:12 start eval E7 sel -> W:\RGB2Thermal\P4\P6\runs\E7\eval\select_4000_darkinit
2026-11-12 15:15:35 end   eval E7 sel
2026-11-12 15:15:35 E7 best = step 4000 lora (val30 pearson 0.4538, hot_frac 0.5197)
2026-11-12 15:15:35 === stage B0_N152 (night152 report, B0 step 6000)
2026-11-12 15:15:35 WARN browser running before gen B0_N152 (chromex11,msedgex7) - continuing (warn-only rule)
2026-11-12 15:15:35 start gen B0_N152 step_6000.pt -> W:\RGB2Thermal\P4\P6\n152\B0_s6000\pred
2026-11-12 16:33:32 end   gen B0_N152: 152 img, 4,677 s
2026-11-12 16:33:32 start eval B0_N152 full 256px -> W:\RGB2Thermal\P4\P6\n152\B0_s6000\eval_full_256
2026-11-12 16:35:22 end   eval B0_N152 full 256px
2026-11-12 16:35:22 start eval B0_N152 full 480px -> W:\RGB2Thermal\P4\P6\n152\B0_s6000\eval_full_480
2026-11-12 16:39:47 end   eval B0_N152 full 480px
2026-11-12 16:39:47 start eval B0_N152 clean 256px -> W:\RGB2Thermal\P4\P6\n152\B0_s6000\eval_clean_256
2026-11-12 16:41:02 end   eval B0_N152 clean 256px
2026-11-12 16:41:02 start eval B0_N152 clean 480px -> W:\RGB2Thermal\P4\P6\n152\B0_s6000\eval_clean_480
2026-11-12 16:43:57 end   eval B0_N152 clean 480px
2026-11-12 16:43:57 C2 objects v2 (+B0) started on CPU, IDLE, pid 10484
2026-11-12 16:43:58 === stage E2 (DoRA, 4000 steps)
2026-11-12 16:43:58 deadline: E2 stays at step 0 (no 500-step segment fits, 602 s left)
2026-11-12 16:43:58 stage E2 not finished (deadline)
2026-11-12 16:43:58 start pack
```

### Hình

- `figures/B0_dW.png` (+ .pdf)
- `figures/B0_gradnorm_lr.png` (+ .pdf)
- `figures/B0_monitor.png` (+ .pdf)
- `figures/B0_train_bands.png` (+ .pdf)
- `figures/B0_train_loss.png` (+ .pdf)
- `figures/B0_val_loss.png` (+ .pdf)
- `figures/compare_bands_B0_E1_E7.png` (+ .pdf)
- `figures/compare_runs.png` (+ .pdf)
- `figures/E1_dW.png` (+ .pdf)
- `figures/E1_gradnorm_lr.png` (+ .pdf)
- `figures/E1_monitor.png` (+ .pdf)
- `figures/E1_train_bands.png` (+ .pdf)
- `figures/E1_train_loss.png` (+ .pdf)
- `figures/E1_val_loss.png` (+ .pdf)
- `figures/E7_dW.png` (+ .pdf)
- `figures/E7_gradnorm_lr.png` (+ .pdf)
- `figures/E7_monitor.png` (+ .pdf)
- `figures/E7_train_bands.png` (+ .pdf)
- `figures/E7_train_loss.png` (+ .pdf)
- `figures/E7_val_loss.png` (+ .pdf)