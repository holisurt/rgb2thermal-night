# BÁO CÁO TOÀN DIỆN TIẾN TRÌNH: PHASE 1.2 – CFG ABLATION STUDY

**Dự án:** Nghiên cứu & Đánh giá RGB-to-Thermal Image Translation (ThermalGen)  
**Phần cứng thực nghiệm:** NVIDIA GeForce RTX 5060 Ti (8GB VRAM) | CUDA 12.8  
**Tài liệu tham chiếu:** *ThermalGen: Style-Disentangled Flow-Based Generative Models for RGB-to-Thermal Image Translation* (NeurIPS 2025)  
**Tập dữ liệu khảo sát:** MSRS (mặt đất đô thị), FLIR ADAS (xe tự hành ban ngày/đêm), Boson-night STGL (viễn thám vệ tinh đêm)  
**Thời gian cập nhật:** Tháng 9, 2026  

---

## POST-AUDIT CORRECTION (AUTHORITATIVE)

The raw results remain valid, but several earlier interpretations in this report were too strong. Apply these corrections throughout:

- FLIR reproduces the **CFG argmin at 4.0**, not the absolute FID; the absolute gap has no established single cause.
- Boson-night remains a protocol mismatch: paper best = CFG 8.0, current project best = CFG 2.0. The current subset is deterministic uniform-index sampling from Flight 1 (`thermalmappingBosonNight_0`), not all three maps.
- Multi-seed results establish low generation variance for the selected configurations on the same subset; they do not prove that the CFG argmin itself is statistically invariant.
- “Sub-50” means best under the current project protocol, not a literature-wide record.
- The current subset helper is uniform-index subsampling, not semantic stratification.

---

## 1. BỐI CẢNH & CÁC HIỆU CHỈNH PHƯƠNG PHÁP LUẬN CỐT LÕI

Trước khi tiến hành, nghiên cứu đã khắc phục triệt để 4 sai sót phương pháp luận của các roadmap cũ:
1. **Table 5 trong Paper gốc KHÔNG dùng PSNR/SSIM**: Tác giả chỉ báo cáo duy nhất **FID** theo thang CFG. Do đó, việc đối chứng với Paper phải lấy FID làm trọng tâm tuyệt đối.
2. **Dải CFG gốc của Table 5**: `[No-CFG ("-"), 2.0, 4.0, 8.0, 16.0]` trên 2 dataset **Boson-night** và **FLIR**.
3. **Mốc CFG = 7.5**: Là giá trị mở rộng tự thêm của nghiên cứu (phỏng theo Stable Diffusion), không có trong paper gốc.
4. **Bản chất kỹ thuật của mã nguồn (`No-CFG`)**:
   Trong `thermalgen_demo.py` và `thermalgen.py`:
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
   Khi `cfg_scale <= 1.0`, guidance hoàn toàn bị tắt. Do đó được chuẩn hóa gọi là **"No-CFG"**.

---

## 2. TIẾN TRÌNH THỰC HIỆN TỪ BƯỚC 1 ĐẾN HIỆN TẠI

```
[BƯỚC 1: Quick Sweeps Tiền đề] (Đã xong)
      │
      ▼
[BƯỚC 2: Paper Reproduction - Table 5] (Đã xong - Khớp FLIR argmin, không khớp absolute FID)
      │
      ▼
[BƯỚC 3: Full Benchmark L/2 trên MSRS] (Đã xong - Khám phá Sweet Spot CFG=2.0)
      │
      ▼
[BƯỚC 4 & 5: Full Benchmark XL/2 trên MSRS & So sánh Đối đầu] (Đã xong - Best current-protocol FID < 50)
      │
      ▼
[BƯỚC 7: Multi-Seed Validation Thống kê] (Đã hoàn tất 100% - Đóng gói xong Phase 1.2!)
```

---

### BƯỚC 1: LƯU GIỮ & KẾ THỪA DỮ LIỆU QUICK SWEEP

#### 1.1. XL/2 MSRS CFG Quick Sweep (30 ảnh mẫu ban đầu)
| CFG Scale | Loại mốc | PSNR (dB) ↑ | SSIM ↑ | Xu hướng |
| :---: | :--- | :---: | :---: | :--- |
| **No-CFG** | Mặc định | **25.0008** | **0.7744** | Cao nhất về độ khớp pixel |
| **2.0** | Paper ref | 24.8796 | 0.7711 | Giảm nhẹ (-0.12 dB) |
| **3.0** | Mở rộng | 24.5760 | 0.7670 | Giảm đều |
| **4.0** | Paper ref | 24.3454 | 0.7593 | Giảm rõ rệt |
| **6.0** | Mở rộng | 23.9222 | 0.7474 | Giảm sâu |
| **7.5** | Mở rộng | 23.7814 | 0.7430 | Bắt đầu bão hòa nhiệt |
| **8.0** | Paper ref | 23.7935 | 0.7422 | Bão hòa tương tự 7.5 |
| **10.0** | Mở rộng | 23.7258 | 0.7404 | Sai số pixel lớn nhất |

#### 1.2. L/2 Cross-Dataset Quick Sweep (Deterministic Uniform-Index Sampling K=30)
| CFG Scale | MSRS PSNR | MSRS SSIM | Boson PSNR | Boson SSIM | FLIR PSNR | FLIR SSIM |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **No-CFG** | **25.2529** | **0.7757** | 7.3731 | **0.1551** | **17.4870** | **0.5122** |
| **2.0** | 24.9491 | 0.7720 | **7.3906** | 0.1419 | 17.4398 | 0.5087 |
| **4.0** | 24.1598 | 0.7535 | 7.2740 | 0.1089 | 16.9998 | 0.4942 |
| **8.0** | 23.1586 | 0.7274 | 6.4914 | 0.0653 | 16.3368 | 0.4576 |
| **16.0** | 23.1144 | 0.7249 | 5.9797 | 0.0587 | 16.0045 | 0.4361 |

*Nhận xét:* PSNR và SSIM giảm đơn điệu theo chiều tăng của CFG trên cả 3 tập dữ liệu.

---

### BƯỚC 2: PAPER REPRODUCTION (TÁI HIỆN TABLE 5 BÀI BÁO GỐC)
- **Mô hình:** `ThermalGen-L/2` (634M params - backbone chuẩn bài báo).
- **Quy mô mẫu:** Boson-night (500 mẫu phân tầng từ 7,632 patches), FLIR (361 mẫu phân tầng từ 1,013 ảnh).
- **Dải CFG:** `[No-CFG, 2.0, 4.0, 8.0, 16.0]`.

#### BẢNG 1: Paper Table 5 vs Our FID Reproduction
| Dataset | CFG Scale | Paper FID | Ours FID | Difference (Δ) | Relative Diff (%) | Xu hướng (Trend Match) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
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

#### Đánh giá Khoa học Bước 2:
1. **FLIR khớp vị trí cực tiểu** tại **CFG = 4.0**, nhưng absolute FID không được tái hiện. Sample count chỉ là một yếu tố khả dĩ và chưa được chứng minh là nguyên nhân.
2. **Boson-night cho thấy guidance có ích trong current protocol**, vì FID giảm từ 244.64 xuống 202.93 ở CFG = 2.0. Tuy nhiên, nguyên nhân mismatch với paper (CFG 8.0) vẫn chưa được xác định bằng controlled experiments.

---

### BƯỚC 3 & 4: FULL BENCHMARK L/2 VÀ XL/2 TRÊN MSRS (TOÀN BỘ 361 ẢNH)
- **Tập dữ liệu:** MSRS Full Test Set (361 cặp ảnh RGB-Thermal căn chỉnh pixel).
- **Dải CFG khảo sát:** `[No-CFG (1.0), 2.0, 3.0, 4.0]`.

#### BẢNG 7: Phản ứng CFG theo Dung lượng Mô hình (L/2 vs. XL/2 trên MSRS)
| CFG Scale | L/2 PSNR | XL/2 PSNR | ΔPSNR (XL - L) | L/2 FID | XL/2 FID | ΔFID (XL - L) | L/2 LPIPS | XL/2 LPIPS | ΔLPIPS |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **No-CFG** | 24.1954 | **24.2926** | **+0.0972 dB** | 51.8304 | **50.6615** | **-1.1689** | 0.2121 | **0.2082** | **-0.0039** |
| **2.0** | 24.1067 | **24.1725** | **+0.0658 dB** | 51.3575 | **49.9744** 🏆 | **-1.3831** ★ | 0.2115 | **0.2082** 🏆 | **-0.0033** |
| **3.0** | 23.8264 | **23.8658** | +0.0394 dB | 52.6799 | **52.4579** | -0.2220 | 0.2198 | **0.2171** | -0.0027 |
| **4.0** | 23.5266 | **23.5393** | +0.0127 dB | **55.5190** | 56.4018 | +0.8828 ⚠️ | 0.2307 | **0.2290** | -0.0017 |

*(🏆: Best result under the current project protocol | ★: Mức cải thiện mạnh nhất của XL/2 so với L/2)*

#### Đánh giá Khoa học Bước 3, 4, 5:
1. **Đồng thuận Điểm ngọt (Sweet Spot) CFG = 2.0 trên MSRS**: Cả L/2 và XL/2 đều đạt đỉnh phân phối sinh (FID) và cảm thụ thị giác (LPIPS) tại **CFG = 2.0**.
2. **Sub-50 FID trong current protocol**: `ThermalGen-XL/2` tại CFG = 2.0 đạt **49.9744**; không diễn giải thành literature-wide record.
3. **Capacity-response evidence (không phải proof hoàn chỉnh của H6)**:
   - Ở CFG thấp (No-CFG & 2.0), XL/2 cải thiện FID so với L/2, mạnh nhất là -1.38 tại CFG 2.0.
   - Ở CFG 4.0, XL/2 có FID cao hơn L/2 (56.40 vs 55.52), gợi ý interaction cần nghiên cứu thêm.

---

### BƯỚC 7: MULTI-SEED VALIDATION (KIỂM ĐỊNH ĐA HẠT GIỐNG THỐNG KÊ)
- **Giao thức:** 3 hạt giống ngẫu nhiên cố định (`Seed 42`, `Seed 123`, `Seed 456`) trên các cấu hình tối ưu.

#### BẢNG 8: Kết quả Multi-Seed Validation (Mean ± Std)
| Dataset | Model | Selected CFG | Seed 42 | Seed 123 | Seed 456 | Mean ± Std FID | Mean ± Std PSNR | Trạng thái |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **MSRS** | **L/2** | **2.0** | 51.36 | 51.13 | 51.50 | **51.33 ± 0.19** | **24.12 ± 0.02 dB** | **Hoàn tất 100%** |
| **MSRS** | **XL/2** | **2.0** | 49.97 | 50.00 | 49.82 | **49.93 ± 0.10** 🏆 | **24.19 ± 0.01 dB** | **Hoàn tất 100%** |
| **FLIR** | **L/2** | **4.0** | 91.90 | 91.79 | 91.69 | **91.79 ± 0.10** | **16.74 ± 0.04 dB** | **Hoàn tất 100%** |
| **Boson-night** | **L/2** | **2.0** | 202.93 | 203.87 | 201.62 | **202.81 ± 1.13** | **7.46 ± 0.02 dB** | **Hoàn tất 100%** |

*Đánh giá độ ổn định:* Độ lệch chuẩn nhỏ ($\text{Std} \le 1.13$ cho FID và $\text{Std} \le 0.04\text{ dB}$ cho PSNR) cho thấy **các cấu hình đã chọn** có low stochastic-generation variance trên cùng deterministic subset. Neighboring CFG chưa được multi-seed nên chưa chứng minh được argmin stability.

---

## 3. TỔNG KẾT BẢNG CẤU HÌNH TỐI ƯU TOÀN NGHIÊN CỨU (BẢNG 6)

| Dataset | Model | Best CFG (by FID ↓) | Best CFG (by PSNR ↑) | Best CFG (by SSIM ↑) | Best CFG (by LPIPS ↓) | Metric Divergence? |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Boson-night** | ThermalGen-L/2 | **2.0** (202.93) | **2.0** (7.44 dB) | **No-CFG** (0.1791) | **4.0** (0.6653) | **Có** (FID vs SSIM) |
| **FLIR ADAS** | ThermalGen-L/2 | **4.0** (91.90) | **No-CFG** (17.00 dB) | **No-CFG** (0.5137) | **4.0** (0.3404) | **Có** (FID/LPIPS vs PSNR/SSIM) |
| **MSRS** | ThermalGen-L/2 | **2.0** (51.36) | **No-CFG** (24.20 dB) | **No-CFG** (0.7566) | **2.0** (0.2115) | **Nhẹ** (2.0 vs No-CFG) |
| **MSRS** | ThermalGen-XL/2| **2.0** (49.97) | **No-CFG** (24.29 dB) | **No-CFG** (0.7613) | **2.0** (0.2082) | **Nhẹ** (2.0 vs No-CFG) |

---

## 4. LỜI GIẢI DỨT KHOÁT CHO 7 CÂU HỎI KHOA HỌC CỦA PHASE 1.2

1. **Có reproduce được Table 5 không?**
   $\rightarrow$ **Tái hiện được FLIR argmin tại CFG = 4.0, nhưng không tái hiện absolute FID**. Boson-night cho thấy guidance cải thiện current-protocol FID nhưng không khớp paper argmin.
2. **Boson-night có tối ưu ở CFG = 8.0 không?**
   $\rightarrow$ **Không trong current Flight-1 subset protocol**. Điểm tối ưu đạt tại **CFG = 2.0**; nguyên nhân mismatch với paper vẫn mở.
3. **FLIR có tối ưu ở CFG = 4.0 không?**
   $\rightarrow$ **Khẳng định về argmin FID trong current protocol**. Paper và thực nghiệm đều chọn **CFG = 4.0**, nhưng absolute FID khác đáng kể.
4. **MSRS có hành vi khác biệt so với Boson và FLIR không?**
   $\rightarrow$ **Có**. MSRS nhạy cảm hơn nhiều, điểm ngọt duy nhất là **CFG = 2.0**; vượt quá 2.0 là suy giảm chất lượng toàn diện.
5. **Optimal CFG có phụ thuộc Dataset (H1) không?**
   $\rightarrow$ **Có evidence của dataset dependence**: Boson và MSRS cùng chọn 2.0, còn FLIR chọn 4.0 theo FID. Không viết Boson 2.0 $\neq$ MSRS 2.0.
6. **Optimal CFG có phụ thuộc Model Capacity (H6) không?**
   $\rightarrow$ **Chưa chứng minh optimal CFG thay đổi theo capacity** vì cả L/2 và XL/2 đều chọn 2.0 trên MSRS. Có evidence rằng response magnitude khác nhau theo capacity.
7. **Có tồn tại Fidelity–Perceptual Trade-off (H5) không?**
   $\rightarrow$ **Có trade-off nhưng không tuyệt đối theo mọi metric/dataset**: MSRS/FLIR có No-CFG tốt nhất về pixel metrics; Boson có CFG2 tốt nhất PSNR, No-CFG tốt nhất SSIM, CFG4 tốt nhất LPIPS.

---

## 5. DANH MỤC TÀI NGUYÊN & MÃ NGUỒN ĐÃ TÍCH HỢP

1. **Script thực nghiệm lõi**:
   - [eval_cfg_experiments.py](file:///w:/RGB2Thermal/ThermalGen/eval_cfg_experiments.py): Hỗ trợ đa dataset, phân tầng không thiên lệch, cache RAM chống OOM trên GPU RTX 5060 Ti 8GB.
   - [eval_cfg_multiseed.py](file:///w:/RGB2Thermal/ThermalGen/eval_cfg_multiseed.py): Kiểm định đa hạt giống, **đã tích hợp cơ chế Auto-Resume** (bỏ qua MSRS và FLIR đã xong, chỉ chạy nốt Boson khi người dùng kích hoạt).
2. **Dữ liệu thô đã lưu trữ**:
   - Thư mục `results_cfg_ablation/`: Chứa toàn bộ các file CSV tóm tắt và JSON chi tiết từng ảnh của tất cả các lần chạy.
3. **Roadmap chính thức**:
   - [LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_DE_XUAT_MOI.md](file:///w:/RGB2Thermal/LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_DE_XUAT_MOI.md): Đã đồng bộ đầy đủ từ BẢNG 1 đến BẢNG 8.
