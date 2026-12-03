# D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_FV_s1/per_object_v2.csv`.

## night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | FV_s1 − F_s1 | recall | 295 | 0.681 | 0.620 | +0.061 | [+0.014, +0.104] | 32/14 | better |
| person | FV_s1 − F_s1 | FP rate | 8 | 0.375 | 0.500 | -0.125 | [-0.500, +0.400] | 1/2 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s1 − I1_s6000 | recall | 295 | 0.681 | 0.664 | +0.017 | [-0.017, +0.052] | 16/11 | CI contains 0 |
| person | FV_s1 − I1_s6000 | FP rate | 8 | 0.375 | 0.375 | +0.000 | [-0.400, +0.400] | 1/1 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s1 − ThermalGen | recall | 295 | 0.681 | 0.505 | +0.176 | [+0.104, +0.248] | 82/30 | better |
| person | FV_s1 − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [-0.333, +0.667] | 2/1 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s1 − TherA_VLM4b_night_darkinit | recall | 295 | 0.681 | 0.580 | +0.102 | [+0.052, +0.153] | 48/18 | better |
| person | FV_s1 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.375 | 0.250 | +0.125 | [-0.250, +0.667] | 2/1 | CI contains 0 (n = 8: không ổn định) |
| car | FV_s1 − F_s1 | recall | 41 | 0.463 | 0.317 | +0.146 | [+0.024, +0.270] | 7/1 | better |
| car | FV_s1 − F_s1 | FP rate | 51 | 0.235 | 0.196 | +0.039 | [-0.071, +0.150] | 5/3 | CI contains 0 |
| car | FV_s1 − I1_s6000 | recall | 41 | 0.463 | 0.463 | +0.000 | [-0.069, +0.070] | 1/1 | CI contains 0 |
| car | FV_s1 − I1_s6000 | FP rate | 51 | 0.235 | 0.275 | -0.039 | [-0.114, +0.035] | 1/3 | CI contains 0 |
| car | FV_s1 − ThermalGen | recall | 41 | 0.463 | 0.634 | -0.171 | [-0.382, +0.027] | 9/16 | CI contains 0 |
| car | FV_s1 − ThermalGen | FP rate | 51 | 0.235 | 0.216 | +0.020 | [-0.123, +0.153] | 7/6 | CI contains 0 |
| car | FV_s1 − TherA_VLM4b_night_darkinit | recall | 41 | 0.463 | 0.659 | -0.195 | [-0.349, -0.059] | 2/10 | worse |
| car | FV_s1 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.235 | 0.176 | +0.059 | [-0.046, +0.180] | 8/5 | CI contains 0 |

## night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | FV_s1 − F_s1 | recall | 181 | 0.680 | 0.608 | +0.072 | [+0.012, +0.133] | 23/10 | better |
| person | FV_s1 − F_s1 | FP rate | 6 | 0.333 | 0.333 | +0.000 | [-0.375, +0.600] | 1/1 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s1 − I1_s6000 | recall | 181 | 0.680 | 0.674 | +0.006 | [-0.034, +0.048] | 7/6 | CI contains 0 |
| person | FV_s1 − I1_s6000 | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.600] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s1 − ThermalGen | recall | 181 | 0.680 | 0.492 | +0.188 | [+0.094, +0.283] | 54/20 | better |
| person | FV_s1 − ThermalGen | FP rate | 6 | 0.333 | 0.000 | +0.333 | [+0.000, +1.000] | 2/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s1 − TherA_VLM4b_night_darkinit | recall | 181 | 0.680 | 0.597 | +0.083 | [+0.017, +0.151] | 29/14 | better |
| person | FV_s1 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.333 | 0.167 | +0.167 | [-0.333, +1.000] | 2/1 | CI contains 0 (n = 6: không ổn định) |
| car | FV_s1 − F_s1 | recall | 34 | 0.500 | 0.324 | +0.176 | [+0.031, +0.324] | 7/1 | better |
| car | FV_s1 − F_s1 | FP rate | 32 | 0.312 | 0.250 | +0.062 | [-0.091, +0.205] | 4/2 | CI contains 0 |
| car | FV_s1 − I1_s6000 | recall | 34 | 0.500 | 0.500 | +0.000 | [-0.080, +0.083] | 1/1 | CI contains 0 |
| car | FV_s1 − I1_s6000 | FP rate | 32 | 0.312 | 0.375 | -0.062 | [-0.152, +0.000] | 0/2 | CI contains 0 |
| car | FV_s1 − ThermalGen | recall | 34 | 0.500 | 0.618 | -0.118 | [-0.350, +0.115] | 9/13 | CI contains 0 |
| car | FV_s1 − ThermalGen | FP rate | 32 | 0.312 | 0.281 | +0.031 | [-0.180, +0.200] | 5/4 | CI contains 0 |
| car | FV_s1 − TherA_VLM4b_night_darkinit | recall | 34 | 0.500 | 0.706 | -0.206 | [-0.391, -0.054] | 2/9 | worse |
| car | FV_s1 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.312 | 0.219 | +0.094 | [-0.038, +0.250] | 6/3 | CI contains 0 |
