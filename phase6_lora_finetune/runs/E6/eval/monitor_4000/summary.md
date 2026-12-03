# monitor_4000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.746 [20.044,23.607] | 0.567 [0.520,0.616] | 0.306 [0.279,0.336] | 0.683 [0.634,0.727] | 0.194 [0.179,0.208] | 0.226 [0.216,0.236] | 0.436 [0.367,0.505] | 0.700 [0.661,0.739] | 0.165 [0.133,0.199] | 0.136 [0.106,0.168] | 0.313 [0.266,0.356] | 0.558 [0.494,0.630] | -0.790 [-3.966,2.475] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.558 [0.494,0.630] | 0.454 [0.350,0.543] | 0.589 [0.542,0.633] | 0.615 [0.481,0.741] | 0.421 [0.266,0.559] | 0.042 [-0.007,0.096] | 0.693 [0.652,0.732] | 20.155 [16.807,23.640] | 0.091 [0.068,0.114] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.691 [0.635,0.743] | 0.209 [0.199,0.219] | 0.498 [0.429,0.570] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.633 [0.562,0.703] | 3.583 [2.333,5.167] | 0.629 | 116 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
