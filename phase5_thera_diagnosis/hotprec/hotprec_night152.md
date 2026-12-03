# hot_precision / false_hot_per_img on night152 (n=152, 256 px; GT mean_int 19.4, GT blobs 1333)

Source: `results/night152_hotprec/summary.json` (diag_eval_v2.py P2c; re-eval of existing outputs only).

| model | hot_precision | false_hot_per_img | pooled precision | pred blobs (total) | images without pred blobs | hot_frac | pearson | dists | mef1_stretch | mean_int |
|---|---|---|---|---|---|---|---|---|---|---|
| ThermalGen | 0.631 [0.593,0.667] | 3.250 [2.882,3.632] | 0.630 | 1336 | 0 | 0.585 | 0.568 | 0.195 | 0.640 | 16.975 |
| TherA_NIGHT | 0.536 [0.436,0.640] | 1.349 [0.849,1.901] | 0.507 | 416 | 109 | 0.380 | 0.068 | 0.362 | 0.552 | 78.413 |
| TherA_NIGHT_darkinit | 0.521 [0.491,0.553] | 6.941 [6.276,7.566] | 0.512 | 2161 | 5 | 0.447 | 0.325 | 0.258 | 0.590 | 22.607 |
| TherA_VLM4b_night_darkinit | 0.568 [0.537,0.600] | 5.829 [5.289,6.362] | 0.560 | 2015 | 0 | 0.578 | 0.450 | 0.225 | 0.635 | 15.794 |
| TherA_RAINY | 0.376 [0.349,0.407] | 7.454 [6.947,7.947] | 0.396 | 1875 | 1 | 0.437 | 0.192 | 0.374 | 0.479 | 81.723 |
| BL_RGBgray | 0.495 [0.462,0.529] | 5.270 [4.816,5.704] | 0.502 | 1609 | 2 | 0.322 | 0.103 | 0.294 | 0.418 | 30.111 |
| BL_RGBgray_inv | nan [nan,nan] | 0.000 [0.000,0.000] | nan | 0 | 152 | 0.291 | -0.103 | 0.446 | 0.418 | 224.889 |
| BL_GTmean | nan [nan,nan] | 0.000 [0.000,0.000] | nan | 0 | 152 | 0.000 | nan | 0.625 | 0.000 | 19.000 |

| pair (paired bootstrap 95% CI) | hot_precision | false_hot_per_img | hot_frac | pearson | dists | mef1_stretch |
|---|---|---|---|---|---|---|
| TherA_VLM4b_night_darkinit-TherA_NIGHT_darkinit | +0.051 [+0.018,+0.084] | -1.112 [-1.763,-0.461] | +0.131 [+0.099,+0.166] | +0.126 [+0.102,+0.150] | -0.033 [-0.038,-0.028] | +0.045 [+0.035,+0.055] |
| TherA_VLM4b_night_darkinit-ThermalGen | -0.062 [-0.105,-0.017] | +2.579 [+1.974,+3.145] | -0.007 [-0.052,+0.037] | -0.118 [-0.146,-0.090] | +0.030 [+0.024,+0.037] | -0.005 [-0.020,+0.010] |
| TherA_NIGHT_darkinit-ThermalGen | -0.109 [-0.153,-0.064] | +3.691 [+2.954,+4.401] | -0.138 [-0.183,-0.096] | -0.244 [-0.273,-0.214] | +0.063 [+0.056,+0.070] | -0.050 [-0.068,-0.033] |
