# CORE_SANITY — gate A cho `thera_train_core.py` (CP-A, 28/10/2026, 18:25–18:40)

**Kết luận: GATE ĐẠT. Không tìm thấy lỗi trong core.** [M]
- Scheduler, đường dữ liệu và VAE khớp với inference.
- Model gốc dựng x̂0 đúng.
- Overfit 1 ảnh bằng LoRA kéo tông về đúng GT.

Vì không có lỗi để sửa, theo quyết định: **không chạy lại 2b; chấp nhận 2b âm tính.**

Cơ chế giải thích 2b âm tính (mục 6) có phần đo được [M]: rò tín hiệu do terminal SNR ≠ 0. Mối liên hệ nhân quả với lỗi của 2b là [H].

Script: `thera_pid_kit\core_sanity.py`, `core_leak_check.py`, `core_overfit.py`, `thera_infer_lora.py`, `run_gate4.ps1`. Số liệu: `P5\core_sanity\*.json`. Ảnh: `P5\core_sanity\overfit\strip_overfit_01003N.png`.

## 1. Scheduler: inference và core giống hệt [M]
| | prediction_type | beta_schedule | beta_start/end | T | steps_offset | clip_sample | set_alpha_to_one | timestep_spacing |
|---|---|---|---|---|---|---|---|---|
| infer_custom (DDIM, từ `stable-diffusion/scheduler`) | epsilon | scaled_linear | 0.00085 / 0.012 | 1000 | 1 | False | False | leading |
| core (DDPM.from_config cùng config) | epsilon | scaled_linear | 0.00085 / 0.012 | 1000 | 1 | False | False | leading |

- `alphas_cumprod` max |diff| = **0.0**.
- DDIM 100 bước chạy t = 991 → 1; train lấy t ∈ [0, 999].
- `weights\scheduler.pt` là **state của LR scheduler** (LambdaLR), không phải noise scheduler. → **Không cần sửa gì.**

## 2. Round-trip VAE theo đúng đường của core (encode fp16 → decode fp32), 4 ảnh train_night [M]
| ảnh | GT mean_int | rec mean_int | PSNR rec (dB) | z_tir std / mean |
|---|---|---|---|---|
| 00005N | 14.56 | 13.00 | 38.2 | 1.19 / −0.26 |
| 00880N | 17.00 | 15.48 | 34.1 | 1.08 / −0.34 |
| 01127N | 26.66 | 25.63 | 38.1 | 1.05 / −0.17 |
| 01374N | 16.09 | 14.73 | 39.0 | 1.19 / −0.26 |

- Input nằm đúng trong [−1, 1]. TIR là **3 kênh giống hệt nhau**. Hệ số 0.18215 (đọc từ config VAE). Latent 60×60 ở 480 px.
- `mode()` và `sample()` cho cùng PSNR (sai khác ≤ 0.001 dB).
- VAE làm tối ảnh khoảng 1–1.6 mức xám ở ảnh rất tối. Đây là giới hạn của SD-VAE, không phải lỗi.
- Token qua adapter: autocast fp16 lệch bf16 (đường của inference) 0.34% (tương đối).

## 3. x̂0 của model GỐC (palette NIGHT), 4 ảnh train, z_t dựng từ GT [M]
x̂0 = (z_t − √(1−ᾱ)·ε̂)/√ᾱ, decode fp32. Trung bình 4 ảnh (GT mean_int 18.6):

| t | x̂0 mean_int | PSNR | pearson |
|---|---|---|---|
| 50 | 17.5 | 35.2 | 0.95 |
| 200 | 18.2 | 31.9 | 0.89 |
| 500 | 17.2 | 28.6 | 0.75 |
| 700 | 14.0 | 26.6 | 0.63 |
| 900 | 13.7 | 25.6 | 0.57 |
| 990 | 15.0 | 26.2 | 0.53 |

- **Đường dữ liệu đúng:** model gốc dựng x̂0 hợp lý ở t nhỏ, và tông đúng ở mọi t.
- Đường train (fp16 + autocast) so với đường inference (fp32 UNet, adapter bf16): ε lệch trung bình **0.36%**, tối đa 1.05%. x̂0 gần như trùng.
- Với palette 2b (s0500, s2000), x̂0 ở t ≤ 500 còn **tốt hơn** NIGHT một chút: PSNR +0.3 đến +1.2, pearson +0.01 đến +0.06.

## 4. Overfit 1 ảnh (01003N, train_night): LoRA r16 / α16 trên to_q, to_k, to_v, to_out.0, lr 1e-4, 300 bước, crop 256, dropout 5/5/5, palette NIGHT [M]
- **Train:** 3.19 M tham số LoRA, 0.45 s/bước. Torch reserved 2952 MiB, alloc 2434 MiB. Loss trung bình 50 bước đầu / cuối: 0.170 / 0.151.
- **Sinh ảnh** bằng `thera_infer_lora.py`, gọi `infer_custom.load_models` / `translate_image` (fp32, DDIM100, seed per-image). **Kiểm tra độ trung thực của wrapper:** không LoRA, ảnh val30 00003N cho kết quả **trùng từng pixel** với output của `infer_custom.py` ở P1 (max |diff| = 0).

| sinh ảnh 01003N (GT mean_int 18.1) | mean_int | pearson với GT (256 px) | PSNR (480) |
|---|---|---|---|
| trước train, CFG 3.5/1.5 | 78.3 | 0.229 | 11.1 |
| trước train, CFG 0/0 | 66.8 | 0.476 | 13.5 |
| **sau train, CFG 3.5/1.5** | **28.3** | **0.770** | **21.3** |
| sau train, CFG 0/0 | 46.0 | 0.753 | 17.9 |
| *chẩn đoán:* trước train + khởi tạo tối (mục 6) | 23.1 | 0.693 | 22.3 |
| *chẩn đoán:* sau train + khởi tạo tối | 23.3 | 0.784 | 23.0 |

**Tiêu chí đạt (mean_int tiến về GT, pearson tăng rõ): ĐẠT.** mean_int 78 → 28, pearson 0.23 → 0.77. Đây là overfit trên chính ảnh train, nên nó chỉ chứng minh pipeline đúng, chưa nói gì về khả năng tổng quát.

## 5. Val ε-MSE của 2b tách theo t (val30, 480 px, nhiễu cố định; trung bình khớp `val.csv` tới 6 chữ số) [M]
| t | NIGHT | 2b s0500 | 2b s2000 | Δ s2000 − NIGHT [95% CI] | Δ tương đối |
|---|---|---|---|---|---|
| 100 | 0.4700 | 0.4584 | 0.4559 | −0.0141 [−0.0160, −0.0124] | −3.0% |
| 300 | 0.2074 | 0.1991 | 0.1971 | −0.0103 [−0.0115, −0.0092] | −5.0% |
| 500 | 0.0786 | 0.0750 | 0.0742 | −0.0044 [−0.0051, −0.0037] | −5.6% |
| 700 | 0.0223 | 0.0211 | 0.0210 | −0.0014 [−0.0017, −0.0011] | −6.2% |
| 900 | 0.0041 | 0.0039 | 0.0039 | −0.0002 [−0.0003, −0.0001] | −4.9% |

- Phần giảm **tuyệt đối** tập trung ở t thấp (100–300), chiếm khoảng 80% tổng mức giảm.
- Xét **tương đối**, mức giảm đều ở mọi t (3–6%).
- ε-MSE ở t cao rất nhỏ. Vì vậy loss ε gần như không ràng buộc vùng t ≥ 700, vốn là vùng quyết định tông toàn cục khi lấy mẫu.

## 6. Vì sao 2b âm tính: rò tín hiệu ở t cuối (terminal SNR ≠ 0)
- Lịch scaled_linear có √ᾱ(991) = **0.072**, √ᾱ(999) = 0.068 [M]. Khi train, z_t ở bước đầu của DDIM vẫn chứa 7% tín hiệu GT.
- Latent của GT MSRS đêm lệch xa 0: trung bình theo kênh trên train_night là [−0.73, −1.65, 0.63, 0.77] [M]. Đây đúng là thông tin "ảnh tối".
- `core_leak_check.py` (t = 991, fp32, 4 ảnh, GT mean_int 18.6) [M]:

| z_t đưa vào UNet | NIGHT | 2b s0500 | 2b s2000 |
|---|---|---|---|
| GT pha nhiễu (đúng tình huống lúc train) | x̂0 mean **16.0** | 10.6 | 8.9 |
| nhiễu thuần (đúng tình huống lúc suy luận) | x̂0 mean **62.5** | 88.2 | 80.3 |

- **Diễn giải:**
  - Model lấy độ sáng toàn cục từ phần tín hiệu rò (khớp với Lin et al. 2024, "Common Diffusion Noise Schedules and Sample Steps are Flawed") [M cho hiện tượng].
  - Loss ε (cả 2b lẫn LoRA) được tối ưu trên z_t **có** tín hiệu rò, nên không bao giờ phải "sinh bóng tối từ nhiễu thuần". Trong khi đó DDIM lại bắt đầu từ nhiễu thuần.
  - Palette 2b học cách dựa **nhiều hơn** vào phần rò: tối hơn khi có GT, sáng hơn khi là nhiễu thuần. Thêm CFG 3.5 khuếch đại nữa (đã đo trong P1b §5.4), kết quả là ảnh trắng xóa. [H cho mối liên hệ nhân quả với lỗi 2b]
- **Hệ quả cho P3 (LoRA):** overfit 1 ảnh vẫn kéo được tông (mean 28 ở 3.5/1.5). LoRA thay đổi cả đường "nhiễu thuần", còn palette chỉ đổi conditioning. Dù vậy, trên nhiều ảnh, rủi ro học "dựa vào phần rò" vẫn còn [H].
- **Hướng sửa đề xuất (CHƯA làm, cần quyết định):**
  - **Chỉ ở inference — khởi tạo tối:** z_T = √ᾱ_T·z̄ + √(1−ᾱ_T)·ε, với z̄ = latent trung bình theo kênh của **train_night**. Không train gì cũng đã cho mean 23 và pearson 0.69 trên ảnh 01003N (từ 78 / 0.23). Cần đánh giá trên val30.
  - **Khi train:** offset noise, hoặc rescale lịch nhiễu về zero-terminal-SNR (phải fine-tune lâu hơn, ảnh hưởng tới cả model).
