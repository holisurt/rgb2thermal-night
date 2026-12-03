# D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_FV/per_object_v2.csv`.

## night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | FV_s0 − F_s0 | recall | 295 | 0.654 | 0.580 | +0.075 | [+0.032, +0.116] | 35/13 | better |
| person | FV_s0 − F_s0 | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s0 − I1_s6000 | recall | 295 | 0.654 | 0.664 | -0.010 | [-0.027, +0.007] | 3/6 | CI contains 0 |
| person | FV_s0 − I1_s6000 | FP rate | 8 | 0.375 | 0.375 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s0 − ThermalGen | recall | 295 | 0.654 | 0.505 | +0.149 | [+0.078, +0.217] | 73/29 | better |
| person | FV_s0 − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s0 − TherA_VLM4b_night_darkinit | recall | 295 | 0.654 | 0.580 | +0.075 | [+0.024, +0.126] | 44/22 | better |
| person | FV_s0 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.375 | 0.250 | +0.125 | [-0.250, +0.625] | 2/1 | CI contains 0 (n = 8: không ổn định) |
| car | FV_s0 − F_s0 | recall | 41 | 0.561 | 0.488 | +0.073 | [-0.071, +0.205] | 6/3 | CI contains 0 |
| car | FV_s0 − F_s0 | FP rate | 51 | 0.275 | 0.255 | +0.020 | [-0.086, +0.120] | 5/4 | CI contains 0 |
| car | FV_s0 − I1_s6000 | recall | 41 | 0.561 | 0.463 | +0.098 | [+0.020, +0.205] | 4/0 | better |
| car | FV_s0 − I1_s6000 | FP rate | 51 | 0.275 | 0.275 | +0.000 | [-0.059, +0.055] | 2/2 | CI contains 0 |
| car | FV_s0 − ThermalGen | recall | 41 | 0.561 | 0.634 | -0.073 | [-0.273, +0.118] | 10/13 | CI contains 0 |
| car | FV_s0 − ThermalGen | FP rate | 51 | 0.275 | 0.216 | +0.059 | [-0.083, +0.182] | 7/4 | CI contains 0 |
| car | FV_s0 − TherA_VLM4b_night_darkinit | recall | 41 | 0.561 | 0.659 | -0.098 | [-0.250, +0.051] | 4/8 | CI contains 0 |
| car | FV_s0 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.275 | 0.176 | +0.098 | [-0.016, +0.214] | 9/4 | CI contains 0 |

## night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | FV_s0 − F_s0 | recall | 181 | 0.652 | 0.575 | +0.077 | [+0.019, +0.136] | 23/9 | better |
| person | FV_s0 − F_s0 | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s0 − I1_s6000 | recall | 181 | 0.652 | 0.674 | -0.022 | [-0.044, -0.005] | 0/4 | worse |
| person | FV_s0 − I1_s6000 | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s0 − ThermalGen | recall | 181 | 0.652 | 0.492 | +0.160 | [+0.072, +0.250] | 48/19 | better |
| person | FV_s0 − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s0 − TherA_VLM4b_night_darkinit | recall | 181 | 0.652 | 0.597 | +0.055 | [-0.016, +0.123] | 25/15 | CI contains 0 |
| person | FV_s0 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [-0.385, +0.667] | 1/1 | CI contains 0 (n = 6: không ổn định) |
| car | FV_s0 − F_s0 | recall | 34 | 0.588 | 0.500 | +0.088 | [-0.086, +0.263] | 6/3 | CI contains 0 |
| car | FV_s0 − F_s0 | FP rate | 32 | 0.344 | 0.344 | +0.000 | [-0.128, +0.120] | 3/3 | CI contains 0 |
| car | FV_s0 − I1_s6000 | recall | 34 | 0.588 | 0.500 | +0.088 | [+0.000, +0.200] | 3/0 | CI contains 0 |
| car | FV_s0 − I1_s6000 | FP rate | 32 | 0.344 | 0.375 | -0.031 | [-0.111, +0.000] | 1/2 | CI contains 0 |
| car | FV_s0 − ThermalGen | recall | 34 | 0.588 | 0.618 | -0.029 | [-0.250, +0.200] | 10/11 | CI contains 0 |
| car | FV_s0 − ThermalGen | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.176, +0.250] | 6/4 | CI contains 0 |
| car | FV_s0 − TherA_VLM4b_night_darkinit | recall | 34 | 0.588 | 0.706 | -0.118 | [-0.281, +0.030] | 3/7 | CI contains 0 |
| car | FV_s0 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.344 | 0.219 | +0.125 | [+0.025, +0.259] | 6/2 | worse |
