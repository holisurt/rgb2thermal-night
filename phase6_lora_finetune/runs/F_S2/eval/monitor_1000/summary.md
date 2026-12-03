# monitor_1000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 20.080 [18.379,21.771] | 0.579 [0.541,0.611] | 0.332 [0.301,0.366] | 0.600 [0.525,0.659] | 0.209 [0.195,0.222] | 0.239 [0.226,0.255] | 0.376 [0.308,0.446] | 0.687 [0.651,0.727] | 0.158 [0.131,0.184] | 0.155 [0.124,0.186] | 0.298 [0.252,0.349] | 0.444 [0.321,0.557] | 3.384 [-1.301,7.966] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.444 [0.321,0.557] | 0.401 [0.324,0.474] | 0.560 [0.491,0.622] | 0.509 [0.336,0.679] | 0.263 [0.078,0.448] | 0.035 [-0.010,0.082] | 0.662 [0.624,0.698] | 24.329 [21.527,27.513] | 0.135 [0.104,0.165] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.665 [0.604,0.723] | 0.214 [0.200,0.231] | 0.456 [0.383,0.533] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.526 [0.393,0.641] | 4.167 [2.917,5.500] | 0.528 | 106 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
