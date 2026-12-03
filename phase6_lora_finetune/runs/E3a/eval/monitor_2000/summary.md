# monitor_2000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 22.309 [20.030,24.585] | 0.592 [0.532,0.651] | 0.309 [0.269,0.353] | 0.676 [0.597,0.742] | 0.186 [0.168,0.206] | 0.234 [0.217,0.251] | 0.409 [0.341,0.477] | 0.720 [0.683,0.763] | 0.178 [0.147,0.207] | 0.102 [0.082,0.123] | 0.372 [0.331,0.419] | 0.498 [0.397,0.587] | -3.792 [-8.315,0.458] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.498 [0.397,0.587] | 0.449 [0.364,0.525] | 0.562 [0.494,0.624] | 0.562 [0.405,0.699] | 0.375 [0.200,0.546] | 0.091 [0.030,0.162] | 0.713 [0.675,0.751] | 17.153 [14.974,19.659] | 0.104 [0.078,0.128] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.678 [0.617,0.735] | 0.214 [0.199,0.229] | 0.478 [0.410,0.550] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.536 [0.420,0.632] | 4.917 [3.417,6.667] | 0.520 | 123 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
