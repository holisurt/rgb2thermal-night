# tests_rules.md: unit test fusion_rules.py (2026-12-13T02:44:21)

| test | kết quả | chi tiết |
|---|---|---|
| E1 α=0 → TG (bit) | ĐẠT | 98/98 |
| E1 α=1 → B′ (bit) | ĐẠT | 98/98 |
| E1 α=0,5 → R2-B của D20 (bit, fusion_region/img/R2-B) | ĐẠT | 98/98 |
| E2 mặt nạ rỗng → đúng nền (TG và R2; biến thể b, c) | ĐẠT | max|F−nền| = 0.0 |
| E4 m = 0 → nền (≤ 1 mức xám sau to_u8) | ĐẠT | max diff = 0.0 |
| Bộ lọc đèn: RGB không có pixel ≥ 245 → E2b = mọi blob giữ nguyên | ĐẠT | 10 ảnh, so bit |
| Bộ lọc đèn: RGB không có pixel ≥ 245 → E2c = E2a | ĐẠT | 10 ảnh, so bit |
| E5 phương sai bằng nhau → R2-K | ĐẠT | max|E5−R2-K| = 3.79e-06, mean w = 0.500000 |
| E3 S_B = S_TG → w = 0,5 (trên pixel S > 0; S = 0 cho w = 0 do +1e-6) | ĐẠT | max|w−0,5| = 2.45e-04 trên 29698 px |

Tổng: ĐẠT tất cả (9/9).
