# step0_check  (n=152, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\C1\msrs\ir_all` · RGB `W:\RGB2Thermal\P4\C1\msrs\rgb_all` · manifest `W:\RGB2Thermal\P4\C1\msrs\manifest_night152.json` cond `None` · names-dir `None`

GT reference: mean_int 19.36 · road_ratio 0.218 · hot blobs 1333 in 152/152 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ThermalGen | model | nan | 25.801 [25.291,26.344] | 0.734 [0.720,0.748] | 0.240 [0.230,0.250] | 0.788 [0.774,0.803] | 0.139 [0.134,0.144] | 0.195 [0.189,0.201] | 0.429 [0.397,0.462] | 0.783 [0.767,0.798] | 0.097 [0.089,0.106] | 0.120 [0.111,0.128] | 0.415 [0.401,0.430] | 0.568 [0.540,0.595] | -2.386 [-3.122,-1.657] |
| TherA_NIGHT_darkinit | model | nan | 21.378 [20.838,21.877] | 0.547 [0.530,0.562] | 0.355 [0.344,0.367] | 0.601 [0.586,0.616] | 0.208 [0.204,0.212] | 0.258 [0.252,0.264] | 0.314 [0.293,0.335] | 0.669 [0.655,0.684] | 0.126 [0.118,0.134] | 0.204 [0.193,0.216] | 0.252 [0.233,0.272] | 0.325 [0.297,0.354] | 3.246 [1.170,5.481] |
| TherA_VLM4b_night_darkinit | model | nan | 23.572 [23.153,24.013] | 0.608 [0.595,0.621] | 0.296 [0.289,0.304] | 0.690 [0.679,0.703] | 0.177 [0.173,0.181] | 0.225 [0.221,0.230] | 0.408 [0.385,0.431] | 0.667 [0.653,0.681] | 0.130 [0.122,0.138] | 0.203 [0.192,0.213] | 0.204 [0.190,0.220] | 0.450 [0.428,0.473] | -3.566 [-4.644,-2.514] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| ThermalGen | 0.568 [0.540,0.595] | 0.571 [0.542,0.599] | 0.640 [0.624,0.656] | 0.585 [0.546,0.625] | 0.410 [0.361,0.459] | 0.022 [0.008,0.035] | 0.786 [0.776,0.797] | 16.975 [16.036,17.935] | 0.205 [0.192,0.218] |
| TherA_NIGHT_darkinit | 0.325 [0.297,0.354] | 0.301 [0.275,0.329] | 0.590 [0.574,0.606] | 0.447 [0.412,0.482] | 0.220 [0.183,0.259] | 0.093 [0.065,0.124] | 0.638 [0.626,0.650] | 22.607 [20.851,24.683] | 0.203 [0.181,0.227] |
| TherA_VLM4b_night_darkinit | 0.450 [0.428,0.473] | 0.375 [0.354,0.395] | 0.635 [0.620,0.648] | 0.578 [0.543,0.611] | 0.327 [0.290,0.365] | 0.039 [0.016,0.064] | 0.686 [0.675,0.698] | 15.794 [15.132,16.436] | 0.167 [0.153,0.180] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| ThermalGen | 0.745 [0.734,0.758] | 0.181 [0.176,0.186] | 0.461 [0.431,0.492] |
| TherA_NIGHT_darkinit | 0.632 [0.617,0.646] | 0.235 [0.230,0.240] | 0.341 [0.319,0.364] |
| TherA_VLM4b_night_darkinit | 0.651 [0.636,0.666] | 0.209 [0.206,0.213] | 0.435 [0.413,0.456] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| ThermalGen | 0.631 [0.593,0.667] | 3.250 [2.882,3.632] | 0.630 | 1336 |
| TherA_NIGHT_darkinit | 0.521 [0.491,0.553] | 6.941 [6.276,7.566] | 0.512 | 2161 |
| TherA_VLM4b_night_darkinit | 0.568 [0.537,0.600] | 5.829 [5.289,6.362] | 0.560 | 2015 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
