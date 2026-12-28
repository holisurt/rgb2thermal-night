## 9. CHANGELOG và sai lệch so với prompt

CHANGELOG đầy đủ ở `P4\P7\CHANGELOG.md`, các dòng từ 13:50 ngày 13/12. Tóm tắt:

- **Code mới** (`P4\P7\tools\`, không sửa script cũ nào):
  - `cp2_common.py`, `cp2_phase0.py`: trạng thái `CP2_STATE.json`, `env_cp2.txt`.
  - `g_cp2_queue.ps1`, `tg_run_cp2.py` (bản sao của `tg_run_cp1.py`, thêm `--job`): hàng đợi GPU.
  - `k_annot_search.py`: liệt kê cây file KAIST.
  - `cp2_eval.py`, `cp2_worker.ps1`: evaluator R2-sym / FMB-TG7 / ens; dùng lại hàm của `cp1_eval.py` qua import.
  - `cp2_mech.py`: C1.
  - `cp2_stats.py`: D25, dùng lại `cp1_stats.py`; chỉ thay hàm đọc dữ liệu lúc chạy, không sửa file.
  - `cp2_tables.py`, `cp2_parts.py`: bảng.
  - `cp2_figs.py`: hình.
  - `cp2_pack.py`: đóng gói.
- **Ghi nối thêm:** D26, D27 vào `P4\P6\DECISIONS.md` (13:50, trước mọi việc khác); TEST_LOG #32–#34 vào `P4\P6\TEST_LOG.md` (13:55, trước khi đánh giá). D28 và #35 không ghi vì KAIST bị bỏ qua.
- **Thư mục mới:**
  - `P4\runs\thermalgen_L2e20_fmb_style7_s42…s51`;
  - `P4\P5\runs\thera_vlm4b_night_darkinit_fmb_s44` (và `_s45` nếu G2b chạy);
  - `P4\P7\eval_cp2\`, `P4\P7\stats_cp2\`, `P4\P7\stats\msrs\mech_*`, `P4\P7\figures\cp2\`, `P4\P7\repro\cp2\`, `P4\P7\report_parts_cp2\`, `audit\cp2\`.
- **Không xóa, di chuyển hay ghi đè file có sẵn nào.**
  - Thư mục tái lập TG đặt ở `repro\cp2\`, vì `repro_check.py` ghi `<cha>\repro_check.json` và không được ghi đè file của CP1.
  - Mọi thư mục tạm của phiên (self-test trong scratchpad) đã xóa.

**Sai lệch so với prompt:**

1. **Bắt đầu lúc 13:50** thay vì 14:00, sớm 10 phút. Pha 0 vẫn đủ: WU tạm dừng đến 01/01/2027, không có cờ chờ khởi động lại, GPU rảnh, manifest 58/58 + 1/1.
2. **KAIST bỏ qua:** không có annotation test trong hai nguồn được phép (§7). Không chạy K1/K2, không ghi D28 và TEST_LOG #35. GPU dồn cho G2b.
3. **Liệt kê GitHub** dùng API `git/trees?recursive=1` (cùng loại thông tin với API contents: tên và kích thước). Không tải file nào.
4. **Self-test evaluator** (2 ảnh FMB-TG7 s42 + 2 ảnh MSRS s42) chạy *trước* khi ghi TEST_LOG #32/#33, chỉ để kiểm code. Output nằm trong scratchpad, đã xóa, không dùng.
5. **E1 α 0,4 không đánh giá lại** trên MSRS/FMB-TG10/M3FD-N: CP1 đã đánh giá nó (thuộc lưới α của D24), nên C2 dùng hàng CP1. Chỉ R2-sym được tính mới. Trên FMB-TG7 và FMB s44+, α 0,4 được tính cùng toàn bộ luật.
6. **R2-sym là affine của R2** (nhận xét giải tích, §4). Vẫn chạy và báo đầy đủ như đăng ký.
7. **Định nghĩa vận hành của C1** (prompt không nói chi tiết):
   - "còn sống" = ảnh ghép có blob *cùng loại* (giả/thật) chạm vùng đơn vị đã dilate 3 px;
   - đơn vị "both" = nhóm liên thông các blob TG và B′ ghép được;
   - (b) dùng z của B′ (affine của B, z gần như trùng; B pred_hot vẫn lấy từ B);
   - (c) "trên đèn" = blob chạm vùng L (như `false_hot_on_lamp` của EVAL-v1).
8. **Worker CPU của CP1 ghi exit code rỗng** (không cache handle tiến trình). Đã sửa trong `cp2_worker.ps1`; các worker R2-sym và C1 đầu phiên (W1–W5) vẫn chạy bản cũ nên log ghi "exit" rỗng. Kết quả của chúng đã được kiểm qua số ảnh và số đơn vị trong output.
9. **Hai hình minh họa ngoài danh sách §5** (`montage_fmb_tg7.png`, `mech_example.png`). Ảnh chọn theo quy tắc cố định, ảnh ghép chỉ trong bộ nhớ, thu nhỏ.
10. **Job GPU thêm: TG10 seed 45 trên FMB** (job đuôi, 17:20–17:25), để B s45 có TG10 cùng seed (C4). Không có trong bảng §4. Giao thức D23 giữ nguyên.
11. **Đánh giá tăng dần** (`cp2_watch.ps1`) và worker chạy ngược chiều cho s44/s45, để kịp giờ. Tôi đã dừng một tiến trình watcher của chính phiên (PID 23152) vì nó làm lại ảnh đã xong. Đã kiểm độ phủ: 175/175 ảnh × 23 cấu hình ở mọi seed và pipeline, hàng per_object khớp.
12. **cp2_stats bỏ seed B chưa đủ ảnh.** Phát hiện lúc 16:10: thống kê FMB-TG7 đã lấy seed 45 khi mới có 27/175 ảnh. Đã sửa trước khi dùng số nào; mọi số trong báo cáo đều tính với seed đủ ảnh.
