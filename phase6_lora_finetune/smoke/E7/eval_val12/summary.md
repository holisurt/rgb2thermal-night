# eval_val12  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 19.780 [18.777,20.605] | 0.490 [0.472,0.511] | 0.372 [0.349,0.399] | 0.549 [0.428,0.642] | 0.211 [0.201,0.222] | 0.259 [0.244,0.274] | 0.336 [0.274,0.400] | 0.758 [0.716,0.796] | 0.139 [0.104,0.174] | 0.103 [0.084,0.122] | 0.452 [0.403,0.509] | 0.265 [0.152,0.386] | 10.650 [5.756,15.062] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.265 [0.152,0.386] | 0.169 [0.060,0.282] | 0.552 [0.497,0.600] | 0.456 [0.340,0.591] | 0.230 [0.038,0.450] | 0.254 [0.168,0.347] | 0.626 [0.575,0.670] | 31.594 [30.024,33.112] | 0.322 [0.269,0.368] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.587 [0.530,0.642] | 0.237 [0.223,0.253] | 0.385 [0.322,0.454] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.495 [0.378,0.634] | 8.417 [5.583,11.083] | 0.460 | 187 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
