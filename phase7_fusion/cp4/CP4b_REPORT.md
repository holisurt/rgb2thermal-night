# CP4b: chạy V1 (pipeline TG trên KAIST-N), 14/12/2026

Kết quả ghi là v3, nằm trong `P4\P8\`. `FROZEN\v1`, `FROZEN\v2_draft` và `FROZEN\v2` không bị sửa; manifest v2 vẫn khớp 506/506 lúc 21:01.

## 1. Tóm tắt

1. TG chạy đúng như CP3: `python.exe` gốc (sha256 ac1e17eb…67f7db, đã kiểm trước mỗi job) với `tg_shim.py`. Bước tái lập PASS (3/3 ảnh, 100 dB). Người dùng đã tự tắt SAC lúc khoảng 20:57; Claude Code không đổi cài đặt nào.
2. Trên ảnh KAIST set00 ban ngày (T0d, đúng loại ảnh style 14 đã học), TG14 đạt **pearson trung vị 0,984** [0,969; 0,990]. Theo #38b: **pipeline đúng trong phân phối**.
3. Đổi tiền xử lý sang P1 (khung đầy đủ ép vuông như ThermalGen) không cải thiện gì trên KAIST-N: Δpearson so với p₀ là +0,003 [−0,003; +0,008].
4. Đổi style cũng không cải thiện, mà còn kém hơn: S10 (MSRS) −0,050 [−0,095; −0,007]; S7 (TARDAL) −0,082 [−0,165; +0,010].
5. **Kết luận #38/#38b: Nhánh A.** TG14 yếu trên KAIST-N là giới hạn của style và của khả năng tổng quát hóa, không phải lỗi pipeline. Các kết luận KAIST bản v2 (H1–H6) giữ nguyên.
6. Trên set05 (đêm, cùng cảm biến, TG không thấy khi train), TG14 đạt trung vị 0,49. Con số này nằm giữa ảnh ngày đã thấy (0,98) và KAIST-N (0,25). Điều đó khớp với giả thuyết style 14 chỉ học từ ảnh ban ngày.
7. Theo yêu cầu người dùng, không chạy Pha 4 (nhánh) và Pha 5 (TG M3FD-N). Quy tắc cũng không chỉ ra nhánh B hay C nào, nên không có nhánh nào bị bỏ.
8. GPU chạy từ 21:06:02 đến 21:22:48 (≈ 0,28 GPU-giờ), 752 ảnh, mọi job rc 0 và đủ ảnh. Hiện không còn job GPU hay tiến trình nền nào của CP4b.

## 2. Nguồn dữ liệu train của ThermalGen (Pha 2.1, chỉ đọc)

- `ThermalGen\README.md:47` hướng dẫn: với các bộ không phải Satellite-Aerial, tải theo link đặt trong `datasets_preprocess` vào `datasets_raw`.
- `ThermalGen\README.md:45`: bộ HF riêng của tác giả (`xjh19972/ThermalGen-Dataset`) chỉ dành cho Satellite-Aerial.
- `ThermalGen\datasets_preprocess\KAIST\README.md:5` trỏ tới mirror `richidubey/KAIST-Multispectral-Pedestrian-Detection-Dataset`.
- `preprocess\format_datasets_KAIST.py:8` đọc `datasets_raw/KAIST/KAIST-Multispectral-Pedestrian-Detection-Dataset/kaist_train`. Tên thư mục này trùng tên repo mirror. Code ghép cặp chỉ nhận cấu trúc `setXX/VXXX` (`:21-37`).
- Repo HF chỉ có 2 commit, cùng ngày 2024-11-04.
- **Kết luận:** README trỏ đúng mirror richidubey, không trỏ tới bộ KAIST gốc đầy đủ. Vì vậy "style 14 học từ set00 ban ngày" là cách đọc phù hợp với code và README.
- **Bằng chứng thực nghiệm:** T0d đạt pearson 0,98 trên 9/10 ảnh, gần như tái tạo GT, nên set00 có trong dữ liệu train. Chưa chứng minh được tác giả không tự bổ sung set05; T0 thấp (0,49) chỉ ủng hộ, chưa chứng minh.

**Dữ liệu tải thêm** (Pha 2.2, nằm trong hạn mức 15 MB đã duyệt):
- 10 cặp set00 ngày, 3,79 MB, chọn theo quy tắc seed 0, cách nhau ≥ 200 frame; quy tắc ghi CHANGELOG trước khi chọn.
- Tổng dung lượng tải của CP4a + CP4b: 7,46 MB.
- SHA256 từng file trong `audit\cp4a\downloads.csv`.

## 3. Bảng Pha 3 (seed 42; mốc p₀ = 0,239)

CI bootstrap 2000, seed 0, theo 82 cụm 10 s (KAIST-N) hoặc theo ảnh (train).

| job | dữ liệu | style / tiền xử lý | n | pearson trung bình [CI] | trung vị [CI] | DISTS | PSNR | false_hot | recall người | Δpearson − p₀ [CI] |
|---|---|---|---|---|---|---|---|---|---|---|
| V1-T0d | set00 ngày (trong phân phối) | 14 / crop | 10 | 0,947 [0,873; 0,988] | **0,984** [0,969; 0,990] | 0,097 | 34,6 | 0,00 | — | — |
| V1-T0 | set05 đêm (chỉ báo) | 14 / crop | 11 | 0,459 [0,348; 0,572] | 0,489 [0,342; 0,579] | 0,345 | 13,7 | 0,78 | — | — |
| V1-T1 | set05 đêm (chỉ báo) | 14 / P1 | 11 | 0,456 [0,341; 0,569] | 0,498 [0,311; 0,595] | 0,340 | 13,4 | 0,44 | — | — |
| mốc p₀ | KAIST-N 240 | 14 / crop (v2) | 240 | 0,239 | 0,252 | — | — | 0,63 | 0,197 | 0 |
| V1-P1 | KAIST-N 240 | 14 / P1 | 240 | 0,241 [0,198; 0,281] | 0,255 | 0,307 | 14,5 | 0,54 | 0,188 | **+0,003 [−0,003; +0,008]** |
| V1-S10 | KAIST-N 240 | 10 / crop | 240 | 0,189 [0,169; 0,209] | 0,200 | 0,333 | 19,9 | 7,68 | 0,218 | **−0,050 [−0,095; −0,007]** |
| V1-S7 | KAIST-N 240 | 7 / crop | 240 | 0,157 [0,104; 0,211] | 0,154 | 0,337 | 11,8 | 3,80 | 0,257 | **−0,082 [−0,165; +0,010]** |

Ghi chú về bảng:
- false_hot tính trên những ảnh có ít nhất một blob GT nóng.
- Δrecall người so với TG14: P1 −0,010 [−0,081; +0,051]; S10 +0,020 [−0,069; +0,097]; S7 +0,059 [−0,017; +0,134]. Cả ba CI đều chứa 0.

**Áp quy tắc:**
- **#38b:** trung vị T0d 0,984 ≥ 0,60, nên "pipeline đúng trong phân phối".
- **Nhánh B** (P1, cần Δ ≥ +0,15 và CI dưới ≥ +0,10): không đạt.
- **Nhánh C** (S10 hoặc S7, cùng điều kiện): không đạt.
- **→ Nhánh A**, ghi vào RUN_STATUS lúc 21:28:39, trước mọi quyết định về nhánh.

**Hình kiểm** (`figs\v1_contact.png`, 8 KAIST-N + 8 set05 + 8 set00, hai thang hiển thị):
- Trên ảnh ngày set00, TG14 gần như trùng GT.
- Trên ảnh đêm (KAIST-N, set05), TG14 và P1 bị cháy trắng theo thang của GT. Khi mỗi ô tự co giãn, ảnh mang dáng ảnh nhiệt ban ngày.
- TG10 tối và đảo tương phản ở nhiều ảnh. TG7 cháy sáng ở một số ảnh.

## 4. Nhánh và H1–H5 bản v3

Không chạy. Quy tắc không chỉ ra nhánh B hay C nào, và người dùng cũng yêu cầu không chạy Pha 4. Không có H1–H5 bản v3; bản v2 giữ nguyên. Đọc theo #38: g trên KAIST không đổi (+0,49), nên không có phép thử thứ hai cho nhánh "ngang sức" của H4.

## 5. Lệch so với prompt

1. **Đổi phạm vi theo yêu cầu người dùng** (khoảng 21:28): chỉ làm V1, không chạy Pha 4 và Pha 5 (TG M3FD-N seed 45–51). Đã ghi CHANGELOG. Pha 4 dù sao cũng không được quy tắc chỉ ra.
2. `P4\P8\env_cp4a.txt` bị script Pha 0 ghi đè lúc 21:01 (đáng lẽ phải ghi ra file mới). Bản của CP4a vẫn còn nguyên trong `checkpoints\CP4a_20261214-2039.zip`. Đã ghi CHANGELOG.
3. Dòng "CP4b Pha 0 PASS" trong RUN_STATUS ghi "lúc 21:04" trong phần nội dung, trong khi giờ thật ở đầu dòng là 21:02.
4. D30b chép đúng văn bản của prompt, có thêm một dòng "ghi chú thực hiện" (cách resize P1, kết quả tái lập), cũng ghi trước khi sinh ảnh.
5. P1: đầu ra được phóng về 640×512 bằng bicubic. Khung đầy đủ của KAIST-N chép từ các file đã tải ở CP3 sang `G:\RGB2Thermal_dl\KAIST\kaistN_full_cp4b`; phần crop của chúng giống từng pixel với `rgb_tg`.
6. `v1_contact.png` thêm 8 hàng set00. Các cột TG10/TG7/B ở hàng train ghi "không áp dụng"; cột P1 ở hàng set00 cũng "không áp dụng".
7. Chrome đang mở trong lúc chạy GPU (quy tắc trình duyệt: chỉ cảnh báo).

## 6. File

- **Code** (`P4\P8\tools\`):
  - `cp4b_register.py`, `v1_dl_day_cp4b.py`, `g_cp4b_queue.ps1`, `v1_eval_cp4b.py`, `v1_contact_cp4b.py`, `cp4b_pack.py`;
  - `tg_shimw_cp4a.py` không dùng, vẫn giữ lại.
- **Kết quả:**
  - `v1_eval\{train_day,train_night,kaistN}\<job>\per_image.csv` và `per_object.csv`;
  - `v1_eval\v1_summary.csv`, `v1_verdict.json`;
  - ảnh TG trong `v1\*_s42` (không đưa vào zip).
- **Sổ:**
  - D30b và #38b, bản chép ở `registry_appended_cp4b.md`;
  - CHANGELOG, RUN_STATUS;
  - log GPU `g_cp4b_log.txt` và `gpu_progress_cp4b.csv`.
