# monitor_4000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.824 [19.401,24.302] | 0.602 [0.554,0.653] | 0.301 [0.268,0.338] | 0.681 [0.602,0.745] | 0.184 [0.165,0.203] | 0.222 [0.207,0.238] | 0.427 [0.357,0.502] | 0.733 [0.703,0.768] | 0.162 [0.134,0.187] | 0.105 [0.084,0.127] | 0.377 [0.322,0.431] | 0.515 [0.409,0.614] | -0.829 [-4.950,3.363] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.515 [0.409,0.614] | 0.491 [0.417,0.568] | 0.576 [0.507,0.636] | 0.588 [0.485,0.690] | 0.411 [0.249,0.566] | 0.060 [0.006,0.128] | 0.718 [0.678,0.758] | 20.115 [16.990,23.642] | 0.101 [0.076,0.127] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.697 [0.637,0.754] | 0.211 [0.194,0.229] | 0.491 [0.404,0.575] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.646 [0.528,0.769] | 3.500 [2.167,4.833] | 0.611 | 108 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
