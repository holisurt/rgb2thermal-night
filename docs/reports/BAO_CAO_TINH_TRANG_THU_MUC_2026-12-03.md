# BÁO CÁO TÌNH TRẠNG THƯ MỤC `W:\RGB2Thermal`

_Quét ngày 2026-12-03. Nguồn: liệt kê trực tiếp trên đĩa và đọc các báo cáo có trong thư mục (P6_FINAL_REPORT, DECISIONS, CP1–CP3, P5 reports, MOC_* Phase 1–3, CHATGPT_WEB_PROJECT_REPORT). Chỉ đọc, không sửa, xóa hay chạy lại gì._

---

## 0. Tóm tắt nhanh

| Mục | Tình trạng |
|---|---|
| Đề tài | Dịch ảnh **RGB → nhiệt (thermal/TIR)**. Baseline chính là **ThermalGen** (NeurIPS 2025). Đối thủ so sánh là **TherA** (CVPR 2026) và **PID**. Hướng mới: **fine-tune TherA bằng LoRA** cho ảnh đêm MSRS. |
| Quy mô | Khoảng **177 600 file**, khoảng **47 GB**. Ổ W: còn trống khoảng **13.7 GB** (đã dùng 48.8 GB, tức khoảng 78% ổ). |
| Git | Thư mục gốc **không phải git repo**. Chỉ `P4\TherA` và `P4\PID` có `.git` (repo upstream). |
| Hoạt động gần nhất | **2026-11-16 07:30**: hàng đợi P6 kết thúc (`P6\status.json`: `stage = STOPPED`, `ok = true`), sinh `P6_FINAL_REPORT.md` và `handoff_P6_final.zip`. Từ đó đến nay (17 ngày) **không có file mới nào**. |
| Đã xong | Phase 1.1–1.3 (ablation ThermalGen), Phase 2A (tự động), Phase 3 (downstream detection), Phase 4 CP1–CP3 (so sánh 3 model), P5 (chẩn đoán TherA, khởi tạo tối, VLM), **P6 (LoRA ablation + model cuối F/FV)**. |
| Còn treo | (1) **Phase 2A chưa có người đánh giá bằng mắt**, nên "baseline tổng thể" của Phase 3 vẫn ghi *pending*. (2) Hàng đợi cuối tuần P5 (S1–S8) **không bao giờ chạy**; P6 đã thay bằng B0. (3) Sau P6 **chưa có quyết định/phiên tiếp theo** nào được ghi lại. |
| Rủi ro vận hành | DLL bị **lật 1 bit** trong TherA venv (đã sửa ngày 11-12; báo cáo khuyên chạy chkdsk/memtest, chưa thấy bằng chứng đã chạy). Smart App Control **chặn matplotlib**, nên hình vẽ bằng SVG. Ổ W: đang khá đầy. |

---

## 1. Cấu trúc thư mục cấp 1

| Đường dẫn | File | Dung lượng | Sửa lần cuối | Nội dung |
|---|---:|---:|---|---|
| `P4\` | 83 753 | **36.7 GB** | 2026-11-16 | Phase 4–6: TherA, PID, LoRA, toàn bộ kết quả mới nhất |
| `ThermalGen\` | 92 809 | **9.7 GB** | 2026-10-02 | Repo ThermalGen + script Phase 1–3 + dataset + venv |
| `artifacts\` | 988 | 0.21 GB | 2026-09-27 | Gói review gửi ChatGPT (Phase 1 Stage B, Phase 2) |
| `new\` | 4 | 0.15 GB | 2026-09-09 | 4 PDF bài báo mới (arXiv 2406.09414, 2410.16268, 2509.24878, 2602.19430) |
| `baseline\` | 3 | 0.05 GB | 2026-09-09 | 3 PDF baseline (1611.07004 = pix2pix, 1703.10593 = CycleGAN, 2108.10257) |
| `docs\superpowers\` | 3 | < 1 MB | 2026-09-26 | Spec/plan/ledger thực thi Phase 2 Wikimedia |
| File ở gốc | 13 | khoảng 0.17 GB | 2026-10-15 | Roadmap, báo cáo mốc, context export, 3 PDF, 1 zip |

### 1.1. File ở thư mục gốc

| File | Kích thước | Vai trò |
|---|---:|---|
| `LO_TRINH_NGHIEN_CUU_CHI_TIET.md` | 9.6 KB | Roadmap v1 (3 giai đoạn: CFG → in-the-wild → so sánh TherA) |
| `LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_DE_XUAT_MOI.md` | 42 KB | Roadmap v2: Reproduction → Ablation → Generalization → Downstream → Efficiency → Cross-model |
| `LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_BASELINE_PHASE3.md` | 56 KB | Roadmap v3 (mới nhất, 10-02): đóng baseline ThermalGen tới Phase 3; edge/distillation/Jetson tách sang roadmap sau |
| `MOC_THUC_NGHIEM_1_2_CFG_ABLATION.md` | 14 KB | Báo cáo Phase 1.2, có mục *POST-AUDIT CORRECTION* |
| `MOC_THUC_NGHIEM_1_3_SAMPLING_ABLATION.md` | 11 KB | Phase 1.3 (bản ở gốc; bản cuối nằm ở `ThermalGen\MOC_1_3_FINAL_REPORT.md`) |
| `MOC_THUC_NGHIEM_PHASE_2_GENERALIZATION.md` | 43 KB | Phase 2 (bản dài; bản log thực thi nằm trong `ThermalGen\`) |
| `PHASE3_END_TO_END_EXECUTION_GUIDE.md` | 40 KB | Hướng dẫn chạy Phase 3 (giao cho agent) |
| `CHATGPT_WEB_PROJECT_REPORT.md` | 49 KB | Handoff từ ChatGPT Web sang Codex (snapshot 09-17) |
| `RGB2THERMAL_CONTEXT_EXPORT.md` | 750 KB | Context export toàn dự án ngày 09-17 (66 059 file / 8.54 GiB lúc đó), nhúng nguyên văn 232 file text |
| `RGB2Thermal_Ket_Qua_Nghien_Cuu_Phase1_2.zip` | 0.4 MB | Gói kết quả Phase 1–2 |
| `1-s2.0-S0957417426009747-main.pdf`, `2501.01223v2.pdf`, `2506.20969v1.pdf`, `Kniaz_ThermalGAN_…pdf` | khoảng 80 MB | Bài báo tham khảo (ThermalGAN ECCVW 2018, …) |

---

## 2. `ThermalGen\`: baseline và Phase 0–3

### 2.1. Cấu trúc

| Thư mục | File | Dung lượng | Ghi chú |
|---|---:|---:|---|
| `.venv\` | 37 439 | 5.0 GB | Python 3.10.21, torch 2.11.0+cu128 |
| `datasets_raw\` | 35 458 | 2.6 GB | **FLIR** (30 854 file, 1.3 GB, bản aligned) + **MSRS** (4 575 file, 0.64 GB). **Không có LLVIP.** |
| `datasets_preprocess\` | 27 | 1.16 GB | Tar MSRS train/test, ảnh vệ tinh STGL, README cho 13 dataset |
| `results_phase3\` | 17 882 | 713 MB | Phase 3: YOLO real/synthetic, checkpoint detector, metric |
| `results_phase2\` | 1 694 | 477 MB | Phase 2A Wikimedia: ảnh nguồn, manifest, dự đoán, bộ human-eval |
| `results_sampling_steps\` | 47 | 27 MB | Phase 1.3: sweep Euler/Dopri5 × 3 dataset × 3 seed |
| `results_cfg_ablation\` | 26 | 1.7 MB | Phase 1.2: JSON/CSV theo dataset + multi-seed |
| `benchmark_results_MSRS\` | 15 | 0.7 MB | Phase 1.1 (model scaling) |
| `configs\` | 51 | | 23 config dataset, train/test cho sit, sit_cond, ldm, pix2pix(HD), cyclegan, vqgan; `phase2_wikimedia.yml` |
| `models\`, `dataloaders\`, `utils\`, `preprocess\`, `scripts\` | | | Code gốc của ThermalGen |
| `phase3\` | 14 .py + `LESSONS.md` | | Pipeline Phase 3 (protocol, integrity, train/eval YOLO) |
| `tests\` | 15 file test | | Test Phase 2/3 (Phase 3 ghi: 65 test pass trước khi chạy full) |
| `checkpoints\` | 1 | | Chỉ có README. Weight lấy từ HF cache (`xjh19972/ThermalGen-L-2`, revision `a57367b4…`) |
| `weights\` | 0 | | **Trống** |

File ở gốc `ThermalGen\`: `thermalgen.py`, `thermalgen_demo.py`, `main.py`, khoảng 12 script `eval_*.py` (CFG, sampling steps, phase 2), `phase2_common.py` / `phase2_commons.py` (hai file khác nhau: tiện ích chung, và client Wikimedia Commons), `prepare_phase2_manifest.py`, `screen_phase2_outputs.py`, `build_phase2_review_assets.py`, cùng các báo cáo `MOC_1_3_*.md`, `MOC_THUC_NGHIEM_PHASE_2/3_*.md` và `HUONG_DAN_BUOC_2.md`.

### 2.2. Kết quả từng phase

| Phase | Trạng thái | Kết quả chính |
|---|---|---|
| **1.1 Model scaling** | XONG | Thử các model B/2, S/2, L/2, XL/2, … trên MSRS |
| **1.2 CFG ablation** | XONG (đã audit lại) | Best theo protocol của project: **XL/2, MSRS, CFG 2.0: FID 49.93 ± 0.10, PSNR 24.19 ± 0.01** (3 seed). FLIR tái lập được *argmin* CFG = 4.0 nhưng không tái lập FID tuyệt đối. Boson-night lệch protocol so với paper (paper CFG 8, project CFG 2). "Sub-50" chỉ đúng trong protocol của project. |
| **1.3 Solver / compute** | XONG (2026-09-19) | Audit cho thấy `num_steps = 50` của Dopri5 là số điểm output, không phải số NFE. Ablation Euler 20/30/50/75/100 với NFE thật: **chọn Euler-20 cho cả 3 dataset** (MSRS, FLIR, Boson). Với FLIR, Euler-50 là lựa chọn nếu ưu tiên chất lượng. |
| **2A Generalization (Wikimedia, không có GT)** | **Tự động XONG, đã đóng băng v1.0 (09-30); đánh giá bằng mắt CHƯA XONG** | 175 ảnh (Day/Night/Indoor/Low-light/Fog-Rain, mỗi loại 35), Euler-20, CFG 2, style MSRS, 1.21 s/ảnh. Giả thuyết H1–H7 **chưa kết luận**. `phase2_human_review_owner01.csv` hiện chỉ chứa *đánh giá sơ bộ của AI*, chưa được chấp nhận làm bằng chứng. |
| **3 Downstream perception (FLIR + YOLO11s)** | XONG (run `phase3_20261001T173922Z`) | Detector train trên nhiệt thật, test trên 1 013 cặp. Ảnh nhiệt tổng hợp chỉ giữ được **30.6% mAP50** (0.433 → 0.132) và **26.8% mAP50-95** (0.226 → 0.061). Kết luận: chưa thay thế được ảnh nhiệt thật. "Baseline tổng thể" còn chờ Phase 2A. |

---

## 3. `P4\`: Phase 4, P5, P6 (TherA / PID / LoRA)

### 3.1. Cấu trúc

| Thư mục | File | Dung lượng | Nội dung |
|---|---:|---:|---|
| `TherA\` | 41 925 | **18.5 GB** | Repo TherA (commit `48b7394`) + `.venv` + weights: `model.pt` 4.2 GB, `unet_ema.pt` 3.3 GB, merged_models, TherA_VLM, SD VAE, palette `NIGHT.pt`/`SUNNY.pt` |
| `PID\` | 27 364 | 8.5 GB | Repo PID (commit `92a8860`) + `.venv` + `flir_c_M.ckpt` 2.2 GB + vq-f8 + TeVNet |
| `P6\` | 5 012 | 7.4 GB | **Phiên mới nhất**: runs LoRA (B0, E1–E7, DAY, F_S1/S2), night152, VLM cache, báo cáo cuối |
| `P5\` | 6 765 | 2.3 GB | Chẩn đoán TherA, khởi tạo tối, VLM 2c, fusion, split dữ liệu |
| `C1\` | 1 391 | 277 MB | Protocol C1: MSRS crop 480 (361 ảnh; 182 đêm / 179 ngày; night30, day30), flir20 |
| `runs\` | 925 | 204 MB | Output CP2/CP3: ThermalGen / TherA / PID trên MSRS night, day30, flir20, night30_enh |
| `results\` | 61 | 1 MB | Metric CP2/CP3 (common, struct, diag_*, timing) |
| `present_2026-10-27\` | 136 | 32 MB | Gói trình bày ngày 27/10 (reports, tables, examples, kit) |
| `thera_pid_kit\` | 120 | 1.4 MB | **Toàn bộ code** P4–P6: trainer LoRA, inference, evaluator v2, script hàng đợi, đóng gói, vẽ SVG |
| `from_claude\`, `logs\`, `smoke_in\` | | | Phụ trợ |
| `handoff_*.zip` (12 file) + `present_*.zip` + `upload_to_drive.zip` | | khoảng 410 MB | Gói bàn giao từng checkpoint (CP2 → P6_final) |

Môi trường ngoài W: `F:\RGB2Thermal_P5\vlm_venv` và `F:\RGB2Thermal_P5\weights` (venv VLM 4-bit dùng để trích cache VLM). Cả hai vẫn tồn tại.

### 3.2. Phase 4 (CP1–CP3, 26–27/10): so sánh 3 model trên MSRS đêm (n = 182, 256 px)

| Model | PSNR | SSIM | LPIPS | FID | DISTS |
|---|---:|---:|---:|---:|---:|
| **ThermalGen L/2 Euler-20** | **25.73** | **0.732** | **0.241** | **70.0** | **0.196** |
| TherA (palette NIGHT) | 10.64 | 0.232 | 0.584 | 147.9 | 0.361 |
| PID (FLIR c=M) | 6.47 | 0.119 | 0.768 | 224.6 | 0.429 |

ThermalGen vượt xa cả hai. PID chạy local khoảng 8.1 s/ảnh (nhanh hơn T4 khoảng 3.7×). TherA khoảng 29 s/ảnh.

### 3.3. P5 (28–29/10): tìm hiểu vì sao TherA kém

- **Audit**: không fine-tune được TherA bằng code phát hành, nên đã viết trainer LoRA tối thiểu (`thera_train_core.py`, `train_thera_lora.py`). Gate core **đạt**.
- **Nguyên nhân lệch tông**: tín hiệu rò ở t ≈ 991 (terminal SNR ≠ 0). **Khởi tạo tối** (dark init, z̄ của tập train) sửa được ngay lúc inference: pearson 0.06 → 0.34 (val30), +0.257 trên night152.
- **VLM 2c** (cache VLM 4-bit cho từng ảnh, prompt có biết là ảnh đêm): cộng thêm pearson +0.126 và hot_frac +0.131 trên night152. Đây là cấu hình TherA tốt nhất trước LoRA, nhưng vẫn đặt nhiều điểm nóng giả hơn ThermalGen (5.8 so với 3.3 blob/ảnh).
- **Fusion** với ThermalGen: không cải thiện thực chất, nên dừng.
- **Split**: train_night 517, val30_night 30, train_day 536, test night152. Không trùng stem với test.
- **Hàng đợi cuối tuần S1–S8 không bao giờ chạy** (máy khởi động lại do Windows Update ngày 11-11). `P5\lora\` trống.

### 3.4. P6 (12–16/11): LoRA ablation và model cuối, **ĐÃ HOÀN TẤT**

- **B0** = cấu hình S1 train 8000 bước, checkpoint chọn ở bước 6000 (D1).
- Ablation ở 4000 bước trên val30: E1 (min-SNR), E2 (DoRA), E3a/E3b (LR 5e-5 / 2e-4), E4 (rank 32), E6 (VLM lúc train), E7 (zt-SNR + v-pred), DAY (dữ liệu ngày). 19 quyết định D1–D19 ghi trong `P6\DECISIONS.md`.
- **Model cuối F** = LoRA r16, LR 2e-4, 4000 bước, palette NIGHT + khởi tạo tối, 3 seed. **FV** = F + cache VLM từng ảnh (đăng ký trước).
- **Kết quả trên night152-clean (n = 98, @256)**:

| Model | PSNR | DISTS | pearson | hot_frac |
|---|---:|---:|---:|---:|
| ThermalGen | **25.87** | **0.201** | **0.546** | 0.545 |
| TherA NIGHT (gốc) | 10.52 | 0.365 | 0.068 | 0.379 |
| NIGHT + dark init | 21.44 | 0.259 | 0.322 | 0.428 |
| B0_s6000 | 22.39 | 0.236 | 0.485 | 0.558 |
| **F** (3 seed) | 23.33 | 0.231 | 0.471 | 0.559 |
| **FV** (3 seed) | 23.42 | 0.226 | 0.498 | **0.607** |

- **Kết luận chính** (theo `P6_FINAL_REPORT.md`):
  - F tốt hơn hẳn TherA gốc + dark init.
  - F ngang VLM + dk về pearson.
  - **F vẫn kém ThermalGen** về pearson, DISTS và PSNR; ngang về hot_frac.
  - FV tốt hơn F một cách nhất quán qua cả 3 seed.
  - Recall người: FV 0.67, so với ThermalGen 0.49.
- **Bài học từ ablation**:
  - Dữ liệu **đêm** là yếu tố quyết định.
  - LR 2e-4 cho kết quả gần như train lâu hơn.
  - min-SNR, DoRA, VLM lúc train và rank 32 đều không đáng giữ.
  - CI bootstrap theo ảnh **không** phản ánh dao động do seed train (D17).
- **Hạn chế đã ghi**:
  - Rò khung kề: 54/152 ảnh test gần trùng với ảnh train, nên bảng *clean* đáng tin hơn. ThermalGen đã thấy MSRS-train, nên số của nó trên val30 bị lạc quan.
  - val30 không đủ lực thống kê.
  - B0 chỉ có 1 seed.
  - Tông ảnh lệch.
  - Số xe ít.
  - E7 chưa hội tụ.

---

## 4. `artifacts\`, `docs\`, `baseline\`, `new\`

- `artifacts\`: 2 gói review gửi ChatGPT. Mỗi gói có **cả bản thư mục lẫn bản .zip** (trùng nội dung):
  - Phase 1 Stage B (09-21): 15 MB zip.
  - Phase 2 (09-27): 69 MB zip, có `.sha256`.
- `docs\superpowers\`: spec, plan và ledger thực thi Phase 2 Wikimedia (09-26).
- `baseline\`, `new\`: 7 PDF bài báo. Tên file là mã arXiv, chưa đổi sang tên dễ đọc.

---

## 5. Dòng thời gian

| Ngày (2026) | Sự kiện |
|---|---|
| 08-25 | Tải bài báo, dựng workspace |
| 09-07 → 09-10 | Clone ThermalGen, Phase 1.1 / 1.2 (CFG, multi-seed) |
| 09-17 | Context export + handoff ChatGPT → Codex |
| 09-17 → 09-19 | Phase 1.3 (audit solver, Euler sweep, Stage B multi-seed) |
| 09-26 → 09-30 | Phase 2A Wikimedia, đóng băng v1.0 |
| 10-01 → 10-02 | Phase 3 downstream (YOLO11s / FLIR) |
| 10-15 | Cập nhật `PHASE3_END_TO_END_EXECUTION_GUIDE.md` |
| 10-26 → 10-27 | Phase 4 CP1–CP3, buổi trình bày 27/10 |
| 10-28 → 10-29 | P5 (audit, gate core, dark init, VLM, fusion, chuẩn bị hàng đợi) |
| 10-30 → 11-11 | Hàng đợi cuối tuần **không chạy**. Máy khởi động lại ngày 11-11 |
| 11-12 → 11-16 | P6 phiên 1–5b. Báo cáo cuối lúc 11-16 07:29 |
| 11-16 → 12-03 | **Không có hoạt động** trong thư mục |

---

## 6. Vấn đề và việc còn mở

### 6.1. Nghiên cứu
1. **Phase 2A human review**: cần chủ dự án tự chấm theo rubric (append-only). Khi xong mới đóng được H1–H7 và "baseline tổng thể" của Phase 3.
2. **Sau P6 chưa có hướng tiếp theo nào được ghi.** Các ứng viên có trong hạn chế của P6:
   - kéo E7 tới khi hội tụ;
   - chạy thêm seed cho B0;
   - z̄ theo từng ảnh thay vì z̄ cố định;
   - test trên domain khác (FLIR / day);
   - viết báo cáo hoặc bài báo từ P6.
3. Roadmap v3 đã tách hướng edge/distillation/Jetson sang roadmap sau. Hiện chưa có file roadmap mới cho hướng này.
4. LLVIP chưa có trên máy (CP1).

### 6.2. Vận hành và môi trường
1. **Bit-flip DLL** (`P4\TherA\.venv\cufft64_11.dll.bitflip_bak_20261112` vẫn còn). Báo cáo khuyên chạy `chkdsk` và memtest; chưa thấy dấu hiệu đã làm.
2. **Smart App Control** chặn `matplotlib` (từ 11-15). Script vẽ phải dùng `svg_figs.py`.
3. **Trình duyệt và GPU**: quy tắc hiện tại là chỉ cảnh báo, không tắt trình duyệt (CP3 từng buộc tắt Chrome).
4. Eval trên CPU làm chậm training GPU 8–35%, nên chạy eval với 1 luồng và ưu tiên IDLE.

### 6.3. Dung lượng và vệ sinh thư mục (ổ W: còn khoảng 13.7 GB)

Ứng viên có thể dọn hoặc chuyển đi. **Chưa làm gì, cần bạn quyết.**

| Mục | Dung lượng | Ghi chú |
|---|---:|---|
| `P4\PID\pretrained\_dl\vq-f8.zip` | 772 MB | Đã giải nén sang `vqf8_pretrained\` |
| `P4\upload_to_drive.zip` | 212 MB | Gói upload Drive thủ công (CP1) |
| `P4\handoff_*.zip` + `present_2026-10-27.zip` | khoảng 200 MB | Đã có bản thư mục tương ứng |
| `artifacts\*.zip` | 84 MB | Trùng với thư mục cùng tên |
| TherA VAE `.bin` + `.safetensors` | 319 MB × 2 | Hai định dạng của cùng một VAE |
| `P4\TherA\weights\unet_ema.pt` | 3.3 GB | Inference không dùng EMA. Chỉ xóa nếu chắc chắn không cần |
| `P6\runs\*\ckpt\state.pt` (ví dụ E7 178 MB) | khoảng vài GB | State resume của run đã xong |
| `P4\thera_pid_kit\*_P1/_P3/_P4/_P5a.*`, `run_local.ps1.bak` | nhỏ | Snapshot script theo phiên (cố ý giữ để tái lập), không cần xóa |

---

## 7. Bản đồ file quan trọng (đọc theo thứ tự)

1. `P4\P6\P6_FINAL_REPORT.md`: kết quả mới nhất và đầy đủ nhất (896 dòng).
2. `P4\P6\DECISIONS.md`: quyết định D1–D19.
3. `P4\P6\TEST_LOG.md`: nhật ký mỗi lần chạm vào tập test (27 mục).
4. `P4\P5\P2_REPORT.md`, `P2b_REPORT.md`, `CORE_SANITY.md`, `AUDIT_THERA_TRAIN.md`: chẩn đoán TherA.
5. `P4\CP1_SETUP_REPORT.md`, `CP2_PID_REPORT.md`, `CP3_DIAG_REPORT.md`: so sánh 3 model.
6. `ThermalGen\MOC_THUC_NGHIEM_PHASE_3_DOWNSTREAM_PERCEPTION.md`, `ThermalGen\results_phase2\PHASE2A_V1_FREEZE.md`, `ThermalGen\MOC_1_3_FINAL_REPORT.md`: baseline ThermalGen.
7. `LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_BASELINE_PHASE3.md`: roadmap hiện hành.
8. Code: `P4\thera_pid_kit\` (README.md, `train_thera_lora_v2.py`, `thera_infer_lora.py`, `diag_eval_v2.py`, `run_p6.ps1`, `p6_final.py`).

## 8. Môi trường

| Thành phần | Giá trị |
|---|---|
| GPU | NVIDIA RTX 5060 Ti 8 GB, CUDA 12.8 |
| OS | Windows 11, PowerShell 5.1 |
| ThermalGen venv | `ThermalGen\.venv`: Py 3.10.21, torch 2.11.0+cu128 |
| TherA venv | `P4\TherA\.venv`: torch 2.11.0+cu128, diffusers 0.42.0, peft 0.21.2 |
| PID venv | `P4\PID\.venv`: Py 3.11.9, torch 2.11.0+cu128, pytorch-lightning 1.9.5 |
| VLM venv | `F:\RGB2Thermal_P5\vlm_venv` (4-bit, cache tất định theo sha256) |
| Model HF | `xjh19972/ThermalGen-L-2` @ `a57367b4…`; `donkeymouse/TherA` @ `f06978ac…`; `FerrisMao/PID` (flir_c_M) |
