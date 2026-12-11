# RULES: quy tắc đánh giá, chống rò rỉ, đăng ký trước

Các quy tắc này là của dự án (P5–P6), không mới đặt ra cho bàn giao. Nguồn: `decisions_excerpt.md`.

## 1. Tập dữ liệu và vai trò

| tập | file stem | nguồn ảnh | vai trò | được phép |
|---|---|---|---|---|
| `train_night` (517) | `splits/train_night.txt` | MSRS **train**, đêm | train LoRA; tính z̄ | train, tính thống kê |
| `val30_night` (30) | `splits/val30_night.txt` | MSRS **train**, đêm (tách khỏi train_night) | **dev để dò prompt / tham số TherA**, chọn checkpoint | dò tùy ý; **không** so với ThermalGen ở đây (ThermalGen đã train trên ảnh này) |
| `night30_dev` (30) | `splits/night30_dev.txt` | MSRS **test**, đêm | dev của nhánh fusion / so với ThermalGen | dò fusion; không cần cho prompt tuning |
| `night152` (152) | `splits/night152.txt` | MSRS **test**, đêm | **report** | chỉ chạy cấu hình đã đăng ký (§3) |
| `night152-clean` (98) | `splits/night152_clean.txt` | ⊂ night152, bỏ 54 ảnh gần trùng train (D5) | **bảng chính** của report | như night152 |

- `night182 = night152 ∪ night30_dev` (`splits/night182.txt`). Các tập được kiểm rời nhau bằng `scripts/export_splits.py`.
- night152-clean có **98** stem (D5: 54 ảnh bị bỏ vì ảnh train gần nhất cách ≤ 3 số khung).
- **Dev cho prompt = val30_night.** `v1` được chọn trên tập này (P2_REPORT D, P2b 1b), nên dùng tiếp để so sánh công bằng.

## 2. Đánh giá

- **Kích thước 256 px, tol 2** cho mọi metric vùng nóng / vật thể (D8). Bảng 480 px (tol 4) chỉ giữ PSNR/SSIM/LPIPS/DISTS/KID/pearson.
- **Dùng đúng hàm load của bộ đánh giá:** `struct_eval.load_gray(path, 256)` = PIL `convert("L").resize((256, 256), BICUBIC)` → uint8. Không resize trước bằng cách khác. Không đổi ảnh sang 8-bit theo cách khác; TherA ghi PNG bằng `torchvision.save_image`.
- GT = `C1/msrs/ir_all` (crop vuông giữa 480×480 của ảnh MSRS 640×480, `prep_c1.py`). Ảnh sinh phải cùng crop (đầu vào RGB = `C1/msrs/rgb_night152`).
- Evaluator: `code/thera_kit/diag_eval_v2.py` (ảnh) và `code/thera_kit/p6_objects_v2.py` (theo vật thể, nhãn `MSRS/test/Segmentation_labels`, CPU). Lệnh mẫu: `docker/scripts/eval.sh` (Linux/Docker) hoặc INSTALL.md §6.
- **Metric ưu tiên** (theo thứ tự đã dùng trong dự án): pearson, hot_frac, DISTS, mEF1-stretch; thêm hot_precision / false_hot_per_img và recall người / xe. `c_lost` / `c_kept` phụ thuộc tông (auto-Canny theo median), chỉ tham khảo (P2b §4).
- **GPU vs CPU:** các metric numpy khớp tuyệt đối; DISTS/LPIPS lệch ≤ 6e-5 mỗi ảnh (RESULTS_BASELINE, ghi chú). Một bảng so sánh nên dùng cùng một thiết bị cho mọi hàng.

## 3. Không dò trên night152, đăng ký trước

1. **Không dò prompt hay tham số trên night152 / night152-clean.** Mọi so sánh phát triển làm trên val30_night.
2. Trước khi chạy một cấu hình mới trên night152: ghi vào file quyết định của nhóm (theo mẫu `decisions_excerpt.md`) **cấu hình đầy đủ** (config JSON + commit), **các cặp sẽ so** và **tiêu chí**. Ghi **trước khi** sinh ảnh.
3. Mỗi lần chạm night152 (sinh ảnh, eval, xem ảnh để chọn) ghi một dòng vào TEST_LOG (mẫu: `docs/decisions/TEST_LOG_P6.md`): thời điểm, tập, mục đích, output dùng, có dùng GT không, **có ảnh hưởng lựa chọn nào không**.
4. Báo **mọi** cấu hình đã đăng ký, kể cả khi kết quả xấu.

## 4. Rò rỉ dữ liệu: ghi rõ khi báo kết quả

- **MSRS nằm trong dữ liệu train của TherA** (bộ R2T2 của TherA có MSRS) **và của ThermalGen** (ThermalGen train trên MSRS-train). night152 là ảnh MSRS **test**, nhưng 54/152 ảnh gần trùng ảnh train (D5), vì vậy bảng chính là night152-clean.
- val30_night nằm trong MSRS-train, nên ThermalGen **đã thấy** các ảnh này. Không so TherA với ThermalGen trên val30.
- z̄ dùng 517 ảnh IR train_night (4 số). Không dùng ảnh test để tính z̄.

## 5. Cách báo kết quả

- **So theo cặp** với mốc tương ứng (ví dụ v2 + dk − v1 + dk), cùng ảnh, cùng seed. **Bootstrap 2000, CI 95%**, theo ảnh: `diag_eval_v2.py --pair A:B` (dùng `struct_eval.boot_ci`, 2000 lần, seed 0). Theo vật thể: `p6_objects_paired.py` (cluster bootstrap theo ảnh, 2000 lần).
- "Tốt hơn / kém hơn" chỉ khi CI không chứa 0.
- **Nhiều seed:** báo **mean ± std qua seed** (std mẫu, ddof = 1) của trung bình theo ảnh. CI paired theo ảnh **không** chứa dao động seed (D17); dải dao động seed đã đo của dự án: LoRA F 3 seed, pearson range 0.010.
- Ghi kèm: prompt (phiên bản + nguyên văn), commit, config JSON, thiết bị eval (CPU/GPU), và câu về rò rỉ ở §4.
