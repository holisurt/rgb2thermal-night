# CONFIG: cấu hình đầy đủ của các run chuẩn

Mọi giá trị dưới đây được trích từ code, `_run_config.json`, `_extract_config.json` và các script chạy (`run_local.ps1`, `run_2c.ps1`, `run_cpa2.ps1`) của workstation. Không có giá trị nào là suy đoán. `<WORKSPACE>` = thư mục làm việc gốc của dự án (không có trong repo). Mỗi run có một file chạy được trong `configs/`; xem `scripts/run_config.py`.

## 1. Bảng tổng hợp

| | R0 TherA gốc | R1 + dark init | R2 VLM orig | R2d VLM orig + dk | **R3 VLM v1 + dk (TherA-B v1)** | FV (tham chiếu) |
|---|---|---|---|---|---|---|
| config | `R0_thera_night_std.json` | `R1_thera_night_darkinit.json` | `R2_vlm_orig_std.json` | `R2d_vlm_orig_darkinit.json` | `R3_vlm_v1_darkinit.json` | `FV_s0_reference.json` |
| điều kiện | palette `NIGHT.pt` [596, 4096] | palette `NIGHT.pt` | cache VLM theo ảnh, prompt `orig` [595, 4096] | như R2 | cache VLM theo ảnh, prompt `v1` [627, 4096] | như R3 |
| dark init | không | **có** | không | **có** | **có** | **có** |
| LoRA | không | không | không | không | không | F seed 0 (rank 16) |
| sinh bằng | TherA `infer_custom.py` (patched) | `thera_infer_lora.py` | `infer_custom.py` (patched) | `thera_infer_lora.py` | `thera_infer_lora.py` | `thera_infer_lora.py` |
| tập đã chạy | night182 (⊃ night152), val30 | night152, val30 | **chỉ val30** | **chỉ val30** | night152, val30 | night152 |

## 2. Tham số chung (mọi run TherA ở trên)

| tham số | giá trị | nguồn |
|---|---|---|
| sampler | `DDIMScheduler.from_pretrained(<TherA>/stable-diffusion, subfolder="scheduler")`, eta 0 | `infer_custom.py` dòng 144, `thera_infer_lora.py` (`scheduler.step(..., eta=0.0)`) |
| cấu hình scheduler | `scaled_linear`, beta 0.00085 → 0.012, 1000 bước train, `steps_offset` 1, `set_alpha_to_one` false, `timestep_spacing` leading, epsilon-prediction | `<TherA>/stable-diffusion/scheduler/scheduler_config.json` (giá trị in ra bằng diffusers 0.42.0) |
| số bước | 100 (DDIM100): timestep 991 → 1 | `--num-steps 100` (mặc định của cả hai script) |
| CFG | text 3.5, image 1.5; `eps = clamp(e_full + 3.5·(e_full − e_null_text) + 1.5·(e_full − e_null_img), −5, 5)` | `--cfg-text/--cfg-image` mặc định; `translate_init` / TherA `translate_image` |
| seed | base 42; seed mỗi ảnh = `(42 + crc32(tên file)) % 2**31`, đặt `torch.manual_seed` + `torch.cuda.manual_seed_all` trước mỗi ảnh | `infer_custom.py` dòng 459–463 (`--per-image-seed`), `thera_infer_lora.py` dòng 192–193 |
| dtype | VAE và UNet fp32; TextAdapter chạy dưới `torch.autocast(bfloat16)`; VAE encode RGB bằng `latent_dist.mode()` | `thera_infer_lora.py` (docstring "fp32, same as infer_custom.py"), `translate_init` |
| độ phân giải sinh | 480×480: đầu vào là crop C1 (ảnh MSRS 640×480 → vuông giữa 480×480, không resize), `--target-size` = None (giữ kích thước, làm tròn bội 32) | `prep_c1.py`, `infer_custom.py --target-size` mặc định |
| output | PNG 3 kênh từ `torchvision.save_image`, 480×480 | `thera_infer_lora.py` |
| VRAM / thời gian (đo) | xem §5 | `_timing.csv` |

## 3. Dark init

| | giá trị | nguồn |
|---|---|---|
| công thức | `x_T = sqrt(ᾱ_t0)·z̄ + sqrt(1 − ᾱ_t0)·ε`, ε ~ N(0, I) (cùng shape latent 1×4×60×60) | `thera_infer_lora.translate_init` |
| t0, ᾱ_t0 | t0 = 991 (timestep DDIM đầu tiên), ᾱ_t0 = 0.0051300623, √ᾱ_t0 = 0.0716 (≈ 7% tín hiệu) | tính lại bằng `DDIMScheduler.set_timesteps(100)` trên scheduler của TherA |
| z̄ | **[−0.7266433238983154, −1.6502012014389038, 0.6329659819602966, 0.7675891518592834]** | `<WORKSPACE>/P4/P5/core_sanity/overfit/train_night_latent_mean.pt` (`n` = 517); `checkpoints/lora_config.json` → `inference.dark_init.zbar` |
| z̄ tính từ | 517 ảnh IR **train_night** (MSRS train, đêm; `splits/train_night.txt`), crop C1 480 px, gray → 3 kênh, [−1, 1], VAE fp16 `latent_dist.mode() × scaling_factor`, trung bình theo H, W rồi theo ảnh | `code/thera_kit/latent_mean.py` (cùng đường encode với `core_overfit.py --latent-mean`); P2b_REPORT 1a: tính lại trên 517 ảnh cho đúng giá trị này |
| z̄ 10 ảnh | [−0.749, −1.732, 0.668, 0.820]: chỉ là ablation, kết quả ≈ z̄ 517 ảnh (val30: Δpearson +0.001) | P2b_REPORT 1b |
| truyền vào | `--init-mean <file .pt | lora_config.json | =a,b,c,d>`; bốn số ở trên cho float32 bit-equal với file .pt | `thera_infer_lora.load_zbar`, `docs/QUICKSTART.md` |

## 4. VLM (TherA-VLM)

| | giá trị | nguồn |
|---|---|---|
| script | `code/thera_kit/extract_vlm_cache.py`, dùng `FrozenLLaVAExtractor` của TherA (không sửa) | |
| base | LLaVA-1.5-7B, HF `liuhaotian/llava-v1.5-7b` @ `4481d270cc22fd5c4d1bb5df129622006ccd9234` | `kit_paths.py`, `scripts/download_weights.py` |
| LoRA VLM | `TherA_VLM/` trong HF `donkeymouse/TherA` @ `f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8` (gồm `non_lora_trainables.bin` của mm_projector) | như trên |
| vision tower | `openai/clip-vit-large-patch14-336` @ `ce19dc912ca5cd21c8a653c79e251e808ccabcd1` (ghim, nạp từ HF cache) | `extract_vlm_cache.py` (`CLIP_REV`) |
| quantization | **4-bit NF4**, double quant, compute fp16, `llm_int8_skip_modules=[mm_projector, lm_head]`; LoRA **không merge** (`merge_lora=False`); lớp LoRA tạo ở fp16 | `extract_vlm_cache.py`, `_extract_config.json` (`quant`, `skip_modules`, `merge_lora`) |
| output | `<stem>.pt` = hidden states `[L, 4096]`, lưu fp16; L = 595 (`orig`), 627 (`v1`) | `_extract_config.json` (`L_values`) |
| tất định | trích lại cho sha256 trùng từng file (đã kiểm trên máy này) | `--skip-existing` (so sha256), bài test fresh-clone 2026-12-10 |
| prompt | xem `PROMPTS.md` | |

## 5. Thời gian và VRAM đo được (RTX 5060 Ti 8 GB, Windows 11)

| bước | đo được | nguồn |
|---|---|---|
| TherA, 1 ảnh 480 px, DDIM100, 3 nhánh CFG | **29.26 s/ảnh** (R1, 152 ảnh), **29.34 s/ảnh** (R3, 152 ảnh); peak torch alloc 5367–5369 MiB | `<WORKSPACE>/P4/P5/runs/thera_{NIGHT,vlm4b_night}_darkinit_night152_s42/_timing.csv` |
| TherA (run R0 cũ, CP2) | 39.70 s/ảnh (182 ảnh), peak 5372 MiB. Chậm hơn vì máy bận lúc đó (P2b ghi 29.2–29.7 s/ảnh cho các run sau) | `<WORKSPACE>/P4/runs/thera_matched_msrs_s42/_timing.csv` |
| VLM extract | nạp model **21.5 s** (một lần), sau đó **0.344 s/ảnh** (trung bình 152 ảnh); peak alloc 5677 MiB, reserved 6096 MiB | `<WORKSPACE>/P4/P5/vlm_cache/night_night152/_extract_config.json` |
| nạp TherA | khoảng 35 s mỗi lần chạy (QUICKSTART đo) | `docs/QUICKSTART.md` |

> Prompt bàn giao kỳ vọng "VLM khoảng 15 s/ảnh, TherA khoảng 31 s/ảnh". Log cho thấy **VLM 0.34 s/ảnh** (cộng 21.5 s nạp model một lần) và **TherA 29.3 s/ảnh**. Bảng trên dùng số trong log.

## 6. Đánh giá

| | giá trị | nguồn |
|---|---|---|
| kích thước | 256 px, tol 2 (metric vật nóng chỉ ở 256, D8) | `diag_eval_v2.py --size 256 --tol 2` (mặc định) |
| load | `struct_eval.load_gray`: PIL `convert("L")` → `resize((256, 256), BICUBIC)` → uint8 (áp cho cả GT, RGB, pred) | `code/thera_kit/struct_eval.py` |
| GT | `C1/msrs/ir_all/<stem>.png` (crop C1 480×480) | `prep_c1.py` |
| tập | night152 = `--manifest manifest_night152.json`; night152-clean = thêm `--names-dir night152_clean/names` (98 ảnh) | `docker/scripts/eval.sh` |
| vùng nóng | blob ≥ max(p98.5, μ + 3σ), vùng liền ≥ 15 px; "nóng" nếu z > 0.25 so với vành elip 15×15 | `diag_eval_v2.py` (`hot_blobs`, `hot_z`) |
| theo vật thể | nhãn `MSRS/test/Segmentation_labels` (car 1, person 2, bike 3), crop C1, NEAREST về 256; vật ≥ 15 px; z > 0.25 | `p6_objects_v2.py` |
| bootstrap | theo ảnh: 2000 lần, seed 0 (`struct_eval.boot_ci`); theo vật thể: cluster bootstrap theo ảnh, 2000 lần (`p6_objects_paired.py`) | |

## 7. Tham số chưa xác định được (UNKNOWN — cần hỏi)

- **Nguồn gốc `NIGHT.pt` (prompt, ảnh, cách trích): CHƯA XÁC ĐỊNH.** TherA không công bố. L = 596 khác 595 của prompt mặc định (PROMPTS.md). File dùng trong mọi run chuẩn là bản tải từ HF `donkeymouse/TherA` @ `f06978ac`, đặt ở `<TherA weights>/palettes/NIGHT.pt`.
  **Cách kiểm tra:** đối chiếu thư mục `palettes/` của bản tải về với danh sách file của repo Hugging Face TherA ở đúng revision, ví dụ
  `python -c "from huggingface_hub import list_repo_files as f; print([x for x in f('donkeymouse/TherA', revision='f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8') if x.startswith('palettes/')])"`.
  Kiểm thêm kích thước / hash từng file (`scripts/download_weights.py --verify` so SHA256 / git blob id với Hub). Bản tải trên workstation có 4 file: `CLOUDY.pt` 4,875,435 B, `NIGHT.pt` 4,883,543 B, `RAINY.pt` 4,875,435 B, `SUNNY.pt` 4,883,543 B. Repo HF có file nào ngoài 4 file này (ví dụ script hay prompt sinh palette) thì đó là manh mối về nguồn gốc. Kết quả kiểm tra ghi vào PROMPTS.md.
- **TherA có trích palette bằng VLM 4-bit không**: không rõ. Docstring của `extract_vlm_cache.py` ghi "presumably extracted unquantized (fp16)" [giả thuyết].
- Batch > 1: không có run chuẩn nào dùng batch > 1 (`thera_infer_lora.py` chỉ xử lý từng ảnh). Ảnh hưởng của batch lên kết quả: chưa đo.
