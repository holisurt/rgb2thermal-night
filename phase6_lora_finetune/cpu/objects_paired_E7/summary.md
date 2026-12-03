# D9: paired per-object recall / FP rate, night152 and night152-clean (256 px; p6_objects_v2 objects)

recall = P(pred hot | GT hot); FP rate = P(pred hot | GT not hot); Δ = A − B on the SAME objects; 95% CI = cluster
bootstrap over images (2000x). 'better/worse' only if the CI excludes 0 (recall: higher is better; FP rate: lower is better).
disc. = discordant objects (A hot & B not / B hot & A not) within the stratum. Source: `P6/cpu/objects_v2_E7/per_object_v2.csv`.

## night152 (n img = 152)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | E7_s4000 − B0_s6000 | recall | 295 | 0.624 | 0.600 | +0.024 | [-0.021, +0.072] | 29/22 | CI contains 0 |
| person | E7_s4000 − B0_s6000 | FP rate | 8 | 0.250 | 0.375 | -0.125 | [-0.400, +0.000] | 0/1 | CI contains 0 (n = 8: không ổn định) |
| person | E7_s4000 − TherA_NIGHT_darkinit | recall | 295 | 0.624 | 0.386 | +0.237 | [+0.168, +0.308] | 93/23 | better |
| person | E7_s4000 − TherA_NIGHT_darkinit | FP rate | 8 | 0.250 | 0.250 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 8: không ổn định) |
| person | E7_s4000 − ThermalGen | recall | 295 | 0.624 | 0.505 | +0.119 | [+0.054, +0.189] | 66/31 | better |
| person | E7_s4000 − ThermalGen | FP rate | 8 | 0.250 | 0.250 | +0.000 | [-0.375, +0.400] | 1/1 | CI contains 0 (n = 8: không ổn định) |
| car | E7_s4000 − B0_s6000 | recall | 41 | 0.610 | 0.366 | +0.244 | [+0.125, +0.375] | 10/0 | better |
| car | E7_s4000 − B0_s6000 | FP rate | 51 | 0.333 | 0.235 | +0.098 | [-0.036, +0.239] | 8/3 | CI contains 0 |
| car | E7_s4000 − TherA_NIGHT_darkinit | recall | 41 | 0.610 | 0.561 | +0.049 | [-0.180, +0.267] | 11/9 | CI contains 0 |
| car | E7_s4000 − TherA_NIGHT_darkinit | FP rate | 51 | 0.333 | 0.294 | +0.039 | [-0.118, +0.196] | 8/6 | CI contains 0 |
| car | E7_s4000 − ThermalGen | recall | 41 | 0.610 | 0.634 | -0.024 | [-0.206, +0.161] | 10/11 | CI contains 0 |
| car | E7_s4000 − ThermalGen | FP rate | 51 | 0.333 | 0.216 | +0.118 | [-0.038, +0.268] | 11/5 | CI contains 0 |

## night152-clean (n img = 98)

| class | A − B | metric | n obj | A | B | Δ | 95% CI | disc. A+/B+ | đọc |
|---|---|---|---|---|---|---|---|---|---|
| person | E7_s4000 − B0_s6000 | recall | 181 | 0.608 | 0.619 | -0.011 | [-0.073, +0.054] | 17/19 | CI contains 0 |
| person | E7_s4000 − B0_s6000 | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | E7_s4000 − TherA_NIGHT_darkinit | recall | 181 | 0.608 | 0.354 | +0.254 | [+0.162, +0.346] | 60/14 | better |
| person | E7_s4000 − TherA_NIGHT_darkinit | FP rate | 6 | 0.167 | 0.167 | +0.000 | [+0.000, +0.000] | 0/0 | CI contains 0 (n = 6: không ổn định) |
| person | E7_s4000 − ThermalGen | recall | 181 | 0.608 | 0.492 | +0.116 | [+0.024, +0.211] | 44/23 | better |
| person | E7_s4000 − ThermalGen | FP rate | 6 | 0.167 | 0.000 | +0.167 | [+0.000, +0.667] | 1/0 | CI contains 0 (n = 6: không ổn định) |
| car | E7_s4000 − B0_s6000 | recall | 34 | 0.618 | 0.382 | +0.235 | [+0.108, +0.364] | 8/0 | better |
| car | E7_s4000 − B0_s6000 | FP rate | 32 | 0.344 | 0.312 | +0.031 | [-0.107, +0.167] | 3/2 | CI contains 0 |
| car | E7_s4000 − TherA_NIGHT_darkinit | recall | 34 | 0.618 | 0.588 | +0.029 | [-0.226, +0.273] | 9/8 | CI contains 0 |
| car | E7_s4000 − TherA_NIGHT_darkinit | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.103, +0.194] | 4/2 | CI contains 0 |
| car | E7_s4000 − ThermalGen | recall | 34 | 0.618 | 0.618 | +0.000 | [-0.229, +0.211] | 10/10 | CI contains 0 |
| car | E7_s4000 − ThermalGen | FP rate | 32 | 0.344 | 0.281 | +0.062 | [-0.120, +0.222] | 5/3 | CI contains 0 |
