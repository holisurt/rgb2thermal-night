---
## Phần viết tay (phiên 5a, 2026-11-15 11:42 → 20:00)

Nhãn: [M] = đo được, [H] = suy luận. Phần "Tóm tắt 1 trang" ở trên và phần "AUTO" ở dưới do `pack_p6.py` sinh lúc dừng.

### 1. Quyết định áp dụng
D13–D16 ghi vào `P6\DECISIONS.md` **trước khi chạy** (bảng "Quyết định sau phiên 4").
- **F_s0 = `runs\E3b\ckpt\step_4000.pt`**, không train lại.
  - Config E3b [M]: `seed 0`, `init_seed null`, nghĩa là LoRA khởi tạo theo seed toàn cục mặc định của torch, không đặt cố định.
- **Seed train mới**: F_S1 = `--seed 1 --init-seed 1`, F_S2 = `--seed 2 --init-seed 2`. Cả luồng dữ liệu lẫn khởi tạo LoRA đều khác E3b. Các tham số còn lại giữ như E3b (LR 2e-4, rank 16, alpha 16, warmup 100, cosine, accum 4).
  - Select val30 chỉ ở 4000 (D2), không eval EMA (D3).
- **Seed inference = 42** cho mọi lần sinh ảnh.

### 2. Lệnh chạy
```
run_p6.ps1 -Until "2026-11-15T20:00" -Stages "F_N152,F_S1,F_S2,FV_N152,E4" -Session P5 -ZipTag P5a -ReserveMin 12
```
- `-ReserveMin 12`: không tiến trình GPU nào được **bắt đầu** sau 19:48. Sinh ảnh dừng sau ảnh đang chạy; train dừng ở checkpoint 500 bước gần nhất. Như vậy eval cuối và pack (khoảng 1 phút, CPU) xong trước 20:00.
- `-ZipTag P5a` → `P4\handoff_P6_P5a.zip`. Report là `SESSION_P5_REPORT.md`.

### 3. Thiết kế stage
- **F_N152** (`n152\F_s0`): E3b@4000 + NIGHT + `--init-mean` (khởi tạo tối), DDIM100, CFG 3.5/1.5, seed 42.
  - Eval 256 (tol 2) và 480 (tol 4), trên full và clean, với 6 model: F_s0, B0_s6000, I1_s6000, ThermalGen, NIGHT + dk, VLM night + dk. Paired F − mỗi model.
  - Theo vật thể trên CPU (1 luồng, IDLE) → `cpu\objects_v2_F`, `cpu\objects_paired_F`. Các cặp: F − B0, ThermalGen, VLM night + dk, NIGHT + dk.
- **F_S1, F_S2** (`runs\F_S1`, `runs\F_S2`): như mọi run (monitor val12 mỗi 1000 bước, val loss, select val30 @4000).
  - Bảng seed `paired\seeds_F.md` gồm:
    - trung bình từng seed;
    - mean ± sd (ddof 1) và range của 3 trung bình seed;
    - paired s1−s0, s2−s0, s2−s1.
  - Cột **"vượt dao động seed?"** trong `summary_4000`: metric có |Δ so với B0@4000| lớn hơn range seed của F. Ô Δ tương ứng có dấu †.
  - [H] Định nghĩa này do tôi chọn vì brief không định nghĩa. Đây là thước đo thô: B0 chỉ có 1 seed, và range của 3 seed là ước lượng dao động rất thô. Người dùng có thể đổi định nghĩa.
- **FV_N152** (`n152\FV_s0`): E3b@4000 + `--cache-dir P5\vlm_cache\night_night152` + khởi tạo tối. Eval như F, thêm tham chiếu F_s0.
  - Paired FV − F, I1, ThermalGen, VLM night + dk (bảng cũng có FV − B0 và − NIGHT + dk vì cùng một lần eval).
  - Theo vật thể: FV − F, I1, ThermalGen, VLM night + dk.
- **E4**: resume 1000 → 4000. Hết giờ thì dừng ở checkpoint.
- TEST_LOG: mỗi stage night152 ghi một dòng (#20 F_N152, #21 FV_N152) **trước khi** sinh ảnh.
  - Lỗi nhãn: hai dòng này ghi "P6 S4" vì mẫu dòng TEST_LOG trong hàm `N152-Model` còn để cứng nhãn phiên 4. Đúng ra là phiên 5a.
  - Tôi không sửa TEST_LOG. Mẫu đã đổi thành `P6 $Session` cho các phiên sau; tiến trình đang chạy đã nạp script từ trước nên vẫn dùng mẫu cũ. F đã chốt ở D14 từ val30, FV đã đăng ký trước ở D15, nên không lựa chọn nào dựa vào night152.

### 4. ETA lúc khởi động [H]
Số liệu tham chiếu: night152 với B0 mất 78 phút; I1 mất 79 phút. E3b mất khoảng 2 giờ cho 4000 bước + 4 monitor + select. E4 chạy 1.21 s/bước.

| Stage | Kết thúc dự kiến | Ghi chú |
|---|---|---|
| F_N152 | khoảng 13:40 | |
| F_S1 | khoảng 15:40 | |
| F_S2 | khoảng 17:40 | |
| FV_N152 | khoảng 19:20 | |
| E4 | khoảng 19:48 | Chỉ còn chỗ cho khoảng 500 bước; phiên 5b chạy tiếp |

### 5. Hình
- Theo brief, tôi đã thử matplotlib bằng `F:\RGB2Thermal_P5\vlm_venv\Scripts\python.exe` [M]: lỗi `ModuleNotFoundError: No module named 'matplotlib'`, tức venv này không cài matplotlib. Python của TherA venv vẫn bị SAC chặn `_path.pyd`. SAC giữ nguyên.
- Pack thử lần lượt cả hai python. Nếu đều lỗi thì dùng `svg_figs.py`: forest plot gồm cả F_S1/F_S2, cùng các small multiples val loss và monitor.

### 6. Code đổi ở phiên 5a
Bản phiên 4 giữ ở `*_P4.*`.
- `run_p6.ps1`:
  - thêm run F_S1, F_S2;
  - `N152-Model` nhận thêm tham chiếu eval (`$extraRefs`), model phụ cho job vật thể (`$objModels`) và ghi chú cột cuối của TEST_LOG;
  - thêm stage F_N152, FV_N152 và tham số `-ZipTag`.
- `p6_paired.py`: thêm F_s0/FV_s0 vào `N152_NEW`, thêm `seed_spread()`, `seeds_table()` (→ `paired\seeds_F.{md,csv}`), và cột "vượt dao động seed?" trong `summary_4000`.
  - Đã thử với 3 run thay thế, chỉ trong bộ nhớ, không ghi gì ra đĩa.
- `pack_p6.py`: thêm `summary_1page_p5` (gồm trạng thái từng stage cho phiên 5b, bảng seed, F/FV night152 và theo vật thể), `--zip-tag`, thử plot bằng vlm_venv rồi mới tới python của TherA.
- `p6_registry.py`: thêm cột night152 cho F_s0/FV_s0 vào hàng E3b.
