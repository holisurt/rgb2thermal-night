# monitor_3000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.370 [19.374,23.466] | 0.583 [0.539,0.629] | 0.318 [0.289,0.351] | 0.654 [0.582,0.711] | 0.195 [0.177,0.214] | 0.231 [0.219,0.244] | 0.394 [0.330,0.466] | 0.711 [0.674,0.749] | 0.177 [0.146,0.211] | 0.112 [0.091,0.135] | 0.338 [0.289,0.387] | 0.511 [0.415,0.600] | 0.891 [-3.610,5.441] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.511 [0.415,0.600] | 0.474 [0.397,0.546] | 0.578 [0.512,0.636] | 0.562 [0.455,0.673] | 0.371 [0.226,0.523] | 0.052 [-0.010,0.123] | 0.690 [0.651,0.727] | 21.836 [18.806,25.036] | 0.112 [0.089,0.134] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.687 [0.630,0.741] | 0.212 [0.198,0.226] | 0.463 [0.397,0.539] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.626 [0.509,0.739] | 3.750 [2.417,5.083] | 0.595 | 111 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
