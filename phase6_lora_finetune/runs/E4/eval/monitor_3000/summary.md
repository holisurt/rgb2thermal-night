# monitor_3000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.351 [19.342,23.485] | 0.578 [0.534,0.626] | 0.319 [0.288,0.352] | 0.657 [0.588,0.713] | 0.194 [0.175,0.212] | 0.232 [0.218,0.247] | 0.398 [0.331,0.471] | 0.720 [0.683,0.758] | 0.174 [0.142,0.208] | 0.106 [0.087,0.126] | 0.348 [0.295,0.400] | 0.510 [0.410,0.602] | 0.831 [-3.783,5.423] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.510 [0.410,0.602] | 0.480 [0.410,0.548] | 0.581 [0.514,0.639] | 0.613 [0.503,0.737] | 0.388 [0.249,0.529] | 0.044 [-0.025,0.125] | 0.694 [0.656,0.732] | 21.776 [18.748,24.850] | 0.108 [0.084,0.131] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.689 [0.630,0.745] | 0.213 [0.199,0.229] | 0.477 [0.409,0.551] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.596 [0.470,0.718] | 3.750 [2.333,5.335] | 0.567 | 104 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
