# CP5 — đủ seed (bản nháp v3) và V2 LLVIP-N

**Kết quả mới, nhãn v3.** v2 không đổi. Mọi quy tắc, tham số, EVAL-v1 và τ* = 0,2224 giữ nguyên. Đăng ký D32, D33, TEST_LOG #40 và #41 trước khi tải dữ liệu và trước mọi lần sinh ảnh. Bootstrap 2000 lần, seed 0, theo đơn vị của domain (ảnh, hoặc cụm với M3FD-N, KAIST-N, LLVIP-N).

## 1. Tóm tắt (10 dòng)

1. Mọi domain giờ có đủ 10 seed TG và 10 seed TherA-B: MSRS, FMB (TG10, TG7), M3FD-N, KAIST-N. Tổng 196/196 job đánh giá, không lỗi, không phải chạy lại.
2. **T6 (KAIST-N) không đổi so với v2.** H1–H5 ĐẠT, H6 KHÔNG ĐẠT (κ* = ∞). Các con số dịch nhỏ và đều nằm trong CI 95 % của v2; dịch lớn nhất là H3 gộp, +0,473 [+0,355; +0,570] so với v2 +0,527 [+0,371; +0,636].
3. **V3 đủ seed:** H7 ĐẠT (KAIST-N ρ = +0,536 [+0,389; +0,662]), H8 KHÔNG ĐẠT. Cả hai giống CP4a.
4. **#40:** có 5 kết luận "đổi" và 3 con số "dịch đáng kể" (mục 3). Dự báo đăng ký trước là "không kết luận nào đổi"; **dự báo này không đúng**.
5. Mọi kết luận "đổi" đều là nhãn sát ngưỡng. Ước lượng điểm v3 nằm trong CI của v2; chỉ cận CI vượt ngưỡng nhờ có thêm seed.
6. Ý nghĩa thực chất: trên FMB, B và E1 α = 0,6/0,9 giờ đạt tiêu chí 5 so với R2. Như vậy ở FMB, nghiêng về B tốt hơn R2 (khớp H4: |g| lớn, B tốt hơn).
7. **E7 với 5 cặp seed rời (D32):** R2-1 hơn TG-ens-2 về recall người ở MSRS, FMB và KAIST-N. Ở M3FD-N thì kém (TG rò rỉ). Không domain nào cho R2-1 hơn B′-ens-2 về recall với CI loại 0, trừ M3FD-N.
8. **V2 LLVIP-N** (D33, `V2_REPORT.md`): H9–H12 ĐẠT, H8 (kiểm trên V2) KHÔNG ĐẠT. TG style 5 yếu (pearson 0,13), B tốt hơn (0,37), R2 có recall cao nhất (0,74).
9. **Style LLVIP = 5:** xác nhận qua `dataset_index` trong `configs/datasets/LLVIP.yml` của ThermalGen; xem `TG_STYLE_MAP.md`. Ảnh LLVIP-N lấy từ tách test, mà ThermalGen dùng tách này làm val/test, nên ảnh nằm trong phân phối của TG nhưng TG không train trên chúng.
10. SAC đọc được là Off trước mọi job TG; không job TG nào bị chặn. Job TG cuối cùng xong lúc 15/12 06:38.

## 2. Bảng seed cuối

| domain | TG | TherA-B | fusion đã đánh giá | E7 cặp rời | ghi chú |
|---|---|---|---|---|---|
| MSRS | 10 (42–51) | 10 | 10 | 5 cặp | |
| FMB-ALL · TG10 | 10 | 10 | 10 | 5 cặp | B s49–51 mới (G1) |
| FMB-ALL · TG7 | 10 | 10 (dùng chung B) | 10 | 5 cặp | |
| M3FD-N | 10 | 10 | 10 | 5 cặp | TG s45–51 (G2) và B s44–51 (G3) mới |
| KAIST-N | 10 | 10 | 10 | 5 cặp | B s46–51 mới (G4), 240/240 ảnh mỗi seed |
| LLVIP-N (V2) | 10 (style 5) + 2 (style 10) | 2 (42–43) | 2 | cặp 42–43 | theo phạm vi V2 trong prompt |

Mọi seed có đủ ảnh và rc 0. Riêng G1 s49 báo rc 4: thư mục còn sót file `_DEADLINE_STOP` từ CP3, sinh lúc 14/12 13:44. Lần chạy này sinh đủ 37 ảnh còn thiếu, nên s49 có 175/175 (xem `seed_inventory.csv`).

## 3. Thay đổi so với v2 (#40)

| loại | domain | mục | v2 | v3 | vì sao |
|---|---|---|---|---|---|
| đổi | FMB · TG10 | B: tiêu chí 5 so với R2 | False | **True** | (ii) cần CI dưới của Δrecall ≥ −0,03: v2 −0,032, v3 −0,026 |
| đổi | FMB · TG10 | E1 α = 0,6: tiêu chí 5 | False | **True** | (i) cần Δfalse_hot ≤ −0,3: v2 −0,294, v3 −0,312 [−0,445; −0,180] |
| đổi | FMB · TG10 | E1 α = 0,9: tiêu chí 5 | False | **True** | (ii) CI dưới của Δrecall: v2 −0,031, v3 −0,026 |
| đổi | M3FD-N | E2a-TG: tiêu chí 5 | False | **True** | (i) cần CI dưới của Δrecall > 0: v2 0,000, v3 +0,013 |
| đổi | FMB · TG7 | dấu E7: R2-1 − B′-ens-2, recall người | +0,009 | −0,005 | v2 dùng seed 42, v3 dùng 5 cặp rời; cả hai sát 0 |
| dịch đáng kể | M3FD-N | E8_k3 − R2: recall người, recall xe, pearson | ≈ 0 | ≈ 0 | dịch cỡ 10⁻³; CI v2 rất hẹp nên điểm v3 rơi ra ngoài |

T3 và bảng criteria cùng báo 4 nhãn đầu, nên `changes_vs_v2.csv` có 12 dòng cho 8 mục riêng. Các kết luận sau **không đổi**:
- H1–H6, H7, H8;
- tiêu chí 1–4 ở mọi domain;
- tiêu chí 5 ở KAIST-N, tức H2;
- mọi con số ở T2.

## 4. E7 với cặp seed rời (D32): R2-1 − X-ens-2, trung bình 5 cặp

| domain | so với | recall người | pearson | DISTS | false_hot/ảnh |
|---|---|---|---|---|---|
| MSRS | TG-ens-2 | **+0,144** [+0,096; +0,195] | +0,021 [+0,007; +0,035] | −0,007 | +0,80 [+0,44; +1,18] |
| MSRS | B′-ens-2 | +0,028 [−0,017; +0,071] | +0,111 [+0,095; +0,128] | −0,015 | −1,35 [−1,79; −0,93] |
| FMB · TG10 | TG-ens-2 | **+0,155** [+0,080; +0,231] | +0,229 [+0,202; +0,255] | −0,017 | −1,25 [−1,55; −0,94] |
| FMB · TG10 | B′-ens-2 | −0,028 [−0,063; +0,006] | −0,098 [−0,115; −0,080] | −0,001 | +0,46 [+0,06; +0,88] |
| FMB · TG7 | TG-ens-2 | **+0,100** [+0,036; +0,159] | +0,040 [+0,023; +0,059] | −0,014 | −0,91 [−1,16; −0,67] |
| FMB · TG7 | B′-ens-2 | −0,005 [−0,041; +0,031] | +0,028 [+0,013; +0,041] | −0,024 | −0,88 [−1,26; −0,54] |
| M3FD-N | TG-ens-2 | −0,098 [−0,132; −0,059] | −0,030 [−0,037; −0,023] | +0,021 | +0,12 [−0,03; +0,30] |
| M3FD-N | B′-ens-2 | **+0,274** [+0,183; +0,367] | +0,095 [+0,078; +0,114] | −0,033 | −2,72 [−3,50; −1,95] |
| KAIST-N | TG-ens-2 | **+0,140** [+0,086; +0,191] | +0,358 [+0,329; +0,387] | −0,042 | +0,84 [+0,67; +1,02] |
| KAIST-N | B′-ens-2 | −0,038 [−0,080; +0,008] | −0,136 [−0,157; −0,115] | 0,000 | −1,57 [−1,79; −1,34] |

Kết luận thực chất giữ nguyên như v2 (T4). Với cùng chi phí hai lần sinh ảnh, fusion R2 thắng việc ensemble nguồn yếu hơn về recall người. Nó không thắng ensemble nguồn mạnh hơn về pearson. So với B′-ens-2, R2-1 giảm false_hot ở 4/5 domain; ngoại lệ là FMB · TG10, nơi false_hot tăng +0,46 [+0,06; +0,88].

## 5. V3 với đủ seed (τ* = 0,2224 cố định, nhãn "v3 — đủ seed")

| domain | Spearman(a1, Δ_img) [CI] |
|---|---|
| MSRS (dev) | +0,153 [−0,033; +0,322] |
| FMB · TG10 (dev) | +0,735 [+0,634; +0,810] |
| FMB · TG7 | +0,016 [−0,152; +0,178] |
| M3FD-N | +0,758 [+0,563; +0,876] |
| KAIST-N | **+0,536** [+0,389; +0,662] |

- **H7 ĐẠT.** KAIST-N có CI dưới > 0, và MSRS cùng FMB đều có ρ > 0.
- **H8 KHÔNG ĐẠT** trên KAIST-N; G chọn R2 ở 69 % số ảnh. Phần pearson đạt: G − R2 = +0,062 [+0,042; +0,084]. Phần false_hot đạt: G − B = −1,28 [−1,52; −1,03]. Phần recall không đạt: G − B = −0,020 [−0,048; +0,009], với B là nguồn có recall cao hơn; CI dưới thấp hơn −0,03.

## 6. Danh sách hình (`P4\P9\figs\`, PNG 300 dpi kèm PDF, nhãn tiếng Anh, đã xem từng hình)

- F_seeds: từng seed của TG, B, R2 theo domain.
- F_forest: Δ so với TG, gồm cả LLVIP-N.
- F_when: Δ(R2 − nguồn tốt hơn) theo g.
- F_alpha: đường cong E1(α). Chú thích đã dàn lại 3 cột, chỉ sửa bố cục.
- F_mechanism: tỉ lệ đốm sống sót.
- F_ens: ensemble k seed ở mọi domain.
- F_v3: a1 theo Δ_img.
- F_qual, F_qual_llvip: ảnh mẫu.
- llvip_contact: contact sheet của LLVIP-N.

## 7. Lệch so với prompt

1. GPU Pha 2 bắt đầu ngay khi các job GPU của Pha V xong, chạy song song với phân tích và đóng gói V2.
2. LLVIP lấy từ mirror HF `jsonhash/LLVIP` ghim `ac1fd33a`, vì link chính thức chỉ có Drive/Baidu. Chỉ tải tách test, từng file bằng HTTP Range.
3. TG LLVIP chạy trên crop đã đăng ký, không ép vuông cả khung như ThermalGen.
4. G2 dùng `tg_run_cp2.py`, tức `tg_run_cp1` cộng thêm nhãn job; giao thức không đổi.
5. Mã thoát rc 4 của G1 s49 do file sót lại (mục 2). Tôi giữ file đó, không xóa.
6. Checkpoint giữa chừng `CP5_status_20261215-1401.zip` làm đúng 14:00. Bộ chờ nền đã bị Claude Code tắt khi máy thiếu RAM, nên tôi chạy trực tiếp.
7. Người dùng tạm dừng từ 16/12 00:34 đến 02:20: 3 job ensemble KAIST-N được treo bằng NtSuspendProcess. Lúc chạy lại không có job lỗi hay hết giờ, nên kết quả không bị ảnh hưởng.
8. `FROZEN\v3_draft` có thêm V2_REPORT.md và TG_STYLE_MAP.md. MANIFEST.sha256 có sha `0c7487ea…e6d4` và liệt kê 207 file.
9. Theo #41, H10 dùng R2-1 là trung bình của hai cách gán seed. E7 theo D32 dùng R2 của seed i. Báo cả hai.

## 8. Trạng thái SAC và TG

| mục | giá trị |
|---|---|
| SAC | đọc chỉ đọc (`Get-MpComputerStatus`) trước mỗi job TG (L-TG, L-TG10, G2); luôn là Off; không sửa gì |
| TGBASE | sha256 khớp `ac1e17eb…67f7db` mọi lần |
| job TG bị chặn | không có |
| job TG cuối | G2 xong 15/12 06:38 |
| tiến trình nền | không còn tiến trình nền nào của CP5 (hàng đợi GPU kết thúc 23:51, bộ điều phối CPU 02:37) |

**Người dùng có thể bật lại SAC.**
