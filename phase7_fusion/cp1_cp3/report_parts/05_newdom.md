## 5. Domain mới (TEST_LOG #31; TherA-B seed 42–43, TG seed 42–44)

Domain xác nhận, không chọn gì trên đó (D25).
- Bootstrap theo cụm cảnh với M3FD-N (34 cụm), theo ảnh với FMB.
- Metric blob chỉ tính trên ảnh có blob GT hợp lệ (M3FD-N 50/81, FMB 128/175).
- Mean ± sd theo seed: TG có 3 seed; B và các luật có 2 seed (s43 là job G5 thêm, có ghi trong CHANGELOG).
- Δ và CI tính trên metric theo ảnh/vật đã trung bình qua các seed chung (42, 43).
- Bảng đầy đủ (mọi luật, LPIPS, Holm): `P4\P7\stats\report_tables.md`.

### 5.1 M3FD-N (81 ảnh, 34 cụm): rò rỉ TG rõ

| cấu hình | recall người | recall xe | pearson | DISTS | false_hot | PSNR |
|---|---|---|---|---|---|---|
| TG (3 seed) | 0,866 ± 0,013 | 0,827 ± 0,023 | **0,967 ± 0,000** | 0,121 ± 0,001 | 0,37 ± 0,02 | 27,26 |
| B (2 seed) | 0,531 ± 0,022 | 0,313 ± 0,009 | 0,841 ± 0,001 | 0,187 ± 0,000 | 3,39 ± 0,27 | 19,38 |
| R2 | 0,811 ± 0,014 | 0,633 ± 0,028 | 0,943 ± 0,000 | 0,152 ± 0,001 | 0,31 ± 0,04 | 24,85 |
| E2c-R2 | 0,801 ± 0,014 | 0,627 ± 0,038 | 0,936 ± 0,000 | 0,153 ± 0,001 | 1,00 ± 0,11 | 24,47 |
| E4-TG | 0,860 ± 0,011 | 0,807 ± 0,009 | 0,964 ± 0,000 | 0,123 ± 0,000 | 0,71 ± 0,01 | 26,79 |

- TG gần như chép lại GT (pearson 0,967; xem `montage_m3fdN.png`). Điều này khớp với D23: M3FD có trong train của TG. CP0 cũng tìm thấy M3FD trong danh sách train ở code TherA (`frozen_vlm_ip2p_dataset.py`), nên rò rỉ có thể có ở cả hai mô hình.
- R2 so với TG: Δrecall người **−0,061 [−0,089; −0,029]**, Δpearson −0,025, ΔDISTS +0,032.
- **Không luật nào đạt tiêu chí 1**, nên không luật nào đạt 1–4.
- So với R2, các luật nền TG (E1 α 0,1–0,4; E2c-TG; E4-TG) "hơn R2" theo tiêu chí 5, chỉ vì R2 bị B kéo xuống. Không luật nào hơn TG.
- E2c-R2 so với R2: Δrecall −0,010 [−0,024; 0,000], Δfalse_hot +0,69 [+0,46; +0,94].
- **E7:** TG-ens-2 hơn R2-1: R2-1 − TG-ens-2 cho Δrecall −0,112 [−0,159; −0,060].
- **M3FD-N không dùng được làm bằng chứng xác nhận cho fusion**, vì TG ở đây không phải mốc zero-shot.

### 5.2 FMB (175 ảnh; ZS 146): TG yếu, TherA-B mạnh nhất

| cấu hình | recall người | recall xe | pearson | DISTS | false_hot | PSNR |
|---|---|---|---|---|---|---|
| TG (3 seed) | 0,303 ± 0,030 | 0,170 ± 0,039 | 0,350 ± 0,001 | 0,359 ± 0,000 | 5,10 ± 0,03 | 11,31 |
| **B** (2 seed) | 0,484 ± 0,019 | **0,358 ± 0,024** | **0,690 ± 0,003** | **0,254 ± 0,001** | **2,75 ± 0,14** | **17,70** |
| R2 | **0,498 ± 0,039** | 0,312 ± 0,008 | 0,594 ± 0,002 | 0,343 ± 0,000 | 3,29 ± 0,06 | 11,55 |
| E2c-R2 | 0,491 ± 0,042 | 0,318 ± 0,016 | 0,596 ± 0,002 | 0,342 ± 0,000 | 3,81 ± 0,07 | 11,55 |
| E3 p1 | 0,509 ± 0,016 | 0,250 ± 0,016 | 0,504 ± 0,001 | 0,354 ± 0,000 | 4,52 ± 0,09 | 11,61 |
| E4-R2 | 0,502 ± 0,039 | 0,324 ± 0,024 | 0,597 ± 0,002 | 0,342 ± 0,000 | 3,64 ± 0,04 | 11,55 |

- TG với style MSRS (10, theo D23) cho ảnh tối và thiếu cấu trúc trên FMB. PSNR 11,3 là do lệch tông (FMB GT sáng); pearson 0,35.
- B′ = tone_match(B, TG) làm tối B: PSNR 17,7 → 11,7, DISTS 0,254 → 0,342. Vì vậy mọi luật dùng B′ đều mang lệch tông của TG.
- **R2 so với TG đạt cả 1–4:** Δrecall người **+0,194 [+0,121; +0,268]**, Δpearson +0,244, ΔDISTS −0,016, Δfalse_hot −1,80.
  - Cũng đạt 1–4: B, B′, E1 α 0,1–0,9, E2a/b/c-R2, E2b-TG, E3, E4-R2.
- **B so với R2:** pearson +0,096 [+0,079; +0,112], DISTS −0,089, false_hot −0,54 [−0,99; −0,10]; recall −0,014 [−0,057; +0,029].
  - B **không đạt tiêu chí 5** vì cận dưới Δrecall −0,057 < −0,03. Với 1 seed thì B đạt; kết luận này đổi khi thêm seed 43.
  - Về pearson, DISTS và false_hot, B một mình tốt hơn R2 rõ rệt.
- Chỉ E1 α 0,7–0,8 (điểm mô tả) "hơn R2". E2c-R2 so với R2: Δrecall −0,007, Δfalse_hot +0,53 [+0,38; +0,68].
- **E7:**
  - R2-1 so với TG-ens-2: Δrecall +0,146 [+0,060; +0,233].
  - R2-1 so với B′-ens-2: Δrecall −0,041 [−0,084; 0,000], Δpearson −0,100. Nghĩa là trung bình 2 mẫu B tốt hơn trộn TG + B.
- **FMB-ZS (146 ảnh, zero-shot cho TG):** cùng chiều.
  - R2 so với TG: Δrecall người +0,205 [+0,127; +0,288], Δpearson +0,255.
  - B so với R2: Δrecall −0,011 [−0,055; +0,034], Δpearson +0,107, Δfalse_hot −0,55 [−1,04; −0,05].
  - E1 α 0,6–0,7 "hơn R2".
- MDE (FMB, Δrecall người, 80 %) ≈ 0,10–0,12: các Δ so với TG lớn hơn MDE; các Δ so với R2 nhỏ hơn MDE.

### 5.3 α*_LODO (E1, D24)

| domain giữ lại | chọn trên | α* | trên domain giữ lại: Δrecall người vs TG | Δpearson | ΔDISTS | Δfalse_hot | đạt 1–4 |
|---|---|---|---|---|---|---|---|
| MSRS | M3FD-N + FMB | 0,1 | +0,058 [+0,037; +0,083] | +0,021 | +0,000 | −0,20 | có (sát ngưỡng 0,05) |
| M3FD-N | MSRS + FMB | 0,7 | −0,163 [−0,213; −0,114] | −0,057 | +0,044 | +0,83 | không |
| FMB | MSRS + M3FD-N | 0,1 | +0,055 [+0,026; +0,084] | +0,047 | −0,004 | −0,25 | có (sát ngưỡng) |

- α tối ưu phụ thuộc nguồn nào mạnh hơn ở từng domain: M3FD-N cần α ≈ 0, FMB cần α ≈ 0,7–0,8, MSRS cần α ≈ 0,4–0,5.
- Ràng buộc DISTS ≤ 0,01 trên M3FD-N ép α* = 0,1 cho hai domain kia.
- Không có α cố định nào tổng quát hóa tốt qua cả ba domain.
