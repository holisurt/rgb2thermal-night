# INSTALL: cài từ đầu trên máy mới

Phần cài đặt dùng lại hướng dẫn đã được kiểm từ một bản clone mới (`docs/QUICKSTART.md`, 2026-12-10, Windows 11 + RTX 5060 Ti 8 GB: output F/FV trùng từng byte với output của dự án). File này chỉ thêm phần riêng cho bàn giao: hai env, dữ liệu MSRS, smoke test và máy VRAM lớn. **Linux chưa được chạy thử**; lệnh Linux viết theo cùng các bước.

## 1. Yêu cầu

| | tối thiểu (đo trên máy dự án) |
|---|---|
| GPU | NVIDIA. TherA: peak torch alloc **5.4 GB** (5367–5372 MiB, `_timing.csv`). VLM 4-bit: peak alloc 5.7 GB, reserved **6.1 GB** (`_extract_config.json`). Card 8 GB chạy được nếu không có chương trình GPU khác |
| driver | hỗ trợ **CUDA 12.8** (torch 2.11.0+cu128; RTX 50xx bắt buộc ≥ 12.8) |
| CPU-only | không hỗ trợ cho sinh ảnh; **đánh giá** (`diag_eval_v2.py --device cpu`, `p6_objects_v2.py`) chạy được trên CPU |
| Python | 3.11 (dự án: 3.11.9), `git` |
| đĩa | weights **25.7 GB** (TherA 10.4 + LLaVA-1.5-7B 13.6 + CLIP-336 1.7), hai env khoảng 5 GB mỗi cái, dữ liệu MSRS + crop C1 (chưa đo, cần hỏi), output: mỗi ảnh PNG 480 px khoảng 0.2–0.3 MB, mỗi cache VLM 4.9 MB/ảnh (`[627, 4096]` fp16) |
| thời gian | TherA khoảng **29.3 s/ảnh** + 18–35 s nạp model mỗi lần chạy (18 s ở smoke test 2026-12-11, 35 s theo QUICKSTART); VLM **0.34 s/ảnh** + 21.5 s nạp model (CONFIG.md §5). 152 ảnh × 1 seed ≈ 75 phút; 10 seed × 4 cấu hình × 152 ảnh ≈ 50 giờ GPU trên card này |

## 2. Clone và branch

```bash
git -c core.longpaths=true clone https://github.com/holisurt/rgb2thermal-night
cd rgb2thermal-night
git checkout handover/prompt-tuning
```

Trên Windows nên clone vào thư mục ngắn: một số đường dẫn trong repo dài tới 145 ký tự.

## 3. Hai env Python (phiên bản khóa)

| env | dùng cho | file khóa | nội dung |
|---|---|---|---|
| `.venv` (main) | TherA inference, z̄, đánh giá | `docker/requirements-docker.txt` | = `pip freeze` của env TherA dự án: diffusers 0.42.0, transformers 5.20.2, peft 0.21.2, accelerate 1.15.0, lpips 0.1.4, piq 0.8.0, scikit-image 0.26.0, … Chỉ khác: `opencv-python` → `opencv-python-headless` (cùng 5.0.0.93) |
| `.venv-vlm` | **chỉ** `extract_vlm_cache.py` | `docker/requirements-vlm.txt` | transformers **4.37.2**, peft **0.11.1**, accelerate 0.27.2, **bitsandbytes 0.50.2**, numpy 1.26.4, tokenizers 0.15.2 (LLaVA của TherA cần transformers cũ) |

Cả hai env dùng **torch 2.11.0 + torchvision 0.26.0 bản cu128**, cài riêng từ index của PyTorch. `pip freeze` của cả hai env trên workstation được chạy lại ngày 2026-12-11 và khớp hai file khóa (chỉ khác bản `pip`).

**Windows (PowerShell)**
```powershell
py -3.11 -m venv .venv
.venv\Scripts\python -m pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128
.venv\Scripts\python -m pip install -r docker/requirements-docker.txt
py -3.11 -m venv .venv-vlm
.venv-vlm\Scripts\python -m pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128
.venv-vlm\Scripts\python -m pip install -r docker/requirements-vlm.txt
```
**Linux (bash)**: giống hệt, đổi `py -3.11` thành `python3.11` và `\Scripts\python` thành `/bin/python`. Trên Linux, `bitsandbytes==0.50.2` là wheel Linux cùng phiên bản. `opencv-python-headless` đã có sẵn trong file khóa.

## 4. Code TherA và weights

```bash
# weights (resumable; --verify re-hash toàn bộ theo SHA256 / git blob id của Hub). Không cần HF token.
.venv/bin/python scripts/download_weights.py                 # -> weights/  (TherA + LLaVA + CLIP, 25.7 GB)
# code TherA, đúng commit + bản vá nhỏ của dự án (thêm --skip-existing, --per-image-seed, _timing.csv)
git clone https://github.com/donkeymouse/TherA third_party/TherA
git -C third_party/TherA checkout 48b73942d2ac09c777da17aa6104961dc6395fde
cd third_party/TherA && ../../.venv/bin/python ../../code/thera_kit/patch_thera.py && cd ../..
# (tùy chọn, chỉ để đối chiếu FV) LoRA của dự án, release v0.6.1, kiểm SHA256
.venv/bin/python scripts/download_checkpoints.py --only F-s0  # -> weights/lora/
```

| weight | nguồn | revision | dung lượng | đặt ở |
|---|---|---|---|---|
| TherA (UNet 8 kênh + TextAdapter `model.pt`, `merged_models/`, `stable-diffusion/` = VAE + scheduler gốc SD-1.4, `palettes/NIGHT.pt`, `TherA_VLM/` = LoRA của TherA-VLM) | HF `donkeymouse/TherA` | `f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8` | 10.4 GB (bỏ `unet_ema.pt`) | `weights/TherA/` |
| LLaVA-1.5-7B | HF `liuhaotian/llava-v1.5-7b` | `4481d270cc22fd5c4d1bb5df129622006ccd9234` | 13.6 GB | `weights/llava-v1.5-7b/` |
| CLIP ViT-L/14-336 (vision tower của LLaVA) | HF `openai/clip-vit-large-patch14-336` | `ce19dc912ca5cd21c8a653c79e251e808ccabcd1` | 1.7 GB | HF cache (`$HF_HOME/hub`) |
| LoRA F / B0 của dự án (chỉ đối chiếu) | GitHub release `v0.6.1` của repo này | SHA256 trong `checkpoints/SHA256SUMS.txt` | 13 MB mỗi file | `weights/lora/` |

**Khai báo đường dẫn** (các script đọc biến môi trường; không đặt thì rơi về đường dẫn của workstation gốc và dừng với thông báo "not found … set …"):
```powershell
$env:THERA_ROOT = "$PWD\third_party\TherA"; $env:WEIGHTS_ROOT = "$PWD\weights"; $env:PYTHONUTF8 = "1"
```
```bash
export THERA_ROOT=$PWD/third_party/TherA WEIGHTS_ROOT=$PWD/weights
```
`WEIGHTS_ROOT` phải chứa `TherA/` và `llava-v1.5-7b/`. Nếu đặt `HF_HOME` thì dùng cùng một giá trị cho `download_weights.py` và `extract_vlm_cache.py` (CLIP nạp từ cache).

## 5. Dữ liệu MSRS và các split

1. Tải MSRS từ nguồn chính thức: <https://github.com/Linfeng-Tang/MSRS> (dự án dùng HEAD `5fa66e3`). Cần `train/{vi,ir}`, `test/{vi,ir}` và `test/Segmentation_labels` (cho metric theo vật thể). Đặt ở `DATA_ROOT/MSRS/`.
2. Dựng crop C1 (vuông giữa 480×480 ở độ phân giải gốc) và các split. Đây đúng là các lệnh của `docker/scripts/prepare_data.sh`, chạy được ngoài Docker:
   ```bash
   D=$DATA_ROOT; K=code/thera_kit
   python $K/prep_c1.py --dataset msrs --rgb-dir $D/MSRS/test/vi --ir-dir $D/MSRS/test/ir --out $D/C1/msrs
   python $K/make_night152.py --c1 $D/C1/msrs            # -> C1/msrs/rgb_night152 + manifest_night152.json
   python $K/make_splits_p5.py --train-vi $D/MSRS/train/vi --test-c1 $D/C1/msrs --out $D/splits
   for s in train_night val30_night; do
     python $K/prep_c1.py --dataset msrs --rgb-dir $D/MSRS/train/vi --ir-dir $D/MSRS/train/ir --names-file $D/splits/$s.txt --out $D/C1/$s
   done
   ```
   night152-clean: copy 98 ảnh trong `splits/night152_clean.txt` từ `C1/msrs/rgb_night152` sang `DATA_ROOT/night152_clean/names/` (dùng với `diag_eval_v2.py --names-dir`).
3. **Kiểm tra** từng thư mục khớp danh sách stem của dự án:
   ```bash
   S=handover/prompt_tuning/scripts/check_data.py
   python $S --split night152       --dir $D/C1/msrs/rgb_night152 --size 480
   python $S --split night152       --dir $D/C1/msrs/ir_all --subset --size 480
   python $S --split val30_night    --dir $D/C1/val30_night/rgb_all --size 480
   python $S --split train_night    --dir $D/C1/train_night/ir_all --size 480
   python $S --split night152_clean --dir $D/night152_clean/names
   ```
   Mỗi lệnh phải in `OK`. Các lệnh này đã chạy trên dữ liệu của workstation ngày 2026-12-11, tất cả `OK`.
4. (Tùy chọn) z̄: không cần tính lại (4 số trong config, bit-equal). Muốn kiểm thì chạy `cd code/thera_kit && python latent_mean.py --ir-dir $D/C1/train_night/ir_all --out zbar.pt`; kết quả phải là z̄ trong CONFIG.md §3.

## 6. Smoke test (2 ảnh, khoảng 4 phút)

Dùng một ảnh **val30_night** (MSRS train) nên không chạm tập test: `00003N`. Chạy cấu hình R1 (TherA + dark init) và R3 (VLM v1 + dark init), rồi eval trên CPU.

```powershell
# Windows; Linux: đổi \ thành / và Scripts\python.exe thành bin/python
$D = "<DATA_ROOT>"; $T = "$env:TEMP\ho_smoke"; New-Item -ItemType Directory -Force "$T\rgb" | Out-Null
Copy-Item "$D\C1\val30_night\rgb_all\00003N.png" "$T\rgb\"
$RC = "handover\prompt_tuning\scripts\run_config.py"
.venv\Scripts\python $RC configs\R1_thera_night_darkinit.json --rgb-dir "$T\rgb" --out-root "$T\out" --seed 42
.venv\Scripts\python $RC configs\R3_vlm_v1_darkinit.json --rgb-dir "$T\rgb" --out-root "$T\out" --cache-root "$T\vlm_cache" --py-vlm .venv-vlm\Scripts\python.exe --seed 42
# eval (CPU) của 2 ảnh vừa sinh, so với GT val30
.venv\Scripts\python code\thera_kit\diag_eval_v2.py --gt "$D\C1\val30_night\ir_all" --rgb "$D\C1\val30_night\rgb_all" --names-dir "$T\rgb" `
  --pred "R1=$T\out\R1_thera_night_darkinit\palette_NIGHT\seed42" --pred "R3=$T\out\R3_vlm_v1_darkinit\v1\seed42" `
  --no-kid --no-baselines --device cpu --out "$T\eval"
```

**Kết quả kỳ vọng.** Cột "dự án" lấy từ `phase5_thera_diagnosis/results/val30_darkinit_ab/per_image.csv` (dòng 00003N, model `TherA_NIGHT_darkinit` = R1, `TherA_VLM4b_night_darkinit` = R3). Cột "smoke" là lần chạy lệnh trên trên workstation ngày 2026-12-11 (cùng GPU, eval CPU).

| | metric | dự án | smoke 2026-12-11 |
|---|---|---|---|
| R1 | pearson | 0.6561 | 0.6561 |
| R1 | hot_frac | 0.5714 | 0.5714 |
| R1 | DISTS | 0.2248 | 0.2242 |
| R1 | PSNR | 19.0834 | 19.0836 |
| R1 | mEF1-stretch | 0.6243 | 0.6244 |
| R1 | độ sáng TB | 23.584 | 23.583 |
| R3 | pearson | 0.7101 | 0.7101 |
| R3 | hot_frac | 0.6429 | 0.6429 |
| R3 | DISTS | 0.1913 | 0.1915 |
| R3 | PSNR | 21.3016 | 21.3017 |
| R3 | mEF1-stretch | 0.6549 | 0.6548 |
| R3 | độ sáng TB | 15.687 | 15.688 |

Kèm theo phải thấy: `_extract_config.json` của cache có `"L_values": [627]`; tensor `00003N.pt` trùng sha256 với cache của dự án (cache VLM tất định). Ảnh R1/R3 của lần smoke khác ảnh dự án ở 0.94% / 0.71% giá trị pixel, mỗi chỗ lệch đúng 1/255 (GPU không tất định); ảnh R0 (thêm để kiểm) trùng từng byte với output `infer_custom.py` của dự án. Thời gian: 1 ảnh TherA 31.5–32.3 s + khoảng 18 s nạp model; VLM 51.6 s cho 1 ảnh (gồm nạp model 22.4 s). nvidia-smi tổng tối đa 7233 MiB (gồm khoảng 1 GB của desktop); torch peak 5364–5368 MiB.

Trên GPU/driver khác, ảnh có thể lệch vài mức xám (thuật toán GPU không tất định; trên card của dự án khoảng 1/6 lần chạy lệch 1/255). Khi đó metric lệch nhỏ. Lệch lớn (ví dụ pearson khác > 0.02, ảnh sáng trắng) là dấu hiệu cấu hình sai: kiểm `_run_config.json` (`init_mean`) và `_extract_config.json` (`prompt`, `L_values` = [627]).

## 7. Máy VRAM lớn (> 8 GB)

- **VLM fp16 (không 4-bit): code hiện tại KHÔNG hỗ trợ.** `extract_vlm_cache.py` gọi `FrozenLLaVAExtractor(..., load_4bit=True, merge_lora=False)` cố định. Muốn chạy fp16 phải thêm một tham số CLI (giữ mặc định 4-bit), ghi cấu hình mới vào `_extract_config.json` và đặt tên phiên bản riêng (ví dụ `v1-fp16`).
- ⚠ **Cảnh báo so sánh:** mọi kết quả chuẩn (bảng RESULTS_BASELINE, TherA-B v1, FV) dùng **VLM 4-bit NF4**. Đổi quantization làm đổi feature. Muốn so công bằng thì **giữ 4-bit**, hoặc **chạy lại cả mốc (v1) bằng fp16** rồi so fp16 với fp16.
- **Batch > 1: không hỗ trợ** trong `thera_infer_lora.py` (xử lý từng ảnh; seed theo từng ảnh). Trên card lớn, chạy **song song nhiều tiến trình** (mỗi tiến trình khoảng 5.4 GB), mỗi tiến trình một seed hoặc một cấu hình, mỗi tiến trình một `--out-root/--seed` riêng. Cách này không đổi kết quả vì seed tính theo từng ảnh.
- Cache VLM không phụ thuộc seed: trích một lần cho mỗi prompt, dùng lại cho mọi seed (`run_config.py` làm sẵn điều này).

## 8. Troubleshooting (đã gặp trên máy dự án)

| triệu chứng | nguyên nhân / cách xử lý | nguồn |
|---|---|---|
| `WinError 4551 … Application Control policy has blocked this file` | Windows Smart App Control chặn DLL. (a) Một lần do file **hỏng 1 bit** (`cufft64_11.dll`, hash sai so với `RECORD` của wheel): cài lại package. (b) Ngày 2026-12-11, `libbitsandbytes_cuda*.dll` trong một env VLM bị chặn dù **hash đúng RECORD**, trong khi env VLM thứ hai (cùng phiên bản, tạo sau) chạy bình thường: tạo lại env. Luôn kiểm hash so với `RECORD` trước. **Không tắt SAC** | ghi chú dự án; kiểm ngày 2026-12-11 |
| `UnicodeEncodeError: 'charmap'` khi chuyển output ra file (Windows) | TherA in ký tự ✓. Đặt `PYTHONUTF8=1`; các script của kit đã tự xử lý | QUICKSTART |
| Prompt bị cắt hoặc không chạy, không báo lỗi | Gọi qua `cmd /c` với prompt có dấu cách / dấu hỏi. Gọi trực tiếp với mảng đối số (PowerShell `& $py @args`, hoặc `subprocess` với list như `run_config.py`) | P2_REPORT mục D |
| `--init-mean -0.72,...` bị hiểu là option | Viết `--init-mean=-0.72,...` (có dấu `=`) | `thera_infer_lora.py` docstring |
| `CUDA out of memory` trên card 8 GB | Đóng trình duyệt / chương trình dùng GPU; chạy fp32 cần khoảng 5.4 GB + desktop | QUICKSTART |
| Ảnh ra sáng trắng / xám | Không áp dark init: kiểm `init_mean` trong `_run_config.json` | QUICKSTART |
| `L_values` khác 627 với prompt v1 | Sai prompt (thừa hoặc thiếu ký tự) hoặc sai phiên bản transformers trong env VLM | `_extract_config.json` |
| Đường dẫn quá dài khi clone (Windows) | `git -c core.longpaths=true clone …`, clone vào thư mục ngắn | README |
| `TherA code not found … set THERA_ROOT` | Đặt `THERA_ROOT` / `WEIGHTS_ROOT` (§4) | `kit_paths.py` |
