# monitor_3000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.368 [19.371,23.414] | 0.574 [0.530,0.622] | 0.322 [0.292,0.354] | 0.651 [0.581,0.707] | 0.196 [0.177,0.215] | 0.234 [0.221,0.247] | 0.391 [0.327,0.463] | 0.712 [0.675,0.753] | 0.170 [0.139,0.200] | 0.118 [0.091,0.149] | 0.323 [0.276,0.372] | 0.501 [0.401,0.593] | 0.771 [-3.624,5.054] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.501 [0.401,0.593] | 0.475 [0.401,0.545] | 0.580 [0.513,0.638] | 0.559 [0.449,0.673] | 0.342 [0.185,0.497] | 0.046 [-0.024,0.131] | 0.683 [0.641,0.723] | 21.716 [18.955,24.613] | 0.107 [0.084,0.131] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.686 [0.627,0.741] | 0.215 [0.201,0.230] | 0.467 [0.405,0.541] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.598 [0.473,0.719] | 3.833 [2.250,5.750] | 0.545 | 101 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
