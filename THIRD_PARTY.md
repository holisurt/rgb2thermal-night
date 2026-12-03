# THIRD_PARTY — repo upstream, trọng số, dữ liệu và cách tải lại

Repo này **không** chứa code upstream, trọng số hay dataset. Dưới đây là đủ thông tin để dựng lại môi trường đã dùng.

## Model và code upstream

### ThermalGen (baseline chính)
- Paper: arXiv 2509.24878 (NeurIPS 2025). Giấy phép code: **MIT** (© 2025 ARPL).
- Code: repo chính thức của tác giả, clone ngày 2026-09-07 vào `W:\RGB2Thermal\ThermalGen\`. Bản local **không có `.git`**, nên không ghi được commit. Hai file upstream đã sửa nằm ở `code/thermalgen_scripts/modified_upstream/`.
- Trọng số: Hugging Face **`xjh19972/ThermalGen-L-2` @ `a57367b490e6dd0eacbd415cd8594b601ca259fe`**, SHA256 `fe205a8c2e62f941a54c27cb653512c42ac674d83b090ab4758fff96ebf27a53` (Phase 3). Các bản XL/2, B/2, … dùng ở Phase 1.1–1.2 lấy trong collection HF `xjh19972/thermalgen-models`.
- Protocol dùng: L/2, Euler-20 (NFE 20); CFG 2 (MSRS, style 10) hoặc CFG 4 (FLIR, style 21); 256 px; seed = 42 + index.

### TherA
- Paper: arXiv 2602.19430 (CVPR 2026). Giấy phép code: **MIT** (© 2025 donkeymouse).
- Code: `https://github.com/donkeymouse/TherA` @ **`48b73942d2ac09c777da17aa6104961dc6395fde`** (2026-06-16). Bản vá local `code/thera_kit/patch_thera.py` thêm `--skip-existing`, `--per-image-seed` và `_timing.csv`, có lưu backup `.orig`.
- Trọng số: Hugging Face **`donkeymouse/TherA` @ `f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8`**. Gồm `model.pt` (UNet 8 kênh full fine-tune + adapter), `merged_models/`, `TherA_VLM/`, `stable-diffusion/` (VAE và scheduler), `palettes/NIGHT.pt`, `palettes/SUNNY.pt`.
  - **`unet_ema.pt` (3.3 GB) đã bị xóa khỏi máy ngày 2026-12-03**, vì inference không dùng EMA. Tải lại từ cùng repo và revision ở trên.
- VLM dùng để trích cache theo ảnh: LLaVA-v1.5-7b, load 4-bit (venv riêng ở `F:\RGB2Thermal_P5\vlm_venv`).
- LoRA của dự án (P6) dùng diffusers 0.42.0 + peft 0.21.2, torch 2.11.0+cu128. Checkpoint LoRA (`step_*.pt`) **không** đưa lên repo.

### PID (đã loại khỏi dự án; bản local đã xóa ngày 2026-12-03)
Kết quả CP2/CP3 của PID vẫn còn trong `phase4_model_comparison/results/`.

| Thành phần | Nguồn tải lại | SHA256 |
|---|---|---|
| Code | `https://github.com/fangyuanmao/PID.git` @ **`92a886035093e39fb852601bd39cda932720fe5f`** (2026-07-09), giấy phép MIT | — |
| Bản vá local | `docs/third_party/pid/PID_P4_patch.diff` (tạo bằng `code/thera_kit/patch_pid.py`) | — |
| taming-transformers (module chép vào) | `https://github.com/CompVis/taming-transformers` @ `3ba01b241669f5ade541ce990f7650a3b8f65318` (giữ `misc/coord.py` của PID) | — |
| Checkpoint PID-FLIR-c=M | HF **`FerrisMao/PID`** → `PID-FLIR-c=M/flir_c_M.ckpt` (2 260 628 850 B) | `4047432CD28006B33BC1021BCE41E5698419EB3B567816C5EA282FBBAABB88F6` |
| TeVNet-FLIR | HF `FerrisMao/PID` → `TeVNet-FLIR/flir-tevnet.pth`, đổi tên thành `pretrained/TeVNet_FLIR/epoch_1000.pth` | `409F3A2A9C0578855AC99CD658663C0DA765A19C794E7F93EF5310461533B673` |
| vq-f8 | `https://ommer-lab.com/files/latent-diffusion/vq-f8.zip` → `model.ckpt` | `7A2961629EA47632EC8F8CB6B5E5E8AD4A9C5BAA48A3C6592EF980D4D9225CB7` |

Phiên bản pip và config: `docs/third_party/pid/PID_P4_VERSIONS.txt`.

### YOLO (Phase 3)
- Ultralytics **8.3.180**, YOLO11s khởi tạo từ checkpoint COCO chính thức. Giấy phép Ultralytics là **AGPL-3.0**.
- Detector đã train (seed 42) có SHA256 `f858eb1ff4d608c27483b50184adcbfb99e5228cd53b1620971eb1aef72af6c3`. File này **không** đưa lên repo.

## Dataset (không phân phối lại)

| Dataset | Dùng ở | Ghi chú |
|---|---|---|
| MSRS | Phase 1, 4–6 | Test 361 ảnh (182 đêm). Split P5: train_night 517, val30_night 30, train_day 536. Danh sách stem nằm trong repo; ảnh thì không |
| FLIR ADAS (bản aligned, biến thể VOC của Zhang et al. ICIP 2020) | Phase 1, 3, 4 | Theo điều khoản gốc của FLIR; không phân phối lại |
| Boson-night / STGL (ThermalGen dataset) | Phase 1 | HF `xjh19972/ThermalGen-Dataset` |
| Wikimedia Commons (175 ảnh) | Phase 2A | Giấy phép từng ảnh, tác giả và link nằm trong `phase2_generalization/results/human_evaluation/ATTRIBUTION.csv` và trong các manifest. Email liên hệ của tác giả đã bị xóa khỏi bản trong repo; tên, giấy phép và link nguồn vẫn giữ để ghi công. Ảnh không đưa lên repo |
| LLVIP | — | Chưa có trên máy |

## Thay đổi so với bản gốc trong repo này
- Email của chủ dự án được thay bằng `<email-redacted>`.
- Email của tác giả ảnh Wikimedia, kể cả dạng viết che chữ, được thay bằng `[email removed]`.
- Vì vậy SHA256 của `phase2_full_manifest.json` và `phase2_human_review_manifest.json` trong repo **khác** bản đóng băng ghi trong `PHASE2A_V1_FREEZE.md`. Bản gốc chưa sửa vẫn nằm trong workspace.
