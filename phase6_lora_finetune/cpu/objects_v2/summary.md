# Per-object v2 (TP/FP/FN/TN of the hot state) night152 (256 px, objects >= 15 px, hot = z > 0.25)

GT hot = object hotter than its 15x15 ring in GT (z_GT > 0.25); pred hot likewise in the prediction. Positive = GT hot.
acc = (TP+TN)/n; precision = TP/(TP+FP); recall = TP/(TP+FN) (= old hit rate restricted to GT-hot objects); F1.
95% CI = cluster bootstrap over images (1000x). bike has very few GT-hot objects -> precision/recall/F1 unstable.

## night152 (n img = 152)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 92 | 41 | 26 | 11 | 15 | 40 | 0.717 | 0.703 | 0.634 | 0.667 [0.535, 0.782] |
| car | TherA_NIGHT | 92 | 41 | 16 | 7 | 25 | 44 | 0.652 | 0.696 | 0.390 | 0.500 [0.321, 0.659] |
| car | TherA_NIGHT_darkinit | 92 | 41 | 23 | 15 | 18 | 36 | 0.641 | 0.605 | 0.561 | 0.582 [0.451, 0.690] |
| car | TherA_VLM4b_night_darkinit | 92 | 41 | 27 | 9 | 14 | 42 | 0.750 | 0.750 | 0.659 | 0.701 [0.585, 0.800] |
| person | ThermalGen | 303 | 295 | 149 | 2 | 146 | 6 | 0.512 | 0.987 | 0.505 | 0.668 [0.613, 0.717] |
| person | TherA_NIGHT | 303 | 295 | 84 | 2 | 211 | 6 | 0.297 | 0.977 | 0.285 | 0.441 [0.369, 0.508] |
| person | TherA_NIGHT_darkinit | 303 | 295 | 114 | 2 | 181 | 6 | 0.396 | 0.983 | 0.386 | 0.555 [0.482, 0.620] |
| person | TherA_VLM4b_night_darkinit | 303 | 295 | 171 | 2 | 124 | 6 | 0.584 | 0.988 | 0.580 | 0.731 [0.685, 0.778] |
| bike | ThermalGen | 67 | 5 | 2 | 9 | 3 | 53 | 0.821 | 0.182 | 0.400 | 0.250 [0.000, 0.526] |
| bike | TherA_NIGHT | 67 | 5 | 3 | 4 | 2 | 58 | 0.910 | 0.429 | 0.600 | 0.500 [0.000, 0.800] |
| bike | TherA_NIGHT_darkinit | 67 | 5 | 3 | 9 | 2 | 53 | 0.836 | 0.250 | 0.600 | 0.353 [0.000, 0.667] |
| bike | TherA_VLM4b_night_darkinit | 67 | 5 | 3 | 12 | 2 | 50 | 0.791 | 0.200 | 0.600 | 0.300 [0.000, 0.522] |

## night152-clean (n img = 98)

| class | model | n obj | GT hot | TP | FP | FN | TN | accuracy | precision | recall | F1 [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| car | ThermalGen | 66 | 34 | 21 | 9 | 13 | 23 | 0.667 | 0.700 | 0.618 | 0.656 [0.507, 0.781] |
| car | TherA_NIGHT | 66 | 34 | 15 | 3 | 19 | 29 | 0.667 | 0.833 | 0.441 | 0.577 [0.381, 0.727] |
| car | TherA_NIGHT_darkinit | 66 | 34 | 20 | 9 | 14 | 23 | 0.652 | 0.690 | 0.588 | 0.635 [0.491, 0.754] |
| car | TherA_VLM4b_night_darkinit | 66 | 34 | 24 | 7 | 10 | 25 | 0.742 | 0.774 | 0.706 | 0.738 [0.615, 0.845] |
| person | ThermalGen | 187 | 181 | 89 | 0 | 92 | 6 | 0.508 | 1.000 | 0.492 | 0.659 [0.591, 0.722] |
| person | TherA_NIGHT | 187 | 181 | 48 | 1 | 133 | 5 | 0.283 | 0.980 | 0.265 | 0.417 [0.327, 0.500] |
| person | TherA_NIGHT_darkinit | 187 | 181 | 64 | 1 | 117 | 5 | 0.369 | 0.985 | 0.354 | 0.520 [0.426, 0.604] |
| person | TherA_VLM4b_night_darkinit | 187 | 181 | 108 | 1 | 73 | 5 | 0.604 | 0.991 | 0.597 | 0.745 [0.694, 0.794] |
| bike | ThermalGen | 39 | 3 | 1 | 5 | 2 | 31 | 0.821 | 0.167 | 0.333 | 0.222 [0.000, 0.600] |
| bike | TherA_NIGHT | 39 | 3 | 2 | 2 | 1 | 34 | 0.923 | 0.500 | 0.667 | 0.571 [0.000, 1.000] |
| bike | TherA_NIGHT_darkinit | 39 | 3 | 2 | 5 | 1 | 31 | 0.846 | 0.286 | 0.667 | 0.400 [0.000, 0.750] |
| bike | TherA_VLM4b_night_darkinit | 39 | 3 | 2 | 7 | 1 | 29 | 0.795 | 0.222 | 0.667 | 0.333 [0.000, 0.625] |
