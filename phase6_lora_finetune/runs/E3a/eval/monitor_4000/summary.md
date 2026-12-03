# monitor_4000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.983 [19.763,24.166] | 0.570 [0.515,0.627] | 0.313 [0.278,0.353] | 0.663 [0.583,0.726] | 0.189 [0.171,0.208] | 0.235 [0.222,0.250] | 0.407 [0.342,0.477] | 0.707 [0.665,0.755] | 0.171 [0.140,0.199] | 0.122 [0.096,0.148] | 0.336 [0.293,0.380] | 0.480 [0.380,0.570] | -3.182 [-7.670,1.107] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.480 [0.380,0.570] | 0.439 [0.358,0.515] | 0.570 [0.504,0.628] | 0.613 [0.480,0.745] | 0.351 [0.174,0.516] | 0.058 [0.003,0.114] | 0.702 [0.662,0.742] | 17.763 [15.208,20.642] | 0.100 [0.075,0.124] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.675 [0.615,0.731] | 0.217 [0.202,0.232] | 0.478 [0.414,0.549] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.576 [0.467,0.680] | 4.417 [2.667,6.417] | 0.535 | 114 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
