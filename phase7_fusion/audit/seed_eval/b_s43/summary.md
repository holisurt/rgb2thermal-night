# b_s43  (n=98, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\C1\msrs\ir_all` · RGB `W:\RGB2Thermal\P4\C1\msrs\rgb_all` · manifest `W:\RGB2Thermal\P4\C1\msrs\manifest_night152.json` cond `None` · names-dir `W:\RGB2Thermal\audit\seed_eval\clean98_names`

GT reference: mean_int 18.50 · road_ratio 0.207 · hot blobs 835 in 98/98 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TG_s43 | model | nan | 25.899 [25.206,26.561] | 0.728 [0.710,0.746] | 0.244 [0.232,0.256] | 0.778 [0.759,0.795] | 0.141 [0.135,0.148] | 0.201 [0.193,0.209] | 0.401 [0.364,0.437] | 0.762 [0.743,0.782] | 0.107 [0.096,0.118] | 0.131 [0.121,0.142] | 0.414 [0.399,0.430] | 0.556 [0.522,0.589] | -2.303 [-3.197,-1.420] |
| B_s43 | model | nan | 23.771 [23.216,24.279] | 0.616 [0.601,0.631] | 0.292 [0.281,0.301] | 0.696 [0.682,0.710] | 0.176 [0.171,0.181] | 0.224 [0.218,0.230] | 0.401 [0.371,0.431] | 0.667 [0.649,0.685] | 0.130 [0.119,0.141] | 0.203 [0.190,0.216] | 0.193 [0.179,0.207] | 0.466 [0.437,0.497] | -2.750 [-3.955,-1.600] |
| R2B_s43 | model | nan | 26.684 [25.992,27.354] | 0.737 [0.719,0.754] | 0.242 [0.231,0.253] | 0.795 [0.780,0.809] | 0.133 [0.128,0.139] | 0.204 [0.197,0.212] | 0.424 [0.387,0.460] | 0.757 [0.738,0.775] | 0.104 [0.096,0.113] | 0.139 [0.126,0.153] | 0.378 [0.358,0.397] | 0.603 [0.575,0.631] | -2.306 [-3.199,-1.421] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| TG_s43 | 0.556 [0.522,0.589] | 0.532 [0.497,0.568] | 0.624 [0.602,0.645] | 0.547 [0.499,0.593] | 0.348 [0.288,0.404] | 0.021 [0.004,0.038] | 0.788 [0.775,0.801] | 16.201 [15.119,17.359] | 0.197 [0.182,0.211] |
| B_s43 | 0.466 [0.437,0.497] | 0.381 [0.356,0.406] | 0.630 [0.611,0.648] | 0.567 [0.521,0.611] | 0.323 [0.269,0.379] | 0.033 [0.006,0.063] | 0.695 [0.681,0.709] | 15.754 [14.942,16.547] | 0.163 [0.145,0.180] |
| R2B_s43 | 0.603 [0.575,0.631] | 0.545 [0.516,0.573] | 0.658 [0.639,0.675] | 0.656 [0.614,0.698] | 0.451 [0.396,0.505] | 0.050 [0.030,0.072] | 0.791 [0.777,0.804] | 16.197 [15.117,17.361] | 0.225 [0.207,0.241] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| TG_s43 | 0.743 [0.729,0.757] | 0.185 [0.179,0.191] | 0.432 [0.396,0.468] |
| B_s43 | 0.668 [0.651,0.684] | 0.207 [0.203,0.212] | 0.436 [0.405,0.465] |
| R2B_s43 | 0.735 [0.721,0.750] | 0.180 [0.175,0.184] | 0.490 [0.455,0.523] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| TG_s43 | 0.628 [0.587,0.670] | 3.235 [2.827,3.694] | 0.632 | 861 |
| B_s43 | 0.585 [0.548,0.621] | 5.286 [4.673,5.898] | 0.576 | 1221 |
| R2B_s43 | 0.686 [0.648,0.723] | 3.510 [3.000,4.051] | 0.670 | 1044 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
