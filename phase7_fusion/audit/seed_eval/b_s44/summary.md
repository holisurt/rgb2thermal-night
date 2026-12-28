# b_s44  (n=98, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\C1\msrs\ir_all` · RGB `W:\RGB2Thermal\P4\C1\msrs\rgb_all` · manifest `W:\RGB2Thermal\P4\C1\msrs\manifest_night152.json` cond `None` · names-dir `W:\RGB2Thermal\audit\seed_eval\clean98_names`

GT reference: mean_int 18.50 · road_ratio 0.207 · hot blobs 835 in 98/98 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TG_s44 | model | nan | 25.832 [25.156,26.528] | 0.726 [0.707,0.743] | 0.246 [0.233,0.259] | 0.776 [0.757,0.794] | 0.142 [0.136,0.148] | 0.202 [0.194,0.210] | 0.400 [0.364,0.435] | 0.763 [0.743,0.782] | 0.107 [0.097,0.118] | 0.129 [0.118,0.141] | 0.416 [0.401,0.432] | 0.551 [0.516,0.584] | -2.317 [-3.251,-1.375] |
| B_s44 | model | nan | 23.798 [23.194,24.357] | 0.615 [0.598,0.631] | 0.291 [0.281,0.301] | 0.697 [0.682,0.712] | 0.175 [0.170,0.181] | 0.225 [0.219,0.231] | 0.402 [0.371,0.433] | 0.669 [0.651,0.687] | 0.130 [0.119,0.141] | 0.201 [0.189,0.215] | 0.198 [0.183,0.215] | 0.463 [0.433,0.495] | -2.969 [-4.230,-1.714] |
| R2B_s44 | model | nan | 26.597 [25.903,27.294] | 0.734 [0.716,0.752] | 0.244 [0.233,0.256] | 0.792 [0.777,0.808] | 0.134 [0.128,0.140] | 0.205 [0.198,0.212] | 0.428 [0.390,0.464] | 0.759 [0.740,0.777] | 0.103 [0.094,0.112] | 0.138 [0.125,0.152] | 0.378 [0.358,0.399] | 0.597 [0.566,0.626] | -2.319 [-3.252,-1.374] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| TG_s44 | 0.551 [0.516,0.584] | 0.528 [0.491,0.563] | 0.622 [0.600,0.642] | 0.554 [0.502,0.603] | 0.368 [0.308,0.423] | 0.028 [0.008,0.048] | 0.788 [0.775,0.801] | 16.186 [15.111,17.316] | 0.197 [0.183,0.211] |
| B_s44 | 0.463 [0.433,0.495] | 0.383 [0.359,0.408] | 0.627 [0.607,0.645] | 0.564 [0.515,0.608] | 0.328 [0.275,0.381] | 0.030 [0.002,0.060] | 0.697 [0.683,0.712] | 15.534 [14.702,16.405] | 0.161 [0.145,0.178] |
| R2B_s44 | 0.597 [0.566,0.626] | 0.542 [0.513,0.570] | 0.656 [0.636,0.672] | 0.645 [0.595,0.689] | 0.448 [0.395,0.501] | 0.053 [0.031,0.077] | 0.791 [0.777,0.804] | 16.185 [15.111,17.313] | 0.223 [0.206,0.239] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| TG_s44 | 0.742 [0.727,0.756] | 0.187 [0.181,0.193] | 0.433 [0.398,0.467] |
| B_s44 | 0.668 [0.652,0.685] | 0.207 [0.202,0.212] | 0.433 [0.401,0.461] |
| R2B_s44 | 0.735 [0.720,0.749] | 0.181 [0.177,0.186] | 0.487 [0.453,0.518] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| TG_s44 | 0.637 [0.595,0.679] | 3.051 [2.684,3.449] | 0.644 | 839 |
| B_s44 | 0.605 [0.570,0.640] | 5.092 [4.510,5.663] | 0.589 | 1214 |
| R2B_s44 | 0.683 [0.643,0.723] | 3.459 [2.918,4.010] | 0.672 | 1032 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
