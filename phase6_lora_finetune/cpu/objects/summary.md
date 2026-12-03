# Per-object metrics night152 (256 px, MSRS Segmentation_labels, C1 crop) — objects >= 15 px

hit = object locally hotter than its 15x15 ring in the prediction (z > 0.25, hot_frac rule); GT hit rate shown as reference.
CI = bootstrap over objects (objects of one image are not independent -> CI optimistic).

| class | n obj | GT hit | model | hit rate | MAE in obj | abs dz |
|---|---|---|---|---|---|---|
| car | 92 | 0.446 | ThermalGen | 0.402 [0.293, 0.500] | 24.066 [19.635, 29.010] | 0.259 [0.221, 0.299] |
| car | 92 | 0.446 | TherA_NIGHT | 0.250 [0.163, 0.348] | 57.657 [52.529, 62.797] | 0.389 [0.322, 0.456] |
| car | 92 | 0.446 | TherA_NIGHT_darkinit | 0.413 [0.315, 0.522] | 43.946 [36.137, 51.679] | 0.391 [0.326, 0.457] |
| car | 92 | 0.446 | TherA_VLM4b_night_darkinit | 0.391 [0.293, 0.500] | 33.926 [27.276, 41.049] | 0.309 [0.257, 0.364] |
| person | 303 | 0.974 | ThermalGen | 0.498 [0.439, 0.558] | 62.301 [58.198, 66.645] | 0.837 [0.776, 0.899] |
| person | 303 | 0.974 | TherA_NIGHT | 0.284 [0.228, 0.337] | 62.208 [59.105, 65.512] | 1.021 [0.966, 1.080] |
| person | 303 | 0.974 | TherA_NIGHT_darkinit | 0.383 [0.330, 0.439] | 70.298 [66.336, 74.436] | 0.938 [0.883, 0.996] |
| person | 303 | 0.974 | TherA_VLM4b_night_darkinit | 0.571 [0.515, 0.627] | 67.668 [63.754, 72.208] | 0.771 [0.709, 0.835] |
| bike | 67 | 0.075 | ThermalGen | 0.164 [0.090, 0.254] | 18.035 [13.813, 22.854] | 0.264 [0.203, 0.335] |
| bike | 67 | 0.075 | TherA_NIGHT | 0.104 [0.045, 0.179] | 48.144 [42.561, 53.655] | 0.305 [0.244, 0.372] |
| bike | 67 | 0.075 | TherA_NIGHT_darkinit | 0.179 [0.090, 0.269] | 22.904 [19.035, 26.924] | 0.320 [0.252, 0.401] |
| bike | 67 | 0.075 | TherA_VLM4b_night_darkinit | 0.224 [0.134, 0.328] | 21.672 [17.877, 26.058] | 0.324 [0.264, 0.392] |