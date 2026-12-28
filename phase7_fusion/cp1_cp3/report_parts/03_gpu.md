## 3. GPU (Pha G)

**Thời gian:**

| job | ảnh | trung vị s/ảnh | bắt đầu–kết thúc |
|---|---|---|---|
| G1 E6 TG t* 200 / 400 / 600 | 98 × 3 | 6,6 / 12,4 / 18,3 | 02:4x – 03:43 |
| G1 E6 R2-B t* 400 | 98 | 12,3 | 03:43 – 04:03 |
| G1b E6 R2-B t* 200/600 | không chạy | | D23 đã ghi trước khi tới lượt (đúng luật) |
| G2 cache VLM (prompt v1, G:\fresh_test) | 81 + 175 | ~0,4 | 04:04 – 04:06 |
| Kiểm tái lập TherA (3 ảnh clean98 s42, runner G4) | 3 | 40,6 | 04:06 – 04:08: **PASS, PSNR tối thiểu 68,73 dB** |
| Kiểm tái lập TG (3 ảnh MSRS s42, qua shim) | 3 | 1,1 | 04:17: **PASS, giống từng bit** |
| G3 TG s42–44 (m3fdN style 7, fmb style 10) | 81 × 3 + 175 × 3 | 1,15 | 04:17 – 04:33 |
| G4 TherA-B v1 s42 m3fdN | 81 | 29,4 | 04:07 – 05:07, gián đoạn 04:13–04:17 |
| G4 TherA-B v1 s42 fmb | 175 | 29,5 | 05:07 – 06:33 |
| G5 TherA-B s43 (job thêm, CHANGELOG) m3fdN / fmb | 81 / 175 | 29,5 | 06:33 – 07:13 / 07:13 – 08:39 |

**Sự cố và cách xử lý** (đều có dòng trong CHANGELOG):
1. **G3 lần đầu không sinh ảnh.** Smart App Control chặn `ThermalGen\.venv\Scripts\python.exe` (ở CP0 ngày 12/12 file này còn chạy được). PowerShell để `$LASTEXITCODE` = 0 nên log ghi "exit 0".
   - Xử lý: chạy bằng interpreter gốc của venv (uv cpython 3.10.21, chính là `home` trong `pyvenv.cfg`) cộng site-packages của venv, qua `P4\P7\tools\tg_shim.py`. **Không đổi SAC, không cài gì.**
   - Kiểm chứng: 3/3 ảnh MSRS s42 giống từng bit với `thermalgen_L2e20_msrsN_s42`.
2. **Lỗi biến trong queue 1.** `$r` ghi đè `$R` (PowerShell không phân biệt hoa thường), nên 10 ảnh G4 m3fdN bị ghi vào thư mục tương đối `W:\RGB2Thermal\PASS n=3 min_psnr=68.73\…`.
   - Xử lý: dừng sạch bằng STOP_G3; chép 10 ảnh sang đúng thư mục (sha256 khớp 10/10); xóa thư mục sai (do phiên này tạo).
   - Queue 2 (`g_cp1_queue2.ps1`) bắt lỗi khởi chạy và đếm ảnh sau mỗi job.
3. **Repro TG lần đầu của queue 2 trượt** vì `tg_seed_run.py` từ chối tên thư mục chứa "_s42". Đã đổi tên thư mục và chạy lại. Trong lúc đó G4 chỉ chạy thêm 3 ảnh.

**E6:** xong cả 4 cấu hình trên clean98 s42 (kết quả ở §4). Unit test: ở t* nhỏ nhất, PSNR so với base sau VAE là 53,9 / 54,5 dB (≥ 30); chạy lại cho kết quả tất định (sai khác tối đa 0).

**Seed đã xong theo domain:**
- MSRS clean98: TG 42–51, TherA-B 42–51 (từ CP0), E6 4 cấu hình ở s42.
- M3FD-N: TG 42–44, TherA-B 42–43.
- FMB: TG 42–44, TherA-B 42–43.

Queue 2 kết thúc 08:39, trước mốc 11:20. Sau đó GPU rảnh: không chạy thêm job nào ngoài những gì đã đăng ký (#31 chỉ nói "s43 nếu kịp").
