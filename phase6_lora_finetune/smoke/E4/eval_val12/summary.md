# eval_val12  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.696 [19.523,23.755] | 0.556 [0.502,0.610] | 0.325 [0.294,0.364] | 0.616 [0.539,0.680] | 0.201 [0.185,0.221] | 0.231 [0.217,0.247] | 0.344 [0.275,0.422] | 0.655 [0.619,0.692] | 0.136 [0.109,0.164] | 0.209 [0.187,0.231] | 0.250 [0.217,0.283] | 0.384 [0.285,0.486] | -4.247 [-8.431,-0.229] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.384 [0.285,0.486] | 0.379 [0.291,0.459] | 0.560 [0.486,0.620] | 0.455 [0.309,0.601] | 0.212 [0.060,0.364] | 0.056 [-0.017,0.135] | 0.659 [0.615,0.699] | 16.698 [14.290,19.362] | 0.119 [0.089,0.148] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.641 [0.584,0.695] | 0.218 [0.205,0.232] | 0.382 [0.318,0.458] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.378 [0.279,0.484] | 8.833 [6.665,11.167] | 0.358 | 165 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
