# D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_I1/per_object_v2.csv`.

## night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | I1_s6000 − B0_s6000 | recall | 295 | 0.664 | 0.600 | +0.064 | [+0.018, +0.109] | 34/15 | better |
| person | I1_s6000 − B0_s6000 | FP rate | 8 | 0.375 | 0.375 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | I1_s6000 − TherA_VLM4b_night_darkinit | recall | 295 | 0.664 | 0.580 | +0.085 | [+0.037, +0.134] | 44/19 | better |
| person | I1_s6000 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.375 | 0.250 | +0.125 | [-0.250, +0.625] | 2/1 | CI contains 0 (n = 8: không ổn định) |
| person | I1_s6000 − ThermalGen | recall | 295 | 0.664 | 0.505 | +0.159 | [+0.088, +0.227] | 77/30 | better |
| person | I1_s6000 − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| car | I1_s6000 − B0_s6000 | recall | 41 | 0.463 | 0.366 | +0.098 | [+0.000, +0.211] | 5/1 | CI contains 0 |
| car | I1_s6000 − B0_s6000 | FP rate | 51 | 0.275 | 0.235 | +0.039 | [-0.083, +0.167] | 5/3 | CI contains 0 |
| car | I1_s6000 − TherA_VLM4b_night_darkinit | recall | 41 | 0.463 | 0.659 | -0.195 | [-0.343, -0.053] | 2/10 | worse |
| car | I1_s6000 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.275 | 0.176 | +0.098 | [-0.000, +0.209] | 9/4 | CI contains 0 |
| car | I1_s6000 − ThermalGen | recall | 41 | 0.463 | 0.634 | -0.171 | [-0.375, +0.027] | 9/16 | CI contains 0 |
| car | I1_s6000 − ThermalGen | FP rate | 51 | 0.275 | 0.216 | +0.059 | [-0.091, +0.187] | 8/5 | CI contains 0 |

## night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | I1_s6000 − B0_s6000 | recall | 181 | 0.674 | 0.619 | +0.055 | [+0.000, +0.114] | 20/10 | CI contains 0 |
| person | I1_s6000 − B0_s6000 | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | I1_s6000 − TherA_VLM4b_night_darkinit | recall | 181 | 0.674 | 0.597 | +0.077 | [+0.011, +0.141] | 25/11 | better |
| person | I1_s6000 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [-0.385, +0.667] | 1/1 | CI contains 0 (n = 6: không ổn định) |
| person | I1_s6000 − ThermalGen | recall | 181 | 0.674 | 0.492 | +0.182 | [+0.094, +0.269] | 51/18 | better |
| person | I1_s6000 − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| car | I1_s6000 − B0_s6000 | recall | 34 | 0.500 | 0.382 | +0.118 | [+0.000, +0.250] | 5/1 | CI contains 0 |
| car | I1_s6000 − B0_s6000 | FP rate | 32 | 0.375 | 0.312 | +0.062 | [-0.107, +0.235] | 4/2 | CI contains 0 |
| car | I1_s6000 − TherA_VLM4b_night_darkinit | recall | 34 | 0.500 | 0.706 | -0.206 | [-0.382, -0.057] | 2/9 | worse |
| car | I1_s6000 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.375 | 0.219 | +0.156 | [+0.033, +0.310] | 7/2 | worse |
| car | I1_s6000 − ThermalGen | recall | 34 | 0.500 | 0.618 | -0.118 | [-0.344, +0.114] | 9/13 | CI contains 0 |
| car | I1_s6000 − ThermalGen | FP rate | 32 | 0.375 | 0.281 | +0.094 | [-0.143, +0.289] | 7/4 | CI contains 0 |
