# D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_F_s1/per_object_v2.csv`.

## night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | F_s1 − B0_s6000 | recall | 295 | 0.620 | 0.600 | +0.020 | [-0.014, +0.056] | 20/14 | CI contains 0 |
| person | F_s1 − B0_s6000 | FP rate | 8 | 0.500 | 0.375 | +0.125 | [+0.000, +0.333] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s1 − ThermalGen | recall | 295 | 0.620 | 0.505 | +0.115 | [+0.042, +0.192] | 71/37 | better |
| person | F_s1 − ThermalGen | FP rate | 8 | 0.500 | 0.250 | +0.250 | [+0.000, +0.500] | 2/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s1 − TherA_VLM4b_night_darkinit | recall | 295 | 0.620 | 0.580 | +0.041 | [-0.018, +0.103] | 44/32 | CI contains 0 |
| person | F_s1 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.500 | 0.250 | +0.250 | [+0.000, +0.638] | 3/1 | CI contains 0 (n = 8: không ổn định) |
| person | F_s1 − TherA_NIGHT_darkinit | recall | 295 | 0.620 | 0.386 | +0.234 | [+0.165, +0.305] | 86/17 | better |
| person | F_s1 − TherA_NIGHT_darkinit | FP rate | 8 | 0.500 | 0.250 | +0.250 | [+0.000, +0.500] | 2/0 | CI contains 0 (n = 8: không ổn định) |
| car | F_s1 − B0_s6000 | recall | 41 | 0.317 | 0.366 | -0.049 | [-0.150, +0.044] | 1/3 | CI contains 0 |
| car | F_s1 − B0_s6000 | FP rate | 51 | 0.196 | 0.235 | -0.039 | [-0.093, +0.000] | 0/2 | CI contains 0 |
| car | F_s1 − ThermalGen | recall | 41 | 0.317 | 0.634 | -0.317 | [-0.500, -0.133] | 7/20 | worse |
| car | F_s1 − ThermalGen | FP rate | 51 | 0.196 | 0.216 | -0.020 | [-0.150, +0.113] | 6/7 | CI contains 0 |
| car | F_s1 − TherA_VLM4b_night_darkinit | recall | 41 | 0.317 | 0.659 | -0.341 | [-0.500, -0.179] | 2/16 | worse |
| car | F_s1 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.196 | 0.176 | +0.020 | [-0.094, +0.132] | 4/3 | CI contains 0 |
| car | F_s1 − TherA_NIGHT_darkinit | recall | 41 | 0.317 | 0.561 | -0.244 | [-0.432, -0.068] | 4/14 | worse |
| car | F_s1 − TherA_NIGHT_darkinit | FP rate | 51 | 0.196 | 0.294 | -0.098 | [-0.220, +0.017] | 3/8 | CI contains 0 |

## night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | F_s1 − B0_s6000 | recall | 181 | 0.608 | 0.619 | -0.011 | [-0.057, +0.035] | 9/11 | CI contains 0 |
| person | F_s1 − B0_s6000 | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.400] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s1 − ThermalGen | recall | 181 | 0.608 | 0.492 | +0.116 | [+0.017, +0.215] | 47/26 | better |
| person | F_s1 − ThermalGen | FP rate | 6 | 0.333 | 0.000 | +0.333 | [+0.000, +0.667] | 2/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s1 − TherA_VLM4b_night_darkinit | recall | 181 | 0.608 | 0.597 | +0.011 | [-0.070, +0.092] | 25/23 | CI contains 0 |
| person | F_s1 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.667] | 2/1 | CI contains 0 (n = 6: không ổn định) |
| person | F_s1 − TherA_NIGHT_darkinit | recall | 181 | 0.608 | 0.354 | +0.254 | [+0.168, +0.339] | 56/10 | better |
| person | F_s1 − TherA_NIGHT_darkinit | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.400] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| car | F_s1 − B0_s6000 | recall | 34 | 0.324 | 0.382 | -0.059 | [-0.184, +0.056] | 1/3 | CI contains 0 |
| car | F_s1 − B0_s6000 | FP rate | 32 | 0.250 | 0.312 | -0.062 | [-0.152, +0.000] | 0/2 | CI contains 0 |
| car | F_s1 − ThermalGen | recall | 34 | 0.324 | 0.618 | -0.294 | [-0.514, -0.079] | 7/17 | worse |
| car | F_s1 − ThermalGen | FP rate | 32 | 0.250 | 0.281 | -0.031 | [-0.208, +0.133] | 4/5 | CI contains 0 |
| car | F_s1 − TherA_VLM4b_night_darkinit | recall | 34 | 0.324 | 0.706 | -0.382 | [-0.577, -0.207] | 2/15 | worse |
| car | F_s1 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.250 | 0.219 | +0.031 | [-0.128, +0.189] | 3/2 | CI contains 0 |
| car | F_s1 − TherA_NIGHT_darkinit | recall | 34 | 0.324 | 0.588 | -0.265 | [-0.500, -0.062] | 4/13 | worse |
| car | F_s1 − TherA_NIGHT_darkinit | FP rate | 32 | 0.250 | 0.281 | -0.031 | [-0.188, +0.100] | 3/4 | CI contains 0 |
