---
## Phần viết tay (phiên 5b, 2026-11-16 00:23 → 09:00)

Nhãn: [M] = đo được, [H] = suy luận.

### 1. Quyết định áp dụng
- D17–D19 ghi vào `DECISIONS.md` lúc 00:2x, **trước khi chạy**.
- FV cho F_s1 và F_s2 được đăng ký trước tại D19 và sẽ báo bất kể kết quả.

### 2. Lệnh chạy
```
run_p6.ps1 -Until "2026-11-16T09:00" -Stages "E4,FS_N152,FVS_N152,FINAL" -Session P5b -ZipTag final -FinalAt "2026-11-16T08:00"
```
- `-FinalAt 08:00`: mọi stage GPU khác FINAL dùng STOP = 07:55.
  - Train dừng ở checkpoint.
  - Sinh ảnh dừng sau ảnh đang chạy.
  - Không bắt đầu eval nào khi còn dưới 7 phút tới STOP.
- **FINAL luôn chạy sau vòng stage**, kể cả khi một stage bị cắt vì hết giờ. Nó bắt đầu ngay khi FVS xong, muộn nhất khoảng 08:00.
- `-MustFit` (FS_N152, FVS_N152): không bắt đầu sinh một bộ night152 nếu (152 − số ảnh đã có) × 31.5 s + nạp model không xong trước 07:55.
  - Một bộ dở không bao giờ được eval.
  - Nếu FV_s2 không chạy, FV được báo với các seed đã xong (D19).

### 3. FINAL (`run_p6.ps1` → `Final-Stage`; `thera_pid_kit\p6_final.py`)
1. Ghi một dòng TEST_LOG trước.
2. **GPU, ngắn**: `diag_eval_v2` 256/480 × full/clean cho TherA NIGHT std (`P4\runs\thera_matched_msrs_s42`) và GT blur σ4 (`P6\cpu\bl_gtblur_s4`) → `P6\final\eval_extra_*`. Bước này bị bỏ nếu còn dưới 40 phút tới 09:00.
   - Lý do: eval CPU của phiên 1 cho LPIPS lệch khoảng 1e-4 so với eval GPU [M] (ví dụ ThermalGen 00008N: 0.2147532 so với 0.2147648). Bảng cuối chỉ dùng hàng eval bằng GPU.
   - Giá trị theo ảnh của cùng một model giống hệt nhau giữa các thư mục eval GPU [M] (B0 00008N @480 trùng mọi chữ số). KID của ThermalGen cũng trùng giữa hai thư mục.
3. **CPU, 8 luồng**: `p6_final.py`.
   - Chạy `p6_objects_v2` cho mọi model → `cpu\objects_v2_final`, và `p6_objects_paired` → `cpu\objects_paired_final`.
   - Bảng chính có CI; F và FV ghi dạng mean ± sd theo seed, kèm CI của trung bình seed tính theo từng ảnh.
   - Bảng paired chính, bảng seed trên test, bảng theo vật thể (mỗi seed + mean ± sd).
   - Hình SVG (hội tụ, forest val30, forest test) và strip PIL.
   - Bảng hyperparameter, dòng thời gian, D1–D19, TEST_LOG, hạn chế → `P6\P6_FINAL_REPORT.md`.
4. Pack (`--zip-tag final`, tối đa 40 MB) → `P4\handoff_P6_final.zip` cùng `SESSION_P5b_REPORT.md`.

### 4. Kiểm thử trước khi tới FINAL
- `p6_final.py --skip-objects --B 300` chạy thử lúc 00:29, ưu tiên IDLE, 1 luồng. TEST_LOG **#22** ghi trước: chỉ đọc lại kết quả, không sinh ảnh.
  - Bảng, paired, forest, small multiples và strip đều sinh đúng.
  - Hai lỗi được sửa sau lần chạy thử:
    - Một câu diễn giải trong tóm tắt bị viết cứng (về FV, E4, xe). Nay các câu này sinh từ số liệu: dấu Δ theo từng seed, cột E4 trong summary_4000, recall theo vật thể.
    - Bộ lọc forest được viết gọn lại.
- Hình matplotlib: vlm_venv không cài matplotlib, còn TherA venv bị SAC chặn. SAC giữ nguyên. Toàn bộ hình mới dùng SVG (`svg_figs.grid`, `svg_figs.forest_rows`) và PIL.

### 5. Code đổi ở phiên 5b
Bản phiên 5a giữ ở `*_P5a.*`.
- `run_p6.ps1`: thêm `-FinalAt`, `N152-Model -MustFit / $objTag`, các stage FS_N152 / FVS_N152, hàm `Final-Stage`, và try ngoài để FINAL luôn chạy. Nhãn dòng TEST_LOG là `P6 $Session`.
- `p6_paired.py`: thêm `e4_traj()` → `paired\e4_vs_B0.md`.
- `svg_figs.py`: thêm `grid()` và `forest_rows()`.
- `pack_p6.py`: thêm `summary_1page_p5b`, zip `final` giới hạn 40 MB.
- File mới: `p6_final.py`.
