# eval_val12  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.873 [19.722,23.946] | 0.546 [0.491,0.601] | 0.325 [0.287,0.370] | 0.597 [0.514,0.670] | 0.194 [0.177,0.214] | 0.240 [0.220,0.260] | 0.325 [0.259,0.403] | 0.605 [0.561,0.652] | 0.146 [0.116,0.173] | 0.249 [0.223,0.274] | 0.233 [0.202,0.264] | 0.326 [0.215,0.439] | -4.983 [-9.064,-1.256] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.326 [0.215,0.439] | 0.313 [0.210,0.405] | 0.564 [0.485,0.628] | 0.346 [0.180,0.529] | 0.122 [-0.019,0.272] | 0.018 [-0.051,0.097] | 0.663 [0.618,0.706] | 15.962 [13.678,18.458] | 0.147 [0.106,0.187] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.633 [0.571,0.691] | 0.229 [0.210,0.252] | 0.323 [0.248,0.411] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.386 [0.263,0.515] | 7.500 [5.833,9.167] | 0.384 | 146 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
