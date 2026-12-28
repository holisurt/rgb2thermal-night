## 2. Dữ liệu (Pha D)

**D-a: nhãn đêm.**
- Nhãn bằng mắt: 384 ảnh mỗi bộ (288 train + 96 holdout, chia đều 10 decile Y_med, seed 0), xem trên 8 sheet × 48 ô, chỉ RGB.
  - FMB: N 196 / D 173 / T 15.
  - M3FD: N 51 / D 308 / T 25.
- Logistic numpy (8 đặc trưng chuẩn hóa, L2 = 1e-2, đêm khi p ≥ 0,8) **trượt holdout ở cả hai bộ**:

| bộ | holdout N | precision N | recall N | ma trận nhầm (thật → dự đoán) | phương án |
|---|---|---|---|---|---|
| FMB | 50 | 0,935 (43/46) | 0,86 (43/50) | N→N 43, N→¬N 7; D→N 0; T→N 3 | dự phòng theo cụm |
| M3FD | 8 | 0,667 (2/3) | 0,25 (2/8) | N→N 2, N→¬N 6; D/T→N 1 | dự phòng theo cụm |

- Dự phòng theo cụm: cụm là đêm nếu có ≥ 1 ảnh nhãn N và không có ảnh D hay T nào.
  - **FMB: 540 ảnh đêm, 83 cụm.** D22 cho 38 ảnh; tính lại trên crop là 40.
  - **M3FD: 331 ảnh đêm, 34 cụm.** D22 cho 255 ảnh; tính lại trên crop là 454.
  - D22 vừa đếm thiếu ở FMB vừa nhận nhầm ảnh chạng vạng/ảnh tối ở M3FD. Điều này khớp với audit F1.

**D-b: cụm cảnh.** Dùng thumbnail nhiệt 64 px, file liền số, NCC ≥ 0,90.
- FMB: 508 cụm / 1.500 ảnh.
- M3FD: 1.340 cụm / 4.200 ảnh.
- File: `data\<bộ>_v2\scene_clusters_<bộ>_v2.csv`.

**D-c: trùng cảnh FMB-đêm ↔ M3FD** (540 ảnh FMB-đêm; ứng viên top 10 theo cosine nhiệt 32×24, M3FD 3 tỉ lệ crop; SIFT, ratio 0,75, RANSAC).

| ngưỡng inlier | DUP | SCENE | NONE | đối chứng FMB00037↔M3FD00329 |
|---|---|---|---|---|
| 40 (đăng ký) | 25 | 1 | 514 | NONE (10 inlier, tỉ lệ 0,526, NCC 0,938) |
| **25 (nới 1 lần, dùng)** | **27** | **3** | **510** | NONE (10 inlier) |

- Ảnh FMB00037 vẫn bị đánh DUP qua M3FD00334: khung cùng cụm cảnh CP0 với 00329, 74 inlier, tỉ lệ 1,00, NCC 1,000. Nghĩa là cảnh trùng vẫn bị phát hiện, chỉ khung 00329 là không khớp được.
- Kiểm bằng mắt (`dc_overlap_sheet_inl25.png`):
  - 24 cặp điểm cao nhất là cùng khung;
  - 2 cặp chỉ bắt được ở ngưỡng 25 là DUP thật;
  - 1 SCENE gần ngưỡng có vẻ dương tính giả. Vẫn giữ, nên chỉ loại thừa khỏi ZS.
- **FMB-ZS = 494 ảnh** (FMB-đêm không có cờ). Cờ được lan ra cả cụm cảnh FMB.

**D-d: tập đánh giá** (tối đa 3 ảnh/cụm, ≤ 240 ảnh, seed 0):

| tập | ảnh | cụm | sha256 eval_set.csv | GT có blob hợp lệ | người / xe / 2 bánh / đèn | người nóng / xe nóng | diện tích người (trung vị, px @256) |
|---|---|---|---|---|---|---|---|
| M3FD-N | 81 | 34 | `540fd6f0…cbe520` | 50/81 | 234 / 364 / 6 / 57 | 196 / 75 | 330 |
| FMB | 175 (ZS 146, 66 cụm; cờ 29) | 83 | `e9015fcc…ddb63` | 128/175 | 244 / 357 / 20 / 74 | 219 / 88 | 67 |
| KAIST-N | không dùng | | | | | | |

- MDE Δrecall người ở 80 % power, theo cụm, var_d lấy từ MSRS (`power_MDE_v3.csv`):
  - M3FD-N: 0,118 (ρ = 0,082), 0,151 (ρ = 0,2).
  - FMB: 0,099 (ρ = 0,082), 0,119 (ρ = 0,2).
  - Chỉ hiệu ứng ≥ 0,10–0,15 mới có thể phát hiện trên domain mới.

**D-e: V03/V19.**
- **V19 xác nhận:** mirror richidubey @32b66ff có `kaist_train` chỉ gồm set00–05, nên set09–11 nằm ngoài train của TG.
- **KAIST không tải:** mirror pin koifisharriet @e0b3fec chỉ có ảnh `kaist_test` (set06–11, 1 Hz), không có annotation, trong khi prompt bắt buộc "chỉ frame có annotation".
- **V03 còn mở:** cây R2T2 @effb2fb chỉ liệt kê được zip (`train/MSRS.zip` 663.017.081 B, `train/KAIST_MDPD.zip`, `LLVIP.zip`, …). Không tải zip nên không biết danh sách file bên trong.
