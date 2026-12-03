# D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_final/per_object_v2.csv`.

## night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | F_s0 − ThermalGen | recall | 295 | 0.580 | 0.505 | +0.075 | [+0.000, +0.149] | 64/42 | CI contains 0 |
| person | F_s0 − ThermalGen | FP rate | 8 | 0.250 | 0.250 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s0 − TherA_NIGHT_darkinit | recall | 295 | 0.580 | 0.386 | +0.193 | [+0.125, +0.264] | 78/21 | better |
| person | F_s0 − TherA_NIGHT_darkinit | FP rate | 8 | 0.250 | 0.250 | +0.000 | [-0.400, +0.375] | 1/1 | CI contains 0 (n = 8: không ổn định) |
| person | F_s0 − TherA_VLM4b_night_darkinit | recall | 295 | 0.580 | 0.580 | +0.000 | [-0.061, +0.064] | 38/38 | CI contains 0 |
| person | F_s0 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.250 | 0.250 | +0.000 | [-0.286, +0.400] | 1/1 | CI contains 0 (n = 8: không ổn định) |
| person | F_s0 − B0_s6000 | recall | 295 | 0.580 | 0.600 | -0.020 | [-0.052, +0.012] | 12/18 | CI contains 0 |
| person | F_s0 − B0_s6000 | FP rate | 8 | 0.250 | 0.375 | -0.125 | [-0.444, +0.000] | 0/1 | CI contains 0 (n = 8: không ổn định) |
| person | F_s1 − ThermalGen | recall | 295 | 0.620 | 0.505 | +0.115 | [+0.042, +0.192] | 71/37 | better |
| person | F_s1 − ThermalGen | FP rate | 8 | 0.500 | 0.250 | +0.250 | [+0.000, +0.500] | 2/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s1 − TherA_NIGHT_darkinit | recall | 295 | 0.620 | 0.386 | +0.234 | [+0.165, +0.305] | 86/17 | better |
| person | F_s1 − TherA_NIGHT_darkinit | FP rate | 8 | 0.500 | 0.250 | +0.250 | [+0.000, +0.500] | 2/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s1 − TherA_VLM4b_night_darkinit | recall | 295 | 0.620 | 0.580 | +0.041 | [-0.018, +0.103] | 44/32 | CI contains 0 |
| person | F_s1 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.500 | 0.250 | +0.250 | [+0.000, +0.638] | 3/1 | CI contains 0 (n = 8: không ổn định) |
| person | F_s1 − B0_s6000 | recall | 295 | 0.620 | 0.600 | +0.020 | [-0.014, +0.056] | 20/14 | CI contains 0 |
| person | F_s1 − B0_s6000 | FP rate | 8 | 0.500 | 0.375 | +0.125 | [+0.000, +0.333] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s2 − ThermalGen | recall | 295 | 0.600 | 0.505 | +0.095 | [+0.023, +0.171] | 67/39 | better |
| person | F_s2 − ThermalGen | FP rate | 8 | 0.500 | 0.250 | +0.250 | [+0.000, +0.500] | 2/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s2 − TherA_NIGHT_darkinit | recall | 295 | 0.600 | 0.386 | +0.214 | [+0.147, +0.283] | 83/20 | better |
| person | F_s2 − TherA_NIGHT_darkinit | FP rate | 8 | 0.500 | 0.250 | +0.250 | [+0.000, +0.500] | 2/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s2 − TherA_VLM4b_night_darkinit | recall | 295 | 0.600 | 0.580 | +0.020 | [-0.038, +0.083] | 41/35 | CI contains 0 |
| person | F_s2 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.500 | 0.250 | +0.250 | [+0.000, +0.638] | 2/0 | CI contains 0 (n = 8: không ổn định) |
| person | F_s2 − B0_s6000 | recall | 295 | 0.600 | 0.600 | +0.000 | [-0.034, +0.034] | 14/14 | CI contains 0 |
| person | F_s2 − B0_s6000 | FP rate | 8 | 0.500 | 0.375 | +0.125 | [+0.000, +0.333] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s0 − F_s0 | recall | 295 | 0.654 | 0.580 | +0.075 | [+0.032, +0.116] | 35/13 | better |
| person | FV_s0 − F_s0 | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s1 − F_s1 | recall | 295 | 0.681 | 0.620 | +0.061 | [+0.014, +0.104] | 32/14 | better |
| person | FV_s1 − F_s1 | FP rate | 8 | 0.375 | 0.500 | -0.125 | [-0.500, +0.400] | 1/2 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s2 − F_s2 | recall | 295 | 0.658 | 0.600 | +0.058 | [+0.013, +0.102] | 29/12 | better |
| person | FV_s2 − F_s2 | FP rate | 8 | 0.375 | 0.500 | -0.125 | [-0.333, +0.000] | 0/1 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s0 − ThermalGen | recall | 295 | 0.654 | 0.505 | +0.149 | [+0.078, +0.217] | 73/29 | better |
| person | FV_s0 − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s1 − ThermalGen | recall | 295 | 0.681 | 0.505 | +0.176 | [+0.104, +0.248] | 82/30 | better |
| person | FV_s1 − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [-0.333, +0.667] | 2/1 | CI contains 0 (n = 8: không ổn định) |
| person | FV_s2 − ThermalGen | recall | 295 | 0.658 | 0.505 | +0.153 | [+0.080, +0.219] | 75/30 | better |
| person | FV_s2 − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | I1_s6000 − B0_s6000 | recall | 295 | 0.664 | 0.600 | +0.064 | [+0.018, +0.109] | 34/15 | better |
| person | I1_s6000 − B0_s6000 | FP rate | 8 | 0.375 | 0.375 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| car | F_s0 − ThermalGen | recall | 41 | 0.488 | 0.634 | -0.146 | [-0.333, +0.045] | 9/15 | CI contains 0 |
| car | F_s0 − ThermalGen | FP rate | 51 | 0.255 | 0.216 | +0.039 | [-0.096, +0.164] | 7/5 | CI contains 0 |
| car | F_s0 − TherA_NIGHT_darkinit | recall | 41 | 0.488 | 0.561 | -0.073 | [-0.286, +0.152] | 9/12 | CI contains 0 |
| car | F_s0 − TherA_NIGHT_darkinit | FP rate | 51 | 0.255 | 0.294 | -0.039 | [-0.174, +0.071] | 5/7 | CI contains 0 |
| car | F_s0 − TherA_VLM4b_night_darkinit | recall | 41 | 0.488 | 0.659 | -0.171 | [-0.357, +0.024] | 5/12 | CI contains 0 |
| car | F_s0 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.255 | 0.176 | +0.078 | [-0.020, +0.188] | 6/2 | CI contains 0 |
| car | F_s0 − B0_s6000 | recall | 41 | 0.488 | 0.366 | +0.122 | [+0.000, +0.250] | 6/1 | CI contains 0 |
| car | F_s0 − B0_s6000 | FP rate | 51 | 0.255 | 0.235 | +0.020 | [-0.044, +0.085] | 2/1 | CI contains 0 |
| car | F_s1 − ThermalGen | recall | 41 | 0.317 | 0.634 | -0.317 | [-0.500, -0.133] | 7/20 | worse |
| car | F_s1 − ThermalGen | FP rate | 51 | 0.196 | 0.216 | -0.020 | [-0.150, +0.113] | 6/7 | CI contains 0 |
| car | F_s1 − TherA_NIGHT_darkinit | recall | 41 | 0.317 | 0.561 | -0.244 | [-0.432, -0.068] | 4/14 | worse |
| car | F_s1 − TherA_NIGHT_darkinit | FP rate | 51 | 0.196 | 0.294 | -0.098 | [-0.220, +0.017] | 3/8 | CI contains 0 |
| car | F_s1 − TherA_VLM4b_night_darkinit | recall | 41 | 0.317 | 0.659 | -0.341 | [-0.500, -0.179] | 2/16 | worse |
| car | F_s1 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.196 | 0.176 | +0.020 | [-0.094, +0.132] | 4/3 | CI contains 0 |
| car | F_s1 − B0_s6000 | recall | 41 | 0.317 | 0.366 | -0.049 | [-0.150, +0.044] | 1/3 | CI contains 0 |
| car | F_s1 − B0_s6000 | FP rate | 51 | 0.196 | 0.235 | -0.039 | [-0.093, +0.000] | 0/2 | CI contains 0 |
| car | F_s2 − ThermalGen | recall | 41 | 0.415 | 0.634 | -0.220 | [-0.422, -0.022] | 8/17 | worse |
| car | F_s2 − ThermalGen | FP rate | 51 | 0.157 | 0.216 | -0.059 | [-0.200, +0.077] | 5/8 | CI contains 0 |
| car | F_s2 − TherA_NIGHT_darkinit | recall | 41 | 0.415 | 0.561 | -0.146 | [-0.342, +0.026] | 6/12 | CI contains 0 |
| car | F_s2 − TherA_NIGHT_darkinit | FP rate | 51 | 0.157 | 0.294 | -0.137 | [-0.260, -0.029] | 1/8 | better |
| car | F_s2 − TherA_VLM4b_night_darkinit | recall | 41 | 0.415 | 0.659 | -0.244 | [-0.421, -0.081] | 3/13 | worse |
| car | F_s2 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.157 | 0.176 | -0.020 | [-0.120, +0.078] | 2/3 | CI contains 0 |
| car | F_s2 − B0_s6000 | recall | 41 | 0.415 | 0.366 | +0.049 | [-0.045, +0.136] | 3/1 | CI contains 0 |
| car | F_s2 − B0_s6000 | FP rate | 51 | 0.157 | 0.235 | -0.078 | [-0.153, -0.019] | 0/4 | better |
| car | FV_s0 − F_s0 | recall | 41 | 0.561 | 0.488 | +0.073 | [-0.071, +0.205] | 6/3 | CI contains 0 |
| car | FV_s0 − F_s0 | FP rate | 51 | 0.275 | 0.255 | +0.020 | [-0.086, +0.120] | 5/4 | CI contains 0 |
| car | FV_s1 − F_s1 | recall | 41 | 0.463 | 0.317 | +0.146 | [+0.024, +0.270] | 7/1 | better |
| car | FV_s1 − F_s1 | FP rate | 51 | 0.235 | 0.196 | +0.039 | [-0.071, +0.150] | 5/3 | CI contains 0 |
| car | FV_s2 − F_s2 | recall | 41 | 0.488 | 0.415 | +0.073 | [-0.059, +0.219] | 6/3 | CI contains 0 |
| car | FV_s2 − F_s2 | FP rate | 51 | 0.275 | 0.157 | +0.118 | [+0.019, +0.234] | 7/1 | worse |
| car | FV_s0 − ThermalGen | recall | 41 | 0.561 | 0.634 | -0.073 | [-0.273, +0.118] | 10/13 | CI contains 0 |
| car | FV_s0 − ThermalGen | FP rate | 51 | 0.275 | 0.216 | +0.059 | [-0.083, +0.182] | 7/4 | CI contains 0 |
| car | FV_s1 − ThermalGen | recall | 41 | 0.463 | 0.634 | -0.171 | [-0.382, +0.027] | 9/16 | CI contains 0 |
| car | FV_s1 − ThermalGen | FP rate | 51 | 0.235 | 0.216 | +0.020 | [-0.123, +0.153] | 7/6 | CI contains 0 |
| car | FV_s2 − ThermalGen | recall | 41 | 0.488 | 0.634 | -0.146 | [-0.333, +0.042] | 8/14 | CI contains 0 |
| car | FV_s2 − ThermalGen | FP rate | 51 | 0.275 | 0.216 | +0.059 | [-0.079, +0.182] | 7/4 | CI contains 0 |
| car | I1_s6000 − B0_s6000 | recall | 41 | 0.463 | 0.366 | +0.098 | [+0.000, +0.211] | 5/1 | CI contains 0 |
| car | I1_s6000 − B0_s6000 | FP rate | 51 | 0.275 | 0.235 | +0.039 | [-0.083, +0.167] | 5/3 | CI contains 0 |

## night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | F_s0 − ThermalGen | recall | 181 | 0.575 | 0.492 | +0.083 | [-0.013, +0.181] | 44/29 | CI contains 0 |
| person | F_s0 − ThermalGen | FP rate | 6 | 0.000 | 0.000 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s0 − TherA_NIGHT_darkinit | recall | 181 | 0.575 | 0.354 | +0.221 | [+0.135, +0.310] | 51/11 | better |
| person | F_s0 − TherA_NIGHT_darkinit | FP rate | 6 | 0.000 | 0.167 | -0.167 | [-0.667, +0.000] | 0/1 | CI contains 0 (n = 6: không ổn định) |
| person | F_s0 − TherA_VLM4b_night_darkinit | recall | 181 | 0.575 | 0.597 | -0.022 | [-0.104, +0.059] | 23/27 | CI contains 0 |
| person | F_s0 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.000 | 0.167 | -0.167 | [-0.400, +0.000] | 0/1 | CI contains 0 (n = 6: không ổn định) |
| person | F_s0 − B0_s6000 | recall | 181 | 0.575 | 0.619 | -0.044 | [-0.084, -0.005] | 5/13 | worse |
| person | F_s0 − B0_s6000 | FP rate | 6 | 0.000 | 0.167 | -0.167 | [-0.667, +0.000] | 0/1 | CI contains 0 (n = 6: không ổn định) |
| person | F_s1 − ThermalGen | recall | 181 | 0.608 | 0.492 | +0.116 | [+0.017, +0.215] | 47/26 | better |
| person | F_s1 − ThermalGen | FP rate | 6 | 0.333 | 0.000 | +0.333 | [+0.000, +0.667] | 2/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s1 − TherA_NIGHT_darkinit | recall | 181 | 0.608 | 0.354 | +0.254 | [+0.168, +0.339] | 56/10 | better |
| person | F_s1 − TherA_NIGHT_darkinit | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.400] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s1 − TherA_VLM4b_night_darkinit | recall | 181 | 0.608 | 0.597 | +0.011 | [-0.070, +0.092] | 25/23 | CI contains 0 |
| person | F_s1 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.667] | 2/1 | CI contains 0 (n = 6: không ổn định) |
| person | F_s1 − B0_s6000 | recall | 181 | 0.608 | 0.619 | -0.011 | [-0.057, +0.035] | 9/11 | CI contains 0 |
| person | F_s1 − B0_s6000 | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.400] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s2 − ThermalGen | recall | 181 | 0.602 | 0.492 | +0.110 | [+0.010, +0.215] | 47/27 | better |
| person | F_s2 − ThermalGen | FP rate | 6 | 0.333 | 0.000 | +0.333 | [+0.000, +0.667] | 2/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s2 − TherA_NIGHT_darkinit | recall | 181 | 0.602 | 0.354 | +0.249 | [+0.164, +0.337] | 56/11 | better |
| person | F_s2 − TherA_NIGHT_darkinit | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.400] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s2 − TherA_VLM4b_night_darkinit | recall | 181 | 0.602 | 0.597 | +0.006 | [-0.082, +0.088] | 26/25 | CI contains 0 |
| person | F_s2 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | F_s2 − B0_s6000 | recall | 181 | 0.602 | 0.619 | -0.017 | [-0.063, +0.030] | 8/11 | CI contains 0 |
| person | F_s2 − B0_s6000 | FP rate | 6 | 0.333 | 0.167 | +0.167 | [+0.000, +0.400] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s0 − F_s0 | recall | 181 | 0.652 | 0.575 | +0.077 | [+0.019, +0.136] | 23/9 | better |
| person | FV_s0 − F_s0 | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s1 − F_s1 | recall | 181 | 0.680 | 0.608 | +0.072 | [+0.012, +0.133] | 23/10 | better |
| person | FV_s1 − F_s1 | FP rate | 6 | 0.333 | 0.333 | +0.000 | [-0.375, +0.600] | 1/1 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s2 − F_s2 | recall | 181 | 0.669 | 0.602 | +0.066 | [+0.010, +0.125] | 19/7 | better |
| person | FV_s2 − F_s2 | FP rate | 6 | 0.167 | 0.333 | -0.167 | [-0.400, +0.000] | 0/1 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s0 − ThermalGen | recall | 181 | 0.652 | 0.492 | +0.160 | [+0.072, +0.250] | 48/19 | better |
| person | FV_s0 − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s1 − ThermalGen | recall | 181 | 0.680 | 0.492 | +0.188 | [+0.094, +0.283] | 54/20 | better |
| person | FV_s1 − ThermalGen | FP rate | 6 | 0.333 | 0.000 | +0.333 | [+0.000, +1.000] | 2/0 | CI contains 0 (n = 6: không ổn định) |
| person | FV_s2 − ThermalGen | recall | 181 | 0.669 | 0.492 | +0.177 | [+0.093, +0.260] | 49/17 | better |
| person | FV_s2 − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | I1_s6000 − B0_s6000 | recall | 181 | 0.674 | 0.619 | +0.055 | [+0.000, +0.114] | 20/10 | CI contains 0 |
| person | I1_s6000 − B0_s6000 | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| car | F_s0 − ThermalGen | recall | 34 | 0.500 | 0.618 | -0.118 | [-0.333, +0.111] | 9/13 | CI contains 0 |
| car | F_s0 − ThermalGen | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.125, +0.212] | 5/3 | CI contains 0 |
| car | F_s0 − TherA_NIGHT_darkinit | recall | 34 | 0.500 | 0.588 | -0.088 | [-0.344, +0.167] | 8/11 | CI contains 0 |
| car | F_s0 − TherA_NIGHT_darkinit | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.105, +0.191] | 5/3 | CI contains 0 |
| car | F_s0 − TherA_VLM4b_night_darkinit | recall | 34 | 0.500 | 0.706 | -0.206 | [-0.414, +0.000] | 4/11 | CI contains 0 |
| car | F_s0 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.344 | 0.219 | +0.125 | [+0.000, +0.286] | 5/1 | CI contains 0 |
| car | F_s0 − B0_s6000 | recall | 34 | 0.500 | 0.382 | +0.118 | [+0.000, +0.269] | 5/1 | CI contains 0 |
| car | F_s0 − B0_s6000 | FP rate | 32 | 0.344 | 0.312 | +0.031 | [-0.077, +0.138] | 2/1 | CI contains 0 |
| car | F_s1 − ThermalGen | recall | 34 | 0.324 | 0.618 | -0.294 | [-0.514, -0.079] | 7/17 | worse |
| car | F_s1 − ThermalGen | FP rate | 32 | 0.250 | 0.281 | -0.031 | [-0.208, +0.133] | 4/5 | CI contains 0 |
| car | F_s1 − TherA_NIGHT_darkinit | recall | 34 | 0.324 | 0.588 | -0.265 | [-0.500, -0.062] | 4/13 | worse |
| car | F_s1 − TherA_NIGHT_darkinit | FP rate | 32 | 0.250 | 0.281 | -0.031 | [-0.188, +0.100] | 3/4 | CI contains 0 |
| car | F_s1 − TherA_VLM4b_night_darkinit | recall | 34 | 0.324 | 0.706 | -0.382 | [-0.577, -0.207] | 2/15 | worse |
| car | F_s1 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.250 | 0.219 | +0.031 | [-0.128, +0.189] | 3/2 | CI contains 0 |
| car | F_s1 − B0_s6000 | recall | 34 | 0.324 | 0.382 | -0.059 | [-0.184, +0.056] | 1/3 | CI contains 0 |
| car | F_s1 − B0_s6000 | FP rate | 32 | 0.250 | 0.312 | -0.062 | [-0.152, +0.000] | 0/2 | CI contains 0 |
| car | F_s2 − ThermalGen | recall | 34 | 0.412 | 0.618 | -0.206 | [-0.448, +0.026] | 7/14 | CI contains 0 |
| car | F_s2 − ThermalGen | FP rate | 32 | 0.188 | 0.281 | -0.094 | [-0.280, +0.067] | 3/6 | CI contains 0 |
| car | F_s2 − TherA_NIGHT_darkinit | recall | 34 | 0.412 | 0.588 | -0.176 | [-0.417, +0.025] | 5/11 | CI contains 0 |
| car | F_s2 − TherA_NIGHT_darkinit | FP rate | 32 | 0.188 | 0.281 | -0.094 | [-0.250, +0.031] | 1/4 | CI contains 0 |
| car | F_s2 − TherA_VLM4b_night_darkinit | recall | 34 | 0.412 | 0.706 | -0.294 | [-0.515, -0.103] | 3/13 | worse |
| car | F_s2 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.188 | 0.219 | -0.031 | [-0.167, +0.091] | 1/2 | CI contains 0 |
| car | F_s2 − B0_s6000 | recall | 34 | 0.412 | 0.382 | +0.029 | [-0.073, +0.125] | 2/1 | CI contains 0 |
| car | F_s2 − B0_s6000 | FP rate | 32 | 0.188 | 0.312 | -0.125 | [-0.241, -0.026] | 0/4 | better |
| car | FV_s0 − F_s0 | recall | 34 | 0.588 | 0.500 | +0.088 | [-0.086, +0.263] | 6/3 | CI contains 0 |
| car | FV_s0 − F_s0 | FP rate | 32 | 0.344 | 0.344 | +0.000 | [-0.128, +0.120] | 3/3 | CI contains 0 |
| car | FV_s1 − F_s1 | recall | 34 | 0.500 | 0.324 | +0.176 | [+0.031, +0.324] | 7/1 | better |
| car | FV_s1 − F_s1 | FP rate | 32 | 0.312 | 0.250 | +0.062 | [-0.091, +0.205] | 4/2 | CI contains 0 |
| car | FV_s2 − F_s2 | recall | 34 | 0.529 | 0.412 | +0.118 | [-0.031, +0.281] | 6/2 | CI contains 0 |
| car | FV_s2 − F_s2 | FP rate | 32 | 0.375 | 0.188 | +0.188 | [+0.048, +0.333] | 6/0 | worse |
| car | FV_s0 − ThermalGen | recall | 34 | 0.588 | 0.618 | -0.029 | [-0.250, +0.200] | 10/11 | CI contains 0 |
| car | FV_s0 − ThermalGen | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.176, +0.250] | 6/4 | CI contains 0 |
| car | FV_s1 − ThermalGen | recall | 34 | 0.500 | 0.618 | -0.118 | [-0.350, +0.115] | 9/13 | CI contains 0 |
| car | FV_s1 − ThermalGen | FP rate | 32 | 0.312 | 0.281 | +0.031 | [-0.180, +0.200] | 5/4 | CI contains 0 |
| car | FV_s2 − ThermalGen | recall | 34 | 0.529 | 0.618 | -0.088 | [-0.300, +0.121] | 8/11 | CI contains 0 |
| car | FV_s2 − ThermalGen | FP rate | 32 | 0.375 | 0.281 | +0.094 | [-0.111, +0.267] | 6/3 | CI contains 0 |
| car | I1_s6000 − B0_s6000 | recall | 34 | 0.500 | 0.382 | +0.118 | [+0.000, +0.250] | 5/1 | CI contains 0 |
| car | I1_s6000 − B0_s6000 | FP rate | 32 | 0.375 | 0.312 | +0.062 | [-0.107, +0.235] | 4/2 | CI contains 0 |
