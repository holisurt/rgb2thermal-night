# monitor_3000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.644 [19.713,23.369] | 0.606 [0.546,0.662] | 0.355 [0.310,0.404] | 0.612 [0.536,0.678] | 0.198 [0.182,0.218] | 0.259 [0.232,0.287] | 0.331 [0.251,0.414] | 0.755 [0.722,0.791] | 0.187 [0.152,0.222] | 0.057 [0.037,0.080] | 0.531 [0.462,0.604] | 0.357 [0.257,0.464] | -0.226 [-4.688,3.994] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.357 [0.257,0.464] | 0.215 [0.097,0.323] | 0.501 [0.432,0.564] | 0.438 [0.287,0.598] | 0.230 [0.034,0.425] | 0.197 [0.149,0.249] | 0.710 [0.674,0.745] | 20.719 [18.376,23.219] | 0.185 [0.123,0.258] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.578 [0.491,0.656] | 0.246 [0.225,0.268] | 0.366 [0.274,0.461] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.586 [0.502,0.677] | 4.583 [3.167,6.167] | 0.563 | 126 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
