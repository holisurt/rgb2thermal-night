# monitor_2000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 17.686 [15.781,19.518] | 0.558 [0.518,0.594] | 0.355 [0.316,0.398] | 0.576 [0.507,0.635] | 0.217 [0.204,0.230] | 0.251 [0.236,0.267] | 0.384 [0.302,0.459] | 0.740 [0.705,0.774] | 0.165 [0.131,0.202] | 0.095 [0.074,0.120] | 0.416 [0.372,0.463] | 0.479 [0.388,0.576] | 13.530 [7.485,19.499] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.479 [0.388,0.576] | 0.425 [0.368,0.478] | 0.523 [0.459,0.586] | 0.643 [0.554,0.731] | 0.455 [0.304,0.607] | 0.142 [0.081,0.204] | 0.644 [0.594,0.691] | 34.475 [28.248,41.685] | 0.157 [0.124,0.191] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.655 [0.603,0.708] | 0.219 [0.202,0.235] | 0.440 [0.364,0.517] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.557 [0.476,0.652] | 4.333 [2.581,6.333] | 0.532 | 111 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
