# monitor_2000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 22.270 [20.054,24.362] | 0.570 [0.515,0.629] | 0.320 [0.284,0.361] | 0.677 [0.605,0.738] | 0.186 [0.168,0.207] | 0.230 [0.214,0.246] | 0.400 [0.335,0.472] | 0.734 [0.704,0.771] | 0.172 [0.142,0.200] | 0.094 [0.072,0.118] | 0.370 [0.323,0.423] | 0.519 [0.428,0.603] | -2.399 [-6.614,1.460] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.519 [0.428,0.603] | 0.474 [0.398,0.547] | 0.568 [0.502,0.625] | 0.622 [0.445,0.778] | 0.420 [0.285,0.552] | 0.081 [0.006,0.169] | 0.712 [0.672,0.751] | 18.546 [16.619,20.566] | 0.094 [0.070,0.118] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.688 [0.630,0.744] | 0.216 [0.202,0.229] | 0.483 [0.414,0.559] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.648 [0.508,0.754] | 3.167 [1.750,4.917] | 0.616 | 99 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
