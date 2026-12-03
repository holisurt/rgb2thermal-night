# D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_F/per_object_v2.csv`.

## night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | F_s0 − B0_s6000 | recall | 295 | 0.580 | 0.600 | -0.020 | [-0.052, +0.012] | 12/18 | CI contains 0 |
| person | F_s0 − B0_s6000 | FP rate | 8 | 0.250 | 0.375 | -0.125 | [-0.444, +0.000] | 0/1 | CI contains 0 (n = 8: không ổn định) |
| person | F_s0 − ThermalGen | recall | 295 | 0.580 | 0.505 | +0.075 | [+0.000, +0.149] | 64/42 | CI contains 0 |
| person | F_s0 − ThermalGen | FP rate | 8 | 0.250 | 0.250 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s0 − TherA_VLM4b_night_darkinit | recall | 295 | 0.580 | 0.580 | +0.000 | [-0.061, +0.064] | 38/38 | CI contains 0 |
| person | F_s0 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.250 | 0.250 | +0.000 | [-0.286, +0.400] | 1/1 | CI contains 0 (n = 8: không ổn định) |
| person | F_s0 − TherA_NIGHT_darkinit | recall | 295 | 0.580 | 0.386 | +0.193 | [+0.125, +0.264] | 78/21 | better |
| person | F_s0 − TherA_NIGHT_darkinit | FP rate | 8 | 0.250 | 0.250 | +0.000 | [-0.400, +0.375] | 1/1 | CI contains 0 (n = 8: không ổn định) |
| car | F_s0 − B0_s6000 | recall | 41 | 0.488 | 0.366 | +0.122 | [+0.000, +0.250] | 6/1 | CI contains 0 |
| car | F_s0 − B0_s6000 | FP rate | 51 | 0.255 | 0.235 | +0.020 | [-0.044, +0.085] | 2/1 | CI contains 0 |
| car | F_s0 − ThermalGen | recall | 41 | 0.488 | 0.634 | -0.146 | [-0.333, +0.045] | 9/15 | CI contains 0 |
| car | F_s0 − ThermalGen | FP rate | 51 | 0.255 | 0.216 | +0.039 | [-0.096, +0.164] | 7/5 | CI contains 0 |
| car | F_s0 − TherA_VLM4b_night_darkinit | recall | 41 | 0.488 | 0.659 | -0.171 | [-0.357, +0.024] | 5/12 | CI contains 0 |
| car | F_s0 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.255 | 0.176 | +0.078 | [-0.020, +0.188] | 6/2 | CI contains 0 |
| car | F_s0 − TherA_NIGHT_darkinit | recall | 41 | 0.488 | 0.561 | -0.073 | [-0.286, +0.152] | 9/12 | CI contains 0 |
| car | F_s0 − TherA_NIGHT_darkinit | FP rate | 51 | 0.255 | 0.294 | -0.039 | [-0.174, +0.071] | 5/7 | CI contains 0 |

## night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | F_s0 − B0_s6000 | recall | 181 | 0.575 | 0.619 | -0.044 | [-0.084, -0.005] | 5/13 | worse |
| person | F_s0 − B0_s6000 | FP rate | 6 | 0.000 | 0.167 | -0.167 | [-0.667, +0.000] | 0/1 | CI contains 0 (n = 6: không ổn định) |
| person | F_s0 − ThermalGen | recall | 181 | 0.575 | 0.492 | +0.083 | [-0.013, +0.181] | 44/29 | CI contains 0 |
| person | F_s0 − ThermalGen | FP rate | 6 | 0.000 | 0.000 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s0 − TherA_VLM4b_night_darkinit | recall | 181 | 0.575 | 0.597 | -0.022 | [-0.104, +0.059] | 23/27 | CI contains 0 |
| person | F_s0 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.000 | 0.167 | -0.167 | [-0.400, +0.000] | 0/1 | CI contains 0 (n = 6: không ổn định) |
| person | F_s0 − TherA_NIGHT_darkinit | recall | 181 | 0.575 | 0.354 | +0.221 | [+0.135, +0.310] | 51/11 | better |
| person | F_s0 − TherA_NIGHT_darkinit | FP rate | 6 | 0.000 | 0.167 | -0.167 | [-0.667, +0.000] | 0/1 | CI contains 0 (n = 6: không ổn định) |
| car | F_s0 − B0_s6000 | recall | 34 | 0.500 | 0.382 | +0.118 | [+0.000, +0.269] | 5/1 | CI contains 0 |
| car | F_s0 − B0_s6000 | FP rate | 32 | 0.344 | 0.312 | +0.031 | [-0.077, +0.138] | 2/1 | CI contains 0 |
| car | F_s0 − ThermalGen | recall | 34 | 0.500 | 0.618 | -0.118 | [-0.333, +0.111] | 9/13 | CI contains 0 |
| car | F_s0 − ThermalGen | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.125, +0.212] | 5/3 | CI contains 0 |
| car | F_s0 − TherA_VLM4b_night_darkinit | recall | 34 | 0.500 | 0.706 | -0.206 | [-0.414, +0.000] | 4/11 | CI contains 0 |
| car | F_s0 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.344 | 0.219 | +0.125 | [+0.000, +0.286] | 5/1 | CI contains 0 |
| car | F_s0 − TherA_NIGHT_darkinit | recall | 34 | 0.500 | 0.588 | -0.088 | [-0.344, +0.167] | 8/11 | CI contains 0 |
| car | F_s0 − TherA_NIGHT_darkinit | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.105, +0.191] | 5/3 | CI contains 0 |
