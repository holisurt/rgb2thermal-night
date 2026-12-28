# repro_eval20  (n=20, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\C1\msrs\ir_all` · RGB `W:\RGB2Thermal\P4\C1\msrs\rgb_all` · manifest `W:\RGB2Thermal\P4\C1\msrs\manifest_night152.json` cond `None` · names-dir `W:\RGB2Thermal\audit\a3c_names`

GT reference: mean_int 16.19 · road_ratio 0.170 · hot blobs 193 in 20/20 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ThermalGen | model | nan | 26.705 [25.404,28.164] | 0.785 [0.749,0.819] | 0.193 [0.169,0.220] | 0.837 [0.803,0.866] | 0.125 [0.113,0.138] | 0.183 [0.170,0.197] | 0.506 [0.423,0.578] | 0.831 [0.797,0.860] | 0.067 [0.052,0.086] | 0.102 [0.086,0.120] | 0.365 [0.329,0.402] | 0.637 [0.587,0.680] | -2.286 [-4.225,-0.564] |
| TherA_NIGHT_darkinit | model | nan | 21.508 [19.547,23.160] | 0.582 [0.531,0.625] | 0.340 [0.305,0.384] | 0.632 [0.586,0.675] | 0.198 [0.187,0.209] | 0.258 [0.239,0.278] | 0.355 [0.311,0.404] | 0.717 [0.692,0.741] | 0.108 [0.094,0.121] | 0.175 [0.152,0.196] | 0.277 [0.205,0.373] | 0.356 [0.273,0.434] | 6.888 [0.988,14.992] |
| TherA_VLM4b_night_darkinit | model | nan | 24.207 [23.178,25.293] | 0.662 [0.633,0.689] | 0.264 [0.247,0.281] | 0.725 [0.693,0.755] | 0.169 [0.160,0.178] | 0.219 [0.206,0.230] | 0.447 [0.382,0.509] | 0.697 [0.666,0.725] | 0.110 [0.095,0.124] | 0.193 [0.172,0.217] | 0.190 [0.157,0.230] | 0.503 [0.431,0.572] | -1.590 [-3.505,0.170] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| ThermalGen | 0.637 [0.587,0.680] | 0.627 [0.553,0.690] | 0.682 [0.640,0.717] | 0.639 [0.535,0.734] | 0.451 [0.306,0.579] | 0.018 [-0.008,0.050] | 0.817 [0.798,0.837] | 13.899 [12.841,15.187] | 0.166 [0.132,0.202] |
| TherA_NIGHT_darkinit | 0.356 [0.273,0.434] | 0.282 [0.227,0.338] | 0.559 [0.519,0.598] | 0.486 [0.391,0.573] | 0.296 [0.202,0.390] | 0.062 [-0.013,0.149] | 0.679 [0.645,0.711] | 23.074 [17.323,30.957] | 0.196 [0.124,0.297] |
| TherA_VLM4b_night_darkinit | 0.503 [0.431,0.572] | 0.387 [0.340,0.436] | 0.630 [0.591,0.664] | 0.597 [0.496,0.688] | 0.387 [0.251,0.523] | 0.072 [-0.003,0.153] | 0.716 [0.691,0.742] | 14.595 [13.454,15.716] | 0.134 [0.099,0.174] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| ThermalGen | 0.804 [0.777,0.829] | 0.169 [0.156,0.182] | 0.549 [0.475,0.611] |
| TherA_NIGHT_darkinit | 0.682 [0.651,0.711] | 0.232 [0.220,0.245] | 0.382 [0.333,0.438] |
| TherA_VLM4b_night_darkinit | 0.712 [0.679,0.742] | 0.202 [0.192,0.213] | 0.487 [0.429,0.541] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| ThermalGen | 0.689 [0.592,0.784] | 2.750 [1.800,3.800] | 0.676 | 170 |
| TherA_NIGHT_darkinit | 0.549 [0.458,0.637] | 5.400 [3.750,7.101] | 0.536 | 233 |
| TherA_VLM4b_night_darkinit | 0.624 [0.513,0.728] | 4.450 [3.150,5.950] | 0.623 | 236 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
