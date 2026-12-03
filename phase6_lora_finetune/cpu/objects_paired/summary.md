# D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_b0/per_object_v2.csv`.

## night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | B0_s6000 − ThermalGen | recall | 295 | 0.600 | 0.505 | +0.095 | [+0.022, +0.167] | 68/40 | better |
| person | B0_s6000 − ThermalGen | FP rate | 8 | 0.375 | 0.250 | +0.125 | [+0.000, +0.444] | 1/0 | CI contains 0 (n = 8: không ổn định) |
| person | B0_s6000 − TherA_VLM4b_night_darkinit | recall | 295 | 0.600 | 0.580 | +0.020 | [-0.035, +0.080] | 38/32 | CI contains 0 |
| person | B0_s6000 − TherA_VLM4b_night_darkinit | FP rate | 8 | 0.375 | 0.250 | +0.125 | [-0.250, +0.625] | 2/1 | CI contains 0 (n = 8: không ổn định) |
| car | B0_s6000 − ThermalGen | recall | 41 | 0.366 | 0.634 | -0.268 | [-0.452, -0.073] | 8/19 | worse |
| car | B0_s6000 − ThermalGen | FP rate | 51 | 0.235 | 0.216 | +0.020 | [-0.119, +0.156] | 7/6 | CI contains 0 |
| car | B0_s6000 − TherA_VLM4b_night_darkinit | recall | 41 | 0.366 | 0.659 | -0.293 | [-0.450, -0.140] | 2/14 | worse |
| car | B0_s6000 − TherA_VLM4b_night_darkinit | FP rate | 51 | 0.235 | 0.176 | +0.059 | [-0.065, +0.184] | 6/3 | CI contains 0 |

## night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | B0_s6000 − ThermalGen | recall | 181 | 0.619 | 0.492 | +0.127 | [+0.030, +0.222] | 49/26 | better |
| person | B0_s6000 − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| person | B0_s6000 − TherA_VLM4b_night_darkinit | recall | 181 | 0.619 | 0.597 | +0.022 | [-0.054, +0.094] | 24/20 | CI contains 0 |
| person | B0_s6000 − TherA_VLM4b_night_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [-0.385, +0.667] | 1/1 | CI contains 0 (n = 6: không ổn định) |
| car | B0_s6000 − ThermalGen | recall | 34 | 0.382 | 0.618 | -0.235 | [-0.450, +0.000] | 8/16 | CI contains 0 |
| car | B0_s6000 − ThermalGen | FP rate | 32 | 0.312 | 0.281 | +0.031 | [-0.172, +0.207] | 5/4 | CI contains 0 |
| car | B0_s6000 − TherA_VLM4b_night_darkinit | recall | 34 | 0.382 | 0.706 | -0.324 | [-0.500, -0.156] | 2/13 | worse |
| car | B0_s6000 − TherA_VLM4b_night_darkinit | FP rate | 32 | 0.312 | 0.219 | +0.094 | [-0.095, +0.276] | 5/2 | CI contains 0 |
