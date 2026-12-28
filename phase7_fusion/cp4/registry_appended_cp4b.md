# Phần ghi nối CP4b

## DECISIONS.md

## D30b — bổ sung V1, ghi trước khi sinh ảnh (CP4b, ghi 14/12/2026 21:02)

- **Trong phân phối:** thay V1-T0 bằng **V1-T0d** (KAIST set00 ban ngày, 10 cặp, style 14, crop như KAIST-N). set00 là phần dữ liệu train mà code ThermalGen ghép được từ mirror. Mục đích: kiểm pipeline của mình đúng hay không trên ảnh trong phân phối của style 14.
- **V1-T0 và V1-T1** (set05 đêm, 11 cặp) trở thành phép đo "KAIST đêm ngoài tập test", chỉ báo.
- Các nhánh B và C, biến thể P1, style 10 và 7, mốc p₀ giữ nguyên như D30. (p₀ = 0,239, `P4\P8\v1\p0.json`.)
- Ghi chú thực hiện (CP4b prompt Pha 3): với P1, đầu ra 256×256 được phóng về 640×512, cắt [64:576, 0:512], rồi resize như GT (256×256 bicubic). Tái lập TG đầu phiên CP4b: PASS 100 dB (TGBASE sha256 ac1e17eb…67f7db + tg_shim.py, như CP3).

## TEST_LOG.md

| 38b | 2026-12-14 21:02 (ghi trước khi sinh ảnh V1), CP4b V1 (GPU TG seed 42) | KAIST set00 ngày (10 cặp, T0d); set05 đêm (11 cặp, T0/T1, chỉ báo); KAIST-N 240 (P1, S10, S7) | TEST_LOG #38b (D30b), quy tắc kết luận bổ sung, **thay mục "Trong phân phối" của #38**: median pearson của V1-T0d ≥ 0,60 → "pipeline đúng trong phân phối"; < 0,40 → "nghi pipeline"; 0,40–0,60 → "không rõ". **Nhánh A:** không biến thể nào đạt B hoặc C, và T0d ≥ 0,60 → "TG14 yếu trên KAIST-N là giới hạn của style/tổng quát hóa, không phải lỗi pipeline; kết luận KAIST v2 giữ nguyên". **Không kết luận:** T0d < 0,60 mà không biến thể nào đạt → báo, không chạy nhánh. Các quy tắc nhánh B, C và phần "kết quả đọc sau nhánh" của #38 giữ nguyên. | MỚI: TG s42 T0d, T0, T1, P1, S10, S7 | có (chỉ để đánh giá) | **Không**: ngưỡng và biến thể cố định trước khi sinh ảnh |
