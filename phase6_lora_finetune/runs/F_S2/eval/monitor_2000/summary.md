# monitor_2000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.764 [19.564,23.987] | 0.578 [0.528,0.630] | 0.316 [0.281,0.356] | 0.658 [0.581,0.722] | 0.191 [0.173,0.211] | 0.235 [0.220,0.251] | 0.402 [0.334,0.480] | 0.704 [0.666,0.746] | 0.167 [0.133,0.198] | 0.130 [0.100,0.156] | 0.364 [0.310,0.419] | 0.478 [0.371,0.575] | -1.182 [-5.108,2.853] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.478 [0.371,0.575] | 0.448 [0.378,0.519] | 0.572 [0.508,0.627] | 0.546 [0.425,0.671] | 0.301 [0.131,0.466] | 0.013 [-0.017,0.050] | 0.700 [0.658,0.739] | 19.763 [16.731,23.125] | 0.111 [0.080,0.146] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.685 [0.625,0.741] | 0.222 [0.204,0.240] | 0.453 [0.379,0.536] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.600 [0.430,0.759] | 4.000 [2.083,6.250] | 0.543 | 105 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
