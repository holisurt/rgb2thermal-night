# monitor_1000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.605 [19.634,23.644] | 0.573 [0.522,0.622] | 0.306 [0.273,0.344] | 0.665 [0.595,0.721] | 0.190 [0.174,0.205] | 0.229 [0.215,0.243] | 0.417 [0.357,0.479] | 0.705 [0.665,0.751] | 0.170 [0.137,0.201] | 0.125 [0.102,0.148] | 0.351 [0.300,0.407] | 0.494 [0.420,0.572] | -3.227 [-7.855,1.227] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.494 [0.420,0.572] | 0.435 [0.360,0.506] | 0.559 [0.511,0.607] | 0.595 [0.478,0.710] | 0.343 [0.197,0.488] | 0.001 [-0.040,0.043] | 0.707 [0.670,0.743] | 17.718 [15.002,20.975] | 0.093 [0.065,0.128] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.677 [0.618,0.732] | 0.208 [0.196,0.222] | 0.455 [0.395,0.526] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.460 [0.374,0.534] | 5.333 [4.333,6.583] | 0.475 | 122 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
