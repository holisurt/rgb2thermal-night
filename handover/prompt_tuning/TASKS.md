# TASKS: việc cần làm và định dạng trả kết quả

Thứ tự: T1 → T2 → T3. Quy tắc chung ở RULES.md. Mọi lần chạm night152 phải ghi TEST_LOG.

## T1. Tái lập mốc trên máy mới (seed 42)

**Mục tiêu:** chứng minh máy mới cho cùng kết quả trước khi đo cái mới.

1. Smoke test (INSTALL.md §6): 00003N của R1 và R3 phải khớp bảng kỳ vọng.
2. Sinh **val30_night** (30 ảnh) cho 4 cấu hình của nhiệm vụ: `R0_thera_night_std`, `R1_thera_night_darkinit`, `R2_vlm_orig_std` (hoặc `R2d_vlm_orig_darkinit`, xem ghi chú), `R3_vlm_v1_darkinit`, seed 42. Eval 256 px và so với bảng dev trong RESULTS_BASELINE.md.
3. Sinh **night152** cho R0, R1, R3 (seed 42) và so với bảng night152 / night152-clean trong RESULTS_BASELINE.md. R0/R1/R3 đã có kết quả chuẩn trên night152, nên lần chạy này **không** cần đăng ký trước. Vẫn ghi TEST_LOG.
4. **TherA + VLM prompt gốc trên night152 chưa từng chạy.** Muốn đưa vào bảng 4 cấu hình thì phải đăng ký trước (RULES.md §3; mẫu ở `decisions_excerpt.md` §8), sau đó mới sinh ảnh.

**Sai lệch cho phép khi so với mốc** (đề xuất, nhóm xác nhận):

| mức | điều kiện | nghĩa |
|---|---|---|
| trùng | ảnh PNG trùng từng byte, hoặc mọi metric trùng (DISTS/LPIPS ≤ 6e-5 mỗi ảnh nếu khác thiết bị eval) | tái lập hoàn toàn |
| chấp nhận | trung bình theo tập: \|Δ pearson\| ≤ 0.005, \|Δ hot_frac\| ≤ 0.01, \|Δ DISTS\| ≤ 0.002, \|Δ PSNR\| ≤ 0.1 dB; **và** paired mới − mốc có CI chứa 0 ở mọi metric chính | khác GPU / driver (thuật toán không tất định); dùng được |
| không đạt | vượt ngưỡng trên | dừng lại, kiểm cấu hình (prompt, z̄, phiên bản package, quantization) trước khi làm T2 |

Ngưỡng "chấp nhận" chọn nhỏ hơn nhiều so với dao động giữa seed đã đo (D17: range pearson 0.010, hot_frac 0.030, DISTS 0.005 giữa 3 seed LoRA).

## T2. 10 seed cho 4 cấu hình → mean ± std

1. Seed suy luận: **42 (đã có) và 9 seed mới**. Chọn trước và ghi vào file quyết định (đề xuất: 0, 1, 2, 3, 4, 5, 6, 7, 8). Seed được cộng với crc32 của tên ảnh, nên mỗi seed là một bộ nhiễu khác nhau cho mọi ảnh.
2. Cấu hình: R0, R1, R2 hoặc R2d, R3. Cache VLM **không phụ thuộc seed**, chỉ trích một lần cho mỗi prompt.
3. Tập: dev val30_night trước. night152 + night152-clean khi đã đăng ký (RULES.md §3).
4. Mỗi seed chạy `diag_eval_v2.py` (256 px, tol 2) và `p6_objects_v2.py`.
5. Bảng: với mỗi cấu hình và metric, **mean ± std qua 10 seed** (std mẫu, ddof = 1) của trung bình theo ảnh. Thêm bảng paired seed-by-seed (cấu hình − R1, cùng seed). Báo cả số seed có CI không chứa 0.
6. **Biểu đồ error bar:** trục x = 4 cấu hình, trục y = metric (pearson, hot_frac, DISTS, recall người), điểm = mean, thanh = ±1 std qua seed. Một hình mỗi tập (val30, night152-clean). Xuất SVG/PNG **không có ảnh MSRS**.

Chi phí GPU (CONFIG.md §5): 152 ảnh × 29.3 s ≈ 75 phút cho mỗi (cấu hình, seed). 4 × 10 trên night152 ≈ 50 giờ trên card 8 GB. Trên card lớn hơn, chạy song song nhiều tiến trình (INSTALL.md §7).

## T3. Cải tiến prompt

1. Đọc "Hạn chế đã biết của prompt v1" trong PROMPTS.md. Mỗi phiên bản mới nhắm vào một hạn chế cụ thể và ghi rõ hạn chế đó. Ví dụ hướng (chưa thử, chỉ là gợi ý): bỏ câu khẳng định "people and running vehicles are the hottest objects" cho cảnh không có người/xe; mô tả tông nền để bớt tối; prompt bám sát prompt lúc train TherA (`orig`) hơn để giảm lệch phân phối.
2. Đặt tên `v2`, `v3`, …; thêm vào PROMPTS.md (nguyên văn, ngày, lý do). Config mới copy từ `configs/R3_vlm_v1_darkinit.json`, **không sửa file v1, không ghi đè output v1**.
3. **Dò trên val30_night**, so paired với v1 + dk (cùng seed). Luật chọn ghi trước khi dò (ví dụ: chọn bản có pearson hoặc hot_frac tốt hơn v1 với CI không chứa 0 và không metric chính nào kém hơn rõ). Cẩn thận: val30 chỉ có 30 ảnh, và dò nhiều prompt trên cùng 30 ảnh sẽ làm lạc quan kết quả. Báo số prompt đã thử.
4. Bản được chọn: đăng ký trước, sau đó chạy night152 với 10 seed như T2 và so với v1.
5. z̄ hiện **cố định** (quyết định P2b §5.2). Đổi z̄ là một thí nghiệm riêng, có tên riêng; không trộn vào phiên bản prompt.

## Trả kết quả cho nhánh fusion

Nhánh fusion dùng **TherA-B v1** (R3, seed 42) cố định đến hết **15/12/2026**. Các phiên bản mới không thay thế v1 trong thời gian đó.

**Gửi qua kênh nội bộ, KHÔNG đưa lên GitHub** (ảnh sinh từ MSRS):

```
<gói>/
  <config name>/<prompt_version>/seed<k>/   # đúng layout của run_config.py
      <stem>.png                            # 480x480, như thera_infer_lora.py ghi ra
      _run_config.json                      # do thera_infer_lora.py ghi
      _handover_run.json                    # do run_config.py ghi: config, lệnh, commit
      _timing.csv
  configs/<config>.json                     # bản config đã dùng
  PROMPTS.md (bản cập nhật)
  eval/<config>_<version>_seed<k>/{summary.json, summary.md, per_image.csv}   # diag_eval_v2
  eval/objects_<...>/{per_object_v2.csv, summary_v2.csv}                        # p6_objects_v2
  TEST_LOG (các dòng mới)
```

- Tên thư mục phải chứa **phiên bản prompt** và **seed**. Không đổi tên file ảnh (stem MSRS), vì evaluator ghép ảnh theo stem.
- Có thể đưa lên GitHub (branch này, qua PR): CSV / JSON chỉ số, PROMPTS.md, config, script. **Không** đưa lên: ảnh, cache `.pt`, weights.
