## 2. GPU

Hàng đợi `P4\P7\tools\g_cp2_queue.ps1` (PID 8636, bắt đầu 13:51, hạn dừng 18:30) cộng job đuôi `g_cp2_tail.ps1`. Có kiểm `STOP_G3` trước mỗi ảnh, `--skip-existing`, W: ≥ 10 GB. Exit code đọc thật: launcher bị chặn được ghi là −1. Sau mỗi job đều đếm ảnh. Nhật ký: `P4\P7\g_cp2_log.txt`; tiến độ từng ảnh: `P4\P7\gpu_progress_cp2.csv`.

| Job | Nội dung | Thời gian | Kết quả |
|---|---|---|---|
| Tái lập TG | 3 ảnh MSRS s42, `tg_seed_run.py` qua `tg_shim.py` (Python gốc uv 3.10) | 13:51–13:52 | **PASS**, giống từng bit (PSNR 100 dB, 3/3) |
| G1 | TG style 7, FMB, seed 42–51 (D26) → `P4\runs\thermalgen_L2e20_fmb_style7_s<seed>` | 13:52–14:27 | rc 0, 10 × 175/175 ảnh, ~1,15 s/ảnh |
| K1 | VLM cache + TG KAIST-N | — | **bỏ qua**: KAIST không có annotation (§7) |
| G2a | TherA-B v1, seed 44, FMB (DDIM 100, CFG 3,5/1,5, dark init) → `P4\P5\runs\thera_vlm4b_night_darkinit_fmb_s44` | 14:27–15:54 | rc 0, 175/175, ~30,4 s/ảnh |
| K2 | TherA-B KAIST-N | — | bỏ qua (như K1) |
| G2b | TherA-B v1, seed 45, FMB → `…_fmb_s45` | 15:54–17:20 | rc 0, 175/175, ~30,5 s/ảnh |
| Đuôi | TG style 10 (giao thức D23), seed 45, FMB → `P4\runs\thermalgen_L2e20_fmb_s45` | 17:20–17:25 | rc 0, 175/175 |

- **Job đuôi TG10 s45 là phần thêm, ngoài §4.** Ở CP1, TG10 trên FMB chỉ có seed 42–44, nên B s45 không có TG10 cùng seed để ghép cặp (C4). VRAM đầy (7,3/8 GB khi TherA chạy), nên job này chạy sau khi hàng đợi kết thúc (~3,5 phút). Đã ghi CHANGELOG.
- Trạng thái hàng đợi lúc đóng gói: hàng đợi CP2 kết thúc lúc 17:20:36 ("cp2 queue finished"), job đuôi lúc 17:25:14. Từ 17:25 GPU rảnh, không còn tiến trình GPU nào của CP2. Mọi job đăng ký đều chạy xong, trừ K1/K2 (KAIST, bỏ qua). Không có phần nào phải chuyển sang CP3.
- Không có job GPU nào cho M3FD-N (theo CP2) hay KAIST.
