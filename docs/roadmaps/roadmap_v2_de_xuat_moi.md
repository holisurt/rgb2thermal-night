# LỘ TRÌNH NGHIÊN CỨU RGB-TO-THERMAL – PHIÊN BẢN ĐỀ XUẤT MỚI

## 0. Mục tiêu

Lộ trình được nâng cấp từ 3 giai đoạn thành quy trình:

**Reproduction → Ablation → Generalization → Downstream Perception → Efficiency → Cross-model Comparison**

Mục tiêu không chỉ là đánh giá ảnh thermal sinh ra có giống ground truth mà còn xác định cấu hình tối ưu, độ ổn định, hiệu quả tính toán, khả năng tổng quát hóa và giá trị đối với perception.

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

## Phase 2 execution status — 2026-09-26

**Phase 2A automated pipeline: complete. Human visual verification: pending. Phase 2B: not activated.**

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

Do not advance scientific claims to Phase 3 on heuristic diagnostics alone. The next roadmap action is to complete the human rubric, condition-consistency pass, and rater-agreement analysis; additional GPU inference is not required by the frozen Phase 2A protocol.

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

# PHASE 3 – DOWNSTREAM PERCEPTION

## Đây là phần nâng cấp quan trọng nhất

Câu hỏi:

**Ảnh thermal sinh ra có hữu ích cho perception không?**

## 3.1. Pipeline

```text
RGB
 ↓
ThermalGen
 ↓
Synthetic Thermal
 ↓
Object Detector
```

So với:

```text
Ground-truth Thermal
 ↓
Object Detector
```

## 3.2. Models

Ưu tiên:

```text
Ground-truth Thermal
ThermalGen-L/2
ThermalGen-XL/2
TherA
```

## 3.3. Metric

```text
mAP50
mAP50-95
Precision
Recall
```

Có thể báo cáo theo class:

```text
Person
Car
Vehicle
```

## 3.4. Câu hỏi

**Pixel-level similarity cao có chuyển thành lợi ích cho detection hay không?**

Lưu ý: MSRS trong ThermalGen được mô tả là image-fusion dataset; không nên tự động xem MSRS là benchmark detection chuẩn. Khi làm downstream detection cần chọn dataset có annotation phù hợp, ví dụ M3FD/FLIR/AVIID tùy protocol.

---

# PHASE 4 – EFFICIENCY / EDGE DEPLOYMENT

## 4.1. Đo

| Model | Params | VRAM peak | Time/image | Resolution | Steps |
|---|---:|---:|---:|---:|---:|
| L/2 | | | | 256² | 50 |
| XL/2 | | | | 256² | 50 |
| TherA-cache | | | | | |

## 4.2. Protocol

- warm-up trước timing;
- chạy nhiều ảnh;
- loại warm-up khỏi timing;
- CUDA synchronization khi đo GPU time;
- ghi batch size;
- ghi precision;
- ghi peak VRAM.

## 4.3. Biểu đồ

Tạo:

1. Quality vs Latency
2. Quality vs VRAM

Mục tiêu: tìm Pareto-optimal configuration.

---

# PHASE 5 – THERMALGEN VS THERA

## 5.1. Kiến trúc khái quát

### ThermalGen

```text
RGB
 ↓
RGB conditioning
 ↓
Flow-based SiT
 ↓
Thermal
```

### TherA

```text
RGB
 ↓
Thermal-aware representation
 ↓
Latent diffusion
 ↓
TIR
```

## 5.2. Reference-cache

Ghi rõ:

**TherA – Reference-cache inference**

Không gọi đây là toàn bộ full TherA-VLM pipeline.

Reference-cache dùng hidden states đã tính trước và không cần load LLaVA khi inference.

Các cache hiện tại của repository:

```text
SUNNY.pt
CLOUDY.pt
RAINY.pt
NIGHT.pt
```

CLI hiện tại của `infer_custom.py` dùng:

```text
--rgb-dir
--output-dir
--reference-cache
```

## 5.3. Benchmark cùng input

Mỗi ảnh:

```text
RGB
 ↓
 ├── ThermalGen
 └── TherA
 ↓
Ground Truth
```

Giữ nhất quán:

- input;
- resolution;
- preprocessing;
- sampling;
- seed;
- metric implementation.

## 5.4. Quantitative

Nếu có GT:

```text
PSNR
SSIM
FID
LPIPS
```

## 5.5. Qualitative

Đánh giá:

- micro-detail;
- boundary preservation;
- thermal contrast;
- object/background separation;
- artifact;
- hallucination;
- thermal plausibility.

## 5.6. Controllability

Chạy cùng RGB với:

```text
SUNNY
CLOUDY
RAINY
NIGHT
```

Kiểm tra khả năng thay đổi thermal appearance trong khi giữ scene geometry.

---

# PHASE 6 – ROOT-CAUSE ANALYSIS

Không dừng ở bảng tổng điểm.

## 6.1. Per-image analysis

Tìm:

- top 10 ảnh tốt nhất;
- top 10 ảnh xấu nhất;
- ảnh có metric bất thường;
- ảnh XL/2 cải thiện rõ nhất;
- ảnh XL/2 gần như không cải thiện so với L/2.

## 6.2. Phân nhóm

```text
Dark scene
Bright scene
Small object
Large object
High thermal contrast
Low thermal contrast
Complex background
Occlusion
```

## 6.3. Câu hỏi

- XL/2 giúp ở điều kiện nào?
- CFG giúp ở điều kiện nào?
- CFG có trường hợp làm xấu output không?
- Tăng sampling steps có đáng với latency không?

---

# PHASE 7 – BỘ KẾT QUẢ CUỐI CÙNG

Nên có ít nhất:

### Bảng 1 – Reproduction

Paper L/2 vs Your L/2

### Bảng 2 – Model scaling

B/2 vs L/2 vs XL/2

### Bảng 3 – CFG ablation

Các CFG được khảo sát

### Bảng 4 – Sampling-step ablation

20 / 30 / 50 / 75 / 100

### Bảng 5 – Multi-seed

mean ± std

### Bảng 6 – ThermalGen vs TherA

PSNR / SSIM / FID / LPIPS

### Bảng 7 – Efficiency

VRAM / latency / params

### Bảng 8 – Downstream perception

mAP / Recall / Precision

### Hình 1

RGB | GT Thermal | L/2 | XL/2 | TherA

### Hình 2

CFG → quality

### Hình 3

Steps → quality / latency

### Hình 4

Quality → latency Pareto

---

# PHASE 8 – THỨ TỰ THỰC HIỆN

## Bước 1

Giữ baseline:

```text
L/2 full MSRS
XL/2 full MSRS
```

## Bước 2

CFG quick sweep.

## Bước 3

Top 3 CFG → full MSRS.

## Bước 4

Sampling-step ablation.

## Bước 5

Multi-seed ở cấu hình quan trọng.

## Bước 6

VRAM + latency cho L/2 và XL/2.

## Bước 7

In-the-wild.

## Bước 8

Downstream detection.

## Bước 9

TherA reference-cache.

## Bước 10

ThermalGen vs TherA.

## Bước 11

Root-cause analysis.

## Bước 12

Viết báo cáo kết quả.

---

# PHASE 9 – NHỮNG ĐIỂM BỎ / SỬA TỪ ROADMAP CŨ

Không nên:

- kết luận CFG tối ưu chỉ từ 20 ảnh;
- dùng 3–5 ảnh in-the-wild làm benchmark định lượng;
- chỉ dựa vào PSNR/SSIM/FID/LPIPS để kết luận hữu ích cho perception;
- gọi reference-cache là full TherA;
- dùng CLI `--input_dir` nếu repository hiện tại yêu cầu `--rgb-dir`;
- so sánh hai model với protocol khác nhau.

---

# PHASE 10 – THU HOẠCH SAU KHI HOÀN THÀNH

Sau khi hoàn thành roadmap, bạn sẽ có:

## 1. Một reproduction baseline đáng tin cậy

Chứng minh pipeline ThermalGen của bạn reproduce được paper trên full MSRS.

## 2. Một model-scaling study

Biết B/2, L/2, XL/2 cải thiện thế nào và chi phí tăng ra sao.

## 3. Một CFG study

Biết vùng CFG phù hợp cho MSRS thay vì giả định trước một giá trị.

## 4. Một sampling study

Biết số bước nào cho trade-off tốt giữa quality và latency.

## 5. Đánh giá stability

Có mean ± std qua nhiều seed.

## 6. Đánh giá generalization

Biết model hoạt động thế nào ngoài MSRS/training distribution.

## 7. Đánh giá perception

Biết synthetic thermal có thực sự giúp detection hay không.

## 8. Efficiency benchmark

Có dữ liệu về VRAM, latency và model size.

## 9. Cross-model benchmark

Có so sánh ThermalGen và TherA trên cùng protocol.

## 10. Root-cause analysis

Không chỉ biết "model A tốt hơn", mà biết model tốt/xấu ở loại cảnh nào và tại sao.

---

# PHASE 11 – CÁC CÂU HỎI NGHIÊN CỨU CUỐI CÙNG CÓ THỂ TRẢ LỜI

1. ThermalGen có reproduce được kết quả công bố không?
2. XL/2 có thực sự tốt hơn L/2 không?
3. CFG nào phù hợp nhất với MSRS?
4. Sampling steps bao nhiêu là hợp lý?
5. Kết quả có ổn định theo seed không?
6. Model có generalize ngoài domain huấn luyện không?
7. Synthetic thermal có giữ thông tin cần thiết cho object detection không?
8. ThermalGen và TherA khác nhau ở quality, controllability và efficiency như thế nào?
9. Model nào phù hợp hơn với deployment hạn chế tài nguyên?
10. Chất lượng tăng thêm của model lớn có đáng chi phí tính toán không?

---

# TÀI LIỆU THAM CHIẾU

- ThermalGen: *Style-Disentangled Flow-Based Generative Models for RGB-to-Thermal Image Translation*, arXiv:2509.24878v1.
- ThermalGen project: `xjh19971.github.io/ThermalGen`
- TherA: *Thermal-Aware Visual-Language Prompting for Controllable RGB-to-Thermal Infrared Translation*, arXiv:2602.19430.
- TherA official repository: `https://github.com/donkeymouse/TherA`

---

# CHECKLIST

- [x] ThermalGen-L/2 full MSRS
- [x] ThermalGen-XL/2 full MSRS
- [x] Model scaling ablation
- [x] CFG quick sweep
- [x] CFG full benchmark
- [x] Phase 1.3 Stage 0 solver/NFE audit
- [x] Phase 1.3 Stage A fixed-Euler compute-budget sweep
- [x] Phase 1.3 Stage B multi-seed shortlist validation
- [x] Multi-seed stability of selected configurations
- [x] Phase 1.3 runtime / VRAM benchmark
- [ ] In-the-wild evaluation
- [ ] Downstream detection
- [ ] TherA reference-cache
- [ ] TherA multi-condition benchmark
- [ ] ThermalGen vs TherA
- [ ] Root-cause analysis
- [ ] Final report
