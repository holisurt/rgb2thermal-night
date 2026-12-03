# monitor_4000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 18.857 [16.236,21.371] | 0.555 [0.494,0.611] | 0.343 [0.308,0.379] | 0.602 [0.532,0.663] | 0.211 [0.193,0.230] | 0.245 [0.230,0.260] | 0.393 [0.328,0.455] | 0.734 [0.708,0.762] | 0.154 [0.126,0.183] | 0.112 [0.092,0.135] | 0.366 [0.312,0.424] | 0.524 [0.445,0.604] | 13.762 [6.674,22.371] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.524 [0.445,0.604] | 0.471 [0.410,0.533] | 0.558 [0.494,0.619] | 0.619 [0.502,0.730] | 0.429 [0.269,0.595] | 0.048 [0.001,0.096] | 0.648 [0.590,0.699] | 34.706 [26.300,45.310] | 0.183 [0.142,0.227] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.681 [0.629,0.730] | 0.215 [0.202,0.230] | 0.495 [0.429,0.555] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.547 [0.386,0.685] | 3.750 [2.165,5.417] | 0.500 | 90 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
