# B0 — định nghĩa (P6, phiên 1, 2026-11-12)

## Tóm tắt
**B0 = cấu hình S1 của P5 (cấu hình mặc định của trainer v1), train 8000 bước.** Đây là **lựa chọn dự phòng, tạm thời**,
vì luật đã chốt ("overall_best theo val30 trong `weekend_status.json` / `best.json`") **không áp dụng được**:
hàng đợi cuối tuần P5 **chưa bao giờ chạy**.

## Vì sao không có overall_best
- `run_weekend.ps1` được hẹn `-NotBefore 2026-10-30T19:00` (PID 956). `P5\logs\weekend_phases.txt` chỉ có một dòng
  "waiting until 10/30/2026 19:00:00". Không có dòng "begin" nào.
- `run_s8.ps1` (PID 29216) cũng chỉ có dòng "waiting".
- Máy khởi động lại ngày 2026-11-11 03:31 (bản cập nhật Windows KB5132061), nên cả hai process đã mất.
- `P5\lora\` trống. Không tồn tại `weekend_status.json`, `best.json` nào, `WEEKEND_RESULTS.md` hay `S8_RESULTS.md`.
  Không có số val30 nào cho S1/S2/S3/S8.

## Luật dự phòng (không dùng night152, không dùng số test nào)
Không có bằng chứng val30 để phân biệt S1/S2/S3, nên chọn cấu hình **ít núm vặn nhất**:
- S1 = trainer v1 với toàn bộ giá trị mặc định.
- S2 thêm noise offset 0.1. Đây là một can thiệp, chưa được chứng minh trên val30.
- S3 là đối chứng dữ liệu ngày, không phải ứng viên cho mô hình đêm.

Lựa chọn này không dựa trên bất kỳ metric nào, kể cả val30.
**Nếu bạn muốn B0 khác** (ví dụ chạy S1/S2 trên val30 trước rồi áp luật cũ), hãy quyết ở phiên sau. Run B0 của P6 vẫn
dùng được như "S1 kéo dài 8000 bước".

## Cấu hình đầy đủ (`train_thera_lora_v2.py`, mặc định = v1)
| mục | giá trị |
|---|---|
| dữ liệu train | `P5\C1\train_night` (517 cặp), crop ngẫu nhiên 256 cùng vị trí cho RGB và TIR, lật ngang p = 0.5 |
| val | `P5\C1\val30_night` (30 cặp, 480 px) |
| điều kiện | palette `TherA\weights\palettes\NIGHT.pt` cố định, adapter đóng băng |
| model | TherA UNet 8 kênh, base fp16 đóng băng; LoRA fp32 r16 / α16, init gaussian, trên to_q, to_k, to_v, to_out.0 của mọi attention (3 188 736 tham số) |
| objective | ε-MSE, DDPM 1000 bước (betas của SD), t ~ U{0..999}, không noise offset, không min-SNR, không input perturbation |
| CFG dropout | 5% token→0, 5% latent RGB→0, 5% cả hai |
| tối ưu | AdamW (wd 0), lr 1e-4, warmup tuyến tính 100 bước, rồi **cosine về 0 tại bước 8000**; batch 1, grad-accum 4 (1 bước = 4 ảnh); clip 1.0; fp16 autocast + GradScaler; gradient checkpointing |
| seed | luồng dữ liệu seed 0 (`micro_rng(0, step, micro)`); init LoRA = seed toàn cục mặc định của torch (giống v1) |
| EMA | decay 0.999 (chỉ lưu, không ảnh hưởng train) |
| số bước | 8000 (S1 là 4000) |
| checkpoint | mỗi 500 bước; monitor mỗi 1000; select val30 ở 2000/4000/6000/8000 (+ EMA ở 8000) |
| eval chọn ckpt | val30, DDIM100, CFG 3.5/1.5, khởi tạo tối z̄ = `P5\core_sanity\overfit\train_night_latent_mean.pt`, seed 42 per-image, fp32, `diag_eval_v2` 256 px tol 2 |
| luật chọn ckpt | pearson lớn nhất; nếu \|Δ\| < 0.005 thì chọn hot_frac cao hơn |

## Số val30 hiện có (tham chiếu, P5 `results\val30_darkinit_ab`, n = 30)
| model | pearson [95% CI] | hot_frac | DISTS | mean_int |
|---|---|---|---|---|
| TherA NIGHT (khởi tạo chuẩn) | 0.0622 [−0.009, 0.129] | 0.383 | 0.357 | 75.1 |
| **TherA NIGHT + khởi tạo tối = điểm xuất phát của B0 (bước 0)** | **0.3401** [0.283, 0.398] | **0.487** | 0.249 | 18.7 |
| cấu hình B0 sau train | chưa có, sẽ ghi ở `runs\B0\select.csv` | | | |

Smoke 50 bước của S1 (P5): val ε-MSE 0.15649 → 0.15277. Phép hồi quy P6 (a) chạy lại đúng 50 bước này.
