# monitor_1000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.190 [19.250,23.119] | 0.558 [0.503,0.613] | 0.323 [0.286,0.364] | 0.640 [0.565,0.702] | 0.201 [0.185,0.217] | 0.245 [0.227,0.262] | 0.380 [0.318,0.446] | 0.697 [0.660,0.738] | 0.166 [0.138,0.196] | 0.137 [0.109,0.165] | 0.341 [0.308,0.379] | 0.450 [0.360,0.541] | -4.019 [-8.652,0.445] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.450 [0.360,0.541] | 0.411 [0.335,0.482] | 0.537 [0.479,0.590] | 0.522 [0.386,0.661] | 0.265 [0.079,0.445] | 0.034 [-0.003,0.073] | 0.699 [0.663,0.734] | 16.926 [14.594,19.584] | 0.088 [0.060,0.124] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.664 [0.602,0.723] | 0.223 [0.211,0.235] | 0.437 [0.371,0.509] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.464 [0.385,0.547] | 5.583 [4.250,7.083] | 0.472 | 127 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
