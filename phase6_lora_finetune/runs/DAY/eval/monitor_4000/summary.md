# monitor_4000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.668 [19.602,23.569] | 0.600 [0.530,0.662] | 0.352 [0.309,0.400] | 0.608 [0.531,0.677] | 0.199 [0.182,0.218] | 0.254 [0.230,0.279] | 0.331 [0.253,0.414] | 0.748 [0.710,0.786] | 0.191 [0.151,0.227] | 0.061 [0.040,0.083] | 0.506 [0.454,0.563] | 0.361 [0.264,0.470] | -1.884 [-6.259,2.237] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.361 [0.264,0.470] | 0.223 [0.105,0.327] | 0.500 [0.432,0.562] | 0.438 [0.287,0.598] | 0.213 [0.004,0.423] | 0.216 [0.162,0.277] | 0.705 [0.669,0.741] | 19.061 [16.895,21.417] | 0.161 [0.107,0.223] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.582 [0.501,0.657] | 0.244 [0.225,0.263] | 0.372 [0.279,0.468] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.589 [0.497,0.687] | 4.333 [2.917,5.833] | 0.559 | 118 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
