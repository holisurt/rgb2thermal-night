# monitor_3000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.272 [19.306,23.340] | 0.595 [0.551,0.638] | 0.313 [0.285,0.346] | 0.661 [0.593,0.716] | 0.193 [0.175,0.212] | 0.229 [0.216,0.243] | 0.402 [0.328,0.482] | 0.725 [0.693,0.757] | 0.174 [0.144,0.205] | 0.101 [0.083,0.118] | 0.356 [0.307,0.404] | 0.514 [0.410,0.610] | 1.178 [-3.214,5.644] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.514 [0.410,0.610] | 0.476 [0.403,0.546] | 0.579 [0.510,0.638] | 0.607 [0.487,0.733] | 0.385 [0.225,0.540] | 0.057 [-0.010,0.142] | 0.694 [0.653,0.732] | 22.123 [19.217,25.037] | 0.115 [0.089,0.140] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.693 [0.634,0.749] | 0.211 [0.198,0.226] | 0.486 [0.416,0.562] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.633 [0.502,0.752] | 3.833 [2.333,5.250] | 0.596 | 114 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
