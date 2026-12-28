# D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/..\..\..\audit\repro_d20\objects_v2/per_object_v2.csv`.

## night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | R1-B − ThermalGen | recall | 295 | 0.627 | 0.505 | +0.122 | [+0.075, +0.175] | 46/10 | better |
| person | R1-B − ThermalGen | FP rate | 8 | 0.250 | 0.250 | +0.000 | [-0.400, +0.286] | 1/1 | CI contains 0 (n = 8: không ổn định) |
| person | R2-B − ThermalGen | recall | 295 | 0.634 | 0.505 | +0.129 | [+0.074, +0.183] | 48/10 | better |
| person | R2-B − ThermalGen | FP rate | 8 | 0.250 | 0.250 | +0.000 | [-0.400, +0.286] | 1/1 | CI contains 0 (n = 8: không ổn định) |
| person | R1-A − ThermalGen | recall | 295 | 0.525 | 0.505 | +0.020 | [-0.017, +0.060] | 18/12 | CI contains 0 |
| person | R1-A − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | R2-A − ThermalGen | recall | 295 | 0.529 | 0.505 | +0.024 | [-0.035, +0.077] | 31/24 | CI contains 0 |
| person | R2-A − ThermalGen | FP rate | 8 | 0.250 | 0.250 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | R1-B − TherA_VLM4b_night_darkinit | recall | 295 | 0.627 | 0.580 | +0.047 | [+0.000, +0.100] | 35/21 | CI contains 0 |
| person | R1-B − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.250 | 0.250 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | R2-B − TherA_VLM4b_night_darkinit | recall | 295 | 0.634 | 0.580 | +0.054 | [+0.007, +0.103] | 32/16 | better |
| person | R2-B − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.250 | 0.250 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | R1-A − TherA_NIGHT_darkinit | recall | 295 | 0.525 | 0.386 | +0.139 | [+0.073, +0.206] | 71/30 | better |
| person | R1-A − TherA_NIGHT_darkinit | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.400] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | R2-A − TherA_NIGHT_darkinit | recall | 295 | 0.529 | 0.386 | +0.142 | [+0.092, +0.191] | 58/16 | better |
| person | R2-A − TherA_NIGHT_darkinit | FP rate | 8 | 0.250 | 0.250 | +0.000 | [-0.400, +0.375] | 1/1 | CI contains 0 (n = 8: không ổn định) |
| person | R1-B − R2-B | recall | 295 | 0.627 | 0.634 | -0.007 | [-0.044, +0.030] | 14/16 | CI contains 0 |
| person | R1-B − R2-B | FP rate | 8 | 0.250 | 0.250 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | R1-A − R2-A | recall | 295 | 0.525 | 0.529 | -0.003 | [-0.052, +0.046] | 22/23 | CI contains 0 |
| person | R1-A − R2-A | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| car | R1-B − ThermalGen | recall | 41 | 0.683 | 0.634 | +0.049 | [-0.103, +0.195] | 6/4 | CI contains 0 |
| car | R1-B − ThermalGen | FP rate | 51 | 0.235 | 0.216 | +0.020 | [-0.085, +0.116] | 4/3 | CI contains 0 |
| car | R2-B − ThermalGen | recall | 41 | 0.805 | 0.634 | +0.171 | [+0.000, +0.324] | 10/3 | CI contains 0 |
| car | R2-B − ThermalGen | FP rate | 51 | 0.255 | 0.216 | +0.039 | [-0.078, +0.148] | 5/3 | CI contains 0 |
| car | R1-A − ThermalGen | recall | 41 | 0.634 | 0.634 | +0.000 | [-0.156, +0.149] | 5/5 | CI contains 0 |
| car | R1-A − ThermalGen | FP rate | 51 | 0.294 | 0.216 | +0.078 | [+0.000, +0.171] | 5/1 | CI contains 0 |
| car | R2-A − ThermalGen | recall | 41 | 0.683 | 0.634 | +0.049 | [-0.143, +0.222] | 8/6 | CI contains 0 |
| car | R2-A − ThermalGen | FP rate | 51 | 0.275 | 0.216 | +0.059 | [-0.038, +0.163] | 5/2 | CI contains 0 |
| car | R1-B − TherA_VLM4b_night_darkinit | recall | 41 | 0.683 | 0.659 | +0.024 | [-0.140, +0.170] | 8/7 | CI contains 0 |
| car | R1-B − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.235 | 0.176 | +0.059 | [-0.053, +0.188] | 6/3 | CI contains 0 |
| car | R2-B − TherA_VLM4b_night_darkinit | recall | 41 | 0.805 | 0.659 | +0.146 | [+0.028, +0.265] | 8/2 | better |
| car | R2-B − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.255 | 0.176 | +0.078 | [-0.023, +0.192] | 6/2 | CI contains 0 |
| car | R1-A − TherA_NIGHT_darkinit | recall | 41 | 0.634 | 0.561 | +0.073 | [-0.139, +0.275] | 9/6 | CI contains 0 |
| car | R1-A − TherA_NIGHT_darkinit | FP rate | 51 | 0.294 | 0.294 | +0.000 | [-0.137, +0.138] | 6/6 | CI contains 0 |
| car | R2-A − TherA_NIGHT_darkinit | recall | 41 | 0.683 | 0.561 | +0.122 | [-0.064, +0.302] | 9/4 | CI contains 0 |
| car | R2-A − TherA_NIGHT_darkinit | FP rate | 51 | 0.275 | 0.294 | -0.020 | [-0.154, +0.109] | 5/6 | CI contains 0 |
| car | R1-B − R2-B | recall | 41 | 0.683 | 0.805 | -0.122 | [-0.263, +0.000] | 2/7 | CI contains 0 |
| car | R1-B − R2-B | FP rate | 51 | 0.235 | 0.255 | -0.020 | [-0.083, +0.047] | 1/2 | CI contains 0 |
| car | R1-A − R2-A | recall | 41 | 0.634 | 0.683 | -0.049 | [-0.194, +0.073] | 2/4 | CI contains 0 |
| car | R1-A − R2-A | FP rate | 51 | 0.294 | 0.275 | +0.020 | [+0.000, +0.068] | 1/0 | CI contains 0 |

## night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | R1-B − ThermalGen | recall | 181 | 0.646 | 0.492 | +0.155 | [+0.089, +0.219] | 33/5 | better |
| person | R1-B − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.400] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | R2-B − ThermalGen | recall | 181 | 0.652 | 0.492 | +0.160 | [+0.092, +0.229] | 34/5 | better |
| person | R2-B − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.400] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | R1-A − ThermalGen | recall | 181 | 0.519 | 0.492 | +0.028 | [-0.017, +0.074] | 10/5 | CI contains 0 |
| person | R1-A − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | R2-A − ThermalGen | recall | 181 | 0.503 | 0.492 | +0.011 | [-0.064, +0.085] | 18/16 | CI contains 0 |
| person | R2-A − ThermalGen | FP rate | 6 | 0.000 | 0.000 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | R1-B − TherA_VLM4b_night_darkinit | recall | 181 | 0.646 | 0.597 | +0.050 | [-0.011, +0.107] | 23/14 | CI contains 0 |
| person | R1-B − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | R2-B − TherA_VLM4b_night_darkinit | recall | 181 | 0.652 | 0.597 | +0.055 | [-0.005, +0.120] | 21/11 | CI contains 0 |
| person | R2-B − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | R1-A − TherA_NIGHT_darkinit | recall | 181 | 0.519 | 0.354 | +0.166 | [+0.083, +0.251] | 48/18 | better |
| person | R1-A − TherA_NIGHT_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | R2-A − TherA_NIGHT_darkinit | recall | 181 | 0.503 | 0.354 | +0.149 | [+0.084, +0.213] | 37/10 | better |
| person | R2-A − TherA_NIGHT_darkinit | FP rate | 6 | 0.000 | 0.167 | -0.167 | [-0.667, +0.000] | 0/1 | CI contains 0 (n = 6: không ổn định) |
| person | R1-B − R2-B | recall | 181 | 0.646 | 0.652 | -0.006 | [-0.061, +0.044] | 11/12 | CI contains 0 |
| person | R1-B − R2-B | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | R1-A − R2-A | recall | 181 | 0.519 | 0.503 | +0.017 | [-0.049, +0.084] | 16/13 | CI contains 0 |
| person | R1-A − R2-A | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| car | R1-B − ThermalGen | recall | 34 | 0.706 | 0.618 | +0.088 | [-0.054, +0.226] | 5/2 | CI contains 0 |
| car | R1-B − ThermalGen | FP rate | 32 | 0.312 | 0.281 | +0.031 | [-0.120, +0.154] | 3/2 | CI contains 0 |
| car | R2-B − ThermalGen | recall | 34 | 0.794 | 0.618 | +0.176 | [-0.023, +0.359] | 9/3 | CI contains 0 |
| car | R2-B − ThermalGen | FP rate | 32 | 0.375 | 0.281 | +0.094 | [-0.061, +0.226] | 4/1 | CI contains 0 |
| car | R1-A − ThermalGen | recall | 34 | 0.647 | 0.618 | +0.029 | [-0.125, +0.180] | 4/3 | CI contains 0 |
| car | R1-A − ThermalGen | FP rate | 32 | 0.344 | 0.281 | +0.062 | [+0.000, +0.156] | 2/0 | CI contains 0 |
| car | R2-A − ThermalGen | recall | 34 | 0.735 | 0.618 | +0.118 | [-0.062, +0.286] | 7/3 | CI contains 0 |
| car | R2-A − ThermalGen | FP rate | 32 | 0.312 | 0.281 | +0.031 | [-0.080, +0.140] | 2/1 | CI contains 0 |
| car | R1-B − TherA_VLM4b_night_darkinit | recall | 34 | 0.706 | 0.706 | +0.000 | [-0.195, +0.171] | 6/6 | CI contains 0 |
| car | R1-B − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.312 | 0.219 | +0.094 | [-0.059, +0.276] | 5/2 | CI contains 0 |
| car | R2-B − TherA_VLM4b_night_darkinit | recall | 34 | 0.794 | 0.706 | +0.088 | [-0.034, +0.200] | 5/2 | CI contains 0 |
| car | R2-B − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.375 | 0.219 | +0.156 | [+0.000, +0.334] | 6/1 | CI contains 0 |
| car | R1-A − TherA_NIGHT_darkinit | recall | 34 | 0.647 | 0.588 | +0.059 | [-0.161, +0.275] | 7/5 | CI contains 0 |
| car | R1-A − TherA_NIGHT_darkinit | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.138, +0.267] | 6/4 | CI contains 0 |
| car | R2-A − TherA_NIGHT_darkinit | recall | 34 | 0.735 | 0.588 | +0.147 | [-0.059, +0.333] | 8/3 | CI contains 0 |
| car | R2-A − TherA_NIGHT_darkinit | FP rate | 32 | 0.312 | 0.281 | +0.031 | [-0.171, +0.222] | 5/4 | CI contains 0 |
| car | R1-B − R2-B | recall | 34 | 0.706 | 0.794 | -0.088 | [-0.250, +0.059] | 2/5 | CI contains 0 |
| car | R1-B − R2-B | FP rate | 32 | 0.312 | 0.375 | -0.062 | [-0.152, +0.000] | 0/2 | CI contains 0 |
| car | R1-A − R2-A | recall | 34 | 0.647 | 0.735 | -0.088 | [-0.250, +0.047] | 1/4 | CI contains 0 |
| car | R1-A − R2-A | FP rate | 32 | 0.344 | 0.312 | +0.031 | [+0.000, +0.111] | 1/0 | CI contains 0 |
