# monitor_7000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.595 [19.243,24.030] | 0.605 [0.553,0.654] | 0.310 [0.276,0.350] | 0.663 [0.588,0.726] | 0.190 [0.170,0.209] | 0.227 [0.212,0.243] | 0.409 [0.340,0.482] | 0.737 [0.705,0.768] | 0.167 [0.137,0.198] | 0.096 [0.079,0.114] | 0.347 [0.300,0.394] | 0.523 [0.420,0.618] | 0.292 [-4.072,4.533] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.523 [0.420,0.618] | 0.478 [0.398,0.555] | 0.578 [0.508,0.639] | 0.629 [0.515,0.748] | 0.435 [0.274,0.579] | 0.109 [0.041,0.184] | 0.702 [0.660,0.743] | 21.237 [18.045,24.979] | 0.122 [0.093,0.153] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.690 [0.629,0.748] | 0.211 [0.196,0.229] | 0.483 [0.405,0.567] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.679 [0.569,0.787] | 3.167 [1.833,4.500] | 0.645 | 107 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
