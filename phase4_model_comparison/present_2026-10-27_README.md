# Gói trình bày Phase 4 — RGB→TIR (MSRS night) — buổi báo cáo 27/10/2026

Tạo lúc 2026-10-27 01:49 trên RTX 5060 Ti 8 GB (W:\RGB2Thermal\P4). Chỉ đọc và copy: không sửa hay xóa run/result nào.

## Mục lục

| Thư mục | Nội dung | Số file |
|---|---|---|
| `01_reports/` | CP1_SETUP_REPORT, CP2_PID_REPORT, CP3_DIAG_REPORT, CP2_summary | 4 |
| `02_tables/` | `common/*_summary.json`, `struct/*_summary.md` (gồm `_affine`, `_hist`, `Seeds_*`), `diag_day30|diag_flir20|diag_night30_enh/summary.{md,json}`, `timing/*.png|*.json`, `diag_timing/phases.txt` | 28 |
| `03_examples/` | 13 thư mục `<nhóm>_<stem>`: ảnh ở độ phân giải gốc của từng nguồn + `strip.png` (cao 360 px, BICUBIC, có nhãn cột) | 82 |
| `04_claude_figures/` | copy toàn bộ `P4\from_claude\` (docx tổng hợp, figures, script) | 11 |
| `05_kit/` | code đánh giá và chạy; `diag_eval_claude_v1_hotfrac.py` giữ nguyên tên, không thay `diag_eval.py` | 10 |

## Model, commit và checkpoint

| Model | Code | Checkpoint | Cấu hình |
|---|---|---|---|
| ThermalGen-L/2 (anchor, frozen Phase 0–3) | `W:\RGB2Thermal\ThermalGen` (không sửa), wrapper `05_kit/tg_infer_dir.py` | HF `xjh19972/ThermalGen-L-2` revision `a57367b490e6dd0eacbd415cd8594b601ca259fe` | Euler 20 NFE, CFG 2, style MSRS=10, seed 42+index, 256×256 |
| TherA | git `48b73942d2ac09c777da17aa6104961dc6395fde` (2026-06-16), có `patch_thera.py` | HF `donkeymouse/TherA` revision `f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8` (`model.pt`), palette `NIGHT.pt` / `SUNNY.pt` | DDIM 100, cfg-text 3.5, cfg-image 1.5, seed 42 + per-image-seed, native 480×480 |
| PID (FLIR c=M) | git `92a886035093e39fb852601bd39cda932720fe5f` (2026-07-09) + patch P4, taming `3ba01b2` | HF `FerrisMao/PID` `flir_c_M.ckpt` SHA256 `4047432C…AABB88F6`, TeVNet-FLIR, vq-f8 | DDIM 200, eta 0, seed 42, 512×512 |

Checkpoint làm việc: CP1 (setup, 26/10), CP2 (eval MSRS night n=182 + PID local + seed/oracle norm, 26/10), CP3 (chẩn đoán day30 / flir20 / night30_enh, 27/10 00:42–01:29).

## Protocol C1

Mọi model nhận **cùng một ảnh RGB đã center-square crop ở độ phân giải gốc** (MSRS 640×480 → 480×480; FLIR 640×512 → 512×512). GT IR được crop cùng box. Mỗi model chạy ở độ phân giải riêng (ThermalGen 256, TherA 480, PID 512). Khi đánh giá, mọi output và GT được chuyển sang grayscale rồi resize về **256×256 bằng một lệnh PIL BICUBIC chung**, và ghép theo stem. Metric: PSNR/SSIM/LPIPS/FID/KID (`eval_common.py`), MS-SSIM/GMSD/DISTS/mEF1/phân tách cạnh kept-leak-hall-lost (`struct_eval.py`), và chẩn đoán có baseline cùng oracle hist-normalization (`diag_eval.py`). Chuẩn hoá `_hist`/`_affine` là ORACLE (có dùng GT), chỉ để tách lỗi tông khỏi lỗi cấu trúc.

## 03_examples

`rgb_stretch.png` chỉ để xem: nhân mỗi ảnh với 255/p99 (p99 tính trên mọi giá trị R, G, B của ảnh đó), rồi clip. Ảnh này không đưa vào model nào. `rgb_enh` là đầu vào thật của các run `_enh` (CLAHE + auto-gamma, `05_kit/enhance_input.py`). Các file khác là bản copy nguyên gốc.

| Thư mục | Cột đủ | Nguồn (kích thước gốc) |
|---|---|---|
| `night_00024N` | 6/6 | rgb 480x480, rgb_stretch p99=149, rgb_stretch 480x480, gt 480x480, ThermalGen 256x256, TherA 480x480, PID 512x512 |
| `night_00838N` | 6/6 | rgb 480x480, rgb_stretch p99=255, rgb_stretch 480x480, gt 480x480, ThermalGen 256x256, TherA 480x480, PID 512x512 |
| `night_01004N` | 6/6 | rgb 480x480, rgb_stretch p99=179, rgb_stretch 480x480, gt 480x480, ThermalGen 256x256, TherA 480x480, PID 512x512 |
| `night_01114N` | 6/6 | rgb 480x480, rgb_stretch p99=254, rgb_stretch 480x480, gt 480x480, ThermalGen 256x256, TherA 480x480, PID 512x512 |
| `night_00766N` | 6/6 | rgb 480x480, rgb_stretch p99=106, rgb_stretch 480x480, gt 480x480, ThermalGen 256x256, TherA 480x480, PID 512x512 |
| `night_01061N` | 6/6 | rgb 480x480, rgb_stretch p99=254, rgb_stretch 480x480, gt 480x480, ThermalGen 256x256, TherA 480x480, PID 512x512 |
| `day_00462D` | 5/5 | rgb 480x480, gt 480x480, ThermalGen 256x256, TherA_SUNNY 480x480, PID 512x512 |
| `day_00186D` | 5/5 | rgb 480x480, gt 480x480, ThermalGen 256x256, TherA_SUNNY 480x480, PID 512x512 |
| `flir_FLIR_09835` | 3/3 | rgb 512x512, gt 512x512, PID 512x512 |
| `flir_FLIR_09549` | 3/3 | rgb 512x512, gt 512x512, PID 512x512 |
| `flir_FLIR_09593` | 3/3 | rgb 512x512, gt 512x512, PID 512x512 |
| `enh_00866N` | 7/7 | rgb_stretch p99=50, rgb_stretch 480x480, rgb_enh 480x480, gt 480x480, TherA 480x480, TherA_enh 480x480, PID 512x512, PID_enh 512x512 |
| `enh_01226N` | 7/7 | rgb_stretch p99=141, rgb_stretch 480x480, rgb_enh 480x480, gt 480x480, TherA 480x480, TherA_enh 480x480, PID 512x512, PID_enh 512x512 |

## Mục bị thiếu

Không thiếu mục nào: mọi stem trong 03_examples có đủ cột, mọi file nguồn được yêu cầu đều tồn tại.

Lưu ý: `04_claude_figures/pid_panel.jpg` là JPEG, được copy nguyên trạng theo yêu cầu "copy toàn bộ".
