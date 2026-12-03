# monitor_1500  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.550 [19.532,23.737] | 0.589 [0.545,0.633] | 0.309 [0.281,0.340] | 0.666 [0.600,0.720] | 0.189 [0.172,0.206] | 0.228 [0.212,0.243] | 0.417 [0.355,0.483] | 0.694 [0.659,0.731] | 0.166 [0.137,0.197] | 0.139 [0.120,0.161] | 0.293 [0.241,0.346] | 0.508 [0.422,0.592] | -1.489 [-6.402,3.284] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.508 [0.422,0.592] | 0.459 [0.383,0.530] | 0.586 [0.515,0.648] | 0.632 [0.516,0.752] | 0.397 [0.245,0.544] | 0.034 [-0.034,0.117] | 0.694 [0.659,0.728] | 19.456 [16.661,22.348] | 0.105 [0.082,0.126] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.677 [0.618,0.732] | 0.205 [0.193,0.219] | 0.491 [0.430,0.557] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.605 [0.513,0.691] | 3.583 [2.500,4.750] | 0.590 | 105 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
