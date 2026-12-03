# P1 REPORT — Phase 5, thứ 4 28/10/2026

Phạm vi tối nay: P1 bước 1–5 và PF bước 1–2. Không làm P2, P3, P4, PF 3–6. Nhãn: [M] = đo hoặc kiểm tra trực tiếp, [H] = suy luận.

## 0. Tóm tắt trạng thái
| Bước | Trạng thái |
|---|---|
| 1. Audit TherA train | **Xong**: `P5\AUDIT_THERA_TRAIN.md` |
| 2. Data split | **Xong**: train_night 517 · val30_night 30 · train_day 536, 0 stem trùng test |
| 3. Evaluator v2 | **Xong** trên CPU: cột tất định khớp CP3 chính xác; cột mới khớp hotfrac chính xác; LPIPS/DISTS/MS-SSIM/KID lệch ≤ 7e-5 vì CPU ≠ CUDA. Lần chạy lại trên CUDA nằm trong job GPU |
| 4 / PF 1–2. Fusion code + test 5 ảnh | **Xong**: `fuse.py`, self-test đạt, strip 5 ảnh |
| 5. Job GPU (TG + TherA val30 + probe palette) | **CHƯA CHẠY**: **Chrome đang mở** (16–18 process lúc 14:22, 14:38, 14:40). Theo yêu cầu, tôi dừng và **không** tự tắt trình duyệt. Script đã sẵn, xem mục 5 |

## 1. Audit (chi tiết trong `AUDIT_THERA_TRAIN.md`)
- **Không LoRA-finetune được bằng code có sẵn.** [M]
  - `train_vlm_guided_ip2p.py` là biến thể kiểu MGIE (CLIP text + EditMapper + IMG token, cần deepspeed và wandb), không sinh ra checkpoint có dạng `{'unet','llava_adapter'}` như model phát hành.
  - Trainer dùng `frozen_vlm_ip2p_cached_dataset.py`, tức là đúng định dạng input của model phát hành, thì không có trong repo.
- **Model phát hành** [M]:
  - UNet SD-1.x 8 kênh, **full fine-tune** (859.5M tham số, không LoRA), 44 436 bước, 80 epoch.
  - **Adapter frozen**: giống hệt từng giá trị với `merged_models\adapter`.
  - Có EMA nhưng inference không dùng.
- **Objective** [M/H]:
  - ε-prediction, MSE, DDPM 1000 bước. Input `cat[z_t(TIR), z(RGB)]`. Có lẽ train ở 256 px.
  - Null ở CFG: token sau adapter → 0, và RGB latent → 0.
  - Xác suất dropout không có trong code; đề xuất 5/5/5 [H].
- **Palette:** 2-D `(596|595, 4096)` fp16. Hiện chỉ có 4 file: CLOUDY, NIGHT, RAINY, SUNNY. [M]
- **Trainer tối thiểu:** import `infer_custom.load_models` rồi dùng `unet.add_adapter(LoraConfig)` (đã chạy thử OK với peft 0.21.2 / diffusers 0.42.0). Cùng một vòng lặp phục vụ được cả 2b (palette học) lẫn P3 (LoRA).
- **Thiếu:** `bitsandbytes` (8-bit AdamW, LLaVA 4-bit) và weights base **LLaVA-1.5-7B** (cần cho 2c, khoảng 14 GB). transformers 5.20 có thể không tương thích với code LLaVA cũ [H].

## 2. Data split (`P5\C1\`)
- Nguồn: `W:\RGB2Thermal\ThermalGen\datasets_raw\MSRS\train\{vi,ir}`, gồm 1083 cặp: 547 N, 536 D, 0 ảnh không có hậu tố. [M]
- `thera_pid_kit\make_splits_p5.py` tạo `P5\C1\splits\{val30_night,train_night,train_day}.txt` và `splits.json`. Sau đó chạy `prep_c1.py --names-file` (không sửa) cho từng tập. Cùng center-crop 480×480 như test.

| Tập | n | Ghi chú |
|---|---|---|
| `P5\C1\val30_night` | **30** | Uniform-index trên 547 stem N đã sort, cùng công thức với night30 của prep_c1. Cố định, danh sách trong `splits.json` |
| `P5\C1\train_night` | **517** | = 547 − val30 |
| `P5\C1\train_day` | **536** | |

- Kiểm tra [M]:
  - 0 stem trùng với 361 stem test (`C1\msrs\rgb_all`).
  - train_night và val30 rời nhau.
  - prep_c1 báo `missing=0`, không có cảnh báo lệch size.
- **⚠ Caveat lớn [M]:** `ThermalGen\configs\datasets\MSRS.yml` có `train: MSRS/train`, nghĩa là **val30_night (và cả train_night) nằm trong tập train của ThermalGen**. Hệ quả:
  - Số của ThermalGen trên val30 sẽ **lạc quan** so với test.
  - PF bước 3 dùng F0 = ThermalGen làm mốc ràng buộc (pearson ≥ F0 − 0.02, leak ≤ F0 + 0.01) và chọn tham số trên val30. Điều này có thể **nghiêng về phía ít dùng TherA hơn** mức tối ưu trên test.
  - So sánh LoRA_night với ThermalGen trên val30 (P3/P4) **không công bằng** với LoRA; chỉ night182 là công bằng.
  - TherA (R2T2) có chứa MSRS hay không: **chưa rõ** [H].
- **Lưu ý tên thư mục:** `prep_c1.py` tự sinh `rgb_night30\` bên trong **mỗi** thư mục split, cùng `rgb_day\`/`rgb_night\`. `P5\C1\train_night\rgb_night30` là 30 ảnh của **train**, **không phải** val30. Val30 là `P5\C1\val30_night\rgb_all` (và `\ir_all`). Tôi không xóa các thư mục này, chỉ ghi chú ở đây.
- Thêm một rủi ro [H], chưa kiểm tra: MSRS train và test có thể chứa các frame liền kề của cùng một chuỗi. Stem không trùng không đảm bảo cảnh không trùng.

## 3. Evaluator v2 (`thera_pid_kit\diag_eval_v2.py`)
- Là `diag_eval.py` (giữ nguyên toàn bộ cột cũ, baseline, oracle hist, pair) cộng thêm 7 cột **copy nguyên hàm** từ `from_claude\diag_eval_claude_v1_hotfrac.py`: `pearson, spearman, mef1_stretch, hot_frac, hot_z_med, rgb_likeness, ssim_s`.
- Thêm cho bảng palette: `mean_int` (trùng định nghĩa với hotfrac) và **`road_ratio` = mean(28% số hàng dưới cùng)/p99(ảnh)**. Cách hiểu "đáy 28% ảnh / p99" này là của tôi [H]; nếu ý bạn khác thì sửa một dòng `road_ratio()`.
- Khác biệt nhỏ:
  - `mef1_stretch` dùng `--tol`. hotfrac cứng tol = 2 = mặc định, nên khớp.
  - Hằng số pixel (blob ≥ 15 px, vòng 15×15, σ = 1.5) **không** scale theo `--size 480`.
  - Pair metrics có thêm các cột mới. Thêm `--no-kid` để sweep nhanh.
- **Kiểm chứng trên night30 cũ** (`check_eval_v2.py`, kết quả ở `P5\results\eval_v2_check\`; lần chạm test được ghi vào `TEST_LOG.md`):

| So sánh | Cột | max abs diff (từng ảnh) | Kết quả |
|---|---|---|---|
| v2 với CP3 `results\diag_night30_enh` (9 model × 30 ảnh) | psnr, ssim, mef1, c_kept/leak/hall/lost, c_n_*, pcc, mean_gap, ssim_hist, mef1_hist | **0** | khớp |
| | gmsd | 6e-8 | khớp |
| | lpips / ms_ssim / dists / dists_hist | 6.4e-5 / 5.2e-6 / 5.2e-5 / 6.9e-5 | lệch vì **CPU so với CUDA** (CP3 chạy CUDA; tôi buộc phải chạy CPU vì Chrome đang mở) |
| | KID | ≤ 8e-5 (BL_GTmean 7e-4) | như trên |
| v2 với hotfrac (5 model × 30 ảnh) | pearson, spearman, mef1_stretch, hot_frac, hot_z_med, rgb_likeness, ssim_s, mean_int | **0** | khớp chính xác |

  Bản hotfrac import `struct_eval` từ thư mục của chính nó, nên tôi chạy với `PYTHONPATH=thera_pid_kit` và không sửa file. Stage `evalcheck` của job GPU sẽ chạy lại phần so với CP3 trên CUDA (ra `v2_night30_cuda\check.json`).
- Trích số v2 trên night30 (256 px, CPU): ThermalGen pearson 0.558 · mef1_stretch 0.660 · hot_frac 0.551 · leak 0.097. TherA pearson 0.082 · 0.584 · 0.345 · 0.131. BL_RGBgray pearson 0.080 · 0.428 · 0.271 · 0.356. [M]

## 4. Fusion (PF 1–2): `thera_pid_kit\fuse.py`, `fuse_strip.py`
- TG (256) luôn được upsample bằng PIL bicubic lên 480. Toàn bộ tính toán dùng float [0,1], output PNG L 480×480, cùng stem. Ghi `_params.json` và `_fuse_log.jsonl` (clip_frac, τ, gate_frac). Có `--skip-existing` và `--names-dir`.
- Các method:
  - **F0:** chỉ upsample TG.
  - **F1/F2:** guided filter He et al. (box, `--r`, `--eps`). a = cov/(var + eps) **được phép âm**, nên vùng TherA đảo cực vẫn ánh xạ về tông của TG.
  - **F3:** Laplacian pyramid 4 mức Gauss (480/240/120/60), tức 3 band chi tiết cộng residual. Residual lấy từ TG; mỗi band = (1−w)·TG + w·TherA′, với TherA′ đã chuẩn hóa mean/std theo TG từng ảnh.
  - **F4:** như F3, nhưng band TherA chỉ dùng tại vùng |∇ GaussBlur(TG, σ = 2)| > τ = percentile `--tau-pct`. Mask được area-downsample theo từng band.
- Những chỗ tôi phải tự chọn vì spec chưa nói rõ [H]: "4 mức" hiểu là 4 mức Gauss (3 band); cách trộn band dùng w; σ của TG_blur = 2 px ở 480.
- **Self-test** [M]:
  - F0 = TG (0).
  - F3 với w = 0 cho lại TG (1e-17, pyramid tái tạo chính xác).
  - F4 với τ = p100 cho lại TG (1e-17).
  - GF(I = p, eps → 0) = p (4e-7).
  - F2 với guide **đảo cực** cho corr(q, TG) = +0.979, đúng như mong muốn.
- **Test 5 ảnh night30** (00004N, 00815N, 01020N, 01198N, 01376N), tham số mặc định r = 4, eps = 1e-3, w = 1, τ = p80. Ảnh: `P5\fusion\_test5\strip_TG_TherA_F0-F4.png`. Chỉ xem bằng mắt, **không tính metric với GT**.
  - Code chạy (0.1–0.2 s cho 5 ảnh). clip_frac của F4 < 0.4%, của F3 tới 1.4%.
  - **F1/F2 ở mặc định chủ yếu làm mờ TG** (người bị nhòe). Lý do: với ảnh tối, var cục bộ của guide nhỏ hơn hoặc bằng eps = 1e-3 nên a → 0, q → box-mean của TG. F2 giữ cấu trúc tốt hơn F1 một chút vì TherA có var lớn hơn RGB. Gợi ý: lưới eps cần cả 1e-4, như đã có trong kế hoạch.
  - **F3 (w = 1)** kéo nhiều texture TherA vào: vân mặt đường, mép nhà. Người bị mềm đi vì chi tiết cao tần của TG bị thay hết.
  - **F4** nằm giữa F0 và F3.
  - Đây chỉ là kiểm tra code. Chọn tham số để thứ 5, trên val30.

## 5. Job GPU qua đêm: CHƯA CHẠY (Chrome mở)
- Đã kiểm tra trình duyệt 3 lần: 14:22 (chrome×16), 14:38 (chrome×18), 14:40 (chrome×16). Tôi không tắt.
- Script đã sẵn sàng và resumable: `thera_pid_kit\run_p1_overnight.ps1`. Script **tự hủy (exit 2) nếu thấy trình duyệt**; đã thử lúc 14:40, hủy đúng, không có process GPU nào được khởi động.
- **Lệnh chạy** (sau khi đóng hết trình duyệt):
  ```
  powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\run_p1_overnight.ps1
  ```
- Các stage theo thứ tự (log: `P5\logs\p1_phases.txt`, `gpu_p1_*.csv` mỗi 2 s gồm VRAM và shared, `thera_p1.log`, `thermalgen_p1.log`, `eval_p1.log`):
  1. `evalcheck`: v2 trên night30 cũ bằng CUDA, cộng `check_eval_v2.py`. Mục đích là đóng điểm lệch CPU/CUDA ở mục 3.
  2. `tg`: ThermalGen L/2, Euler20, CFG 2, style MSRS, seed 42+i → `P5\runs\thermalgen_L2e20_val30N_s42`.
  3. `thera`: TherA DDIM100, 3.5/1.5, seed 42 per-image, chạy **NIGHT trước** rồi tới CLOUDY, RAINY, SUNNY → `P5\runs\thera_<PAL>_val30N_s42`.
     - `thera_NIGHT_val30N_s42` vừa là run "TherA (NIGHT)" vừa là thư mục NIGHT của probe. Cùng lệnh và seed nên không chạy hai lần.
     - Một palette lỗi thì vẫn chạy tiếp palette sau.
  4. `eval`: `diag_eval_v2` 256 px trên val30 → `P5\results\val30_p1\summary.md`, và `palette_table.md` (palette → mean_int, pearson, road_ratio, hot_frac, kèm mef1_stretch, leak, hot_z_med và tham chiếu GT).
- **ETA** [H, từ CP3: TherA khoảng 30.7 s/ảnh khi không bị tràn VRAM]: TG khoảng 1 phút; TherA 4 × (khoảng 1.5 phút load + 30 × 31 s) ≈ 68 phút; eval khoảng 5 phút. **Tổng khoảng 75 phút.** Peak VRAM dự kiến: torch 5.37 GB, dedicated của process khoảng 6.2 GB (CP3), dưới 6.5 GB.
- Chạy lại cùng lệnh là resume. Chạy riêng một stage: `-Stage evalcheck|tg|thera|eval`.

## 6. File mới / thay đổi
- **Mới trong `thera_pid_kit\`:** `make_splits_p5.py`, `diag_eval_v2.py`, `check_eval_v2.py`, `fuse.py`, `fuse_strip.py`, `palette_table_p5.py`, `run_p1_overnight.ps1`.
- **Không sửa:** `prep_c1.py`, `diag_eval.py`, `struct_eval.py`, `tg_infer_dir.py`, file nào trong TherA, file hotfrac, run hay result cũ.
- **`P5\`:**
  - `C1\{splits,val30_night,train_night,train_day}`
  - `results\eval_v2_check\{v2_night30,hotfrac_night30,check.txt}`
  - `fusion\_test5\{rgb5,F0..F4,strip_TG_TherA_F0-F4.png}`
  - `logs\{prep_c1_p5.log,p1_phases.txt}`
  - `AUDIT_THERA_TRAIN.md`, `TEST_LOG.md`, report này.

## 7. Quyết định (bạn chốt ngày 2026-10-28, khoảng 14:55)
1. **Split đánh giá** (vì ThermalGen đã train trên MSRS/train):
   - `val30_night`: **chỉ** dùng để chọn checkpoint palette/LoRA của TherA. **Không** so với ThermalGen trên val30. Vì vậy stage `tg` bị bỏ khỏi `run_p1_overnight.ps1 -Stage all`, và bảng eval val30 không còn dòng hay pair ThermalGen.
   - **dev = night30** (tập con của test, đã dùng ở CP3): dùng để chọn tham số fusion và cho mọi so sánh có ThermalGen trong lúc phát triển. Dùng lại output night182 của CP2, không chạy lại.
   - **report = night152** = night182 − night30: `C1\msrs\rgb_night152` + `C1\msrs\manifest_night152.json` (tạo bằng `make_night152.py`, không sửa `manifest_c1.json`). Số cuối của mọi cấu hình có ThermalGen hoặc fusion báo trên night152; night182 chỉ để nối với CP2.
2. **road_ratio**: giữ định nghĩa hiện tại (mean 28% hàng dưới / p99).
3. **Fusion**: chấp nhận pyramid 3 band + residual và σ = 2.
   - Guided filter: TG và guide **mỗi cái chuẩn hóa theo p1–p99 của chính ảnh đó** trước khi lọc, sau đó map ngược về thang của TG.
   - Lưới r ∈ {2,4,8}, eps ∈ {1e-4,1e-3,1e-2} trên ảnh đã chuẩn hóa.
   - Chọn tham số trên night30 (CPU) → `P5\fusion\selected_params.json`. **Chưa chạy night152.**
4. **2c**: tải nền base LLaVA-1.5-7B (đúng bản TherA cần) và cài bitsandbytes vào venv **riêng**. Chỉ tải và cài, chưa chạy. Quyết định 2c để tối thứ 5.
5. **Kéo 2b lên tối nay**: `thera_train_core.py` (dùng chung cho 2b và P3) + `learn_palette.py`. Thứ tự GPU: P1 → smoke 50 bước → nếu peak ≤ 6.5 GB thì chạy 2000 bước (checkpoint mỗi 250, eval val30 mỗi 500).

Kết quả thực hiện các quyết định này: `P5\P1b_REPORT.md`.
