# monitor_3000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 17.845 [15.463,20.050] | 0.528 [0.473,0.581] | 0.364 [0.325,0.402] | 0.575 [0.510,0.630] | 0.222 [0.208,0.237] | 0.255 [0.236,0.274] | 0.383 [0.316,0.444] | 0.723 [0.697,0.748] | 0.159 [0.132,0.186] | 0.119 [0.099,0.139] | 0.344 [0.299,0.393] | 0.522 [0.446,0.603] | 16.325 [9.451,24.417] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.522 [0.446,0.603] | 0.473 [0.420,0.530] | 0.559 [0.499,0.617] | 0.660 [0.550,0.762] | 0.460 [0.310,0.617] | 0.056 [0.010,0.102] | 0.629 [0.575,0.680] | 37.270 [29.288,47.106] | 0.173 [0.135,0.217] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.677 [0.625,0.728] | 0.217 [0.203,0.232] | 0.482 [0.416,0.546] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.579 [0.433,0.715] | 3.250 [1.833,4.917] | 0.547 | 86 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
