# D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_F_s2/per_object_v2.csv`.

## night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | F_s2 − B0_s6000 | recall | 295 | 0.600 | 0.600 | +0.000 | [-0.034, +0.034] | 14/14 | CI contains 0 |
| person | F_s2 − B0_s6000 | FP rate | 8 | 0.500 | 0.375 | +0.125 | [+0.000, +0.333] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s2 − ThermalGen | recall | 295 | 0.600 | 0.505 | +0.095 | [+0.023, +0.171] | 67/39 | better |
| person | F_s2 − ThermalGen | FP rate | 8 | 0.500 | 0.250 | +0.250 | [+0.000, +0.500] | 2/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s2 − TherA_VLM4b_night_darkinit | recall | 295 | 0.600 | 0.580 | +0.020 | [-0.038, +0.083] | 41/35 | CI contains 0 |
| person | F_s2 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.500 | 0.250 | +0.250 | [+0.000, +0.638] | 2/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s2 − TherA_NIGHT_darkinit | recall | 295 | 0.600 | 0.386 | +0.214 | [+0.147, +0.283] | 83/20 | better |
| person | F_s2 − TherA_NIGHT_darkinit | FP rate | 8 | 0.500 | 0.250 | +0.250 | [+0.000, +0.500] | 2/0 | CI contains 0 (n = 8: không ổn định) |
| car | F_s2 − B0_s6000 | recall | 41 | 0.415 | 0.366 | +0.049 | [-0.045, +0.136] | 3/1 | CI contains 0 |
| car | F_s2 − B0_s6000 | FP rate | 51 | 0.157 | 0.235 | -0.078 | [-0.153, -0.019] | 0/4 | better |
| car | F_s2 − ThermalGen | recall | 41 | 0.415 | 0.634 | -0.220 | [-0.422, -0.022] | 8/17 | worse |
| car | F_s2 − ThermalGen | FP rate | 51 | 0.157 | 0.216 | -0.059 | [-0.200, +0.077] | 5/8 | CI contains 0 |
| car | F_s2 − TherA_VLM4b_night_darkinit | recall | 41 | 0.415 | 0.659 | -0.244 | [-0.421, -0.081] | 3/13 | worse |
| car | F_s2 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.157 | 0.176 | -0.020 | [-0.120, +0.078] | 2/3 | CI contains 0 |
| car | F_s2 − TherA_NIGHT_darkinit | recall | 41 | 0.415 | 0.561 | -0.146 | [-0.342, +0.026] | 6/12 | CI contains 0 |
| car | F_s2 − TherA_NIGHT_darkinit | FP rate | 51 | 0.157 | 0.294 | -0.137 | [-0.260, -0.029] | 1/8 | better |

## night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | F_s2 − B0_s6000 | recall | 181 | 0.602 | 0.619 | -0.017 | [-0.063, +0.030] | 8/11 | CI contains 0 |
| person | F_s2 − B0_s6000 | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.400] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s2 − ThermalGen | recall | 181 | 0.602 | 0.492 | +0.110 | [+0.010, +0.215] | 47/27 | better |
| person | F_s2 − ThermalGen | FP rate | 6 | 0.333 | 0.000 | +0.333 | [+0.000, +0.667] | 2/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s2 − TherA_VLM4b_night_darkinit | recall | 181 | 0.602 | 0.597 | +0.006 | [-0.082, +0.088] | 26/25 | CI contains 0 |
| person | F_s2 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s2 − TherA_NIGHT_darkinit | recall | 181 | 0.602 | 0.354 | +0.249 | [+0.164, +0.337] | 56/11 | better |
| person | F_s2 − TherA_NIGHT_darkinit | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.400] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| car | F_s2 − B0_s6000 | recall | 34 | 0.412 | 0.382 | +0.029 | [-0.073, +0.125] | 2/1 | CI contains 0 |
| car | F_s2 − B0_s6000 | FP rate | 32 | 0.188 | 0.312 | -0.125 | [-0.241, -0.026] | 0/4 | better |
| car | F_s2 − ThermalGen | recall | 34 | 0.412 | 0.618 | -0.206 | [-0.448, +0.026] | 7/14 | CI contains 0 |
| car | F_s2 − ThermalGen | FP rate | 32 | 0.188 | 0.281 | -0.094 | [-0.280, +0.067] | 3/6 | CI contains 0 |
| car | F_s2 − TherA_VLM4b_night_darkinit | recall | 34 | 0.412 | 0.706 | -0.294 | [-0.515, -0.103] | 3/13 | worse |
| car | F_s2 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.188 | 0.219 | -0.031 | [-0.167, +0.091] | 1/2 | CI contains 0 |
| car | F_s2 − TherA_NIGHT_darkinit | recall | 34 | 0.412 | 0.588 | -0.176 | [-0.417, +0.025] | 5/11 | CI contains 0 |
| car | F_s2 − TherA_NIGHT_darkinit | FP rate | 32 | 0.188 | 0.281 | -0.094 | [-0.250, +0.031] | 1/4 | CI contains 0 |
