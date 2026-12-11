# PROMPTS: mọi prompt VLM đã thử (nguyên văn)

Prompt đi vào **TherA-VLM** (LLaVA-1.5-7B + LoRA TherA_VLM, 4-bit NF4) qua `code/thera_kit/extract_vlm_cache.py`. Output mỗi ảnh là hidden states `[L, 4096]` fp16, gồm 576 token ảnh + token của prompt. TherA dùng chuỗi này làm điều kiện, thay cho palette cố định (`palettes/NIGHT.pt`, `[596, 4096]`).

**Dự án mới thử 2 prompt** (`orig` và `v1`). Cả hai được chọn trước khi xem kết quả (P2_REPORT mục D, P2b_REPORT mục 1c). Phiên bản mới đặt tên `v2`, `v3`, … và thêm vào cuối file này.

## Bảng phiên bản

| phiên bản | prompt (nguyên văn, giữa hai dấu ») | L | cache đã trích (workstation) | run TherA | tập đã chạy |
|---|---|---|---|---|---|
| `orig` | »How would this RGB scene appear in long-wave thermal infrared spectrum« | 595 | `<WORKSPACE>/P4/P5/vlm_cache/orig` (30) | `thera_vlm4b_orig_val30N_s42` (khởi tạo chuẩn), `thera_vlm4b_orig_darkinit_val30N_s42` | **chỉ val30_night** |
| `v1` | »How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects« | 627 | `.../P5/vlm_cache/night` (val30, 30), `.../P5/vlm_cache/night_night152` (152), `.../P6/vlm_cache/train_night` (517) | `thera_vlm4b_night_val30N_s42`, `thera_vlm4b_night_darkinit_val30N_s42`, **`thera_vlm4b_night_darkinit_night152_s42` (= TherA-B v1)**; FV dùng cùng cache | val30_night, night152 |

- Nguồn prompt: `code/thera_kit/run_2c.ps1` (biến `$PROMPTS`, khóa `orig` / `night`), `run_cpa2.ps1` (`$PROMPT_NIGHT`) và `run_p6.ps1` (`$NIGHT_PROMPT`). Prompt cũng được lưu trong `_extract_config.json` của từng cache. Cả ba nơi giống hệt nhau từng ký tự.
- **Tên trong code và kết quả:** `orig` = `TherA_VLM4b_orig*`. `v1` = khóa `night` trong code = `TherA_VLM4b_night*` trong `summary.json`. Tên `v1` chỉ dùng trong bàn giao này.
- L lấy từ `_extract_config.json` (`L_values`). `v1` = `orig` + đoạn " at night? Nighttime thermal scene: …" (32 token).

### Prompt gốc của TherA (mốc)

- **Mặc định trong code TherA** (`infer_custom.py` dòng 86, `frozen_llava_extractor.py` dòng 288, `llava/data/frozen_vlm_ip2p_dataset.py` dòng 261 = prompt lúc train TherA): »How would this RGB scene appear in long-wave thermal infrared spectrum«, **không có dấu chấm**. Đây chính là `orig` ở trên.
- **README của TherA** (dòng 212, ví dụ `--llava-prompt`): »How would this RGB scene appear in long-wave thermal infrared spectrum.«, **có dấu chấm**. Dự án **chưa chạy** bản này.
- Palette `NIGHT.pt` có L = 596, còn `orig` cho L = 595. Không rõ NIGHT.pt được tạo từ prompt nào và ảnh nào; TherA không công bố. P2_REPORT mục D đo: text tail của `v1` có cosine 0.29 với text tail của NIGHT.pt, còn `orig` chỉ 0.02, nên **có thể** NIGHT được tạo từ một prompt về ban đêm **[giả thuyết, chưa kiểm]**. Việc 1 token chênh có phải do dấu chấm không cũng **chưa kiểm**: tokenize hai prompt là xác nhận được ngay.

## Kết quả theo phiên bản

Số đầy đủ kèm CI và nguồn: `RESULTS_BASELINE.md`. Tóm tắt ở đây chỉ chép lại từ đó.

- **val30_night** (`phase5_thera_diagnosis/results/val30_darkinit_ab`): đủ cả 4 tổ hợp {orig, v1} × {khởi tạo chuẩn, dark init}.
- **night152**: chỉ có `v1` + dark init (TherA-B v1) và FV (LoRA + v1 + dark init).

So sánh theo cặp đã có (P2b_REPORT mục 1b/1c, CI 95% bootstrap theo ảnh):

| cặp | tập | pearson | hot_frac | DISTS | mEF1-stretch |
|---|---|---|---|---|---|
| v1 + dk − dk (palette NIGHT) | val30 | +0.096 [+0.058, +0.143] | +0.062 [+0.002, +0.121] | −0.026 [−0.035, −0.017] | +0.046 [+0.022, +0.071] |
| orig + dk − dk | val30 | +0.047 [+0.002, +0.098] | +0.079 [+0.015, +0.141] | +0.001 [−0.012, +0.015] | +0.003 [−0.028, +0.036] |
| v1 + dk − dk | night152 | +0.126 [+0.102, +0.150] | +0.131 [+0.099, +0.166] | −0.033 [−0.038, −0.028] | +0.045 [+0.035, +0.055] |

(nguồn: `phase5_thera_diagnosis/P2b_REPORT.md`; bảng paired gốc ở `results/val30_darkinit_ab/summary.md` và `results/night152_darkinit_2c/summary.md`)

## Hạn chế đã biết của prompt v1 (việc T3 cần cải thiện)

Mỗi dòng ghi nguồn. [M] = đo được, [H] = giả thuyết.

1. **Ảnh tối hơn GT** khi cộng với dark init: độ sáng trung bình 15.8 so với GT 19.4 trên night152; 14.3 so với 18.8 trên val30 [M] (P2b_REPORT 1b, 1c). z̄ được tính cho palette NIGHT, trong khi cache theo ảnh tự nó đã kéo tối (độ sáng 40.8 so với 75 khi khởi tạo chuẩn, P2_REPORT D). Quyết định P2b §5.2: **giữ z̄ cố định, không tune**; tông lệch là hạn chế đã biết.
2. **Nhiều điểm nóng giả:** 5.83/ảnh trên night152, so với ThermalGen 3.25 (`RESULTS_BASELINE.md`) [M].
3. **Bịa thêm người / thiếu xe nóng:** 01004N sinh 2 người trong khi GT có 1, và không tạo được xe tải nóng; quan sát trên 4 ảnh [M, định tính] (P2b_REPORT 1c). Prompt `orig` cũng bịa người ở 01146N, 01375N (val30, P2_REPORT D).
4. **Mặt tiền nhà nóng sai** và nhiễu texture (val30 strip, P2_REPORT D) [M, định tính].
5. **Đặc trưng ngoài phân phối:** TherA được train với prompt `orig`, nên v1 nằm ngoài phân phối lúc train. Cosine với palette phát hành khoảng 0.03 (P2_REPORT D) [M]. Hiệu ứng có thể không ổn định khi đổi câu chữ [H].
6. **Prior cứng cho mọi ảnh:** v1 khẳng định "people and running vehicles are the hottest objects" cho mọi cảnh, kể cả cảnh không có người/xe. Đây có thể là nguồn của điểm nóng giả và người bịa [H].
7. **Chỉ 1 prompt, n = 30** khi chọn (P2_REPORT D, "Rủi ro") [M].

## Thêm phiên bản mới (quy ước)

1. Thêm một dòng vào bảng trên: `v2`, prompt nguyên văn, ngày, người viết, lý do thay đổi so với bản trước.
2. Tạo config mới bằng cách copy `configs/R3_vlm_v1_darkinit.json`. Đổi `name`, `vlm.prompt_version`, `vlm.prompt`; **không sửa file v1**.
3. Chạy bằng `scripts/run_config.py`. Cache được đặt ở `<cache-root>/v2_<sha8>`, output ở `<out-root>/<name>/v2/seed<k>`. Script từ chối ghi đè cache của prompt khác hoặc output đã có.
4. Dò trên **val30_night** (RULES.md). Ghi kết quả dev vào đây. Chỉ đưa lên night152 sau khi đã đăng ký cấu hình (RULES.md §3).
