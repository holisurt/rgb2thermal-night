## 6. Vật sát ngưỡng (C4, khám phá; TEST_LOG #37)

**Tập xét.** MSRS clean98, 10 seed. Lấy các vật (người, xe, xe hai bánh) có GT nóng mà TG bỏ sót nhưng B bắt được: **565 cặp vật × seed** trên 98 ảnh. Trong số này, R2 làm rơi xuống dưới ngưỡng (z_R2 ≤ 0,25) **129** cặp (23%) và giữ **436** cặp (77%), khớp con số 77% của CP2.

| đặc trưng | bị rơi: trung vị | được giữ: trung vị | Δ trung vị (rơi − giữ) [CI 95%] | AUC (rơi > giữ) |
|---|---|---|---|---|
| diện tích (px ở 256²) | 151 | 208 | −57 [−115; +63] | 0,49 |
| khoảng cách tới vùng đèn (px) | 7 | 5 | +2 [−6; +13] | 0,50 |
| độ sáng RGB (Y trung bình) | 25,6 | 31,6 | −6,1 [−9,1; +0,0] | 0,42 |
| z của B′ | 0,336 | 0,510 | **−0,174 [−0,300; −0,090]** | **0,21** |
| z của TG | −0,176 | +0,072 | **−0,248 [−0,293; −0,169]** | **0,24** |
| z của GT | 0,795 | 1,003 | −0,208 [−0,404; +0,036] | 0,38 |

CI: bootstrap 2000 (seed 0) theo ảnh. AUC = P(giá trị của vật bị rơi > giá trị của vật được giữ); 0,5 nghĩa là không phân biệt được.

**Đọc.**
- Kích thước, khoảng cách tới đèn và độ sáng ảnh **không** phân biệt vật bị rơi với vật được giữ (AUC 0,42–0,50, CI của Δ chứa 0).
- Hai yếu tố phân biệt rõ là **biên độ trong hai nguồn**. Vật bị rơi có z_B′ thấp hơn (0,34 so với 0,51, tức sát ngưỡng 0,25). Ở chính vật đó, TG lại "lạnh hơn nền" (z_TG −0,18 so với +0,07). Phép trung bình 0,5·TG + 0,5·B′ kéo z xuống dưới ngưỡng khi B′ chỉ vừa vượt ngưỡng và TG có tương phản âm.
- Hệ quả cho thiết kế luật: muốn cứu nhóm này phải cho B′ thắng ở chỗ TG có tương phản âm. E8 không làm được việc đó: E8 chỉ dán blob đơn nguồn có median z ≥ κ, mà vật sát ngưỡng lại có z thấp, nên E8 không chạm tới chúng. Đổi lại, E8 dán thêm blob giả đơn nguồn có z cao (§4). Đây là gợi ý, chưa được kiểm định.

Hình `figures/cp3/nearthr_msrs.png` (+ PDF). Bảng `stats_cp3/msrs_nearthr/nearthr_table.csv`; điểm `nearthr_points.csv`.
