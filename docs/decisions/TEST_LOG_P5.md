# TEST_LOG — mọi lần chạm vào test set đóng băng (C1\msrs night182 và các tập con)

Quy tắc (cập nhật theo quyết định 2026-10-28):
- **night30** (`C1\msrs\rgb_night30`) = **dev**: được dùng để chọn tham số fusion và cho mọi so sánh phát triển có ThermalGen.
- **night152** (`C1\msrs\rgb_night152`, `manifest_night152.json`) = **report**: chỉ chạy cấu hình cuối.
- **night182** chỉ dùng để nối số với CP2.
- **val30_night** (MSRS-train) chỉ dùng để chọn checkpoint palette/LoRA của TherA; không so với ThermalGen.

| # | Thời điểm | Tập | Mục đích | Output đã dùng | Có dùng GT? | Có ảnh hưởng tới lựa chọn nào không |
|---|---|---|---|---|---|---|
| 1 | 2026-10-28 14:31–14:35 | night30 | P1 bước 3: kiểm chứng `diag_eval_v2.py` so với CP3 và bản hotfrac (CPU) | output CŨ (CP2/CP3): TherA, TherA_enh, PID, PID_enh, ThermalGen | có (metric) | Không: chỉ so số với số cũ |
| 2 | 2026-10-28 14:37 | 5 ảnh night30 (00004N, 00815N, 01020N, 01198N, 01376N) | PF bước 2: test code `fuse.py` (F0–F4, tham số mặc định), xuất strip | output CŨ: ThermalGen msrsN, TherA matched | **không** (chỉ xem bằng mắt + clip_frac) | Không |
| 3 | 2026-10-28 14:57:43–14:58:17 | night30 | Lặp lại #1 trên CUDA (stage `evalcheck`): mọi cột khớp CP3 với diff = 0 | output CŨ | có (metric) | Không |
| 4 | 2026-10-28 ~14:59 | night182 → night152 | Tạo split report `rgb_night152` + `manifest_night152.json` (chỉ copy file, không model, không metric) | – | không | Không |
| 5 | 2026-10-28 15:00–15:11 | **night30 = dev** | PF bước 3: chọn tham số fusion (27 cấu hình, diag_eval_v2 480 px, tol 4, CPU) → `P5\fusion\selected_params.json`, cộng paired delta trên dev (`selection_paired_dev.md`) | output CŨ: ThermalGen msrsN (256), TherA matched (480), RGB C1 | có (metric) | **Có**: chọn tham số fusion, đúng vai trò dev đã quyết định. night152 chưa bị chạm |

Từ sau #5 tới khoảng 18:20 ngày 28/10: 2b và chẩn đoán CFG **chỉ dùng val30_night** (MSRS-train). Không có lần chạm test nào thêm.

| # | Thời điểm | Tập | Mục đích | Output đã dùng | Có dùng GT? | Có ảnh hưởng tới lựa chọn nào không |
|---|---|---|---|---|---|---|
| 6 | 2026-10-28 18:23–18:50 | **night152 = report** | CP-A B: F0, F1, F2, F4 với `selected_params.json` (F3 bỏ qua vì không có cấu hình đạt trên dev), diag_eval_v2 ở 480 px (tol 4) và 256 px (tol 2), paired delta F4−F0, F2−F1, F2−F0 → `results\fusion_night152_{480,256}` | output CŨ của CP2: ThermalGen msrsN, TherA matched, RGB C1 | có | **Không**: chỉ báo cáo cấu hình đã chọn trên dev, không chọn lại gì |
| 7 | 2026-10-28 18:39–19:55 | **night152 = report** | CP-A C: TherA RAINY (DDIM100, 3.5/1.5, seed 42 per-image) chạy MỚI trên 152 ảnh → `P5\runs\thera_RAINY_night152_s42`. diag_eval_v2 256 px với ThermalGen và TherA NIGHT (run CP2, không chạy lại); pair RAINY−NIGHT, RAINY−ThermalGen → `results\night152_rainy` | MỚI: TherA RAINY. CŨ: ThermalGen, TherA NIGHT | có | **Không**: RAINY đã được nêu từ val30 trước khi chạy test, không chọn gì dựa trên số test |

Gate A (`CORE_SANITY.md`) và D (2c) chỉ dùng train_night / val30_night. Không chạm test.

CP-A lượt 2 (2026-10-29), darkinit = chế độ eval chính thức:

| # | Thời điểm | Tập | Mục đích | Output đã dùng | Có dùng GT? | Có ảnh hưởng tới lựa chọn nào không |
|---|---|---|---|---|---|---|
| 8 | 2026-10-29 00:10–01:26 | **night152 = report** | CP-A2 1a: TherA NIGHT + darkinit (z̄ train_night cố định từ CP-A, DDIM100, 3.5/1.5, seed 42 per-image) chạy MỚI trên 152 ảnh → `P5\runs\thera_NIGHT_darkinit_night152_s42`. diag_eval_v2 256 px cùng ThermalGen, TherA NIGHT, TherA RAINY; pair darkinit−NIGHT, darkinit−ThermalGen, darkinit−RAINY → `results\night152_darkinit` | MỚI: NIGHT+darkinit. CŨ: ThermalGen, TherA NIGHT (CP2), TherA RAINY (CP-A) | có | **Không**: darkinit được quyết từ val30 trước khi chạy test, không chọn gì dựa trên số test |
| 9 | 2026-10-29 01:26–01:53 | **night152 = report** | CP-A2 1d: fusion F0, F2, F4 (CPU) với `selected_params.json` giữ nguyên, guide = TherA NIGHT + darkinit (#8) → `P5\fusion\night152_darkinit`. diag_eval_v2 480 px (tol 4) và 256 px (tol 2); pair F4−F0, F2−F0, F4−F4(guide NIGHT gốc, CP-A) → `results\fusion_night152_darkinit_{480,256}` | MỚI: F0/F2/F4. CŨ: ThermalGen, F4 của CP-A | có | **Không**: tham số không tune lại, chỉ đổi guide theo quyết định |
| 10 | 2026-10-29 02:26–03:45 | **night152 = report** | CP-A2 1c (chỉ chạy vì luật trên val30 đạt: pearson +0.096 [+0.058,+0.143], `results\val30_darkinit_ab\decision_1c.json`): trích cache VLM4b với prompt night (đúng prompt của 2c, không thêm prompt) cho 152 ảnh → `P5\vlm_cache\night_night152`; TherA + cache + darkinit → `P5\runs\thera_vlm4b_night_darkinit_night152_s42`. diag_eval_v2 256 px cùng ThermalGen, NIGHT+darkinit (#8); pair với cả hai → `results\night152_darkinit_2c` | MỚI: VLM4b night+darkinit. CŨ: ThermalGen, #8 | có | **Không**: quyết định chạy dựa trên luật val30 định trước |
| 11 | 2026-10-29 04:14–04:30 | night152 (00008N, 00012N, 00016N), day30 (00055D, 00103D, 00127D), flir20 (FLIR_08865, FLIR_09024, FLIR_09041): 3 ảnh mỗi tập | P3 dry-run toàn chuỗi `run_weekend.ps1 -DryRun` (LoRA 20 bước): chỉ kiểm tra pipeline S4–S7 chạy được. Output (ảnh, metric, zip) **đã xóa** sau khi kiểm tra; chỉ giữ `logs\weekend_dryrun_phases.txt` và `logs\weekend_dryrun_WEEKEND_RESULTS.md` | MỚI: LoRA 20 bước (gần như trùng model gốc) | có (metric n = 3, không đọc để chọn) | **Không** |
| 12 | 2026-10-29 09:25–09:48 (+ kiểm chứng tới 10:05) | **night152 = report** | P2c: **chỉ eval lại, không sinh ảnh**. `diag_eval_v2.py` mới (thêm `hot_precision`, `false_hot_per_img`), CPU, 256 px, trên output ĐÃ CÓ: ThermalGen, TherA NIGHT (CP2), NIGHT+darkinit (#8), VLM4b night+darkinit (#10), RAINY (#7) → `results\night152_hotprec`. Pair VLM4b night dk − NIGHT dk, VLM4b night dk − ThermalGen, NIGHT dk − ThermalGen. Kiểm chứng: GT làm ảnh sinh (`results\night152_hotprec_sanityGT`); cùng input chạy code cũ (scratch) để diff; 20 ảnh đầu chạy đơn luồng code cũ/mới (scratch); strip overlay 4 ảnh (00024N, 00838N, 01004N, 01114N) → `P5\hotprec` | CŨ: cả 5 output | có | **Không**: chỉ thêm cột metric; không chọn tham số/cấu hình nào |
| 13 | 2026-10-29 09:33–09:37 | night152 (00008N, 00012N, 00016N, 3 ảnh giống #11) | S8 dry-run `run_s8.ps1 -DryRun` (LoRA smoke 50 bước, luật quyết định chạy với n = 3): chỉ kiểm tra pipeline. Output đã xóa; giữ `logs\s8_dryrun_phases.txt`, `logs\s8_dryrun_S8_RESULTS.md` | MỚI: LoRA 50 bước (+ palette / + cache VLM night152), không dùng để chọn | có (metric n = 3, không đọc để chọn) | **Không** |

Hàng đợi cuối tuần (`run_weekend.ps1`): mỗi lần chạm test được script **tự ghi** một dòng `W-<MMddHHmm>`. S8 (`run_s8.ps1`, chạy sau S7) tự ghi dòng `S8-<MMddHHmm>` vào cùng bảng này:

| # | Thời điểm | Tập | Mục đích | Output đã dùng | Có dùng GT? | Có ảnh hưởng tới lựa chọn nào không |
|---|---|---|---|---|---|---|
