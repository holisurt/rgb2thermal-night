# D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_FV_s2/per_object_v2.csv`.

## night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | FV_s2 − F_s2 | recall | 295 | 0.658 | 0.600 | +0.058 | [+0.013, +0.102] | 29/12 | better |
| person | FV_s2 − F_s2 | FP rate | 8 | 0.375 | 0.500 | -0.125 | [-0.333, +0.000] | 0/1 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s2 − I1_s6000 | recall | 295 | 0.658 | 0.664 | -0.007 | [-0.039, +0.025] | 10/12 | CI contains 0 |
| person | FV_s2 − I1_s6000 | FP rate | 8 | 0.375 | 0.375 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s2 − ThermalGen | recall | 295 | 0.658 | 0.505 | +0.153 | [+0.080, +0.219] | 75/30 | better |
| person | FV_s2 − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s2 − TherA_VLM4b_night_darkinit | recall | 295 | 0.658 | 0.580 | +0.078 | [+0.033, +0.126] | 43/20 | better |
| person | FV_s2 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.375 | 0.250 | +0.125 | [-0.250, +0.625] | 2/1 | CI contains 0 (n = 8: không ổn định) |
| car | FV_s2 − F_s2 | recall | 41 | 0.488 | 0.415 | +0.073 | [-0.059, +0.219] | 6/3 | CI contains 0 |
| car | FV_s2 − F_s2 | FP rate | 51 | 0.275 | 0.157 | +0.118 | [+0.019, +0.234] | 7/1 | worse |
| car | FV_s2 − I1_s6000 | recall | 41 | 0.488 | 0.463 | +0.024 | [-0.056, +0.114] | 2/1 | CI contains 0 |
| car | FV_s2 − I1_s6000 | FP rate | 51 | 0.275 | 0.275 | +0.000 | [-0.059, +0.057] | 2/2 | CI contains 0 |
| car | FV_s2 − ThermalGen | recall | 41 | 0.488 | 0.634 | -0.146 | [-0.333, +0.042] | 8/14 | CI contains 0 |
| car | FV_s2 − ThermalGen | FP rate | 51 | 0.275 | 0.216 | +0.059 | [-0.079, +0.182] | 7/4 | CI contains 0 |
| car | FV_s2 − TherA_VLM4b_night_darkinit | recall | 41 | 0.488 | 0.659 | -0.171 | [-0.341, -0.021] | 2/9 | worse |
| car | FV_s2 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.275 | 0.176 | +0.098 | [+0.000, +0.213] | 7/2 | CI contains 0 |

## night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | FV_s2 − F_s2 | recall | 181 | 0.669 | 0.602 | +0.066 | [+0.010, +0.125] | 19/7 | better |
| person | FV_s2 − F_s2 | FP rate | 6 | 0.167 | 0.333 | -0.167 | [-0.400, +0.000] | 0/1 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s2 − I1_s6000 | recall | 181 | 0.669 | 0.674 | -0.006 | [-0.052, +0.038] | 7/8 | CI contains 0 |
| person | FV_s2 − I1_s6000 | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s2 − ThermalGen | recall | 181 | 0.669 | 0.492 | +0.177 | [+0.093, +0.260] | 49/17 | better |
| person | FV_s2 − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s2 − TherA_VLM4b_night_darkinit | recall | 181 | 0.669 | 0.597 | +0.072 | [+0.011, +0.136] | 26/13 | better |
| person | FV_s2 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [-0.385, +0.667] | 1/1 | CI contains 0 (n = 6: không ổn định) |
| car | FV_s2 − F_s2 | recall | 34 | 0.529 | 0.412 | +0.118 | [-0.031, +0.281] | 6/2 | CI contains 0 |
| car | FV_s2 − F_s2 | FP rate | 32 | 0.375 | 0.188 | +0.188 | [+0.048, +0.333] | 6/0 | worse |
| car | FV_s2 − I1_s6000 | recall | 34 | 0.529 | 0.500 | +0.029 | [-0.069, +0.128] | 2/1 | CI contains 0 |
| car | FV_s2 − I1_s6000 | FP rate | 32 | 0.375 | 0.375 | +0.000 | [-0.103, +0.088] | 2/2 | CI contains 0 |
| car | FV_s2 − ThermalGen | recall | 34 | 0.529 | 0.618 | -0.088 | [-0.300, +0.121] | 8/11 | CI contains 0 |
| car | FV_s2 − ThermalGen | FP rate | 32 | 0.375 | 0.281 | +0.094 | [-0.111, +0.267] | 6/3 | CI contains 0 |
| car | FV_s2 − TherA_VLM4b_night_darkinit | recall | 34 | 0.529 | 0.706 | -0.176 | [-0.370, +0.000] | 2/8 | CI contains 0 |
| car | FV_s2 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.375 | 0.219 | +0.156 | [+0.038, +0.300] | 5/0 | worse |
