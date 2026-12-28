# CP0_REPORT: CP0+ chạy qua đêm 12/12/2026 (T0 03:13:13)

Đầu vào: `FROZEN\v1\FROZEN_LEDGER_v1_12-12.md` và prompt CP0+. Prompt được ưu tiên hơn sổ: chọn MSRS + FMB-đêm + M3FD-đêm, KAIST test-đêm làm dự phòng.
Mọi đường dẫn tương đối tính từ `W:\RGB2Thermal\`. Chi tiết từng câu hỏi ở `VERIFY_ANSWERS.md`.

## 1. Tóm tắt

- **Trạng thái:** CP0 hoàn tất qua hai lượt.
  - CP0+ (03:13–05:29) bị Windows Update khởi động lại lúc 05:29. Không có file hỏng (mục 10).
  - CP0-finish (14:08–15:19) chạy nốt s44, pha E, bước 3, báo cáo này và zip.
- **Sổ và tái lập:**
  - 542 số trong sổ: 523 MATCH, 19 MATCH_ROUNDING, **0 MISMATCH**.
  - A3a, A3b, A3c (CPU) và G2 (GPU) đều ĐẠT.
  - FROZEN v1: SHA256 khớp 58/58. Sổ v1.1 có manifest riêng (`FROZEN_v1.1_MANIFEST.sha256`) và được đặt chỉ đọc.
- **Biến thiên theo seed (D21, clean98):**
  - Δ(R2-B − TG) qua 3 seed: recall người +0,173 ± 0,022, pearson +0,049 ± 0,004, DISTS +0,0030 ± 0,0003, false_hot +0,17 ± 0,31.
  - **R2-B đạt cả 4 tiêu chí D20 ở cả 3 seed** (42, 43, 44; xét từng seed, không gộp).
  - TG qua 10 seed: pearson 0,549 ± 0,003, recall người 0,486 ± 0,015.
  - Chỉ mô tả độ biến thiên, không kết luận mới (mục 11).
- **Rò rỉ dữ liệu:**
  - M3FD nằm trong train của TG (qua TARDAL) và có trong train của TherA theo code (V18).
  - KAIST nằm trong train của TG qua thư mục `kaist_train`. Theo quy ước KAIST thì set06–11 nhiều khả năng ngoài train, nhưng **chưa xác nhận** vì chưa liệt kê HF (V19).
  - FMB là ứng viên zero-shot duy nhất.
- **Dữ liệu mới:**
  - Theo D22 (τ\* = 46): FMB 38 ảnh đêm, M3FD 255 ảnh đêm.
  - Có 662 ảnh FMB giáp ranh (46 ≤ Y_med ≤ 110) đã chuẩn bị để gán nhãn bằng mắt (V20).
  - Metric blob nóng suy biến trên FMB/M3FD.
  - MDE của M3FD khi tính cụm cảnh ≥ **0,137**, thay cho 0,06 (mục 5).
- **GPU:** TG s43–51 và TherA-B s43–44 xong. Hàng đợi nền TherA-B s45–51 đang chạy (PID 24024); dừng bằng `checkpoints\STOP_G3`.
- **Cần người dùng quyết ở CP1:**
  - cờ KAIST test-đêm;
  - luật D23 (đường ảnh vào mô hình, metric blob, loại ảnh lệch);
  - có bật `HF_LISTING` cho V03 và KAIST không.

## 2. Đối chiếu sổ (A2)

- 542 số ở ledger §2, §3, §4.1–4.8 được đối chiếu với file gốc:
  - **523 MATCH, 19 MATCH_ROUNDING, 0 MISMATCH, 0 NO_SOURCE.**
  - Nguồn: `analysis.json`, `paired.csv`, `per_object_v2.csv`, các `summary.json` của P5/P6.
- **Không có MISMATCH nào.**
- 19 MATCH_ROUNDING (17 mean_int, 2 psnr) chỉ lệch vì sổ in ít chữ số. Lấy giá trị gốc làm tròn theo số chữ số sổ in thì ra đúng số trong sổ, ví dụ mean_int TG 16,975 → 16,98 và PSNR A 21,439 → 21,4.
- Các ô CI sổ bỏ trống được điền từ file gốc: `ledger_ci_fill.csv` (59 dòng).
- File: `ledger_check.csv`, công cụ `tools/a2_ledger_check.py`.

## 3. Tái lập

| Bước | Kết quả | Chi tiết |
|---|---|---|
| A3a (CPU) eval lại TG/A/B night152 | **ĐẠT** | max \|diff\| 2,6e-09 so với `night152_hotprec` và `step0_check` |
| A3c (CPU) chạy lại 20 ảnh lần 2 | **ĐẠT** | 2.160 ô giống từng ký tự |
| A3b (CPU) chạy lại toàn bộ D20 | **ĐẠT** | 912/912 ảnh R1/R2/mask giống bit; `analysis.json` 1.612 trường, max \|diff\| 3,2e-09; `tables.md` giống từng byte |
| G2 (GPU) seed 42 | **ĐẠT** | TG 5/5 ảnh giống bit (max \|Δ\| = 0); TherA-B 5 ảnh: max \|Δpixel\| = 1, PSNR ≥ 68,75 dB, mean \|Δpearson\| = 4,5e-05 (ngưỡng ≤ 0,01) |

Chi tiết: `repro_cpu.md`, `repro_check.csv`.

## 4. V01–V18 (tóm tắt; đầy đủ trong `VERIFY_ANSWERS.md`)

- **V01:** F0 khác TG **chỉ do resample** 256→480→256. Ảnh F0 tái tạo giống bit F0 cũ (152/152), cho đúng DISTS 0,203 / LPIPS 0,247 so với 0,195 / 0,240 của TG.
- **V02:** TG 1,16 s/ảnh. VLM 0,34 s/ảnh, cộng 21,4 s nạp model một lần. TherA 29,3–30,7 s/ảnh (khoảng 36 s nếu có job CPU chạy cùng). Con số "VLM ~15 s" là sai.
- **V03:** không có danh sách R2T2 trên máy (KHÔNG TÌM THẤY). Code train TherA ghi MSRS nằm trong train nhưng không rõ split. Cần đọc dataset card HF ở CP sau.
- **V04:** dev night30 = 30 ảnh đêm MSRS-**test** không thuộc night152 (phần bù trong 182). 0 ảnh trùng night152, nhưng 30/30 ảnh cách ±3 khung so với MSRS-train.
- **V05:** z̄ được tính từ **517 ảnh nhiệt đêm MSRS-train** (`P5\C1\train_night`), không phải khoảng 10 ảnh. Không dùng ảnh test.
- **V06:** vòng 2 dùng lại nguyên `selected_params.json`, **không chọn lại**.
- **V07:** DECISIONS = `P4\P6\DECISIONS.md` (mục cuối trước CP0 là D20); TEST_LOG = P5 #1–13 và P6 #14–28. D20 **khớp** §2.
- **V08:** MSRS train 1.083 / test 361 (182 test-N). ThermalGen train trên MSRS/train, val và test trên MSRS/test. night152 = test-N trừ dev30. clean98 = luật SSIM ±3 khung, chạy lại ra đúng 98.
- **V09:** embedding VLM **không phụ thuộc seed** và có cache theo ảnh. G3 dùng lại cache.
- **V10, V11:** trích code nguyên văn (diag_eval_v2 dòng 72–106; p6_objects_v2 dòng 36–83). Adapter cho recall **giống hệt** p6_objects_v2 trên MSRS.
- **V12:** FV = 3 seed **train** LoRA (E3b), seed inference 42, **có** dark init. 7/7 số §4.8 MATCH.
- **V13:** tone-match đúng công thức §3 (std ddof = 0). Mặt nạ R1 tính trên **S** (thô), đúng D20. Với ngưỡng tương đối, kết quả giống tính trên S′.
- **V14:** `datasets.csv` (Downloads) là bảng kê **thầy gửi**. Ảnh và kết quả LLVIP / M3SVD **KHÔNG TÌM THẤY** trên máy.
- **V15:** TherA dùng DDIM100, CFG 3.5/1.5, eta 0, t0 = 991 (ᾱ = 0,00513). TG dùng euler NFE20, CFG 2, style MSRS, **ngẫu nhiên theo seed** (`torch.randn`).
- **V16:** 1/26 commit có email cá nhân: `[commit removed]` (`[email removed]`). Không rewrite.
- **V17:** mọi số [F\*] đều khớp file gốc, nên có thể nâng lên [F].
- **V18:** M3FD ở trong train của TG qua TARDAL (index 7). Split 80/20 dùng shuffle **không seed**, nên danh sách 840 ảnh test **không khôi phục được**. Code TherA cũng ghi M3FD **có trong train**, mâu thuẫn với nhãn "zero-shot" của sổ.
- **V19 (CP0-finish, `V19_kaist.md`):** TG **có** train trên KAIST. KAIST chỉ nằm trong `train_datasets` (`configs\train\sit\sit_l2_q.yml:53`), không có trong val/test.
  - Code lấy **mọi** set trong thư mục `kaist_train` của mirror HF `richidubey/...` (`preprocess\format_datasets_KAIST.py:8, 21`).
  - Theo quy ước KAIST, train = set00–05, nên **nhiều khả năng** TG không thấy set06–11. Tuy vậy, điều này **chưa xác định** nếu chưa liệt kê tên thư mục trên HF (`HF_LISTING = KHÔNG`).
  - Code TherA không nhắc KAIST ở đâu cả.
- **V20 (CP0-finish):** có **662** ảnh FMB với 46 ≤ Y_med ≤ 110 (train 550, test 112), liệt kê trong `fmb_candidates.csv`.
  - 6 contact sheet RGB (`figures/fmb_sheet_1..6.png`, 48 ảnh mỗi sheet) chỉ chứa được 288 ứng viên có Y_med thấp nhất (46,9–88,1). 374 ứng viên còn lại chỉ có trong CSV, vì prompt giới hạn tối đa 6 sheet.
  - **Chưa gán nhãn.**

## 5. Dữ liệu mới (FMB, M3FD)

- **Tải** (`DATA_PROVENANCE.md`): FMB `train.zip` + `test.zip` (1,13 GB) và M3FD `M3FD_Detection.zip` (6,1 GB) vào `G:\RGB2Thermal_dl\`, có SHA256. Không tải KAIST hay bộ nào khác.
- **τ\* = 46** (accuracy 0,969 trên MSRS-train D/N).
- **Ảnh đêm:**
  - FMB **38** (train 33, test 5; 52 ảnh giáp ranh): **< 100, nên bật cờ dự phòng KAIST**. Không tải KAIST.
  - M3FD **255** (314 ảnh giáp ranh).
  - Contact sheet giáp ranh cho thấy luật hiệu chỉnh trên MSRS **có thể đếm thiếu** đêm có đèn của FMB/M3FD. Chỉ báo, không chỉnh.
- **Nhãn:**
  - FMB không có bảng lớp trong file (KHÔNG TÌM THẤY). Ánh xạ id 0–14 xác định **bằng mắt** (`figures/fmb_label_ids.png`), tin cậy trung bình với id 4, 5, 14. Đèn đường thuộc Pole, không thuộc "lamp" (Traffic light).
  - Overlay 3 ảnh mỗi bộ khớp vật thể.

| Bộ (đêm) | Ảnh | Người (nóng GT) | Xe (nóng GT) | 2 bánh (nóng) | Lamp | Độ sáng nhiệt TB |
|---|---|---|---|---|---|---|
| MSRS night152 | 152 | 303 (295) | 92 (41) | 67 (5) | 0 | 19,4 |
| MSRS clean98 | 98 | 187 (181) | 66 (34) | 39 (3) | 0 | 18,5 |
| FMB | 38 | 31 (31) | 72 (16) | 2 (2) | 4 | 76,5 |
| M3FD | 255 | 675 (449) | 1.111 (151) | 25 (25) | 1 | 91,6 |

FMB < 150 người nóng: **thêm một lý do cho cờ KAIST**.

- **Căn chỉnh** (Sobel + phaseCorrelate, 256 px):
  - FMB: shift trung vị 2,3 px, 11/38 ảnh > 3 px, **9 ảnh nghi lệch**.
  - M3FD: trung vị 1,9 px, p90 3,4 px, 27 ảnh > 3 px, **10 ảnh nghi lệch**.
  - Không có viền 0.
  - Trên MSRS night152, bộ ước lượng **không tin cậy**: RGB đêm gần đen, response trung vị 0,077, shift trung vị 31,6 px. Cờ "nghi lệch" chỉ là gợi ý, cần nhìn tay trước D23.
- **Cụm cảnh M3FD đêm:**
  - 127 cụm từ 255 ảnh (104 ảnh đơn, cụm lớn nhất 24 ảnh).
  - FMB↔M3FD: 0 cặp có NCC ≥ 0,90 (trung vị NCC lớn nhất 0,66). Không thấy trùng ảnh giữa hai bộ.
- **Test adapter** (`adapter_tests.md`):
  - T1 (GT làm ảnh sinh → recall 1,000) và T2 (ảnh hằng → 0) **ĐẠT** ở cả 3 bộ × 3 lớp.
  - T3 tổng hợp (blob giả trong bbox lamp) **ĐẠT**.
  - T4 trên MSRS:
    - bbox suy từ mask cho recall cao hơn mask, người **+0,034** (clean +0,039), xe **+0,089** (clean +0,119). Đây là độ lệch của adapter: recall bbox không so trực tiếp được với recall mask.
    - Adapter mask giống hệt p6_objects_v2.
- **Phát hiện quan trọng:** metric blob nóng của EVAL-v1 **suy biến** trên FMB/M3FD.
  - Ảnh nhiệt sáng, nên ngưỡng μ + 3σ > 255 ở 8/38 ảnh FMB và 85/255 ảnh M3FD.
  - GT không có blob nóng nào ở 21/38 ảnh FMB và 161/255 ảnh M3FD.
  - Vì vậy hot_frac, false_hot và false_hot_on_lamp mất nghĩa trên các ảnh đó. Ở 2 lamp FMB thật, T3b không bắt được blob vì lý do này.
- **MDE** (Δ recall người R2-B − TG, power 80%, α 0,05; phương sai và DEFF 1,12 lấy từ MSRS clean98):

| Bộ | MDE |
|---|---|
| MSRS clean98 | 0,096 |
| MSRS night152 | 0,075 |
| FMB | **0,22** (31 người nóng) |
| M3FD | 0,06 (449 người nóng) |

  MDE của M3FD **lạc quan**, vì chưa tính tương quan theo cụm cảnh.

- **MDE v2 cho M3FD, có tính cụm cảnh** (CP0-finish, `power_MDE_v2.csv`, công cụ `tools/mde_v2.py`):
  - Tái lập v1: 0,0595, khớp.
  - 449 người nóng GT nằm trong 82 trên 127 cụm cảnh. Cụm có trung vị 3 người nhưng có một cụm 153 người, nên kích thước cụm hiệu dụng (Kish) m_eff = 57,8.
  - DEFF = 1 + (m_eff − 1)·ρ. ICC ở mức cụm cảnh không đo được, vì chưa có output mô hình trên M3FD.

| ρ (mức cụm cảnh) | DEFF | n hiệu dụng | MDE |
|---|---|---|---|
| 0,082 (= ICC mức ảnh của MSRS, lạc quan) | 5,7 | 79 | **0,137** |
| 0,2 | 12,4 | 36 | 0,203 |
| 0,5 | 29,4 | 15 | 0,313 |
| 1 (cận trên: các khung liền nhau là cùng người) | 57,8 | 7,8 | 0,439 |

  - Ngay cả với ρ lạc quan nhất, MDE của M3FD là **0,137**, tức gấp khoảng 2,3 lần con số 0,06 của v1. Kết quả này chưa đổi quyết định nào; chỉ ghi lại để dùng ở D23.

## 6. GPU

- **G1, thời gian** (`timing.csv`):
  - TG L/2 (euler 20, CFG 2): 1,158 s/ảnh ở 256 px (10 ảnh, sd 0,002). Bản chạy đóng băng s42 là 1,213 s.
  - VLM 4-bit: 0,416 s/ảnh, cộng 21,4 s nạp model.
  - TherA (DDIM100, dark init, fp32): 30,7 s/ảnh khi chạy một mình; 35,9 s/ảnh trung bình 10 ảnh khi có job CPU chạy cùng. Bản chạy đóng băng s42 là 29,3 s.
- **G2, tái lập seed 42:** ĐẠT. TG giống từng bit; TherA-B lệch pixel tối đa 1, PSNR ≥ 68,75 dB (`repro_check.csv`).
- **G3, seed mới** (D21; `seed_progress.csv`, mọi ảnh qua PIL verify):

| Mô hình | Tập | Seed | Ảnh | Thời gian | Tốc độ |
|---|---|---|---|---|---|
| TG | night152 | 43–51 | 9 × 152/152 | 03:32–03:59 | ~1,16 s/ảnh |
| TherA-B v1 | clean98 | 43 | 98/98 | 03:59–04:59 | ~36,5 s/ảnh |
| TherA-B v1 | clean98 | 44 | 98/98 | 04:59–05:29 (49 ảnh) + 14:09–14:40 (49 ảnh, chạy tiếp) | ~36,5–37,5 s/ảnh |

  - Tốc độ thực tế của TherA khoảng 36,5 s/ảnh, chậm hơn khoảng 25% so với 29,3 s của bản đóng băng, vì GPU dùng chung với các app desktop (Chrome, Edge, Discord, Steam, Zalo, Teams, overlay). Các app này không bị tắt.
  - s44 bị ngắt lúc 05:29 (mục 10) rồi chạy tiếp bằng `--skip-existing`. Kết quả kiểm `s44_resume_check.csv`: 98/98 ảnh verify OK, 49/49 ảnh cũ không đổi (SHA256, mtime, kích thước).
- **Hàng đợi nền** (bước 6 của CP0-finish): TherA-B v1 trên clean98, seed 45 → 51, chạy tách khỏi phiên (`audit\tools\g3_filler.ps1`, PID 24024, bắt đầu 14:40).
  - Ước tính khoảng 60 phút mỗi seed, khoảng 7 giờ cho cả 7 seed.
  - Dừng sạch bằng cách tạo file rỗng `W:\RGB2Thermal\checkpoints\STOP_G3`; file được kiểm trước mỗi seed và trước mỗi ảnh.
  - Seed nào xong sẽ được đánh giá ở CP1, không đánh giá trong CP0.

## 7. Audit mở rộng (A6)

Chi tiết: `audit_extended.md`.
- 0 lỗi cú pháp trên 495 file .py.
- Không có token hay khóa trong repo. 4 email đều là `res***@example.org`, email ví dụ trong test.
- 2 JSON kết quả tracked lớn hơn 5 MB (10,8 và 8,6 MB). `.gitignore` chặn ảnh, trọng số, venv và dataset. Đề xuất thêm `data/`.
- Câu sai X01/X02 **còn trong** các .docx ở `Downloads`: `Fusion_2Vong_DayDu_11-12`, `Fusion_2Vong_KetQua_KhoiTaoToi_11-12`, `OnTap_…_10-12`, `BaoCao_Fusion_Vung_TrungBinh_11-12`, `finetune+fusion`, `HanhTrinh_…`. Trong W: chỉ còn trong chính ledger.
- DECISIONS D1–D22 và TEST_LOG #1–#29 liên tục, không trùng, ngày không giảm.

## 8. Đề xuất cho sổ v1.1 (chỉ đề xuất, **chưa sửa sổ**)

1. **§2, dòng dev night30:**
   - thay "[P V04]" bằng: "30 ảnh đêm MSRS-test ngoài night152 (`C1\msrs\rgb_night30`); 0 trùng night152; 30/30 cách ±3 khung so với MSRS-train".
   - Ghi chú: chọn tham số Phase 5 trên dev gần trùng train.
2. **§2, baseline TG:** ghi "F0 = TG qua bicubic 256→480→256; chênh DISTS +0,008, LPIPS +0,007 **chỉ do resample** (V01)".
3. **§3, dark init:** "z̄ = trung bình latent của **517 ảnh nhiệt đêm MSRS-train** (P5\C1\train_night, 480 px)", thay cho "khoảng 10 ảnh". Nâng z̄ và √ᾱ lên [F].
4. **§3, thời gian:** TG 1,16 s/ảnh; VLM 0,34 s/ảnh + 21,4 s nạp; TherA 29,3–30,7 s/ảnh + 12,6 s nạp. Bỏ "VLM ~15 s".
5. **§3, FV:** "3 seed train LoRA (E3b), seed inference 42, có dark init"; nâng §4.8 lên [F].
6. **§4.4, R1:** "m tính trên S (thô)"; tone-match dùng std ddof = 0. §4.1: nâng các số [F\*] lên [F].
7. **§6, bảng dữ liệu:**
   - M3FD/TG: đổi "test 840 giữ ngoài" thành "**không xác định ở mức ảnh**", vì shuffle không seed.
   - M3FD/TherA: đổi "zero-shot" thành "**có trong train theo code TherA**" (`frozen_vlm_ip2p_dataset.py:106, 156`), cần đối chiếu dataset card.
   - MSRS/TherA: "có trong train (code), split chưa rõ".
   - FMB: TG zero-shot (không có config); TherA chưa thấy bằng chứng.
   - Hệ quả: theo chuẩn rò rỉ mới, M3FD là **in-distribution** cho cả hai mô hình. FMB là ứng viên zero-shot duy nhất, nhưng chỉ có 38 ảnh đêm.
8. **Số ảnh đêm theo luật D22:** FMB 38 (< 100, và < 150 người nóng), M3FD 255. **Cờ KAIST test-đêm** cần người dùng quyết ở CP1.
9. **EVAL-v1 trên domain mới:** cần một luật đăng ký trước (D23) cho ảnh có ngưỡng blob > 255 hoặc GT 0 blob. Ví dụ: báo hot_frac/false_hot chỉ trên ảnh có blob GT, kèm số ảnh. Trước khi có luật thì không dùng các metric blob để so domain.
10. **Recall bằng bbox (M3FD)** lệch so với recall mask: người +0,03, xe +0,09 đến 0,12 trên MSRS. Phải báo cả recall bbox của MSRS khi so giữa domain.
11. **Thêm vào §5 (X):** danh sách .docx còn chứa X01/X02 (mục 7 ở trên).
12. **Ghi V14:** `datasets.csv` là bảng kê thầy gửi, dữ liệu LLVIP/M3SVD chưa có trên máy.
13. **Đường ảnh vào mô hình (D5), đề xuất cho D23.** Chỉ ghi lại, chưa chọn.
    - **MSRS (C1):**
      - crop vuông giữa ở độ phân giải gốc: 640×480 → `[80,0,560,480]` = 480×480, không resize (`C1\msrs\manifest_*.json`, protocol `C1_center_square_native_res`).
      - TherA chạy 480 px. TG resize RGB về 256 (bilinear + antialias, `tg_infer_dir.py:6`).
      - Eval ở 256 (`load_gray`, bicubic).
    - **FMB 800×600 và M3FD 1024×768** (cùng tỉ lệ 4:3):
      - crop vuông giữa: FMB `[100,0,700,600]` (600²), M3FD `[128,0,896,768]` (768²);
      - **resize về 480** cho TherA (giữ cùng độ phân giải làm việc như MSRS; ảnh ngoài 480 chưa được kiểm với TherA) và 256 cho TG;
      - GT và nhãn crop cùng box, rồi về 256 (BICUBIC cho ảnh, NEAREST cho mask; bbox thì tỉ lệ hóa). `eval_adapter.crop_box` làm đúng việc này.
      - Phương án khác: giữ độ phân giải gốc cho TherA (600, 768). Chưa kiểm, nên không đề xuất mặc định.
    - **Style ThermalGen** (`ThermalGen\configs\datasets\*.yml`, dataset_index; 23 style 0–22):
      - M3FD: **TARDAL = 7** (in-distribution, đúng nguồn);
      - FMB: không có style riêng. Ứng viên: MSRS = 10 (giống giao thức hiện tại), hoặc TARDAL = 7 (cùng nhóm tác giả và camera với M3FD, chỉ là giả thuyết, chưa kiểm), hoặc FLIR = 21.
      - Ngoài ra có lớp null (y = 1000, `thermalgen_demo.py:103`), nhưng đó là nhánh unconditional của CFG, không phải một style.
      - CFG 2 và checkpoint L/2 giữ nguyên. Phải chọn **trước** khi chạy, không chọn theo kết quả test.
    - **TherA:**
      - cache VLM prompt v1 trích mới cho ảnh FMB/M3FD (0,34 s/ảnh, không phụ thuộc seed);
      - dark init giữ z̄ MSRS (phương án tối thiểu), hoặc tính z̄ mới từ ảnh đêm **không thuộc tập test** của domain đó (FMB/M3FD hầu như không có). Cần đăng ký ở D23.

## 9. Thời gian, việc chưa làm, sai lệch so với prompt

- **CP0+:** chạy từ 03:13:13 tới 05:29:06, tức 2 giờ 16 phút trên kế hoạch 5 giờ, thì bị Windows Update khởi động lại (mục 10). Trước lúc ngắt đã xong:
  - Pha 0, A1–A7, D1–D4 (D5 là đề xuất viết tay), VERIFY_ANSWERS;
  - G1, G2; G3 gồm TG s43–51 và TherA-B s43.
- **CP0-finish:** 14:08 → 15:19 (hạn của phiên là 16:38).
  - 14:08: bước 0 (Update đã tạm dừng; manifest v1.1).
  - 14:09–14:40: s44 chạy tiếp.
  - 14:15–14:20: bước 3 (V19, V20, MDE v2).
  - 14:40: pha E bắt đầu (b 43 9 phút, b 44 9 phút) và hàng đợi nền bắt đầu.
  - 14:58–15:19: E-TG10 (TG s45–51 trên clean98).
  - 15:20: CP0_REPORT và zip.
  - Sau đó là báo cáo và zip.
- **Việc chưa làm, hoặc để lại cho CP1:**
  - Đánh giá các seed TherA-B do hàng đợi nền sinh ra (s45 trở đi).
  - Bước 4 (liệt kê tên file trên HF cho V03/KAIST): **không chạy**, vì `HF_LISTING = KHÔNG`. Hệ quả: V03 vẫn KHÔNG TÌM THẤY; set06–11 của KAIST vẫn chưa xác định (V19).
  - Gán nhãn đêm FMB bằng mắt (V20) để bước sau.
- **Sai lệch so với prompt** (đều được ghi cả trong `RUN_STATUS.md` → "CP0-finish notes"):
  1. `thera_infer_lora.py:140` tự ghi lại `_run_config.json` mỗi lần chạy. Vì vậy `s44\_run_config.json` giờ có `deadline 2026-12-12T15:24` thay cho 07:48; các trường khác giống hệt. Script không được sửa, nên không tránh được.
  2. Launcher s44 ghi đè dòng trạng thái `audit\gpu_progress.txt`. Nội dung cũ đã được lưu trong `RECOVERY_REPORT.md` và `audit\RUN_STATUS_before_finish.md`. Từ đó trở đi, dòng trạng thái được ghi vào các file `*_finish.txt`.
  3. `RUN_STATUS.md` được trình ghi `status_loop_v2.ps1` viết lại 15 phút một lần, đúng như prompt yêu cầu. Bản ngay trước CP0-finish được lưu ở `audit\RUN_STATUS_before_finish.md`.
  4. V20: 662 ứng viên, nhưng prompt giới hạn 6 sheet × 48 = 288 ảnh. Các sheet chứa 288 ảnh có Y_med thấp nhất; toàn bộ 662 ảnh nằm trong `fmb_candidates.csv` (cột `sheet` để trống nếu không có trên sheet).
  5. `build_zip_v2.py` nâng giới hạn số hình từ 8 lên 11 (5 hình CP0+ và 6 sheet).
  6. Thứ tự tiêu chí D20: D20 đăng ký trên night152, nhưng TherA-B seed ≥ 43 chỉ có trên clean98, nên cả 3 seed đều được xét trên clean98.
  7. `e_log_v2.txt` bị lỗi hiển thị chữ có dấu, do PowerShell chuyển mã khi ghi log. Các file kết quả không bị ảnh hưởng.

## 10. Sự cố 05:29 và cách chạy tiếp

- **Nguyên nhân:** Windows Update tự khởi động lại theo lịch để cài KB5143579. Event log có User32 1074 (MoUsoCoreWorker, "Service pack (Planned)") và Kernel-Power 109 "Reboot".
  - Đây **không phải** mất điện: không có Kernel-Power 41 hay 6008, không có dump, lần tắt trước thành công.
  - Giờ hoạt động lúc đó là 09:00–03:00, nên khung 03:00–09:00 được phép khởi động lại.
  - Chi tiết: `RECOVERY_REPORT.md` (trong zip).
- **Thiệt hại:** không có file hỏng. TherA-B s44 dừng ở 49/98; ảnh đang sinh dở (01012N) chưa được ghi ra đĩa. Pha E, bản báo cáo cuối và zip chưa làm.
- **Chạy tiếp:**
  - 14:08: người dùng tạm dừng Windows Update tới 2027-01-01. Không còn cờ chờ khởi động lại.
  - s44 được chạy lại với `--seed 44 --skip-existing` (`tools/g3_s44_resume_v2.ps1`).
  - Seed được gán theo từng ảnh: `seed + crc32(tên ảnh)` (`thera_infer_lora.py:155`). Vì vậy 49 ảnh mới giống như khi chạy liền một mạch, trong giới hạn nhiễu GPU (G2: lệch pixel ≤ 1).
  - `s44_resume_check.csv`: 98/98 ảnh verify OK; 49/49 ảnh cũ không đổi (SHA256 trước khi chạy tiếp ở `audit\s44_pre_resume_sha.csv`, cùng mtime và kích thước so với `recovery\g3_image_verify.csv`).
- **Đính chính:** báo cáo recovery dẫn chứng seed theo ảnh bằng `infer_custom.py:460`. Đúng ra script được chạy là `thera_infer_lora.py:155`; hai chỗ dùng cùng một công thức.
- **D21, D22, TEST_LOG #29:** mỗi mục chỉ có 1 lần, không ghi trùng. CP0-finish không ghi thêm gì vào DECISIONS hay TEST_LOG.

## 11. Pha E: biến thiên theo seed (D21; chi tiết `seed_summary.md`, `seed_variance.csv`)

- **Cấu hình:** tập clean98 (98 ảnh), 256 px, diag_eval_v2 tol 2 (CPU). Recall vật thể đo bằng eval_adapter (giống hệt p6_objects_v2 trên MSRS). Cấu hình D20 giữ nguyên.
- **Seed 42:** lấy số đóng băng của D20 (`analysis.json`, mục `night152-clean`), không tính lại, vì A3b đã chứng minh tính lại giống từng bit.
- **Seed 43, 44:** R2-B_k = 0,5·TG_k + 0,5·tone-match(B_k). Ảnh R2-B chỉ nằm trong thư mục tạm và đã bị xóa sau mỗi lần đánh giá.
- **Số seed:** B và R2-B có n = 3 (42–44). TG có n = 3 khi ghép cặp, n = 10 khi tính cả E-TG10 (42–51).
- **Chỉ mô tả độ biến thiên; không kết luận mới.**

| cấu hình | pearson | recall người | recall xe | false_hot/ảnh | DISTS | PSNR | hot_frac |
|---|---|---|---|---|---|---|---|
| TG (n=3) | 0,551 ± 0,005 | 0,501 ± 0,008 | 0,637 ± 0,017 | 3,27 ± 0,24 | 0,2011 ± 0,0006 | 25,87 ± 0,03 | 0,549 ± 0,005 |
| TG (n=10) | 0,549 ± 0,003 | 0,486 ± 0,015 | 0,629 ± 0,040 | 3,21 ± 0,17 | 0,2013 ± 0,0010 | 25,87 ± 0,04 | 0,561 ± 0,011 |
| B (n=3) | 0,465 ± 0,002 | 0,610 ± 0,012 | 0,686 ± 0,017 | 5,32 ± 0,25 | 0,2240 ± 0,0006 | 23,80 ± 0,03 | 0,569 ± 0,007 |
| R2-B (n=3) | 0,600 ± 0,003 | 0,674 ± 0,029 | 0,794 ± 0,000 | 3,44 ± 0,08 | 0,2041 ± 0,0004 | 26,66 ± 0,05 | 0,660 ± 0,016 |
| **Δ(R2-B − TG), theo cặp** | +0,049 ± 0,004 | +0,173 ± 0,022 | +0,157 ± 0,017 | +0,17 ± 0,31 | +0,0030 ± 0,0003 | +0,79 ± 0,03 | +0,111 ± 0,020 |

- **4 tiêu chí D20, xét từng seed trên clean98, không gộp:**

| seed | (1) Δ rec người ≥ +0,05, CI > 0 | (2) CI thấp Δ pearson ≥ −0,01 | (3) Δ DISTS ≤ +0,01 | (4) Δ false_hot ≤ +1,5 | cả 4 |
|---|---|---|---|---|---|
| 42 (đóng băng) | đạt +0,160 [+0,092, +0,229] | đạt +0,053 [+0,038, +0,068] | đạt +0,003 | đạt −0,18 | đạt |
| 43 | đạt +0,199 [+0,134, +0,266] | đạt +0,047 [+0,033, +0,062] | đạt +0,003 | đạt +0,28 | đạt |
| 44 | đạt +0,160 [+0,081, +0,236] | đạt +0,046 [+0,031, +0,060] | đạt +0,003 | đạt +0,41 | đạt |

- **Lưu ý khi đọc:**
  - Chỉ có 3 seed, nên các std ở trên còn rất thô.
  - Recall xe của R2-B bằng 0,794 ở cả 3 seed (27/34 vật thể); đây là trùng số trên một tập nhỏ.
  - Δ false_hot đổi dấu giữa các seed (−0,18 / +0,28 / +0,41), nhưng ở cả 3 seed đều nằm trong ngưỡng +1,5.
  - Seed TherA-B từ 45 trở đi (hàng đợi nền) sẽ được đánh giá ở CP1.
