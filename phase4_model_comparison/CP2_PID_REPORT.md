# CP2 — PID local + bổ sung A–F (MSRS night, n=182)

Ngày 2026-10-26 · RTX 5060 Ti 8 GB · Phạm vi: chỉ ảnh đêm `C1\msrs\rgb_night` (182) và `rgb_night30` (30).
Không động vào `TherA\.venv`, env ThermalGen, các run cũ trong `runs\`. Tất cả số ở 256×256, cùng evaluator.

## 1. PID local — cài đặt
- Repo: `W:\RGB2Thermal\P4\PID`, **commit `92a886035093e39fb852601bd39cda932720fe5f`** (2026-07-09).
- Venv: `P4\PID\.venv`, Python 3.11.9. Torch 2.11.0+cu128 / torchvision 0.26.0+cu128 (pin bằng bản của TherA), pytorch-lightning 1.9.5. Các gói khác theo đúng danh sách. Chi tiết có trong `PID\PID_P4_VERSIONS.txt` (pip freeze, SHA256 weights).
- `patch_pid.py`: đã có `PATCH_RGB2THERMAL` trong `scripts\rgb2ir_vqf8.py`, `ldm\models\diffusion\ddpm_tev.py` (và cả `ddpm.py`, `main.py`). Diff: `PID\PID_P4_patch.diff`.
- `taming\modules`: copy từ taming-transformers commit `3ba01b2`, không ghi đè (giữ `misc\coord.py` của PID). Đã có `vqvae`, `losses`, `discriminator`.
- Weights: `pretrained\PID-FLIR-c=M\flir_c_M.ckpt`, `pretrained\TeVNet_FLIR\epoch_1000.pth` (copy từ `flir-tevnet.pth`), `pretrained\vqf8_pretrained\model.ckpt` (từ vq-f8.zip).
  TeVNet load bình thường (0 missing / 0 unexpected). vq-f8 có "49 unexpected keys", là key loss/discriminator, không ảnh hưởng.
- `PID-FLIR-c=M_P4.yaml` giống hệt bản gốc từng byte. Không cần đặt `ckpt_path = null`.
- Runner: `thera_pid_kit\run_pid_local.ps1 -Block smoke|night|seeds|all`.
  Lệnh dùng: `--steps 200 --ddim_eta 0.0 --seed s --skip-existing`, kèm các biến env theo yêu cầu. Log ghi vào `logs\pid_local_<tag>.log`, màn hình chỉ in tóm tắt.

## 2. PID — smoke và full
- Smoke (5 ảnh đầu của night30): **8.57 s/ảnh, peak 4132 MiB**. ETA = 8.57 × 242 = 0.58 h, ≤ 3 h nên đã chạy full. Thư mục smoke đã xóa.
- Soi bằng mắt: output là ảnh thermal grayscale kiểu FLIR. Ở cảnh tương đối sáng (`00004N`) PID giữ được layout đường/cây. Ở cảnh rất tối, PID **bịa nội dung** (mất người, layout không khớp).
  Pipeline đúng; đây là giới hạn domain (checkpoint FLIR dùng trên ảnh MSRS rất tối).
- Full:

| Run | Ảnh | s/ảnh mean | Ghi chú |
|---|---|---|---|
| night s42 | 182/182 | 8.07 (median 8.06; 20 ảnh đầu 8.20, 20 ảnh cuối 7.93) | 0.41 h |
| night30 s123 | 30/30 | 8.00 | |
| night30 s456 | 30/30 | 8.00 | |

  Peak VRAM 4132 MiB. **Local ≈ 8.1 s/ảnh, so với T4 ~30 s/ảnh: nhanh hơn ~3.7×.** Stem output trùng 100% với input.
- (A) Theo yêu cầu: **latency của PID được đo khi desktop rảnh.**
  Lưu ý trung thực: tôi không kiểm tra process lúc PID chạy (20:24–20:59). Lúc 21:46 Chrome vẫn mở (26–29 process).

## 3. Kết quả chính (MSRS night, n=182)
KID đã đặt seed (B). FID, PSNR, SSIM, LPIPS không đổi so với CP2.

| Model | PSNR↑ | SSIM↑ | LPIPS↓ | FID↓ | KID↓ | MS-SSIM↑ | GMSD↓ | DISTS↓ | mEF1↑ | lost↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| TherA (NIGHT) | 10.64 | 0.232 | 0.584 | 147.9 | 0.1001 | 0.288 | 0.274 | 0.361 | 0.256 | 0.475 |
| ThermalGen L/2 E20 | **25.73** | **0.732** | **0.241** | **70.0** | **0.0104** | **0.787** | **0.140** | **0.196** | **0.430** | **0.412** |
| PID FLIR c=M | 6.47 | 0.119 | 0.768 | 224.6 | 0.2065 | 0.278 | 0.244 | 0.429 | 0.174 | 0.878 |

Leak theo vùng dark / dim / lit:
- TherA: 0.118 / 0.286 / 0.245
- ThermalGen: 0.079 / 0.216 / 0.195
- PID: 0.151 / 0.306 / 0.281

**Chẩn đoán oracle (C).** Đây là chẩn đoán dùng GT, chỉ để tách lỗi tông/AGC khỏi lỗi cấu trúc, **không thay thế metric gốc**.

| Model | SSIM none / affine / hist | DISTS none / affine / hist | mEF1 none / affine / hist |
|---|---|---|---|
| TherA | 0.232 / 0.721 / 0.632 | 0.361 / 0.476 / 0.282 | 0.256 / 0.041 / 0.236 |
| ThermalGen | 0.732 / 0.771 / 0.744 | 0.196 / 0.247 / 0.182 | 0.430 / 0.341 / 0.461 |
| PID | 0.119 / 0.717 / 0.596 | 0.429 / 0.488 / 0.290 | 0.174 / 0.014 / 0.163 |

- Phần lớn khoảng cách SSIM của TherA và PID là do **tông/AGC**: sau `hist`, SSIM tăng từ 0.23 lên 0.63 (TherA) và từ 0.12 lên 0.60 (PID).
  Dù vậy ThermalGen vẫn tốt hơn về cấu trúc (hist: SSIM 0.744, DISTS 0.182). CI không chồng nhau.
- **Cảnh báo về `affine`:** khi tương quan pred–GT thấp, hồi quy least-squares nén contrast. Hậu quả là SSIM tăng giả tạo, còn edge metric sụp (Canny dùng ngưỡng tuyệt đối): mEF1 0.04, lost 0.90.
  Vì vậy với edge/DISTS nên đọc **`hist`**, không nên đọc `affine`.

**Seed stability (D, night30, 3 seed).**

| | pixel_std↓ | pairwise SSIM↑ | pairwise mEF1↑ |
|---|---|---|---|
| TherA (42 / 123 / 456, per-image-seed) | 0.041 | 0.673 | **0.812** |
| ThermalGen (42+i / 10123+i / 10456+i) | **0.010** | **0.875** | 0.634 |
| PID (42 / 123 / 456) | 0.063 | 0.362 | 0.371 |

- Ở thời điểm làm bước 6, TherA và ThermalGen **chưa có** seed 123/456. Tôi bổ sung ở bước D theo đúng spec phần bổ sung, không chạy thêm gì ngoài spec.
- ThermalGen: đã assert 3 seed khác nhau trên từng ảnh và 3 tập seed không giao nhau (42–223, 10123–10152, 10456–10485). NFE = 20. Seed thực tế nằm trong `_seeds.csv`.

## 4. Timing TherA (E)
- Kiểm tra 10 ảnh đầu của night30 (`thera_pid_kit\thera_timing_check.ps1`): **36.68 s/ảnh mean**. Từng ảnh: 30.8, 29.7, rồi 37.0–41.2. Trung bình ảnh 3–10 là 38.29 s. So với smoke 30.34 s và full run 39.70 s.
  **Điều kiện "không có trình duyệt" KHÔNG thỏa:** Chrome mở 29 process. Tôi không tự đóng trình duyệt.
- Giám sát GPU mỗi 2 s trong lúc chạy:
  - Clock giữ 2752–2767 MHz, nhiệt ≤72 °C, không có clock-event reason nào active. Công suất 105–141 W, dưới limit 180 W. Vậy **không phải throttling**.
  - Đúng lúc chậm lại (từ ảnh 3): VRAM dedicated của python tăng từ 6.01 lên 6.18 GB, tổng VRAM 7.6/8.15 GB, **shared (RAM hệ thống) tăng từ 78 lên 142 MiB**, công suất tụt từ ~138 xuống ~115 W trong khi clock không đổi (GPU phải chờ).
    → Giả thuyết mạnh nhất: **VRAM tràn sang shared memory của WDDM** (sysmem fallback). Đây mới là tương quan, chưa chứng minh nhân quả.
  - Seed run 123/456 cho cùng dạng (30 s, rồi 37–39 s). PID (4.1 GB) không bị chậm dần.
- Để đo đúng điều kiện: đóng hết trình duyệt rồi chạy
  `powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\thera_timing_check.ps1`.
  Nếu vẫn chậm, có thể thử đặt "CUDA - Sysmem Fallback Policy = Prefer No Sysmem Fallback" trong NVIDIA Control Panel (chưa thử).
- Thư mục tạm đã xóa. Timing và log GPU ở `results\timing\thera_check10_20261026_214706_*.csv`.

## 5. Deviation và thay đổi code
1. `eval_common.py`: thêm `torch.manual_seed(0)` trước khi tạo KID và trước `compute()`. KID giờ lặp lại được (all = night tuyệt đối).
   Đã chạy lại common cho TherA và ThermalGen: KID đổi 0.1066→0.1001 (TherA) và 0.0110→0.0104 (ThermalGen); các metric khác giữ nguyên.
2. `struct_eval.py`: thêm `--norm {none,affine,hist}` theo từng ảnh, tự thêm hậu tố tag, ghi `norm` và `norm_note` vào summary.
   File `none` của TherA/ThermalGen là từ lần chạy CP2 (code cũ); phép tính giống hệt, chỉ thiếu field `norm`.
3. `tg_infer_dir.py`: không đổi so với CP2. Seed ThermalGen = base + index trong danh sách night30 đã sort.
4. PID: `rgb2ir_vqf8.py` tự center-crop rồi resize lên 512 (với input C1 vuông thì crop là no-op). Output RGB 512×512; evaluator chuyển sang L và resize 256 như các model khác.
5. Weights tải bằng `curl` từ URL resolve của HF, không dùng `hf_hub_download`. Kích thước khớp với HF API. Zip vq-f8 vẫn giữ ở `PID\pretrained\_dl\`.
6. Log cài đặt có một dòng `NativeCommandError`: đó là thông báo `git clone` của pip ghi ra stderr, vô hại.
   Lần chạy struct_eval PID đầu tiên bị cắt pipeline ở phía PowerShell (exit −1), nên tôi đã chạy lại đầy đủ (exit 0).
7. File mới: `run_pid_local.ps1`, `thera_timing_check.ps1`, `summarize_cp2.py`. Diff kit so với CP1: `results\kit_changes_CP1_to_CP2.diff`.

## 6. Đóng gói
- `W:\RGB2Thermal\P4\handoff_CP2_pid.zip` (7.1 MB, 83 file + `pid\`; 1 zip là đủ, không cần chia) gồm:
  - toàn bộ `results\common\*`, `results\struct\*` (kể cả `_affine`, `_hist`, `Seeds_*`), `results\timing\*`, `results\CP2_summary.md`;
  - `_timing.csv` của các run PID và các run seed TherA/ThermalGen (kèm `_seeds.csv`, `_run_config.json`);
  - log `pid_local_*`, `thera_seeds`, `thera_timing_check`, `thermalgen`;
  - `PID_P4_VERSIONS.txt` (commit), `PID_P4_patch.diff`, yaml P4, code kit đã sửa, report này;
  - `pid\`: 182 ảnh PNG 256×256 L, resize BICUBIC, cùng quy cách với `handoff_CP2_images`.
