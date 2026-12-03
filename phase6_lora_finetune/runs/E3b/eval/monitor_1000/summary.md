# monitor_1000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.508 [19.711,23.358] | 0.590 [0.537,0.639] | 0.312 [0.278,0.351] | 0.658 [0.584,0.719] | 0.191 [0.175,0.205] | 0.229 [0.215,0.244] | 0.414 [0.347,0.485] | 0.706 [0.668,0.750] | 0.167 [0.133,0.199] | 0.127 [0.103,0.154] | 0.356 [0.307,0.407] | 0.481 [0.382,0.571] | -2.581 [-7.005,1.747] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.481 [0.382,0.571] | 0.406 [0.305,0.496] | 0.551 [0.504,0.598] | 0.569 [0.467,0.683] | 0.339 [0.190,0.479] | 0.002 [-0.060,0.059] | 0.709 [0.672,0.745] | 18.364 [15.775,21.227] | 0.108 [0.075,0.142] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.675 [0.613,0.733] | 0.207 [0.194,0.223] | 0.465 [0.402,0.534] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.546 [0.441,0.648] | 4.500 [3.167,6.250] | 0.534 | 116 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
