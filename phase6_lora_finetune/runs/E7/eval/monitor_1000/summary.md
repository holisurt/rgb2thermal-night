# monitor_1000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 11.213 [9.773,12.658] | 0.273 [0.226,0.316] | 0.563 [0.514,0.613] | 0.323 [0.245,0.391] | 0.279 [0.268,0.290] | 0.332 [0.308,0.358] | 0.261 [0.196,0.323] | 0.637 [0.547,0.725] | 0.163 [0.126,0.204] | 0.200 [0.128,0.279] | 0.452 [0.393,0.508] | 0.336 [0.231,0.443] | 51.806 [40.091,64.549] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.336 [0.231,0.443] | 0.199 [0.104,0.302] | 0.467 [0.413,0.530] | 0.581 [0.493,0.684] | 0.368 [0.229,0.506] | 0.138 [0.074,0.206] | 0.508 [0.455,0.561] | 72.751 [61.091,84.317] | 0.354 [0.283,0.426] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.603 [0.559,0.647] | 0.273 [0.263,0.283] | 0.406 [0.318,0.490] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.353 [0.241,0.451] | 4.333 [1.667,7.502] | 0.358 | 81 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
