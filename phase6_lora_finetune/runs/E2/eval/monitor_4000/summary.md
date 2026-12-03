# monitor_4000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.821 [19.714,23.962] | 0.572 [0.522,0.624] | 0.318 [0.284,0.356] | 0.664 [0.592,0.723] | 0.191 [0.173,0.210] | 0.232 [0.218,0.247] | 0.403 [0.335,0.479] | 0.713 [0.677,0.753] | 0.165 [0.136,0.195] | 0.122 [0.093,0.154] | 0.330 [0.281,0.383] | 0.503 [0.401,0.595] | -1.346 [-5.695,2.869] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.503 [0.401,0.595] | 0.467 [0.389,0.541] | 0.576 [0.511,0.634] | 0.588 [0.454,0.731] | 0.356 [0.191,0.514] | 0.050 [-0.019,0.134] | 0.696 [0.654,0.736] | 19.598 [16.927,22.395] | 0.101 [0.077,0.126] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.685 [0.625,0.741] | 0.216 [0.201,0.232] | 0.489 [0.424,0.561] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.650 [0.530,0.761] | 2.917 [1.750,4.083] | 0.639 | 97 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
