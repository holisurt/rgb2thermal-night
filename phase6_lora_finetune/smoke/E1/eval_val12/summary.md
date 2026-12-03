# eval_val12  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.481 [19.422,23.436] | 0.562 [0.510,0.613] | 0.327 [0.298,0.363] | 0.612 [0.535,0.674] | 0.204 [0.189,0.222] | 0.233 [0.220,0.247] | 0.345 [0.278,0.419] | 0.659 [0.625,0.692] | 0.136 [0.110,0.162] | 0.205 [0.187,0.223] | 0.241 [0.207,0.276] | 0.385 [0.285,0.486] | -3.255 [-7.479,0.774] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.385 [0.285,0.486] | 0.391 [0.306,0.470] | 0.560 [0.488,0.619] | 0.555 [0.423,0.687] | 0.238 [0.077,0.387] | 0.069 [-0.004,0.147] | 0.649 [0.605,0.688] | 17.690 [15.263,20.254] | 0.118 [0.091,0.147] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.638 [0.581,0.692] | 0.219 [0.206,0.235] | 0.387 [0.324,0.460] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.394 [0.284,0.502] | 8.167 [6.000,10.419] | 0.384 | 159 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
