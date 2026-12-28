### 3.3 Kết luận H1–H6

| H | kết luận | số liệu (Δ [CI 95%], bootstrap theo cụm) |
|---|---|---|
| H1 | **ĐẠT** | tiêu chí 1–4 = True/True/True/True; Δrecall người +0.145 [+0.087; +0.197], Δpearson +0.362 [+0.334; +0.390], ΔDISTS -0.044 [-0.047; -0.041], Δfalse_hot +0.620 [+0.437; +0.807] |
| H2 | **ĐẠT** | luật đạt tiêu chí 5: không có; Δfalse_hot(E2c-R2 − R2) +0.136 [+0.087; +0.186] |
| H3 | **ĐẠT** | both − TG-only +0.602 [+0.450; +0.713]; both − B-only +0.511 [+0.354; +0.622]; gộp +0.527 [+0.371; +0.636] (bootstrap theo cụm, seed 42 43 44 45) |
| H4 | **ĐẠT** | g = pearson(B) − pearson(TG) = +0.490 [+0.444; +0.538]; nguồn tốt hơn = B; pearson(R2) − pearson(B) = -0.128 [-0.149; -0.108]; |g| > 0,10 → dự đoán R2 < nguồn tốt hơn |
| H5 | **ĐẠT** | recall người R2-1 − TG-ens-2 = +0.124 [+0.068; +0.176]; thêm: R2-1 − B′-ens-2 = -0.030 [-0.077; +0.022] |
| H6 | **KHÔNG ĐẠT** | κ* = ∞ (D29: không κ nào thỏa ràng buộc trên MSRS) → E8 ≡ R2 giống từng bit → không thể đạt tiêu chí 5. Khám phá E8_k3: tiêu chí 5 (i) False (ii) True; Δrecall người +0.002 [+0.000; +0.009], Δfalse_hot +0.260 [+0.199; +0.323] |
