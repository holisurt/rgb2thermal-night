## 4. MSRS clean98, toàn bộ luật (TEST_LOG #30; 10 seed 42–51, TG_k ghép với B_k)

Nguồn: `P4\P7\stats\msrs\` (per_seed, deltas, criteria, holm, strata, e0_*), bảng đầy đủ ở `report_tables.md`.

**Bảng chính.** Mean ± sd theo seed (ddof = 1, n = 10). DISTS/LPIPS: TG, B, R2 và E2c-R2 đủ 10 seed; các luật khác chỉ seed 42–44.

| cấu hình | recall người | recall xe | pearson | DISTS | false_hot/ảnh | PSNR |
|---|---|---|---|---|---|---|
| TG | 0,486 ± 0,015 | 0,629 ± 0,040 | 0,549 ± 0,003 | 0,201 ± 0,001 | 3,21 ± 0,17 | 25,87 ± 0,04 |
| B (TherA-B v1) | 0,610 ± 0,016 | 0,679 ± 0,032 | 0,466 ± 0,003 | 0,224 ± 0,001 | 5,36 ± 0,19 | 23,82 ± 0,06 |
| **R2** (= E1 α 0,5) | **0,652 ± 0,026** | **0,771 ± 0,030** | **0,599 ± 0,002** | 0,204 ± 0,001 | 3,51 ± 0,12 | **26,66 ± 0,04** |
| E1 α 0,4 (mô tả) | 0,645 ± 0,019 | 0,765 ± 0,042 | 0,604 ± 0,002 | 0,204 ± 0,000 | 3,14 ± 0,13 | 26,71 ± 0,04 |
| E2c-R2 (headline) | 0,639 ± 0,021 | 0,768 ± 0,026 | 0,588 ± 0,002 | 0,203 ± 0,001 | 4,19 ± 0,16 | 26,50 ± 0,04 |
| E2c-TG | 0,534 ± 0,026 | 0,629 ± 0,042 | 0,560 ± 0,004 | 0,198 ± 0,001 | 4,12 ± 0,13 | 25,95 ± 0,04 |
| E3 p1 | 0,653 ± 0,019 | 0,682 ± 0,068 | 0,577 ± 0,002 | 0,202 ± 0,001 | 4,08 ± 0,14 | 26,11 ± 0,04 |
| E4-R2 | 0,640 ± 0,018 | 0,765 ± 0,024 | 0,589 ± 0,002 | 0,203 ± 0,000 | 4,06 ± 0,20 | 26,51 ± 0,04 |

**So với TG** (CI 95 % bootstrap 2000, metric theo ảnh/vật đã trung bình qua 10 seed):
- R2: Δrecall người **+0,167 [+0,118; +0,217]**; Δpearson +0,049 [+0,036; +0,063]; ΔDISTS +0,003; Δfalse_hot +0,30 [−0,02; +0,64]. **Đạt cả 4 tiêu chí D20.**
- Cũng đạt 1–4: E1 α 0,1–0,7, E2a-TG, E2a-R2, E2c-R2, E3 p1/max, E4-R2.
- Trượt: B và B′ (pearson, DISTS, false_hot); E2b (false_hot +2,2–2,4); E2c-TG và E4-TG (Δrecall < 0,05).

**Tiêu chí 5 (hơn R2, D25):** **không luật E2–E7 đăng ký nào đạt.**
- So với R2, mọi luật E2/E3/E4 tăng false_hot rõ rệt: +0,27 … +2,08, p Holm ≤ 0,043 với mọi luật.
- Không luật nào tăng recall người: E3 p1 +0,001 (p Holm 1,0); E2c-R2 −0,014 [−0,027; −0,003] (p Holm 0,05); E4-R2 −0,012 (p Holm 0,18).
- Chỉ điểm E1 α 0,4 trên đường mô tả đạt tiêu chí 5: false_hot −0,37 [−0,51; −0,23], pearson +0,005, recall −0,007 [−0,018; +0,003]. α 0,1–0,3 có (i) qua false_hot nhưng trượt (ii) vì cận dưới Δrecall < −0,03. Đường α chỉ để mô tả: **không được chọn α trên MSRS**; α*_LODO xem §5.

**E7: ensemble cùng số mẫu.**
- R2-1 (1 seed TG + 1 seed B) so với TG-ens-2: Δrecall người +0,110 [+0,037; +0,182]; Δpearson +0,020 [+0,006; +0,035]; ΔDISTS −0,007; Δfalse_hot +0,80 [+0,31; +1,29].
- R2-1 so với B′-ens-2: Δrecall +0,022 [−0,038; +0,083] (không rõ); pearson +0,112; false_hot −1,48.
- Nghĩa là lợi ích recall của R2 không chỉ do lấy trung bình 2 mẫu: TG trung bình 2 seed chỉ đạt 0,541.
- k tăng 1 → 10: R2-k recall 0,652 → 0,707 và pearson 0,599 → 0,638, nhưng DISTS 0,204 → 0,245 (ảnh mờ).

**E5** (K = 4, trọng số nghịch phương sai) so với đối chứng R2-K4: Δrecall người **−0,055 [−0,104; −0,006]**; Δpearson −0,011; Δfalse_hot −0,24 [−0,58; +0,12]. E5 không hơn trung bình thường.

**E0** (10 seed):
- Tương quan lỗi |TG − GT| và |B′ − GT| theo pixel: vùng vật nóng 0,61 ± 0,02; vùng đèn 0,36 ± 0,01; nền 0,45 ± 0,01.
- B′ gần GT hơn TG trên 49,9 % pixel vật nóng.
- Recall người: TG 0,486, B 0,611, trần hợp 0,743 ± 0,018. Chỉ TG bắt được 0,132; chỉ B bắt được 0,257.
- R2 đạt (0,652 − 0,486)/(0,743 − 0,486) ≈ 65 % khoảng tới trần.
- Xe: trần 0,882; R2 0,771.

**E6 SDEdit** (seed 42, output thô; so với TG/R2/B cùng seed 42):

| base, t* | Δrecall người vs TG | Δpearson vs TG | ΔDISTS vs TG | Δfalse_hot vs TG | Δrecall người vs R2 | Δpearson vs B | Δfalse_hot vs B |
|---|---|---|---|---|---|---|---|
| TG, 200 | +0,088 [+0,029; +0,146] | +0,022 | +0,025 | −0,25 | −0,072 [−0,139; −0,010] | +0,102 | −2,31 |
| TG, 400 | +0,138 [+0,056; +0,220] | +0,008 | +0,028 | −0,05 | −0,022 | +0,088 | −2,11 |
| TG, 600 | +0,138 [+0,052; +0,225] | −0,027 | +0,025 | +0,68 | −0,022 | +0,053 | −1,38 |
| R2-B, 400 | +0,149 [+0,067; +0,229] | −0,047 | +0,029 | +1,80 | −0,011 | +0,033 | −0,27 |

- E6 từ TG giữ recall gần B nhưng giảm false_hot so với B khoảng một nửa.
- Mọi cấu hình trượt tiêu chí 3: DISTS +0,025…+0,029 so với TG.
- Không cấu hình nào hơn R2: pearson thấp hơn 0,03–0,10.

**Phân tầng** (gộp vật × 10 seed):
- **Vật TG bỏ sót** (n = 1.074): R2 bắt lại 0,416, B 0,526.
- **Vật TG bắt được** (n = 1.106): R2 giữ 0,915, E2c-R2 0,886, E2c-TG 0,962.
- **Người nhỏ** (tertile dưới): R2 0,602, cao hơn cả TG (0,474) lẫn B (0,446).
- **Người vừa:** R2 0,487, TG 0,315, B 0,518.
- **Gần đèn** (< 10 px): R2 0,707, TG 0,533.
- **Theo độ sáng ảnh:** R2 cao nhất ở cả 3 tertile.
- **Thắng/thua theo ảnh** (pearson so với TG): R2 71/27, E2c-R2 66/32, B 33/65.
