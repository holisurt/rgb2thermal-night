# LỘ TRÌNH NGHIÊN CỨU RGB-TO-THERMAL – PHIÊN BẢN ĐỀ XUẤT MỚI

## 0. Mục tiêu

Lộ trình được nâng cấp từ 3 giai đoạn thành quy trình:

**Reproduction → Ablation → Generalization → Downstream Perception → ThermalGen Baseline Closure**

Mục tiêu của roadmap hiện tại là hoàn tất baseline ThermalGen: reproduction, ablation, generalization và downstream perception. Các hướng edge deployment, lightweight model, distillation, quantization và realtime Jetson sẽ được tách sang roadmap nghiên cứu tiếp theo.

---

# PHASE 0 – REPRODUCTION BASELINE

## 0.1. Protocol

ThermalGen paper sử dụng 4 metric:

- PSNR ↑
- SSIM ↑
- FID ↓
- LPIPS ↓

Paper đánh giá ở 256×256 với 50 denoising steps. MSRS có 1,083 train và 361 test samples.

## 0.2. Kết quả hiện tại

### ThermalGen-L/2 – full MSRS test

```text
PSNR  = 24.2179 dB
SSIM  = 0.7558
FID   = 52.6494
LPIPS = 0.2128
```

Paper:

```text
PSNR  = 24.38 dB
SSIM  = 0.76
FID   = 52.31
LPIPS = 0.21
```

Kết luận: reproduction rất sát paper, đủ tốt để dùng làm baseline.

### ThermalGen-XL/2 – full MSRS test

```text
PSNR  = 24.2375 dB
SSIM  = 0.7602
FID   = 51.5242
LPIPS = 0.2082
```

So với L/2:

```text
ΔPSNR  = +0.0196 dB
ΔSSIM  = +0.0044
ΔFID   = -1.1252
ΔLPIPS = -0.0046
```

XL/2 tốt hơn cả 4 metric nhưng mức gain nhỏ.

---

# PHASE 1 – ABLATION CÓ HỆ THỐNG

## 1.1. Model Scaling Ablation

### Mục tiêu

Kiểm tra kích thước backbone ảnh hưởng thế nào đến chất lượng.

### Cấu hình

Ưu tiên:

```text
ThermalGen-B/2
ThermalGen-L/2
ThermalGen-XL/2
```

Nếu checkpoint B/2 khả dụng.

### Giữ cố định

- cùng MSRS test set;
- cùng preprocessing;
- cùng resolution;
- cùng sampling steps;
- cùng seed/protocol;
- cùng metric implementation.

### Bảng cần tạo

| Model | Params | PSNR | SSIM | FID | LPIPS | VRAM | Time/img |
|---|---:|---:|---:|---:|---:|---:|---:|
| B/2 | | | | | | | |
| L/2 | | 24.2179 | 0.7558 | 52.6494 | 0.2128 | | |
| XL/2 | | 24.2375 | 0.7602 | 51.5242 | 0.2082 | | |

### Câu hỏi nghiên cứu

**Model lớn hơn có cải thiện đủ nhiều để bù chi phí tính toán không?**

---

# PHASE 1.2 – CFG ABLATION

## 1.2.0. Tổng quan & Các hiệu chỉnh phương pháp luận

### 4 Điểm hiệu chỉnh trọng yếu so với roadmap cũ:
1. **Paper ThermalGen Table 5 KHÔNG báo cáo PSNR/SSIM**: Table 5 của bài báo gốc chỉ đo và báo cáo **FID** theo thang Classifier-Free Guidance (CFG). Mọi kết luận của tác giả về "optimal CFG" đều dựa trên phân phối sinh (FID), không phải độ khớp từng pixel (PSNR/SSIM).
2. **Thang đo CFG gốc của Paper**: Table 5 thử nghiệm trên 2 dataset với các mức:
   - Thang CFG: `No-CFG ("-"), 2.0, 4.0, 8.0, 16.0`
   - Datasets: **Boson-night** và **FLIR**.
3. **Paper KHÔNG có CFG = 7.5**: Mức CFG = 7.5 là giá trị mở rộng do nghiên cứu này tự đề xuất (phỏng theo Stable Diffusion), không có trong bài báo gốc.
4. **Bản chất kỹ thuật của mã nguồn (`No-CFG` thay vì `CFG=1.0`)**:
   Trong mã nguồn thực tế của ThermalGen (`thermalgen_demo.py` và `thermalgen.py`):
   ```python
   self.use_cfg = self.model_config['cfg_scale'] > 1.0
   if self.use_cfg:
       # Nâng đôi batch để chạy song song conditional và null conditioning (y_null = 1000)
       color_images = torch.cat([color_images, color_images], 0)
       y = torch.cat([dataset_idx, y_null], 0)
   else:
       # Không kích hoạt guidance, chỉ chạy standard conditional forward
       y = dataset_idx
   ```
   Do đó, khi đặt `cfg_scale <= 1.0`, cơ chế guidance hoàn toàn bị tắt. Việc gọi cấu hình này là "CFG=1.0" trong phần reproduction là không chuẩn xác về mặt thuật ngữ. Cần định danh chính xác là **"No-CFG"**.

---

### Dữ liệu đối chiếu gốc từ Paper ThermalGen (Table 5)

*Trích lục Table 5: FID performance across CFG scale factors:*

| CFG Scale | Boson-night FID | FLIR FID | Ghi chú từ Paper |
|:---|:---:|:---:|:---|
| **No-CFG ("-")** | 161.22 | 70.09 | Baseline không dùng guidance |
| **2.0** | 157.57 | 66.54 | Guidance nhẹ |
| **4.0** | 126.50 | **63.43** | **Optimal trên FLIR** |
| **8.0** | **116.46** | 68.24 | **Optimal trên Boson-night** |
| **16.0** | 137.95 | N/A *(không báo cáo)* | Guidance quá mạnh gây suy giảm phân phối |

**Phân tích của Paper**:
- Trên Boson-night, guidance mạnh (CFG = 8.0) đạt FID tốt nhất (116.46), giúp định hình rõ nét style nhiệt trong điều kiện ban đêm thiếu sáng.
- Trên FLIR, guidance vừa phải (CFG = 4.0) đạt FID tối ưu (63.43); tăng lên 8.0 khiến FID tăng lên 68.24 (chất lượng giảm).
- **Paper KHÔNG báo cáo kết quả CFG cho MSRS trong Table 5**. Do đó, MSRS cần một nghiên cứu độc lập có hệ thống.

---

### Chiến lược Metric & Phân định phạm vi

Tuyệt đối không gộp tất cả metric thành một bảng rồi gọi chung là "Paper Reproduction". Thí nghiệm được phân tách minh bạch thành 2 luồng:

1. **A. Paper Reproduction**: Lấy **FID** làm metric duy nhất và cốt lõi để so sánh trực tiếp với Table 5.
2. **B. Extended Image-Quality Analysis**: Đo lường đa chiều trên 4 metric:
   - **PSNR (dB)**: *Pixel-level fidelity* – Độ sai lệch $L_2$ giữa ảnh sinh và Ground Truth ở không gian pixel.
   - **SSIM**: *Structural similarity* – Mức độ bảo toàn cấu trúc cạnh, độ tương phản và độ chói.
   - **LPIPS**: *Perceptual similarity* – Khoảng cách đặc trưng sâu cảm thụ thị giác (AlexNet backbone).
   - **FID**: *Distribution similarity* – Khoảng cách Fréchet giữa phân phối ảnh thật và ảnh sinh trên không gian đặc trưng Inception-V3 (*Lưu ý: FID là metric phân phối generative, không phải detection metric*).

---

## 1.2.1. Paper Reproduction (Table 5)

### Giao thức thực nghiệm (Reproduction Protocol)
- **Model Backbone**: `ThermalGen-L/2` (Model chuẩn được benchmark xuyên suốt Table 4 và Table 5 trong paper).
- **Datasets**: `Boson-night` (3 flight maps) và `FLIR` (toàn bộ 1,013 ảnh align_validation).
- **Dải CFG gốc**: `[No-CFG, 2.0, 4.0, 8.0, 16.0]`.
- **Metric chính**: `FID`.
- **Mục tiêu**: Xác thực xem có tái hiện được xu hướng chữ U của FID không:
  - Boson-night có đạt cực tiểu FID tại CFG = 8.0 hay không?
  - FLIR có đạt cực tiểu FID tại CFG = 4.0 hay không?

### BẢNG 1: Paper Table 5 vs Our FID Reproduction

| Dataset | CFG Scale | Paper FID | Ours FID | Difference (Δ) | Relative Diff (%) | Xu hướng (Trend Match) |
|:---|:---|:---:|:---:|:---:|:---:|:---:|
| **Boson-night** | No-CFG | 161.22 | 244.64 | +83.42 | +51.7% | Baseline |
| **Boson-night** | 2.0 | 157.57 | **202.93** | +45.36 | +28.8% | **Ours Best** (Giảm mạnh -41.7 FID) |
| **Boson-night** | 4.0 | 126.50 | 230.41 | +103.91 | +82.1% | Tăng trở lại |
| **Boson-night** | 8.0 | **116.46** | 249.76 | +133.30 | +114.5% | *Paper Best* (Bị quá bão hòa nhiệt) |
| **Boson-night** | 16.0 | 137.95 | 263.41 | +125.46 | +90.9% | Suy thoái phân phối nặng |
| **FLIR** | No-CFG | 70.09 | 100.57 | +30.48 | +43.5% | Baseline |
| **FLIR** | 2.0 | 66.54 | 95.61 | +29.07 | +43.7% | Giảm đều (-4.96 FID) |
| **FLIR** | 4.0 | **63.43** | **91.90** | +28.47 | +44.9% | **Trùng khớp tuyệt đối (Paper & Ours Best)** |
| **FLIR** | 8.0 | 68.24 | 102.43 | +34.19 | +50.1% | Tăng trở lại (+10.53 FID) |
| **FLIR** | 16.0 | N/A | 120.42 | N/A | N/A | Suy giảm phân phối mạnh |

*Đánh giá kết quả (hiệu chỉnh sau audit):*
- **Best CFG theo Paper**: Boson-night = 8.0 | FLIR = 4.0
- **Best CFG theo Reproduction**: Boson-night = **2.0** | FLIR = **4.0**
- **Khả năng tái hiện xu hướng (Reproducibility)**:
  - **FLIR**: tái hiện được vị trí cực tiểu/argmin tại **CFG = 4.0**, nhưng không tái hiện absolute FID. Chưa có controlled experiment đủ để quy độ lệch tuyệt đối cho riêng sample count.
  - **Boson-night**: mismatch vẫn là vấn đề mở. Protocol hiện tại dùng 500 uniform-index patches từ `thermalmappingBosonNight_0` (Flight 1), và đạt cực tiểu tại CFG = 2.0 thay vì 8.0. Chưa được phép kết luận nguyên nhân là thermal clipping, flight composition, preprocessing hay sample count nếu chưa có thí nghiệm kiểm soát.

---

## 1.2.2. Extended CFG Study: Pixel & Perceptual Analysis

Nghiên cứu mở rộng nhằm giải quyết câu hỏi trung tâm: **"Optimal CFG có phụ thuộc vào đặc tính dataset và dung lượng mô hình (model capacity) hay không?"**

### Cấu hình mở rộng:
- **Models so sánh**: `ThermalGen-L/2` (634M params) và `ThermalGen-XL/2` (935M params).
- **Datasets**: `MSRS` (361 test images), `Boson-night`, và `FLIR`.
- **Dải CFG khảo sát**: `[No-CFG, 2.0, 3.0, 4.0, 5.0, 6.0, 7.5, 8.0, 10.0, 16.0]`.
  - *No-CFG, 2.0, 4.0, 8.0, 16.0*: Các điểm neo từ bài báo gốc.
  - *7.5*: Điểm mở rộng phỏng theo tiêu chuẩn diffusion tổng quát.
  - *3.0, 5.0, 6.0, 10.0*: Các điểm trung gian giúp phân giải mịn đường cong đáp ứng CFG.

### Dữ liệu Quick Sweep hiện có (Được lưu giữ làm tiền đề)

#### 1. XL/2 MSRS CFG Quick Sweep – PSNR/SSIM (30 samples)
*(Nghiên cứu mở rộng ban đầu, không phải reproduction Table 5)*

| CFG Scale | PSNR (dB) | SSIM | Ghi chú quan sát |
|:---:|:---:|:---:|:---|
| **No-CFG** | **25.0008** | **0.7744** | Cao nhất về độ khớp pixel và cấu trúc |
| **2.0** | 24.8796 | 0.7711 | Giảm nhẹ (-0.12 dB) |
| **3.0** | 24.5760 | 0.7670 | Giảm đều |
| **4.0** | 24.3454 | 0.7593 | |
| **5.0** | 24.1113 | 0.7521 | |
| **6.0** | 23.9222 | 0.7474 | |
| **7.5** | 23.7814 | 0.7430 | Điểm mở rộng |
| **8.0** | 23.7935 | 0.7422 | |
| **10.0** | 23.7258 | 0.7404 | |

#### 2. L/2 Cross-Dataset CFG Quick Sweep – PSNR/SSIM (Deterministic Uniform-Index Sampling, K=30)
*(Thực hiện với deterministic evenly spaced index sampling K=30 trên cả 3 tập dữ liệu; đây không phải semantic stratification.)*

| CFG Scale | MSRS PSNR | MSRS SSIM | Boson PSNR | Boson SSIM | FLIR PSNR | FLIR SSIM |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **No-CFG** | **25.2529** | **0.7757** | 7.3731 | **0.1551** | **17.4870** | **0.5122** |
| **2.0** | 24.9491 | 0.7720 | **7.3906** | 0.1419 | 17.4398 | 0.5087 |
| **3.0** | 24.3106 | 0.7605 | 7.2523 | 0.1262 | 17.0207 | 0.4996 |
| **4.0** | 24.1598 | 0.7535 | 7.2740 | 0.1089 | 16.9998 | 0.4942 |
| **5.0** | 23.5000 | 0.7407 | 6.9878 | 0.0820 | 16.5580 | 0.4809 |
| **6.0** | 23.1781 | 0.7316 | 6.6584 | 0.0716 | 16.7247 | 0.4697 |
| **7.5** | 23.2564 | 0.7297 | 6.5911 | 0.0707 | 16.3668 | 0.4676 |
| **8.0** | 23.1586 | 0.7274 | 6.4914 | 0.0653 | 16.3368 | 0.4576 |
| **16.0** | 23.1144 | 0.7249 | 5.9797 | 0.0587 | 16.0045 | 0.4361 |

*Nhận xét sơ bộ từ Quick Sweep:*
- Về mặt **pixel fidelity** (PSNR/SSIM), xu hướng suy giảm đơn điệu theo CFG xuất hiện nhất quán trên cả 3 datasets: `No-CFG > CFG 2 > ... > CFG 16`.
- Điều này tạo nên sự đối lập trực tiếp với Table 5 (nơi CFG 4 hoặc 8 đạt FID tốt nhất), gợi mở sự tồn tại của **Fidelity–Perceptual Trade-off**.

---

### Giao thức Lấy mẫu (Sampling Protocol)

Để tăng tính tái lập và tránh prefix sampling bias rõ ràng (không tuyên bố loại bỏ hoàn toàn selection bias):
1. **Tuyệt đối không dùng `sorted(...)[:N]`** vì sẽ làm biến dạng phân phối dữ liệu (ví dụ: chỉ lấy toàn ảnh chụp ban ngày hoặc ảnh tĩnh).
2. **Nguyên tắc cốt lõi**:
   - Tính tất định (Deterministic & Reproducible): Cố định `seed = 42`.
   - Tính đồng nhất mẫu (Sample Alignment): Cùng danh sách file/chỉ số index được áp dụng chính xác cho mọi mức CFG, mọi model, và mọi phương pháp so sánh.
   - Chiến lược Deterministic Uniform-Index Sampling: Chia đều không gian chỉ số `[0, N-1]` thành $K$ đoạn bằng nhau và lấy index cách đều. Không gọi đây là semantic stratification nếu chưa định nghĩa strata.
3. **Phân định Quick Sweep vs. Full Benchmark**:
   - Quick Sweep: Dùng $K=30$ deterministic uniform-index samples để khảo sát sơ bộ.
   - Protocol Phase 1.2 đã chạy: MSRS = full 361 test images; FLIR = 361/1,013 uniform-index pairs; Boson-night = 500/7,632 uniform-index patches từ Flight 1. Một full benchmark FLIR/Boson toàn bộ vẫn là protocol khác và chưa được thay thế bằng các subset hiện tại.

---

## 1.2.3. Giả thuyết Nghiên cứu (Research Hypotheses)

Các giả thuyết cần được kiểm chứng thông qua thực nghiệm (phải đối chiếu dữ liệu trước khi kết luận):
- **H1 (Dataset-Dependency)**: *Optimal CFG phụ thuộc chặt chẽ vào phân phối miền của dataset.* (Ảnh vệ tinh Boson-night có thể phản ứng khác hoàn toàn ảnh đường phố mặt đất MSRS/FLIR).
- **H2 (MSRS Structural Priority)**: *MSRS có thể tối ưu ở CFG thấp (No-CFG hoặc 2.0)* do cặp ảnh RGB-Thermal được căn chỉnh rất chính xác (pixel-aligned), khiến việc can thiệp guidance mạnh làm lệch cấu trúc hình học có sẵn.
- **H3 (Boson Contrast Amplification)**: *Boson-night hưởng lợi từ CFG cao (xung quanh 8.0)* vì ảnh viễn thám đêm có độ tương phản tự nhiên rất thấp; guidance mạnh đóng vai trò tăng cường độ tách biệt nhiệt độ (thermal contrast).
- **H4 (FLIR Moderate Guidance)**: *FLIR đạt tối ưu ở mức CFG trung gian (xung quanh 4.0)* do đặc thù camera xe hơi ADAS cần cân bằng giữa cấu trúc vật thể và phân bố nhiệt động học.
- **H5 (Fidelity–Perceptual Trade-off)**: *Tăng CFG cải thiện chất lượng cảm thụ và phân phối sinh (giảm FID/LPIPS) nhưng bắt buộc phải đánh đổi bằng sự suy giảm độ khớp pixel trực tiếp (giảm PSNR/SSIM).*
- **H6 (Capacity-Dependent Response)**: *Mô hình dung lượng lớn hơn (XL/2 vs L/2) có khả năng điều hướng style tốt hơn ở CFG thấp, do đó có thể đạt điểm bão hòa guidance sớm hơn.*

---

## 1.2.4. Khung Phân tích Khoa học (Scientific Analysis Framework)

Sau khi thu thập đầy đủ 4 metrics trên toàn bộ các cấu hình, tiến hành trả lời 9 câu hỏi cốt lõi:
1. **Dataset-specificity**: Giá trị CFG tối ưu có phân hóa rõ rệt giữa MSRS, FLIR và Boson-night không?
2. **Boson-night Validation**: Boson-night có thực sự đạt đỉnh phân phối tại CFG = 8.0 như báo cáo của Paper Table 5 không?
3. **FLIR Validation**: FLIR có đạt điểm cực tiểu FID tại CFG = 4.0 như bài báo khẳng định không?
4. **MSRS Behavior**: MSRS có ưu tiên CFG thấp (No-CFG hoặc 2.0) trên cả FID hay chỉ trên PSNR/SSIM?
5. **Metric Divergence**: PSNR/SSIM và FID/LPIPS có chọn ra các mức CFG tối ưu đối nghịch nhau không?
6. **Fidelity–Perceptual Trade-off**: Đồ thị Pareto giữa PSNR và FID/LPIPS diễn biến ra sao khi tăng CFG?
7. **Model Capacity Effect**: L/2 và XL/2 có phản ứng tương đồng hay khác biệt trước thang guidance?
8. **Sensitivity Ranking**: Dataset nào nhạy cảm nhất (biến động metric lớn nhất) khi thay đổi CFG?
9. **Thermal Semantics vs. Pixel Alignment**: Việc tăng CFG có làm thay đổi phân bố nhiệt độ (style) rõ rệt hơn nhưng làm dịch chuyển biên dạng vật thể không?

---

## 1.2.5. Giao thức Đa Hạt giống (Multi-Seed Validation)

Vì ThermalGen là mô hình sinh ngẫu nhiên (diffusion/flow-matching), việc đánh giá trên 1 seed có thể chịu ảnh hưởng cục bộ của nhiễu Gaussian ban đầu.
- **Giai đoạn Quick Sweep & Screening**: Chạy trên `seed = 42` để tiết kiệm tài nguyên.
- **Giai đoạn Top Candidate Validation**: Đối với 2–3 mức CFG tiềm năng nhất trên mỗi dataset, tiến hành lặp lại thực nghiệm trên **3–5 seeds ngẫu nhiên cố định** (`seed ∈ {42, 123, 456, 789, 1024}`).
- **Báo cáo kết quả**: Báo cáo bắt buộc dưới dạng **Mean ± Standard Deviation** để chứng minh độ ổn định thống kê.

---

## 1.2.6. Hệ thống Bảng Kết quả Tổng hợp (Target Tables)

### BẢNG 2: Ma trận CFG × Dataset × PSNR (dB) ↑

| Model | Dataset | No-CFG | 2.0 | 3.0 | 4.0 | 5.0 | 6.0 | 7.5 | 8.0 | 10.0 | 16.0 |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **L/2** | **MSRS** | **24.1954** | 24.1067 | 23.8264 | 23.5266 | | | | | | |
| **L/2** | **Boson-night** | 7.3844 | **7.4439** | | 7.3782 | | | | 6.8687 | | 6.2065 |
| **L/2** | **FLIR** | **16.9973** | 16.9780 | | 16.7188 | | | | 16.2706 | | 15.8476 |
| **XL/2**| **MSRS** | **24.2926** | 24.1725 | 23.8658 | 23.5393 | | | | | | |
| **XL/2**| **Boson-night** | | | | | | | | | | |
| **XL/2**| **FLIR** | | | | | | | | | | |

---

### BẢNG 3: Ma trận CFG × Dataset × SSIM ↑

| Model | Dataset | No-CFG | 2.0 | 3.0 | 4.0 | 5.0 | 6.0 | 7.5 | 8.0 | 10.0 | 16.0 |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **L/2** | **MSRS** | **0.7566** | 0.7557 | 0.7485 | 0.7398 | | | | | | |
| **L/2** | **Boson-night** | **0.1791** | 0.1630 | | 0.1221 | | | | 0.0819 | | 0.0678 |
| **L/2** | **FLIR** | **0.5137** | 0.5101 | | 0.4990 | | | | 0.4750 | | 0.4430 |
| **XL/2**| **MSRS** | **0.7613** | 0.7604 | 0.7533 | 0.7445 | | | | | | |
| **XL/2**| **Boson-night** | | | | | | | | | | |
| **XL/2**| **FLIR** | | | | | | | | | | |

---

### BẢNG 4: Ma trận CFG × Dataset × FID ↓

| Model | Dataset | No-CFG | 2.0 | 3.0 | 4.0 | 5.0 | 6.0 | 7.5 | 8.0 | 10.0 | 16.0 |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **L/2** | **MSRS** | 51.8304 | **51.3575** | 52.6799 | 55.5190 | | | | | | |
| **L/2** | **Boson-night** | 244.64 | **202.93** | | 230.41 | | | | 249.76 | | 263.41 |
| **L/2** | **FLIR** | 100.57 | 95.61 | | **91.90** | | | | 102.43 | | 120.42 |
| **XL/2**| **MSRS** | 50.6615 | **49.9744** | 52.4579 | 56.4018 | | | | | | |
| **XL/2**| **Boson-night** | | | | | | | | | | |
| **XL/2**| **FLIR** | | | | | | | | | | |

---

### BẢNG 5: Ma trận CFG × Dataset × LPIPS ↓

| Model | Dataset | No-CFG | 2.0 | 3.0 | 4.0 | 5.0 | 6.0 | 7.5 | 8.0 | 10.0 | 16.0 |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **L/2** | **MSRS** | 0.2121 | **0.2115** | 0.2198 | 0.2307 | | | | | | |
| **L/2** | **Boson-night** | 0.6931 | 0.6699 | | **0.6653** | | | | 0.6944 | | 0.7119 |
| **L/2** | **FLIR** | 0.3482 | 0.3405 | | **0.3404** | | | | 0.3582 | | 0.3924 |
| **XL/2**| **MSRS** | **0.2082** | **0.2082** | 0.2171 | 0.2290 | | | | | | |
| **XL/2**| **Boson-night** | | | | | | | | | | |
| **XL/2**| **FLIR** | | | | | | | | | | |

---

### BẢNG 6: Điểm Cấu hình Tối ưu (Best CFG) theo Từng Metric

| Dataset | Model | Best CFG (by FID ↓) | Best CFG (by PSNR ↑) | Best CFG (by SSIM ↑) | Best CFG (by LPIPS ↓) | Metric Divergence? |
|:---|:---|:---:|:---:|:---:|:---:|:---:|
| **Boson-night** | ThermalGen-L/2 | **2.0** (202.93) | **2.0** (7.44 dB) | **No-CFG** (0.1791) | **4.0** (0.6653) | **Có** (FID vs SSIM) |
| **FLIR** | ThermalGen-L/2 | **4.0** (91.90) | **No-CFG** (17.00 dB) | **No-CFG** (0.5137) | **4.0** (0.3404) | **Có** (FID/LPIPS vs PSNR/SSIM) |
| **MSRS** | ThermalGen-L/2 | **2.0** (51.36) | **No-CFG** (24.20 dB) | **No-CFG** (0.7566) | **2.0** (0.2115) | **Nhẹ** (2.0 vs No-CFG) |
| **MSRS** | ThermalGen-XL/2| **2.0** (49.97) | **No-CFG** (24.29 dB) | **No-CFG** (0.7613) | **2.0 / No-CFG** (0.2082) | **Nhẹ** (2.0 vs No-CFG) |

---

### BẢNG 7: Phản ứng CFG theo Dung lượng Mô hình (L/2 vs. XL/2 trên MSRS)

| CFG Scale | L/2 PSNR | XL/2 PSNR | ΔPSNR (XL-L) | L/2 FID | XL/2 FID | ΔFID (XL-L) | L/2 LPIPS | XL/2 LPIPS | ΔLPIPS |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **No-CFG** | 24.1954 | **24.2926** | **+0.0972 dB** | 51.8304 | **50.6615** | **-1.1689** | 0.2121 | **0.2082** | **-0.0039** |
| **2.0** | 24.1067 | **24.1725** | **+0.0658 dB** | 51.3575 | **49.9744** | **-1.3831** | 0.2115 | **0.2082** | **-0.0033** |
| **3.0** | 23.8264 | **23.8658** | +0.0394 dB | 52.6799 | **52.4579** | -0.2220 | 0.2198 | **0.2171** | -0.0027 |
| **4.0** | 23.5266 | **23.5393** | +0.0127 dB | **55.5190** | 56.4018 | +0.8828 | 0.2307 | **0.2290** | -0.0017 |
| **8.0** | | | | | | | | | |

---

### BẢNG 8: Kiểm định Đa Hạt giống (Multi-Seed Validation: Mean ± Std qua 3 Seeds)

| Dataset | Model | Selected CFG | Seed 1 (42) | Seed 2 (123) | Seed 3 (456) | Mean ± Std FID | Mean ± Std PSNR |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **MSRS** | **L/2** | **2.0** | 51.36 | 51.13 | 51.50 | **51.33 ± 0.19** | **24.12 ± 0.02 dB** |
| **MSRS** | **XL/2** | **2.0** | 49.97 | 50.00 | 49.82 | **49.93 ± 0.10** 🏆 | **24.19 ± 0.01 dB** |
| **FLIR** | **L/2** | **4.0** | 91.90 | 91.79 | 91.69 | **91.79 ± 0.10** | **16.74 ± 0.04 dB** |
| **Boson-night** | **L/2** | **2.0** | 202.93 | 203.87 | 201.62 | **202.81 ± 1.13** | **7.46 ± 0.02 dB** |

*Đánh giá độ ổn định thống kê (hiệu chỉnh):*
- Trên cả 4 **cấu hình đã chọn**, độ lệch chuẩn của FID nhỏ ($\text{Std} \le 1.13$) và PSNR nhỏ ($\text{Std} \le 0.04\text{ dB}$) qua seeds 42/123/456.
- Kết quả này chứng minh các cấu hình đã chọn có **low stochastic-generation variance** trên cùng deterministic subset. Nó không chứng minh argmin CFG là bất biến vì các neighboring CFG chưa được multi-seed, và cũng không đo subset uncertainty.

---

## 1.2.7. Quy hoạch Đồ thị Trực quan hóa (Visualization Plan)

Sau khi hoàn tất thu thập dữ liệu, vẽ các biểu đồ chuyên dụng:
1. **Biểu đồ đơn Dataset (CFG Curves)**:
   - `Boson-night`: Đường cong CFG vs. FID, PSNR, SSIM, LPIPS.
   - `FLIR`: Đường cong CFG vs. FID, PSNR, SSIM, LPIPS.
   - `MSRS`: Đường cong CFG vs. FID, PSNR, SSIM, LPIPS.
2. **Biểu đồ đối sánh Đa Dataset & Đa Mô hình**:
   - `Best CFG Comparison Bar Chart`: Trực quan hóa giá trị CFG tối ưu giữa các datasets.
   - `Cross-Capacity Response`: So sánh độ dốc đường cong đáp ứng của L/2 vs. XL/2.
3. **Biểu đồ Đánh đổi (Trade-off Pareto Frontiers)**:
   - `FID vs. PSNR Curve`: Chứng minh sự đánh đổi giữa phân phối sinh và độ trung thực pixel.
   - `FID vs. LPIPS Curve`: Đánh giá tương quan giữa đặc trưng mạng sâu Inception và AlexNet.

---

## 1.2.8. Lộ trình Thực thi Tối ưu Chi phí Tính toán (GPU Execution Strategy)

Nhằm tối ưu hóa thời gian và tài nguyên GPU RTX 5060 Ti 8GB:

- **BƯỚC 1: Lưu giữ & Kế thừa Dữ liệu Quick Sweep**: Bảo toàn các kết quả quick sweep đã chạy thành công (XL/2 MSRS 30 samples, L/2 Cross-Dataset K=30 stratified).
- **BƯỚC 2: Chạy Paper Reproduction (Table 5)**:
  - Model: `ThermalGen-L/2`.
  - Datasets: `Boson-night` + `FLIR`.
  - CFG: `[No-CFG, 2.0, 4.0, 8.0, 16.0]`.
  - Đo `FID` (kèm PSNR/SSIM/LPIPS phụ trợ) để chốt ngay Bảng 1 đối chiếu Table 5.
- **BƯỚC 3: Full Benchmark L/2 trên MSRS**:
  - Model: `ThermalGen-L/2`.
  - Dataset: `MSRS` (toàn bộ 361 test images).
  - Khảo sát các mức trọng tâm: `[No-CFG, 2.0, 3.0, 4.0]`.
  - Đo đầy đủ 4 metrics (PSNR, SSIM, FID, LPIPS).
- **BƯỚC 4: Full Benchmark XL/2 trên MSRS**:
  - Model: `ThermalGen-XL/2`.
  - Dataset: `MSRS` (toàn bộ 361 test images).
  - Khảo sát các mức trọng tâm: `[No-CFG, 2.0, 3.0, 4.0]`.
  - Đo đầy đủ 4 metrics.
- **BƯỚC 5: Phân tích So sánh Model Capacity (L/2 vs XL/2)**: Tổng hợp Bảng 7 để trả lời H6.
- **BƯỚC 6: Mở rộng CFG Mục tiêu (Nếu cần thiết)**: Nếu đường cong FID trên MSRS xuất hiện cực tiểu bất thường ở vùng cao, mở rộng chạy thêm `CFG ∈ [5.0, 6.0, 7.5, 8.0, 10.0]`.
- **BƯỚC 7: Multi-seed Validation**: Chạy 3 seeds trên các cấu hình Top Candidate để hoàn thiện Bảng 8.

---

## 1.2.9. Mục tiêu Khoa học Cần Trả lời Cuối Cùng

Sau khi hoàn thành Phase 1.2, nghiên cứu phải trả lời dứt khoát 7 câu hỏi khoa học:
1. *Chúng ta có tái hiện thành công Table 5 của paper ThermalGen không?*
2. *Boson-night có thực sự đạt tối ưu tại CFG = 8.0 không?*
3. *FLIR có thực sự đạt tối ưu tại CFG = 4.0 không?*
4. *MSRS có hành vi khác biệt so với Boson-night và FLIR không?*
5. *Optimal CFG có mang tính phụ thuộc dataset (dataset-specific) không?*
6. *Optimal CFG có thay đổi theo kích thước mô hình (L/2 vs XL/2) không?*
7. *Có tồn tại sự đánh đổi thực sự giữa Pixel Fidelity (PSNR/SSIM) và Perceptual/Distributional Alignment (LPIPS/FID) khi điều chỉnh CFG không?*

---

# 1.3. Solver / Compute-Budget Ablation

## Methodological correction

The released inference path calls:

```python
sample_ode(sampling_method="dopri5", num_steps=50, atol=1e-6, rtol=1e-3)
```

For adaptive Dopri5, `num_steps` is the number of requested output/interpolation points, not the number of internal integration steps or NFE. Therefore, changing it from 20 to 100 is not a valid denoising-compute sweep.

## Stage 0 — completed on 2026-09-17

Two paired MSRS samples, ThermalGen-L/2, CFG 2.0, seed 42:

| Solver protocol | Requested count | Count meaning | Mean NFE | Mean model-only latency | Final output |
|---|---:|---|---:|---:|---|
| Dopri5 | 20 | output points | 47 | 3.1518 s | reference |
| Dopri5 | 100 | output points | 47 | 3.1961 s | bitwise identical to 20 |
| Fixed Euler | 20 | integration intervals | 20 | 1.3651 s | differs from Euler-50 |
| Fixed Euler | 50 | integration intervals | 50 | 3.3124 s | differs from Euler-20 |

The two-sample metrics are diagnostic only and must not be used as benchmark conclusions.

## Protocol decision

Phase 1.3 is split into two explicitly different protocols:

1. **Author-reference anchor:** adaptive Dopri5, 50 output points, `atol=1e-6`, `rtol=1e-3`, with measured actual NFE.
2. **Compute-budget ablation:** fixed Euler with exactly `20 / 30 / 50 / 75 / 100` integration intervals. Euler is selected because one interval corresponds to one SiT RHS/model evaluation, so requested steps equal measured NFE.

The fixed-Euler sweep is a **new protocol** and must not be described as the same 50-step protocol as the author Dopri5 baseline.

### Stage-A protocol table

| Protocol | Requested steps/output points | Actual NFE | PSNR | SSIM | FID | LPIPS | Model-only time/img | Peak VRAM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dopri5 author anchor | 50 output points | measured, adaptive | reported | reported | reported | reported | reported | reported |
| Fixed Euler | 20 steps | 20 | reported | reported | reported | reported | reported | reported |
| Fixed Euler | 30 steps | 30 | reported | reported | reported | reported | reported | reported |
| Fixed Euler | 50 steps | 50 | reported | reported | reported | reported | reported | reported |
| Fixed Euler | 75 steps | 75 | reported | reported | reported | reported | reported | reported |
| Fixed Euler | 100 steps | 100 | reported | reported | reported | reported | reported | reported |

Stage A used ThermalGen-L/2, seed 42, with fixed CFG per dataset: MSRS=2.0, FLIR=4.0, Boson-night=2.0. For Boson-night, Phase 1.3 uses the mixed-flight evaluation subset (Flights 1/3/5, 400 samples per flight, N=1,200) through the explicit `--boson-protocol mixed_flights` CLI option; the legacy Flight-1-only N=500 protocol remains available for Phase 1.2 reproduction.

## Stage A — completed on 2026-09-19

All six planned runs completed with paired sample order and paired `seed + sample_index` values:

```text
MSRS: Dopri5 anchor + Euler 20/30/50/75/100, N=361
FLIR: Dopri5 anchor + Euler 20/30/50/75/100, N=361
Boson mixed Flights 1/3/5: Dopri5 anchor + Euler 20/30/50/75/100, N=1,200
```

Main findings:

- Euler latency is linear in NFE (`R² > 0.99996`) while peak allocated VRAM is effectively constant.
- MSRS Euler-20 is best on all four tested quality metrics and is 54.0% faster than Dopri5.
- FLIR has a metric trade-off: Euler-20 is best on PSNR/SSIM, Euler-75 is best on Euler FID, and Dopri5 is best on overall LPIPS.
- Boson Euler-20 improves FID by 4.38% and latency by 60.6% relative to Dopri5, but its LPIPS is 0.316% worse.
- Mixed-flight Boson exposes a strong domain shift: Flight 1 is substantially easier than Flights 3 and 5.

The pre-registered rule was applied using the stricter 1% LPIPS limit. Frozen Stage-B shortlists:

```text
MSRS: Euler 20 / 30 / 50
FLIR: Euler 20 / 30 / 50
Boson mixed Flights 1/3/5: Euler 20 / 30
```

Stage A seed 42 was reused. Stage B ran only seeds 123 and 456. Stage-A evidence is in `ThermalGen/MOC_1_3_STAGE_A_RESULTS.md`; the executable runner is `ThermalGen/run_phase_1_3_stage_b.ps1`.

## Stage B - completed on 2026-09-19

All six Stage-B runs completed and passed protocol, manifest, ordered-sample, provenance, paired-RNG, exact-NFE, and environment checks. Mean ± sample standard deviation was computed over seeds `42 / 123 / 456`.

| Dataset | Registered efficiency selection | Three-seed FID | Three-seed LPIPS | Model-only time/image |
|---|---:|---:|---:|---:|
| MSRS | Euler-20 | 49.7917 ± 0.2804 | 0.210686 ± 0.000353 | 1.1781 ± 0.0074 s |
| FLIR | Euler-20 | 92.5170 ± 0.2110 | 0.341917 ± 0.000668 | 1.1793 ± 0.0077 s |
| Boson mixed Flights 1/3/5 | Euler-20 | 191.0450 ± 0.9000 | 0.772257 ± 0.000121 | 1.1772 ± 0.0080 s |

Euler-20 remained within the registered FID and LPIPS degradation limits at every seed. FLIR retains a reproducible trade-off: Euler-20 is best for PSNR/SSIM and efficiency, while Euler-50 is the quality-first alternative for FID/LPIPS.

Final report and machine-readable summary:

```text
ThermalGen/MOC_1_3_FINAL_REPORT.md
ThermalGen/results_sampling_steps/phase_1_3_stage_b_multiseed_summary.csv
```

**Phase 1.3 status: complete. Next experimental phase: Phase 2, in-the-wild / cross-domain generalization protocol design.**

---

# 1.4. Multi-seed Stability

Multi-seed stability has been evaluated for the selected Phase 1.2 CFG configurations and for the Phase 1.3 Euler shortlists. Phase 1.3 used the frozen seeds `42 / 123 / 456` on identical ordered evaluation samples and reports mean ± sample standard deviation.

The earlier generic proposal to run seeds 0-4 is retired for Phase 1.3 to avoid redundant compute after the three-seed plan was pre-registered and completed. Additional seeds should only be added if required by a later statistical protocol, not post hoc because of an inconvenient result.

---

# PHASE 2 – IN-THE-WILD / CROSS-DOMAIN GENERALIZATION

## Phase 2 execution status — 2026-09-30

**Phase 2A v1.0: frozen. Automated pipeline: complete. Owner human visual verification: pending/in progress. Phase 2B: optional and not activated.**

Freeze v1.0 bao gồm dataset, manifest, preprocessing, inference outputs, solver settings, diagnostics và deterministic review subset. Owner ratings tiếp tục theo append-only policy; không được silently overwrite rating đã ghi. Đây là single-human-rater project nên inter-rater agreement được ghi là `N/A`. Không còn GPU experiment bắt buộc nào cho Phase 2A. Human evaluation có thể được hoàn tất song song với Phase 3 và không phải dependency đầu vào cho detector. Phase 2B không chặn việc bắt đầu hoặc hoàn tất Phase 3.

Canonical freeze ledger: `ThermalGen/results_phase2/PHASE2A_V1_FREEZE.md`. File `phase2_human_review_owner01.csv` hiện chứa AI preassessment và không được xem là human evidence nếu owner chưa trực tiếp review/validate; file này nằm ngoài frozen automated-artifact tree.

The approved Wikimedia Commons protocol produced 175 traceable RGB photographs, balanced at 35 images for each of Day, Night, Indoor, Low-light, and Fog/Rain. The final manifest passed source-only review, license/provenance checks, duplicate checks, preprocessing validation, and output integrity checks.

Measured execution:

| Run | N | Actual NFE | Mean model latency | End-to-end |
|---|---:|---:|---:|---:|
| ThermalGen-L/2, Euler-20 | 175 | 20 for every image | 1.2082 s/image | 214.48 s |
| ThermalGen-L/2, Dopri5-50 reference | 50 | 32–62, mean 47.0 | 2.7944 s/image | 143.59 s |

The 50 paired solver outputs show close numerical agreement (mean absolute difference 0.00767 on a 0–1 scale; mean Pearson 0.99781), but this is solver agreement rather than thermal correctness. A deterministic 60-image blinded review package is ready. H1–H7 remain unresolved until human ratings are completed.

```text
ThermalGen/MOC_THUC_NGHIEM_PHASE_2_GENERALIZATION.md
ThermalGen/results_phase2/manifests/phase2_full_manifest.json
ThermalGen/results_phase2/human_evaluation/blinded_pass1/
```

Do not advance Phase 2 scientific claims from heuristic diagnostics alone. The remaining Phase 2A action is the append-only owner rubric and condition-consistency pass; inter-rater agreement is `N/A`. These tasks may run in parallel with Phase 3, and additional GPU inference is not required by the frozen Phase 2A protocol.

## 2.1. Vai trò

3–5 ảnh chỉ là qualitative demonstration, không nên xem là benchmark chính.

## 2.2. Mini-benchmark

Tạo các nhóm:

```text
Day
Night
Indoor
Low-light
Fog/Rain
```

Mỗi nhóm khoảng 20–50 ảnh nếu khả thi.

## 2.3. Khi không có GT thermal

Không dùng PSNR/SSIM/FID/LPIPS làm metric chính.

Dùng rubric 1–5:

| Condition | Geometry | Thermal realism | Object contrast | Artifact | Overall |
|---|---:|---:|---:|---:|---:|
| Day | | | | | |
| Night | | | | | |
| Indoor | | | | | |
| Low-light | | | | | |
| Fog/Rain | | | | | |

Quan sát:

- preservation của hình học;
- vị trí vật thể;
- thermal contrast;
- nóng/lạnh có hợp lý theo ngữ cảnh;
- hallucination;
- artifacts;
- output có chỉ là grayscale RGB hay không.

---

## 2.4. Phase 2B — Optional Paired Cross-Domain Generalization

Phase 2B là **nhánh mở rộng tùy chọn**, không phải điều kiện bắt buộc để đóng Phase 2 hoặc bắt đầu Phase 3.

Mục tiêu: nếu tìm được một dataset paired RGB–thermal bên ngoài protocol Phase 1 có provenance và alignment đủ tin cậy, đánh giá quantitative cross-domain generalization bằng ground-truth thermal thật.

Dataset candidate chỉ được kích hoạt nếu qua các gate:

- RGB và thermal thực sự synchronized / spatially aligned;
- thermal là real-sensor thermal, không phải generated/pseudo/color-map;
- split và license đủ rõ để evaluation/reporting;
- không có leakage/duplicate đáng kể với Phase 1 hoặc known training data;
- dynamic range và pair alignment qua visual audit;
- sample count đủ để metric có ý nghĩa.

Nếu được kích hoạt, protocol phải tách riêng khỏi Phase 2A và dùng:

```text
ThermalGen-L/2 + Euler-20
PSNR / SSIM / LPIPS / FID vs real thermal GT
separate manifest / result directory / report
```

Nếu không có dataset nào qua gate, **skip Phase 2B và đóng Phase 2 sau human verification của Phase 2A**.

---

# PHASE 3 – DOWNSTREAM PERCEPTION & THERMALGEN BASELINE CLOSURE

## 3.0. Vai trò của Phase 3

Phase 3 là **giai đoạn cuối cùng của baseline ThermalGen** trong roadmap hiện tại.

Các Phase trước đã trả lời:

1. ThermalGen có reproduce được kết quả paper hay không?
2. Model capacity, CFG và sampling budget ảnh hưởng thế nào đến chất lượng?
3. Cấu hình nào có trade-off chất lượng / compute hợp lý?
4. ThermalGen có generalize ngoài các benchmark paired đã dùng hay không?

Phase 3 trả lời câu hỏi cuối cùng:

> **Synthetic thermal do ThermalGen sinh ra có giữ đủ thông tin phục vụ downstream object detection hay không?**

Mục tiêu của Phase 3 không phải tiếp tục tối ưu ảnh sinh theo thị giác, mà kiểm tra xem chất lượng ảnh từ Phase 0–2 có thực sự chuyển thành giá trị cho perception hay không.

Baseline ThermalGen chỉ được xem là **đóng** khi Phase 3 hoàn tất **và** Phase 2A owner human visual verification được đóng. Phase 3 hoàn tất không tự động thay thế human evidence của Phase 2A.

Human evaluation của Phase 2A có thể được hoàn tất **song song** với Phase 3. Phase 3 không sử dụng human score của Phase 2 làm input cho detector.

---

## 3.1. Phạm vi

Phase 3 core baseline chỉ đánh giá:

```text
Ground-truth Thermal
vs.
ThermalGen Synthetic Thermal
```

Không đưa TherA hoặc RGB-to-Thermal model khác vào baseline hiện tại.

Các model/paper khác sẽ được đưa vào một roadmap nghiên cứu tiếp theo nếu phù hợp với mục tiêu edge/realtime.

---

## 3.2. Frozen ThermalGen configuration

Để tránh post-hoc tuning, Phase 3 sử dụng cấu hình ThermalGen đã được chọn từ Phase 1:

```text
Model       : ThermalGen-L/2
Resolution  : 256 × 256
Solver      : Fixed Euler
NFE         : 20
CFG         : frozen theo protocol/dataset đã lựa chọn
Seed policy : deterministic và logged
Precision   : logged
Batch size  : logged
```

Euler-20 được giữ làm cấu hình chính vì Phase 1.3 cho thấy đây là operating point quality–latency hợp lý nhất trong protocol hiện tại.

Không điều chỉnh solver, NFE hoặc CFG dựa trên kết quả detector của Phase 3.

---

## 3.3. Dataset selection gate

Dataset Phase 3 phải được audit trước khi chạy benchmark chính.

Yêu cầu tối thiểu:

1. Có ảnh thermal thật.
2. Có annotation object detection hợp lệ.
3. Có mapping RGB ↔ thermal đủ rõ để sinh synthetic thermal từ RGB và đánh giá trên cùng sample/annotation.
4. Có train / validation / test split xác định được hoặc có thể freeze split tái lập.
5. Annotation đủ cho các class quan trọng của dataset, ví dụ `Person`, `Car`, `Vehicle` hoặc class tương ứng.
6. Không sửa annotation sau khi xem kết quả model.
7. Mọi filtering và sample exclusion phải được log.
8. Kiểm tra leakage/overlap với dữ liệu ThermalGen đã biết; nếu dataset là in-domain hoặc có khả năng overlap, phải ghi rõ phạm vi claim thay vì gọi là cross-domain.
9. Kiểm tra spatial alignment RGB–thermal, image integrity và annotation integrity.

Candidate datasets có thể audit:

```text
M3FD
FLIR
AVIID
```

Danh sách trên chỉ là candidate. Dataset cuối cùng chỉ được freeze sau khi kiểm tra:

```text
pair alignment
annotation format
class mapping
split integrity
image count
license / usage
possible training overlap
```

MSRS không tự động được dùng cho Phase 3 vì roadmap hiện tại chủ yếu dùng MSRS như image-translation benchmark và chưa xác lập annotation detection phù hợp.

---

## 3.4. Core experimental design

### Branch A — Real Thermal Reference

```text
Ground-truth Thermal
        ↓
Object Detector
        ↓
Detection Metrics
```

Đây là reference branch.

### Branch B — ThermalGen Synthetic Thermal

```text
RGB
 ↓
ThermalGen-L/2
Euler-20
 ↓
Synthetic Thermal
 ↓
SAME Object Detector
 ↓
Detection Metrics
```

Hai branch phải dùng:

```text
same samples
same annotations
same detector architecture
same detector weights
same detector input resolution
same confidence threshold
same NMS settings
same metric implementation
```

Biến chính được phép thay đổi trong core comparison:

```text
Real Thermal
vs.
Synthetic Thermal
```

---

## 3.5. Detector protocol

Phase 3 ưu tiên **một detector duy nhất** để tránh biến baseline thành detector-comparison study.

Detector phải được freeze trước comparison chính.

Protocol phải log tối thiểu:

```text
Detector architecture
Checkpoint / training protocol
Training split
Input resolution
Batch size
Precision
Confidence threshold
IoU / NMS settings
Random seed
Hardware
Software versions
```

### Preferred baseline design

Nếu có detector checkpoint phù hợp được train trên real thermal:

```text
Train / obtain detector on REAL thermal
               ↓
        Freeze detector
               ↓
        ┌───────────────┐
        │               │
Real Thermal       Synthetic Thermal
        │               │
        └──── Same detector ────┘
```

Không fine-tune detector riêng cho Synthetic Thermal trong **core experiment**.

Lý do: core Phase 3 cần đo domain gap giữa real thermal và ThermalGen synthetic thermal, không phải khả năng detector thích nghi sau retraining.

Fine-tuning / training-on-synthetic có thể là experiment mở rộng sau này nhưng không thuộc baseline tối thiểu.

---

## 3.6. Metrics

Metric chính:

```text
mAP@0.50
mAP@0.50:0.95
Precision
Recall
```

Nếu dataset hỗ trợ, báo cáo thêm per-class AP:

```text
AP_person
AP_car
AP_vehicle
...
```

Báo cáo cả absolute gap và retention:

```text
ΔmAP50
ΔmAP50-95
ΔPrecision
ΔRecall
```

Với:

```text
ΔmAP = mAP_synthetic - mAP_real
```

và:

```text
Relative retention = mAP_synthetic / mAP_real × 100%
```

Không dùng PSNR/SSIM/FID/LPIPS làm metric chính của Phase 3. Các metric image quality chỉ được dùng để đối chiếu phụ nếu đã có từ phase trước hoặc nếu có lý do rõ ràng.

---

## 3.7. Primary result tables

### Bảng A — Core downstream comparison

| Input domain | Detector | mAP50 | mAP50-95 | Precision | Recall |
|---|---|---:|---:|---:|---:|
| Real Thermal | Frozen detector | | | | |
| ThermalGen-L/2 Euler-20 | Same frozen detector | | | | |

### Bảng B — Performance retention

| Metric | Real Thermal | Synthetic Thermal | Absolute Gap | Retention |
|---|---:|---:|---:|---:|
| mAP50 | | | | |
| mAP50-95 | | | | |
| Precision | | | | |
| Recall | | | | |

---

## 3.8. Per-class analysis

Nếu annotation cho phép:

| Class | Real Thermal AP | Synthetic Thermal AP | ΔAP |
|---|---:|---:|---:|
| Person | | | |
| Car | | | |
| Vehicle | | | |

Mục tiêu:

> Xác định class nào giữ perception information tốt và class nào chịu domain gap lớn nhất.

---

## 3.9. Per-image / failure analysis

Không chỉ báo cáo aggregate mAP.

Thu thập các trường hợp:

```text
Real Thermal detected → Synthetic missed
Real Thermal missed → Synthetic detected
Both detected correctly
Synthetic produces localization shift
Synthetic preserves object geometry but loses thermal contrast
```

Với mỗi case ưu tiên lưu:

```text
RGB
Real Thermal
Synthetic Thermal
Real-Thermal Detection
Synthetic-Thermal Detection
```

Phần này dùng để liên kết kết quả detection với failure modes quan sát ở Phase 2, nhưng không được dùng để thay thế metric định lượng.

---

## 3.10. Relationship with Phase 2

Phase 2 và Phase 3 trả lời hai câu hỏi khác nhau.

### Phase 2

```text
Does the generated thermal image
look structurally and semantically plausible?
```

### Phase 3

```text
Does the generated thermal image
preserve information useful for detection?
```

Human evaluation của Phase 2 có thể chạy song song với Phase 3.

Sau khi cả hai hoàn tất, có thể đối chiếu:

```text
Qualitative quality
        ↕
Detection performance
```

để xem ảnh nhìn tốt có đồng nghĩa với downstream usefulness hay không.

Không dùng human score Phase 2 để tune detector hoặc tune ThermalGen cho Phase 3.

---

## 3.11. Research questions

Phase 3 cần trả lời tối thiểu:

### RQ1 — Performance gap

**Detector chạy trên Synthetic Thermal mất bao nhiêu performance so với Real Thermal?**

### RQ2 — Perception retention

**ThermalGen có giữ đủ geometry và object information để detector vẫn hoạt động hay không?**

### RQ3 — Class-specific gap

**Class nào chịu domain gap lớn nhất?**

### RQ4 — Failure-mode link

**Detection failures có liên quan đến các failure mode đã quan sát trong Phase 2 hay không?**

Ví dụ:

```text
low thermal contrast
geometry distortion
small-object loss
hallucination
background confusion
```

### RQ5 — Baseline value for future edge work

**ThermalGen-L/2 + Euler-20 có đủ giá trị để đóng vai trò teacher/reference baseline cho nghiên cứu edge deployment tiếp theo hay không?**

RQ5 chỉ là đánh giá baseline để định hướng nghiên cứu sau; không được diễn giải thành tuyên bố rằng ThermalGen-L/2 có thể chạy realtime trực tiếp trên Jetson Nano B01 4GB.

---

## 3.12. Hypotheses

### H1 — Perception retention

Synthetic Thermal sẽ đạt detection performance thấp hơn Real Thermal nhưng vẫn giữ được một tỷ lệ đáng kể downstream information.

### H2 — Geometry advantage

Do Phase 2 cho thấy ThermalGen tương đối mạnh về geometry/object-position preservation, detector có thể giữ localization tốt hơn so với những gì pixel-level image-quality gap gợi ý.

### H3 — Semantic contrast bottleneck

Các object hoặc scene có thermal contrast yếu sẽ tạo ra detection degradation lớn hơn.

### H4 — Metric divergence

PSNR / SSIM / LPIPS / FID không nhất thiết dự đoán trực tiếp downstream mAP.

Các giả thuyết trên phải được đối chiếu với kết quả thực nghiệm trước khi kết luận.

---

## 3.13. Required artifacts

Phase 3 phải tạo tối thiểu:

```text
ThermalGen/
└── results_phase3/
    ├── manifests/
    ├── synthetic_thermal/
    ├── detector_predictions/
    │   ├── real_thermal/
    │   └── synthetic_thermal/
    ├── metrics/
    ├── per_class/
    ├── failure_cases/
    ├── figures/
    └── summaries/
```

Machine-readable outputs nên gồm:

```text
phase3_manifest.json
phase3_metrics.json
phase3_metrics.csv
phase3_per_class.csv
phase3_per_image.csv
```

Final report đề xuất:

```text
ThermalGen/MOC_THUC_NGHIEM_PHASE_3_DOWNSTREAM_PERCEPTION.md
```

---

## 3.14. Execution order

```text
1. Audit candidate detection datasets
2. Freeze dataset + split + class mapping
3. Freeze detector protocol
4. Prepare/generate ThermalGen synthetic thermal
5. Evaluate SAME detector on Real Thermal
6. Evaluate SAME detector on Synthetic Thermal
7. Compute aggregate + per-class metrics
8. Run per-image/failure analysis
9. Write Phase 3 report
10. Update roadmap and close ThermalGen baseline
```

Không cần chờ human evaluation Phase 2 hoàn tất để bắt đầu bước 1–8 của Phase 3.

---

## 3.15. Runtime planning trên RTX 5060 Ti 8GB

Thời gian thực tế phụ thuộc dataset và detector được freeze.

Ước tính ban đầu:

| Công đoạn | Thời gian dự kiến |
|---|---:|
| Dataset audit + manifest | 30–60 phút |
| Synthetic thermal generation | 10–30 phút |
| Detector setup / sanity check | 15–30 phút |
| Detector training nếu cần | ~1–4 giờ |
| Eval Real Thermal | 5–15 phút |
| Eval Synthetic Thermal | 5–15 phút |
| Per-class / failure analysis | 15–30 phút |
| Report + logs | 20–40 phút |

Nếu đã có detector checkpoint phù hợp: **khoảng 1–2 giờ practical**.

Nếu phải train detector: **khoảng 3–6 giờ practical**.

Các con số trên chỉ là planning estimate; runtime thực tế phải được log trong Phase 3.

---

## 3.16. Completion criteria

Phase 3 chỉ được đánh dấu complete khi:

- [x] Dataset detection đã được audit và freeze.
- [x] Train/val/test split được ghi lại.
- [x] Class mapping được freeze.
- [x] ThermalGen configuration được freeze.
- [x] Detector protocol được freeze.
- [x] Synthetic thermal generation hoàn tất.
- [x] Real Thermal detector evaluation hoàn tất.
- [x] Synthetic Thermal detector evaluation hoàn tất.
- [x] mAP50 / mAP50-95 / Precision / Recall được tính.
- [x] Per-class analysis hoàn tất nếu annotation cho phép.
- [x] Detection failure cases được lưu.
- [x] Protocol, provenance và runtime được ghi đầy đủ.
- [x] Phase 3 final report được tạo.
- [x] Main roadmap được cập nhật.

---

## 3.17. ThermalGen baseline closure

Sau khi Phase 3 và Phase 2A owner human verification đều hoàn tất, baseline ThermalGen gồm:

```text
PHASE 0
Paper reproduction
        ↓
PHASE 1
Model / CFG / Solver ablation
        ↓
PHASE 2
Cross-domain generalization
        ↓
PHASE 3
Downstream perception
        ↓
THERMALGEN BASELINE COMPLETE
```

Baseline này trả lời bốn tầng:

```text
1. Can it reproduce?
2. How should it be configured?
3. Does it generalize?
4. Is the generated representation useful for perception?
```

---

# POST-BASELINE RESEARCH DIRECTION — NOT PART OF CURRENT BASELINE

Sau khi đóng ThermalGen baseline, roadmap nghiên cứu tiếp theo sẽ tập trung vào deployment thực tế:

```text
RGB Camera
    ↓
Realtime RGB → Thermal
    ↓
Edge AI
    ↓
Jetson Nano B01 4GB
```

Các hướng candidate hiện tại:

1. Lightweight RGB-to-Thermal architecture.
2. Knowledge distillation từ ThermalGen hoặc teacher model phù hợp.
3. Quantization (`FP16`, `INT8`, hoặc phương pháp phù hợp với deployment target).
4. Model pruning nếu cần.
5. TensorRT / deployment optimization.
6. Realtime camera pipeline.
7. Latency / FPS / memory profiling trên Jetson Nano B01 4GB.
8. Các paper lightweight/realtime RGB-to-Thermal mới sẽ được audit và bổ sung sau.
9. Downstream perception chạy trên synthetic thermal realtime.
10. So sánh quality–latency–memory giữa các phương pháp edge.

Các hướng này **không được trộn vào kết quả baseline ThermalGen hiện tại**. Chúng sẽ được xây thành roadmap riêng sau khi Phase 3 hoàn tất.

---

# TÀI LIỆU THAM CHIẾU

- ThermalGen: *Style-Disentangled Flow-Based Generative Models for RGB-to-Thermal Image Translation*, arXiv:2509.24878v1.
- ThermalGen project: `xjh19971.github.io/ThermalGen`

---

# CHECKLIST

## ThermalGen baseline

- [x] ThermalGen-L/2 full MSRS reproduction
- [x] ThermalGen-XL/2 full MSRS reproduction
- [x] Model scaling ablation
- [x] CFG quick sweep
- [x] CFG full benchmark
- [x] Phase 1.3 Stage 0 solver/NFE audit
- [x] Phase 1.3 Stage A fixed-Euler compute-budget sweep
- [x] Phase 1.3 Stage B multi-seed shortlist validation
- [x] Multi-seed stability of selected configurations
- [x] Phase 1.3 runtime / VRAM benchmark
- [x] Phase 2A automated in-the-wild evaluation pipeline
- [ ] Phase 2A owner human visual verification *(can run in parallel with Phase 3)*
- Phase 2B: **optional / not activated / does not block Phase 3**
- [x] Phase 3 detection dataset audit + freeze
- [x] Phase 3 detector protocol freeze
- [x] Phase 3 synthetic thermal generation
- [x] Phase 3 Real Thermal detection evaluation
- [x] Phase 3 Synthetic Thermal detection evaluation
- [x] Phase 3 aggregate + per-class analysis
- [x] Phase 3 failure-case analysis
- [x] Phase 3 final report
- [ ] **THERMALGEN BASELINE COMPLETE**

---

## Phase 3 measured closure — 2026-10-02

**Phase 3: COMPLETE. Overall ThermalGen baseline: PENDING PHASE 2A OWNER HUMAN CLOSURE.** Phase2B remains optional/not activated; no owner human ratings were created by this run.

Exact dataset: existing Zhang et al. ICIP2020 aligned FLIR VOC variant,4,129 source train/1,013 source TEST pairs. Final TRAIN/VAL/TEST=**3,716/413/1,013**; whole100-frame numeric-ID proxy validation groups, seed42. Native classes **bicycle, car, dog, person** retained before training; dog has only13 TEST boxes. One1-pixel derived-box repair and two duplicate TRAIN car labels are documented; original data preserved.

Generator: **ThermalGen-L/2, CFG4, Euler20,256×256,FP32,batch1**; all1,013 corresponding TEST outputs passed NFE/count/hash checks. Detector: **YOLO11s**, official COCO initializer followed by real-thermal TRAIN-only fine-tuning, seed42,100epochs; selected by real-VAL mAP50–95 alone. Frozen detector SHA256 `f858eb1ff4d608c27483b50184adcbfb99e5228cd53b1620971eb1aef72af6c3`. Operating point **t*=0.24408549070358276**, selected only on413 real VAL images and shared by both branches. AP uses full ranked predictions above the fixed0.001 floor; same input/GT/classes/NMS/weights on TEST.

| Metric (0–1) | Real | Synthetic | Synthetic−Real | Retention |
|---|---:|---:|---:|---:|
| mAP50 | 0.433316 | 0.132410 | −0.300906 | 30.56% |
| mAP50–95 | 0.225948 | 0.060568 | −0.165380 | 26.81% |
| Macro precision | 0.441356 | 0.228819 | −0.212537 | 51.84% |
| Macro recall | 0.429911 | 0.138461 | −0.291450 | 32.21% |

Conditional multi-seed **not triggered**: absolute AP50–95 gap0.16538 exceeds0.02, aggregate/per-class directions agree, and inspection of10 deterministic panels showed no material opposite performance trend plausibly sensitive to detector seed. No multi-seed variance or statistical significance claim. AP50–95 retention: car37.21%, bicycle13.18%, person12.33%; dog41.53% is a ratio of near-zero AP and low support, not useful/stable dog detection.

At the shared threshold:5,900 real versus1,989 synthetic TP;4,010 GT detections lost,99 gained.1,890 common matched GT objects have mean confidence/IoU deltas−0.09369/−0.10127.43 deterministic panels saved. Synthetic is **not a performance-equivalent real-thermal replacement** in this known-domain protocol. Broad geometry in reviewed examples does not ensure preserved detection; causes and physical thermal accuracy remain unproven. Future lightweight/distillation work should benchmark these perception losses, not assume the teacher is perception-faithful. No Jetson Nano realtime claim.

Measured full training42.63 minutes; generation20.42 minutes; complete real/synthetic evaluation36.23/39.78 seconds. All65 tests and fresh result verification pass.

Artifacts: [final report](ThermalGen/MOC_THUC_NGHIEM_PHASE_3_DOWNSTREAM_PERCEPTION.md), [Stage-0 freeze](ThermalGen/results_phase3/stage0/PHASE3_STAGE0_FREEZE.md), [metrics](ThermalGen/results_phase3/metrics/phase3_metrics.json), [runtime](ThermalGen/results_phase3/metrics/phase3_runtime.json), [qualitative review](ThermalGen/results_phase3/metrics/qualitative_seed_review.json), [final integrity checklist](ThermalGen/results_phase3/stage0/final_integrity_checklist.json).
