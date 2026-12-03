# monitor_4000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.834 [19.721,24.031] | 0.579 [0.529,0.630] | 0.313 [0.279,0.351] | 0.670 [0.599,0.729] | 0.189 [0.170,0.208] | 0.230 [0.214,0.247] | 0.408 [0.337,0.484] | 0.719 [0.687,0.754] | 0.169 [0.138,0.198] | 0.112 [0.093,0.132] | 0.341 [0.285,0.395] | 0.513 [0.413,0.606] | -1.113 [-5.639,3.337] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.513 [0.413,0.606] | 0.477 [0.404,0.547] | 0.579 [0.515,0.637] | 0.637 [0.515,0.762] | 0.402 [0.260,0.544] | 0.050 [-0.017,0.131] | 0.707 [0.669,0.744] | 19.831 [17.011,22.803] | 0.106 [0.080,0.133] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.691 [0.631,0.747] | 0.215 [0.199,0.232] | 0.483 [0.414,0.558] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.613 [0.465,0.739] | 3.250 [2.167,4.417] | 0.614 | 101 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
