# monitor_1000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.208 [19.295,22.887] | 0.584 [0.527,0.634] | 0.361 [0.317,0.407] | 0.601 [0.515,0.677] | 0.199 [0.182,0.218] | 0.268 [0.243,0.291] | 0.318 [0.243,0.407] | 0.769 [0.737,0.806] | 0.179 [0.142,0.217] | 0.052 [0.036,0.067] | 0.577 [0.520,0.641] | 0.289 [0.159,0.429] | 2.540 [-2.532,7.499] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.289 [0.159,0.429] | 0.158 [0.010,0.291] | 0.510 [0.445,0.566] | 0.398 [0.248,0.564] | 0.157 [-0.052,0.373] | 0.089 [0.037,0.152] | 0.706 [0.669,0.744] | 23.485 [20.990,26.200] | 0.240 [0.170,0.327] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.578 [0.491,0.659] | 0.249 [0.229,0.271] | 0.382 [0.309,0.466] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.518 [0.397,0.656] | 5.000 [3.167,7.000] | 0.459 | 111 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
