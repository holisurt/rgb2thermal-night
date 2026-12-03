# TIMELINE — 08/2026 → 11/2026

Mỗi phase ghi theo trình tự: **câu hỏi → làm gì → kết quả → quyết định**. Ngày lấy từ báo cáo và thời điểm file. Commit trong repo này được tạo ngày 2026-12-03 (không backdate); dòng thời gian thật nằm ở đây.

## 2026-08-25 → 09-07 · Chuẩn bị
- Tải bài báo (ThermalGen, TherA, ThermalGAN, pix2pix, CycleGAN, …), dựng workspace `W:\RGB2Thermal`.
- 09-07: clone ThermalGen, tạo venv (torch 2.11.0+cu128, RTX 5060 Ti 8 GB). Roadmap v1 có 3 giai đoạn: CFG → ảnh in-the-wild → so sánh TherA.

## 09-08 → 09-17 · Phase 1.1–1.2: model scaling và CFG ablation
- **Câu hỏi:** chất lượng thay đổi thế nào theo kích thước model và CFG? Có tái lập được Table 5 của paper không?
- **Làm:** sweep CFG {No-CFG, 2, 4, 7.5, 8, 16} trên MSRS, FLIR, Boson-night. Chạy full benchmark L/2 và XL/2. Chạy multi-seed (42/123/456).
- **Kết quả:**
  - XL/2, MSRS, CFG 2.0: FID **49.93 ± 0.10**, PSNR 24.19.
  - FLIR tái lập được *argmin* CFG = 4, nhưng không tái lập được FID tuyệt đối.
  - Boson lệch protocol so với paper (paper CFG 8, dự án CFG 2).
- **Quyết định:** chỉ phát biểu "tốt nhất theo protocol của dự án". Ghi mục POST-AUDIT CORRECTION (`docs/reports/MOC_THUC_NGHIEM_1_2_CFG_ABLATION.md`).
- 09-17: context export + handoff ChatGPT → Codex (`docs/archive/`). Roadmap v2 thêm Efficiency và Cross-model.

## 09-17 → 09-19 · Phase 1.3: solver và compute budget
- **Câu hỏi:** cần bao nhiêu bước tích phân?
- **Làm:** Stage 0 audit cho thấy `num_steps=50` của Dopri5 là số điểm output, không phải NFE. Sau đó chạy ablation Euler 20/30/50/75/100 với NFE thật. Stage B dùng 3 seed.
- **Kết quả:** chọn **Euler-20** cho MSRS, FLIR và Boson. Với FLIR, Euler-50 là lựa chọn nếu ưu tiên chất lượng.
- **Quyết định:** Euler-20 (NFE 20) thành protocol cho mọi phase sau (`phase1_thermalgen_baseline/reports/MOC_1_3_FINAL_REPORT.md`).

## 09-26 → 09-30 · Phase 2A: generalization trên Wikimedia
- **Câu hỏi:** ThermalGen xử lý thế nào với ảnh thật tùy ý (ngày, đêm, trong nhà, thiếu sáng, sương mưa)?
- **Làm:** 175 ảnh Wikimedia Commons có giấy phép tái sử dụng, provenance đầy đủ; Euler-20 cộng một tập tham chiếu Dopri5; bộ ảnh mù cho người đánh giá.
- **Kết quả:** phần tự động hoàn tất và **đóng băng v1.0 ngày 09-30**. Không có GT nên không tính PSNR/FID.
- **Quyết định:** H1–H7 chờ chủ dự án đánh giá bằng mắt (append-only). **Đến 2026-12-03 vẫn chưa xong.**

## 10-01 → 10-02 · Phase 3: downstream perception (FLIR + YOLO11s)
- **Câu hỏi:** detector train trên nhiệt thật giữ được bao nhiêu hiệu năng khi thay ảnh thật bằng ảnh ThermalGen?
- **Làm:** Stage 0 audit; train YOLO11s trên nhiệt thật (seed 42); đánh giá cặp trên 1 013 ảnh test.
- **Kết quả:** chỉ giữ **30.6% mAP50** (0.433 → 0.132) và 26.8% mAP50-95.
- **Quyết định:** ảnh tổng hợp không thay được ảnh thật trong protocol này. Roadmap v3 (10-02) đóng baseline ThermalGen; edge/distillation tách sang roadmap sau.

## 10-26 → 10-27 · Phase 4 (CP1–CP3): so sánh ThermalGen / TherA / PID trên MSRS đêm
- **Câu hỏi:** dùng chung protocol C1 (crop vuông, cùng evaluator), model nào tốt hơn trên ảnh đêm?
- **Làm:** CP1 dựng TherA, PID và wrapper ThermalGen. CP2 eval 182 ảnh đêm, chạy PID local. CP3 chẩn đoán day30, flir20 và night30 tăng sáng.
- **Kết quả:** ThermalGen vượt xa hai model còn lại (PSNR 25.7 so với 10.6 và 6.5). TherA cho ảnh **quá sáng**. PID bịa nội dung trên ảnh rất tối.
- **Quyết định:** buổi trình bày 27/10. Hướng tiếp theo là tìm hiểu vì sao TherA thất bại và thử fine-tune nó.

## 10-28 → 10-29 · Phase 5: chẩn đoán TherA
- **Câu hỏi:** TherA hỏng ở đâu, và sửa được lúc inference không?
- **Làm:**
  - Audit code train: không thể LoRA bằng code có sẵn → viết trainer tối thiểu. Gate core đạt.
  - Đo rò tín hiệu ở terminal SNR.
  - Thử khởi tạo tối, palette RAINY, VLM 4-bit với prompt biết đêm, và fusion với ThermalGen.
  - Chia dữ liệu: train_night 517, val30, test night152.
- **Kết quả:**
  - **Khởi tạo tối** trên night152: pearson +0.26.
  - Thêm VLM 2c: hot_frac ngang ThermalGen, nhưng điểm nóng giả gấp khoảng 1.8 lần.
  - Fusion không cải thiện thực chất → dừng.
- **Quyết định:** lên lịch hàng đợi LoRA cuối tuần (S1–S8). **Hàng đợi không bao giờ chạy**: máy khởi động lại ngày 11-11 do Windows Update.

## 11-12 → 11-16 · Phase 6: LoRA ablation và model cuối
- **Câu hỏi:** fine-tune LoRA trên ảnh đêm có cải thiện TherA không? Thành phần nào đáng giữ?
- **Làm:** 6 phiên hàng đợi GPU.
  - B0: cấu hình S1, 8000 bước, chọn checkpoint bước 6000.
  - Ablation ở 4000 bước: E1 min-SNR, E2 DoRA, E3a/E3b LR, E4 rank 32, E6 VLM lúc train, E7 zt-SNR, DAY.
  - F chạy 3 seed; FV đăng ký trước.
  - Test trên night152 và night152-clean; đánh giá theo vật thể.
- **Sự cố:**
  - DLL `cufft64_11.dll` bị lật 1 bit → Smart App Control chặn torch; đã thay DLL khớp RECORD.
  - SAC chặn matplotlib → chuyển sang vẽ SVG.
  - E2 và E4 bị cắt vì hết giờ phiên → resume.
- **Kết quả:**
  - F tốt hơn rõ so với TherA + dk.
  - FV hơn F nhất quán qua 3 seed.
  - Vẫn kém ThermalGen về pearson, DISTS và PSNR.
- **Quyết định:** D1–D19 (`docs/decisions/DECISIONS_P6.md`). F = rank 16, LR 2e-4, 4000 bước (D14). Báo cả F lẫn FV (D15, D19).

## 11-17 · Báo cáo gửi GVHD
- Gửi báo cáo tổng hợp. File chưa có trong repo (xem `docs/deliverables/README.md`).

## 11-27 · Audit trình bày
- Phát hiện 8 lỗi trình bày trong báo cáo 17/11; dữ liệu gốc vẫn đúng (`docs/audit/AUDIT_2026-11-27.md`).

## 12-03 · Bố cục lại workspace và tạo repo
- Dọn khoảng 12.2 GB:
  - xóa PID (đã loại khỏi dự án), `unet_ema.pt`, các zip trùng, `state.pt` của run đã xong;
  - giữ `state.pt` của E7;
  - giữ VAE thừa, vì chưa chạy được phép thử inference đầy đủ.
- Tạo repo này.
