# monitor_4000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.889 [19.753,24.127] | 0.585 [0.535,0.636] | 0.313 [0.279,0.351] | 0.670 [0.596,0.732] | 0.190 [0.171,0.208] | 0.230 [0.216,0.245] | 0.409 [0.341,0.482] | 0.714 [0.674,0.755] | 0.173 [0.141,0.207] | 0.113 [0.088,0.141] | 0.340 [0.286,0.394] | 0.511 [0.414,0.601] | -1.393 [-5.892,3.019] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.511 [0.414,0.601] | 0.467 [0.384,0.545] | 0.575 [0.511,0.633] | 0.614 [0.477,0.747] | 0.384 [0.237,0.529] | 0.050 [-0.012,0.120] | 0.705 [0.667,0.743] | 19.551 [16.654,22.693] | 0.108 [0.084,0.131] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.686 [0.626,0.742] | 0.214 [0.199,0.230] | 0.481 [0.418,0.553] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.695 [0.580,0.798] | 2.750 [1.667,3.917] | 0.680 | 103 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
