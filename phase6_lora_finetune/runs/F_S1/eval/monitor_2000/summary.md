# monitor_2000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.361 [19.548,23.439] | 0.602 [0.561,0.644] | 0.303 [0.278,0.332] | 0.670 [0.613,0.717] | 0.190 [0.175,0.204] | 0.220 [0.209,0.230] | 0.426 [0.358,0.497] | 0.716 [0.673,0.760] | 0.173 [0.139,0.206] | 0.111 [0.087,0.137] | 0.347 [0.302,0.391] | 0.534 [0.461,0.607] | 1.343 [-3.255,5.956] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.534 [0.461,0.607] | 0.468 [0.398,0.526] | 0.595 [0.530,0.652] | 0.607 [0.482,0.726] | 0.396 [0.243,0.540] | 0.041 [-0.015,0.102] | 0.698 [0.661,0.736] | 22.288 [18.862,25.975] | 0.130 [0.096,0.162] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.687 [0.630,0.741] | 0.204 [0.192,0.217] | 0.495 [0.427,0.569] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.629 [0.494,0.769] | 4.167 [2.167,6.500] | 0.554 | 112 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
