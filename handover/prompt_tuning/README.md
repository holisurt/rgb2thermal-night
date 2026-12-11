# Bàn giao: prompt tuning VLM + dark init cho TherA (ban đêm)

Branch `handover/prompt-tuning` (tạo từ `main` @ `99c9cf8`, ngày 2026-12-11). Thư mục này chỉ gồm tài liệu, config, danh sách stem, bảng chỉ số và vài script nhỏ. **Không có ảnh, dataset hay weights.** Code chạy thật nằm sẵn trong repo (`code/thera_kit/`) và được tham chiếu, không copy.

## Bài toán

TherA (CVPR 2026; SD-1.4 với UNet 8 kênh + TextAdapter, điều kiện là hidden states của TherA-VLM) sinh ảnh nhiệt **ban đêm** trên MSRS bị **"ngày hóa"**: tông quá sáng, mặt đường nóng, vật nóng (người, xe) không nổi. Pearson với GT chỉ 0.068 trên night152 (RESULTS_BASELINE.md). Dự án đã tìm ra hai can thiệp **không cần train**:

1. **Dark init.** Lịch nhiễu của TherA có terminal SNR > 0: ở bước DDIM đầu tiên t = 991, ᾱ = 0.00513, tức √ᾱ ≈ 0.072, nên latent ban đầu còn khoảng 7% tín hiệu. Khởi tạo chuẩn (nhiễu thuần) vì thế để lọt một tông trung bình sáng. Dark init thay x_T bằng

   `z_T = √ᾱ_T · z̄ + √(1 − ᾱ_T) · ε`

   với z̄ = trung bình latent theo kênh của 517 ảnh nhiệt đêm train (4 số, CONFIG.md §3). Kết quả: pearson 0.068 → 0.325 trên night152.
2. **Prompt VLM ban đêm.** Thay palette cố định `NIGHT.pt` bằng feature TherA-VLM **theo từng ảnh** (LLaVA-1.5-7B + LoRA TherA-VLM, 4-bit), với prompt có thêm "at night" và một câu prior nhiệt (prompt **v1**, PROMPTS.md). Cộng với dark init: pearson 0.450, hot_frac 0.578 trên night152 (cấu hình **TherA-B v1**).

> **Lưu ý về palette `NIGHT.pt`** (điều kiện của "TherA gốc"): nguồn gốc (prompt, ảnh, cách trích) **chưa xác định**; TherA không công bố. Cách kiểm tra: đối chiếu thư mục `palettes/` của weights TherA đã tải với danh sách file của repo Hugging Face `donkeymouse/TherA` @ `f06978ac` (lệnh mẫu ở CONFIG.md §7).

## Nhiệm vụ của người nhận

1. **So sánh** TherA gốc / TherA + dark init / TherA + VLM prompt gốc / TherA + VLM prompt night (v1) + dark init trên cùng split, cùng bộ đánh giá.
2. **Nhiều seed** (mục tiêu 10) để báo mean ± std.
3. **Cải thiện các hạn chế** của prompt hiện tại.

Chi tiết, thứ tự và định dạng trả kết quả: **TASKS.md**.

## Đọc theo thứ tự

| # | file | để làm gì |
|---|---|---|
| 1 | README.md (file này) | bức tranh chung |
| 2 | RULES.md | tập nào dùng để làm gì; không dò trên night152; rò rỉ dữ liệu; cách báo cáo |
| 3 | RESULTS_BASELINE.md | số chuẩn để tái lập (night152, night152-clean, dev val30) |
| 4 | PROMPTS.md | 2 prompt đã thử, kết quả, hạn chế của v1, quy ước đặt phiên bản |
| 5 | CONFIG.md + `configs/` | cấu hình đầy đủ của từng run chuẩn (sampler, CFG, seed, dtype, z̄, VLM, eval) |
| 6 | INSTALL.md | cài env, tải weights, dựng dữ liệu, smoke test, máy VRAM lớn, lỗi thường gặp |
| 7 | TASKS.md | T1 tái lập, T2 10 seed, T3 cải tiến prompt; cách gửi kết quả |
| 8 | `decisions_excerpt.md` | trích nguyên văn các quyết định / TEST_LOG liên quan |
| — | `scripts/README.md`, `splits/README.md`, `results/README.md` | mô tả từng file trong thư mục con |

Tài liệu gốc của dự án (đọc khi cần): `phase5_thera_diagnosis/P2_REPORT.md` (phát hiện dark init, thử VLM 4-bit lần đầu), `P2b_REPORT.md` (dark init chính thức, VLM v1 + dk trên night152), `phase6_lora_finetune/P6_FINAL_REPORT.md`, `docs/QUICKSTART.md`.

## Đối chiếu với LoRA (FV)

Release **v0.6.1** của repo có LoRA đêm của dự án: <https://github.com/holisurt/rgb2thermal-night/releases/tag/v0.6.1> (`python scripts/download_checkpoints.py`). **FV** = LoRA F + VLM prompt v1 + dark init là biến thể TherA tốt nhất của dự án (RESULTS_BASELINE.md, hàng FV). Nhiệm vụ này **không** dùng LoRA; FV chỉ để biết mức trần hiện tại (`configs/FV_s0_reference.json`).

## Phối hợp với nhánh fusion

- Nhánh fusion dùng cố định **TherA-B v1** = prompt **v1** + dark init với z̄ hiện tại, VLM **4-bit**, seed **42** (`configs/R3_vlm_v1_darkinit.json`), **đến hết 15/12/2026**.
- Mỗi prompt mới phải có **tên phiên bản** (`v2`, `v3`, …) và **không ghi đè output v1** (không ghi đè ảnh, cache VLM hay config). `scripts/run_config.py` đặt output theo `<config>/<phiên bản>/seed<k>` và từ chối ghi vào thư mục đã có.
- Ảnh gửi cho nhánh fusion qua kênh nội bộ, không qua GitHub (TASKS.md, mục cuối).
