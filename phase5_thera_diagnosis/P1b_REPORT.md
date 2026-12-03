# P1b REPORT — thực hiện quyết định 28/10 (P1 GPU, fusion dev, 2c prep, 2b)

Ngày 2026-10-28, 14:57 → 18:20 · RTX 5060 Ti 8 GB. **Trình duyệt: không có** ở mọi lần kiểm tra, từ 14:57 tới hết, kể cả ở mọi ranh giới stage. Không có lần tạm dừng nào.
Nhãn: [M] = đo hoặc kiểm tra trực tiếp, [H] = suy luận. Các quyết định được ghi ở `P1_REPORT.md` mục 7.

## 0. Tóm tắt
| Việc | Kết quả |
|---|---|
| Job P1 GPU | **Xong** 14:57–16:11, exit 0. Evaluator v2 trên CUDA khớp CP3 **tuyệt đối** (mọi cột, diff = 0). TherA × 4 palette trên val30 + bảng palette |
| Split dev/report | `C1\msrs\rgb_night152` (152 ảnh) + `manifest_night152.json`. TEST_LOG đã cập nhật |
| Fusion: chọn tham số trên dev (night30) | **Xong** → `P5\fusion\selected_params.json`. **Fusion gần như không thắng F0** (mục 3). Chưa chạy night152 |
| 2c prep | **Xong**: venv riêng `F:\RGB2Thermal_P5\vlm_venv` + base **liuhaotian/llava-v1.5-7b** + CLIP-336. Chưa chạy gì |
| 2b | Code xong (`thera_train_core.py`, `learn_palette.py`, `run_2b.ps1`). Smoke đạt (3.7 GB, 0.87 s/bước). 2000 bước xong. **Kết quả âm tính:** palette học làm ảnh TherA trắng xóa; không checkpoint nào hơn NIGHT (mục 5) |

## 1. Job P1 (`run_p1_overnight.ps1`, log `P5\logs\p1_phases.txt`, `gpu_p1_20261028_145742.csv`)
- **Đã sửa theo quyết định 1:** bỏ stage `tg` khỏi `-Stage all` (không chạy ThermalGen trên val30); bảng val30 không còn dòng hay pair ThermalGen. Thêm kiểm tra trình duyệt ở mọi ranh giới stage và trước mỗi palette (gặp trình duyệt thì exit 3).
- **evalcheck (CUDA)**: `diag_eval_v2` so với CP3 `diag_night30_enh`. **Toàn bộ 18 cột chung khớp với diff = 0** (lần chạy CPU trước còn lệch ~7e-5 ở LPIPS/DISTS). Cột mới khớp hotfrac với diff = 0. Kết quả: `P5\results\eval_v2_check\v2_night30_cuda\check.json`. [M]
- **TherA val30**, 4 palette (NIGHT, CLOUDY, RAINY, SUNNY), mỗi palette 30/30 ảnh:
  - Tốc độ: 36.2 / 35.7 / 35.7 / 35.7 s/ảnh. Torch peak 5372 MiB; dedicated của process tối đa 6176 MiB (≤ 6.5 GB); shared 142 MiB. [M]
  - **Không có trình duyệt mà vẫn bị chậm** theo đúng mẫu cũ: ảnh 1–2 khoảng 30 s, từ ảnh 3 khoảng 36.6 s, shared 78 → 142 MiB. Đây là bằng chứng thêm rằng hiện tượng chậm **không do Chrome**. Một lần ngược lại: TherA s2000 của 2b chạy 29.3 s/ảnh suốt cả run. [M]
- **Bảng palette** (`P5\results\val30_p1\palette_table.md`, n = 30, 256 px). GT: mean_int 18.8, road_ratio 0.197. Theo quyết định, không so với ThermalGen.

| palette | mean_int | pearson | road_ratio | hot_frac | mef1_stretch | leak |
|---|---|---|---|---|---|---|
| NIGHT | 75.1 | 0.062 [−0.009, 0.129] | 0.632 | 0.383 | **0.553** | 0.147 |
| CLOUDY | 80.8 | 0.008 | 0.501 | 0.341 | 0.522 | 0.141 |
| RAINY | 79.4 | **0.186** [0.112, 0.262] | **0.483** | **0.436** | 0.476 | 0.141 |
| SUNNY | 109.3 | 0.029 | 0.634 | 0.342 | 0.505 | 0.176 |
| BL_RGBgray | 27.7 | 0.086 | 0.253 | 0.357 | 0.425 | 0.352 |

  - Cả 4 palette đều sáng gấp 4–6 lần GT, và mặt đường đều "nóng" (road_ratio 0.48–0.63, trong khi GT là 0.20).
  - **RAINY** cho pearson và hot_frac cao nhất, road_ratio thấp nhất. Đổi lại mef1_stretch thấp nhất. NIGHT có mef1_stretch cao nhất.
  - CI của pearson giữa RAINY và NIGHT chỉ chồng nhau một chút. Paired delta chưa tính.

## 2. Split dev / report (quyết định 1)
- `thera_pid_kit\make_night152.py` tạo `C1\msrs\rgb_night152` (**152** ảnh = 182 − 30) và `C1\msrs\manifest_night152.json`. Script assert night30 ⊂ night182. `manifest_c1.json` không bị sửa. [M]
- `TEST_LOG.md` có thêm các mục #3 (evalcheck), #4 (tạo night152) và #5 (chọn fusion trên dev). night152 **chưa bị chạm**.

## 3. Fusion: chọn tham số trên dev = night30 (`select_fusion_p5.py`)
- **Code thay đổi theo quyết định 3** (`fuse.py`): F1/F2 dùng `guided_filter_norm`, tức TG và guide mỗi cái chia theo p1–p99 của chính nó (không clip), lọc, rồi map ngược về thang của TG. Self-test vẫn đạt (F2 với guide đảo cực cho corr = +0.979).
- **Cách chạy:** 27 cấu hình (F0; F1/F2 với r × eps 9 cấu hình mỗi loại; F3 với w; F4 với w × τ), input là output CP2 có sẵn (ThermalGen msrsN 256, TherA matched 480, RGB C1). `diag_eval_v2 --size 480 --tol 4 --no-kid --no-baselines`, CPU, 15:00–15:11.
- Kết quả: `P5\fusion\selection_table.md`, `selection_paired_dev.md`, `sel_night30\eval480\`.
- **Tiêu chí:** max mef1_stretch, với leak ≤ leak(F0) + 0.01 = 0.0656 và pearson ≥ pearson(F0) − 0.02 = 0.5337.

| method | được chọn | mef1_stretch | leak | pearson | hot_frac | DISTS |
|---|---|---|---|---|---|---|
| F0 tg_bicubic | – | 0.591 | 0.056 | 0.554 | 0.478 | 0.221 |
| F1 tg_guided_rgb | r = 2, eps = 1e-4 | 0.478 | 0.054 | 0.566 | 0.488 | 0.286 |
| F2 tg_guided_thera | r = 2, eps = 1e-4 | 0.496 | 0.048 | 0.565 | 0.488 | 0.279 |
| F3 laplacian | **không cấu hình nào đạt ràng buộc** (leak 0.067 / 0.078) | – | – | – | – | – |
| F4 gated | w = 1, τ = p90 | **0.600** | 0.056 | 0.573 | 0.477 | 0.230 |

**Paired delta trên dev** (bootstrap 95% CI) [M]:
- **F4 − F0:**
  - mef1_stretch +0.009 [−0.001, +0.020]: **không có ý nghĩa**.
  - pearson +0.020 [+0.010, +0.030]: có ý nghĩa.
  - DISTS +0.009 (tệ hơn); mEF1 thô −0.125 (tệ hơn).
- **F1 − F0 / F2 − F0:** mef1_stretch −0.113 / −0.095; DISTS +0.065 / +0.059. Guided filter làm mượt TG nhiều hơn là thêm cạnh.
- **F2 − F1 (TherA làm guide so với RGB làm guide):** mef1_stretch +0.018 [+0.013, +0.023], leak −0.006 [−0.010, −0.003], DISTS −0.006. **TherA là guide tốt hơn RGB, có ý nghĩa thống kê**, nhưng cả hai vẫn kém F0.

**Đọc kết quả:**
- Với tiêu chí đã chốt, chỉ F4 nhỉnh hơn F0, và mức nhỉnh đó nằm trong nhiễu đối với chính metric mục tiêu.
- Ở F1/F2, cấu hình tốt nhất đều nằm **ở biên lưới** (r nhỏ nhất, eps nhỏ nhất); ở F4, τ cũng ở biên (p90). Tối ưu có thể nằm ngoài lưới (r = 1, eps < 1e-4, τ > p90), nhưng các cấu hình đó tiến dần về F0. [H]
- Đã ghi `selected_params.json` đúng như quyết định. **Chưa chạy night152.**

## 4. 2c prep (quyết định 4): chỉ tải và cài, chưa chạy
- **Bản LLaVA TherA cần** [M]:
  - `TherA_VLM\config.json`: `LlavaLlamaForCausalLM`, `model_type llava_llama`, transformers 4.37.2, vision tower `openai/clip-vit-large-patch14-336`.
  - Key LoRA có dạng `base_model.model.model.layers.*`; `non_lora_trainables` chứa `model.mm_projector.*`.
  - `frozen_llava_extractor` → `builder.load_pretrained_model` → `LlavaLlamaForCausalLM.from_pretrained(base)`.
  - Kết luận: cần base **định dạng LLaVA gốc**, tức **`liuhaotian/llava-v1.5-7b`**. README của TherA ghi `llava-hf/llava-1.5-7b-hf` (định dạng HF `LlavaForConditionalGeneration`); bản đó **không** khớp key, nên tôi **không** tải nó.
- **Đã tải** (log `P5\logs\vlm_env.log`):
  - `F:\RGB2Thermal_P5\weights\llava-v1.5-7b`: 2 shard .bin, 9.5 + 3.4 GB, kèm tokenizer và `mm_projector.bin`. Commit **`4481d270cc22fd5c4d1bb5df129622006ccd9234`**.
  - `openai/clip-vit-large-patch14-336`: chỉ `pytorch_model.bin` 1.6 GB, nằm trong HF cache `C:\Users\hhadu\.cache\huggingface\hub` vì config tham chiếu theo tên. Commit `ce19dc912ca5cd21c8a653c79e251e808ccabcd1`.
- **Venv riêng** `F:\RGB2Thermal_P5\vlm_venv` (Python 3.11.9): torch 2.11.0+cu128, transformers **4.37.2**, tokenizers 0.15.2, peft 0.11.1, accelerate 0.27.2, **bitsandbytes 0.50.2** (wheel Windows), huggingface_hub 0.24.7, numpy 1.26.4. Import thử thành công. Có `pip freeze` trong log.
- **Lý do đặt trên F:** W: chỉ còn khoảng 24 GB trống, dưới mức ≥ 30 GB mà run cuối tuần (P3) yêu cầu. F: còn 130 GB. Script: `thera_pid_kit\install_vlm_env.ps1` (resumable).
- Chưa kiểm tra [H]: code LLaVA của repo có chạy với torch 2.11 không, và 4-bit có vừa 8 GB không. Hai việc này để tối thứ 5.

## 5. 2b: palette học (quyết định 5)
### 5.1 Code
- **`thera_train_core.py`** (dùng chung cho 2b và P3):
  - Load model bằng chính `infer_custom.load_models` (import, không sửa), nên UNet 8 kênh, adapter và VAE khớp 100%.
  - Weights frozen được cast sang fp16 khi train (theo cách diffusers làm textual inversion). Eval luôn chạy bằng `infer_custom.py` fp32, không đổi.
  - Mục tiêu: ε-MSE, DDPM 1000 bước (betas của TherA). Input `cat[z_t(TIR), z(RGB)]`: RGB dùng `mode()`, TIR dùng `sample()`, × 0.18215.
  - Null cho CFG giống lúc inference: token sau adapter → 0, RGB latent → 0.
  - Dataset C1: random crop đồng bộ, TIR gray → 3 kênh, [−1, 1].
  - Seed theo (seed, step, micro), nên resume cho đúng cùng chuỗi mẫu.
  - Có sẵn `add_lora` / `lora_state` cho P3.
- **`learn_palette.py`**:
  - Chỉ c (596 × 4096, khởi tạo từ NIGHT) được train. AdamW lr 1e-3, **weight_decay = 0** (vì decay sẽ kéo c về 0 chứ không về c0).
  - Regularizer λ = 1e-4 · mean_token(Σ₄₀₉₆(c − c0)²). Cách chuẩn hóa này là tôi chọn [H]; với độ trôi ~5.7 thì reg chỉ khoảng 6e-4, gần như không tác động.
  - Batch 1, grad-accum 4 (1 bước = 4 ảnh); fp16 autocast + GradScaler; gradient checkpointing; clip 1.0.
  - CFG dropout: chỉ drop RGB, 5%. Drop token thì c không nhận gradient. [H]
  - Lưu `step_XXXX.pt` mỗi 250 bước (fp16 [596, 4096], đúng định dạng NIGHT.pt) và `state.pt` để resume.
  - Val ε-MSE dùng nhiễu cố định trên val30 ở 480 px (t ∈ {100, 300, 500, 700, 900}), đo mỗi 250 bước.
- **`run_2b.ps1`**: smoke → gate VRAM → 4 đoạn × 500 bước. Sau mỗi đoạn: TherA (`infer_custom.py`, `--reference-cache step_XXXX.pt`, giữ nguyên 3.5/1.5/DDIM100/seed) trên val30, rồi `diag_eval_v2` → `P5\results\val30_2b`. Có log GPU 2 s một mẫu và kiểm tra trình duyệt ở mỗi stage.

### 5.2 Smoke (50 bước, `P5\palette_learn_smoke\smoke_gate.json`) [M]
- **Peak VRAM:** dedicated của process 3674 MiB; torch reserved 3076 / alloc 2665 MiB. **≤ 6.5 GB, đạt.**
- **Tốc độ:** **0.87 s/bước** (4 ảnh/bước).
- **Loss train:** trung bình 10 bước đầu / cuối là 0.139 / 0.153. Con số này **không nói lên gì**, vì t ngẫu nhiên nên loss từng bước rất nhiễu.
- **Val ε-MSE** (paired): 0.15649 → **0.15524**. Loss có giảm.

### 5.3 Run chính 2000 bước (`P5\palette_learn\`, 16:15–17:56)
- Train 4 × khoảng 7.7 phút (0.86 s/bước). TherA val30 khoảng 18 phút mỗi lần.
- Dedicated tối đa của cả run là 6240 MiB (trong lúc TherA inference); shared tối đa 142 MiB. [M]
- **Val ε-MSE giảm đều:**

| bước | 0 | 250 | 500 | 750 | 1000 | 1250 | 1500 | 1750 | 2000 |
|---|---|---|---|---|---|---|---|---|---|
| val ε-MSE | 0.15649 | 0.15253 | 0.15152 | 0.15105 | 0.15093 | 0.15077 | 0.15069 | 0.15049 | **0.15041** (−3.9%) |
| độ trôi mean_token‖c − c0‖² | 0 | 4.80 | 4.92 | 5.02 | 5.24 | 5.36 | 5.59 | 5.52 | 5.75 |

- **Nhưng ảnh TherA thì tệ hơn hẳn** (`P5\results\val30_2b\summary.md`, 256 px, n = 30) [M]:

| | mean_int | pearson | road_ratio | hot_frac | mef1_stretch | leak | DISTS | PSNR |
|---|---|---|---|---|---|---|---|---|
| TherA NIGHT (gốc) | 75.1 | 0.062 | 0.632 | **0.383** | **0.553** | **0.147** | **0.357** | **10.84** |
| 2b s0500 | 197.7 | −0.002 | 0.753 | 0.278 | 0.345 | 0.167 | 0.455 | 2.76 |
| 2b s1000 | 200.5 | 0.077 | 0.691 | 0.265 | 0.385 | 0.196 | 0.441 | 2.64 |
| 2b s1500 | 203.3 | 0.108 | 0.697 | 0.294 | 0.394 | 0.171 | 0.438 | 2.51 |
| 2b s2000 | 195.0 | **0.116** | 0.666 | 0.287 | 0.412 | 0.174 | 0.442 | 2.85 |

  **Paired delta s2000 − NIGHT:**
  - pearson +0.054 [−0.017, +0.129]: không có ý nghĩa.
  - hot_frac −0.096 [−0.219, +0.025].
  - **mef1_stretch −0.141 [−0.186, −0.097]**.
  - leak +0.026.

  Mọi checkpoint đều cho mef1_stretch tệ hơn NIGHT có ý nghĩa. Ảnh bị **trắng xóa**, có chỗ tông gần như đảo (người tối hơn nền). Xem `P5\palette_learn\_diag\strip_night_vs_s0500.png`.
- `P5\palette_learn\best_by_val.json`:
  - Theo luật đề xuất (pearson trước, rồi hot_frac), checkpoint tốt nhất trong số palette học là `step_2000`.
  - **Khuyến nghị: giữ NIGHT, không đưa 2b lên test như hiện tại.**
- Không thử lr 3e-4 (P2-A ghi "nếu thời gian cho phép"). Lý do: ở s0250 độ trôi token đã ngang s0500, nên giảm lr nhiều khả năng chỉ làm chậm cùng một hướng hỏng. [H]

### 5.4 Chẩn đoán nhỏ: có phải do CFG? (`run_2b_cfgdiag.ps1`)
- Chỉ dùng val30, 4 ảnh: 00003N, 00888N, 01146N, 01375N. Ảnh: `P5\palette_learn\_diag\strip_cfg_diag.png`. Số: `cfg_diag_numbers.txt`. Với n = 4, phần này chỉ mang tính định tính.

| (cfg-text, cfg-image) | NIGHT mean_int | s2000 mean_int |
|---|---|---|
| (3.5, 1.5), mặc định | 78.8 | 205.4 |
| (1, 0) | 85.3 | 148.7 |
| (0, 0), tức chỉ ε_full, đúng thứ được train | 79.6 | 109.1 |

GT mean_int của 4 ảnh này là 15.4.

- **CFG khuếch đại sai lệch rất mạnh:** với s2000, mean_int 109 → 205 khi bật CFG. Với NIGHT, CFG gần như không đổi tông. [M]
- **Nhưng ngay cả khi không có CFG, s2000 vẫn sáng hơn NIGHT** (109 so với 80, GT 15), ảnh nhiễu texture.
- Nghĩa là palette học làm giảm ε-MSE từng bước, nhưng đẩy quỹ đạo lấy mẫu DDIM về phía sáng hơn. Có thể do lệch giữa ε-MSE trung bình theo t và chất lượng mẫu (exposure bias), hoặc do phần lợi tập trung ở một số dải t. [H]
- **Gợi ý cho CP-A (chưa làm):**
  1. Tách val ε-MSE theo t để xem phần giảm nằm ở đâu.
  2. Đổi objective sang dạng nhìn thấy CFG / quỹ đạo (ví dụ loss trên x̂₀ của nhánh có guidance), hoặc thêm ràng buộc trực tiếp lên token sau adapter (‖tok − tok₀‖) thay vì lên c.
  3. Trọng tâm đặt vào LoRA (P3), vì nó sửa được UNet thay vì chỉ sửa conditioning.

## 6. File mới / thay đổi trong lượt này
- **Mới:** `make_night152.py`, `select_fusion_p5.py`, `install_vlm_env.ps1`, `thera_train_core.py`, `learn_palette.py`, `run_2b.ps1`, `run_2b_cfgdiag.ps1`.
- **Sửa:** `fuse.py` (GF chuẩn hóa p1–p99), `run_p1_overnight.ps1` (bỏ TG/val30, thêm browser gate).
- **Không sửa:** file TherA, `prep_c1.py`, `diag_eval*.py`, run/result cũ.
- **Data mới:** `C1\msrs\rgb_night152`, `C1\msrs\manifest_night152.json`.
- **Run mới:** `P5\runs\thera_{NIGHT,CLOUDY,RAINY,SUNNY}_val30N_s42`, `P5\runs\thera_pal2b_s{0500,1000,1500,2000}_val30N_s42`.
- **Kết quả:**
  - `P5\results\{val30_p1, val30_2b, eval_v2_check\v2_night30_cuda}`
  - `P5\fusion\{selected_params.json, selection_table.md, selection_paired_dev.md, sel_night30\}`
  - `P5\palette_learn{,_smoke}\`
- **Ngoài W:** `F:\RGB2Thermal_P5\{vlm_venv, weights\llava-v1.5-7b}` và CLIP trong HF cache trên C:.
- **Dung lượng:** P5 chiếm khoảng 0.85 GB.

## 7. Quyết định CP-A (bạn chốt ngày 2026-10-28, tối)
- **A. Gate bắt buộc** trước mọi việc dùng `thera_train_core` (chạy lại 2b, P3 LoRA). Kết quả ghi vào `P5\CORE_SANITY.md`. Các bước:
  1. Scheduler của inference so với scheduler của core.
  2. Round-trip VAE.
  3. x̂0 của model gốc ở t ∈ {50, 200, 500}.
  4. Overfit 1 ảnh: LoRA r16, lr 1e-4, 300 bước; sinh ảnh bằng infer_custom (3.5/1.5) và bằng CFG (0,0). Đạt nếu mean_int tiến về GT và pearson tăng rõ.
  5. Val ε-MSE của 2b tách theo t.
  
  Nếu tìm ra lỗi: sửa, rồi chạy lại 2b 1000 bước. Nếu không có lỗi: chấp nhận 2b âm tính, giải thích ghi nhãn [H]. **Gate chưa đạt thì không chạy P3.**
- **B. Fusion:** F0–F4 với `selected_params.json` trên night152, 480 px kèm bảng 256 px. Paired delta F4−F0, F2−F1, F2−F0. Không sửa tiêu chí hay lưới. Ghi TEST_LOG.
- **C. TherA-RAINY trên night152**, cùng TherA-NIGHT (run CP2) và ThermalGen. diag_eval_v2 trên night152, paired delta RAINY−NIGHT. Ghi TEST_LOG.
- **D. 2c** (timebox 3 giờ, làm sau A–C): extractor TherA_VLM 4-bit trong vlm_venv chạy trên val30, với prompt gốc và 1 prompt night-aware. Cache per-image → TherA → diag_eval_v2.
- **E. P3:** yêu cầu đĩa trống của run_weekend giảm còn ≥ 15 GB; checkpoint LoRA đặt trên `F:\RGB2Thermal_P5` nếu W: thiếu chỗ.
- **Thứ tự GPU:** A → C → D; B chạy CPU song song. Báo cáo: `P5\P2_REPORT.md` + `handoff_P5_A.zip` (≤ 30 MB).
