# rgb2thermal-night

Nghiên cứu **dịch ảnh RGB → ảnh nhiệt hồng ngoại (thermal IR) cho cảnh ban đêm**. Repo lưu tiến độ, quyết định và kết quả từ 08/2026 đến 11/2026: code riêng của dự án, báo cáo và bảng số. **Repo không chứa** dataset, trọng số hay ảnh sinh hàng loạt (xem [THIRD_PARTY.md](THIRD_PARTY.md) để tải lại).

> **Chạy thử mô hình trên ảnh của bạn** (3 lệnh: cài → tải → chạy; Windows / Linux, GPU NVIDIA ≥ 8 GB): [`docs/QUICKSTART.md`](docs/QUICKSTART.md). LoRA đã fine-tune: release [`v0.6.1`](https://github.com/holisurt/rgb2thermal-night/releases/tag/v0.6.1) (model card: [`checkpoints/MODEL_CARD.md`](checkpoints/MODEL_CARD.md)).
>
> **Try the model on your own images** (install → download → run): [`docs/QUICKSTART.md`](docs/QUICKSTART.md) · release [`v0.6.1`](https://github.com/holisurt/rgb2thermal-night/releases/tag/v0.6.1).

## Câu hỏi nghiên cứu

1. **Baseline:** ThermalGen (NeurIPS 2025) hoạt động thế nào theo CFG, solver/NFE, trên ảnh ngoài phân bố, và với detector downstream?
2. **So sánh:** trên ảnh đêm MSRS, ThermalGen, TherA (CVPR 2026) và PID khác nhau ra sao khi dùng chung một protocol?
3. **Cải thiện TherA:** vì sao TherA cho ảnh quá sáng trên MSRS đêm? Sửa lúc inference (khởi tạo tối, VLM) và fine-tune LoRA trên 517 ảnh đêm có đuổi kịp ThermalGen không?

## Kết quả chính

**Tập night152-clean** (98 ảnh test, đã bỏ ảnh gần trùng với train; 256 px). Nguồn: `phase6_lora_finetune/final/main_table.csv` và `objects_final.csv`. F và FV là trung bình 3 seed train.

| Cấu hình | pearson | hot_frac | điểm nóng giả/ảnh | DISTS | PSNR | recall người | recall xe |
|---|---:|---:|---:|---:|---:|---:|---:|
| TherA gốc | 0.068 | 0.379 | n/a* | 0.365 | 10.52 | 0.265 | 0.441 |
| + khởi tạo tối (dk) | 0.322 | 0.428 | 6.90 | 0.259 | 21.44 | 0.354 | 0.588 |
| + dk + VLM | 0.466 | 0.577 | 5.59 | 0.223 | 23.82 | 0.597 | 0.706 |
| B0 (+dk + LoRA 1e-4, bước 6000) | 0.485 | 0.558 | 3.96 | 0.236 | 22.39 | 0.619 | 0.382 |
| F (3 seed) | 0.471 | 0.559 | 3.62 | 0.231 | 23.33 | 0.595 | 0.412 |
| FV = F + VLM (3 seed) | 0.498 | 0.607 | 3.61 | 0.226 | 23.42 | 0.667 | 0.539 |
| ThermalGen | 0.546 | 0.545 | 3.53 | 0.201 | 25.87 | 0.492 | 0.618 |

\*TherA gốc quá sáng, chỉ khoảng 3 vùng nóng/ảnh nên không so được. Ảnh hằng số đạt PSNR 24.57.

**Đọc bảng:**
- **Khởi tạo tối** sửa lỗi tông do rò tín hiệu ở t ≈ 991 (terminal SNR ≠ 0). Chỉ cần đổi lúc inference đã kéo pearson từ 0.07 lên 0.32.
- **LoRA trên ảnh đêm** (F) làm giảm mạnh điểm nóng giả (6.9 xuống 3.6 mỗi ảnh). **FV** tốt nhất trong các biến thể TherA về pearson, hot_frac và recall người.
- So với ThermalGen, xét theo **điểm ước lượng**:
  - FV cao hơn về hot_frac và recall người;
  - số điểm nóng giả ngang ThermalGen;
  - ThermalGen vẫn tốt hơn về pearson, DISTS, PSNR và recall xe.

  Có khác biệt rõ hay không phải xem CI trong báo cáo P6. Ví dụ: F so với ThermalGen về hot_frac thì CI chứa 0.
- Dữ liệu **đêm** là yếu tố quyết định: train trên ảnh ngày thì kém rõ.
- LR 2e-4 ở 4000 bước cho kết quả tương đương LR 1e-4 ở 6000 bước.

Chi tiết (CI 95% bootstrap, so sánh cặp, dao động seed, hạn chế): [`phase6_lora_finetune/P6_FINAL_REPORT.md`](phase6_lora_finetune/P6_FINAL_REPORT.md).

> ⚠ Báo cáo gửi GVHD ngày 17/11 có lỗi trình bày (dữ liệu gốc đúng). Xem [`docs/audit/AUDIT_2026-11-27.md`](docs/audit/AUDIT_2026-11-27.md).

### Các phase trước

| Phase | Kết quả |
|---|---|
| 1.2 CFG | ThermalGen-XL/2, MSRS, CFG 2.0: **FID 49.93 ± 0.10**, PSNR 24.19 ± 0.01 (3 seed). Đây là kết quả tốt nhất *theo protocol của dự án*, không phải kỷ lục chung |
| 1.3 Solver | `num_steps=50` của Dopri5 là số điểm output, không phải NFE. Với NFE thật cố định, **Euler-20** được chọn cho MSRS, FLIR và Boson |
| 2A Generalization | 175 ảnh Wikimedia (5 điều kiện), Euler-20. Phần tự động đã đóng băng v1.0. **Đánh giá bằng mắt: CHƯA XONG** |
| 3 Downstream | YOLO11s train trên nhiệt thật FLIR. Thay bằng ảnh ThermalGen chỉ giữ được **30.6% mAP50** (0.433 → 0.132) và 26.8% mAP50-95 |
| 4 So sánh (MSRS đêm, n = 182) | ThermalGen PSNR 25.73 / DISTS 0.196 / FID 70.0, so với TherA 10.64 / 0.361 / 147.9 và PID 6.47 / 0.429 / 224.6 |

## Cách đọc repo

| Thư mục | Nội dung |
|---|---|
| [`TIMELINE.md`](TIMELINE.md) | Dòng thời gian 08–11/2026. Mỗi phase: câu hỏi → làm gì → kết quả → quyết định |
| `docs/roadmaps/` | Lộ trình v1 → v3 (**v3 hiện hành**) |
| `docs/reports/` | Báo cáo mốc chung (MOC 1.2, MOC 1.3 protocol, protocol Phase 2, hướng dẫn Phase 3, hiện trạng 2026-12-03) |
| `docs/decisions/` | `DECISIONS_P6.md` (D1–D19, do người dùng quyết), `TEST_LOG_P5.md`, `TEST_LOG_P6.md` (mọi lần chạm vào tập test) |
| `docs/audit/` | Lỗi trình bày đã biết + việc còn mở |
| `docs/deliverables/` | Báo cáo đã gửi (xem README trong đó) |
| `phase1_thermalgen_baseline/` … `phase6_lora_finetune/` | Mỗi phase: script, kết quả CSV/JSON, báo cáo, vài hình |
| `code/thera_kit/` | Code P4–P6 (`thera_pid_kit`): trainer LoRA, inference, evaluator v2, hàng đợi GPU. `snapshots/` giữ bản script theo từng phiên |
| `code/thermalgen_scripts/` | Test và tiện ích riêng của dự án nằm trong cây ThermalGen, cùng 2 file upstream đã sửa |

## Checkpoints

LoRA đêm của dự án (F 3 seed + B0) **không nằm trong git**. Chúng là asset của GitHub release [`v0.6.1`](https://github.com/holisurt/rgb2thermal-night/releases/tag/v0.6.1) (bản mới nhất; cùng file `.safetensors` với `v0.6-night-lora`), định dạng `.safetensors`, kèm `lora_config.json`, `MODEL_CARD.md` và `SHA256SUMS.txt`. Chỉ phát hành LoRA của nhóm; trọng số TherA, LLaVA, TherA-VLM và dữ liệu MSRS tải từ nguồn gốc.
- Bảng file, SHA256 và cách dùng: [`checkpoints/README.md`](checkpoints/README.md). Kết quả, hạn chế và license (CreativeML Open RAIL-M): [`checkpoints/MODEL_CARD.md`](checkpoints/MODEL_CARD.md).
- **Chạy F / FV trên ảnh bất kỳ, không cần Docker (Windows / Linux):** [`docs/QUICKSTART.md`](docs/QUICKSTART.md) (`scripts/run_thermal.py`).
- Tải và kiểm SHA256: `python scripts/download_checkpoints.py` (mặc định `v0.6.1`, `--tag` chọn bản cũ; đặt file vào `weights/lora/`); trọng số bên thứ ba: `python scripts/download_weights.py`.
- Chạy train / inference / eval trong Docker: [`docs/DOCKER.md`](docs/DOCKER.md).

**Clone trên Windows:** một số đường dẫn tương đối dài tới 145 ký tự. Nên clone vào thư mục ngắn, hoặc dùng `git -c core.longpaths=true clone …`.

**Lưu ý về đường dẫn:** script dùng đường dẫn tuyệt đối `W:\RGB2Thermal\...` của máy làm việc (Windows, RTX 5060 Ti 8 GB). Repo này chủ yếu để lưu trữ và đọc. Riêng pipeline P6 (train / inference / eval) đọc được đường dẫn từ biến môi trường `DATA_ROOT`, `WEIGHTS_ROOT`, `RUNS_ROOT`, `THERA_ROOT` (`code/thera_kit/kit_paths.py`; không đặt biến thì giữ nguyên đường dẫn Windows và script báo lỗi rõ nếu không tìm thấy), có hướng dẫn chạy native (`docs/QUICKSTART.md`) và Docker (`docs/DOCKER.md`).

**Quy ước số liệu:**
- Metric vùng nóng chỉ báo ở 256 px (D8).
- CI là bootstrap theo ảnh và không chứa dao động do seed train (D17).
- Bảng *clean* (n = 98) đáng tin hơn night152 đầy đủ, vì 54 ảnh của bản đầy đủ gần trùng với train và ThermalGen đã train trên MSRS-train.
