# eval_val12  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 23.033 [21.154,24.880] | 0.580 [0.522,0.642] | 0.282 [0.255,0.310] | 0.705 [0.647,0.753] | 0.175 [0.162,0.188] | 0.212 [0.199,0.224] | 0.461 [0.382,0.534] | 0.661 [0.628,0.695] | 0.139 [0.114,0.163] | 0.200 [0.180,0.220] | 0.221 [0.184,0.259] | 0.508 [0.439,0.588] | -7.057 [-10.619,-3.720] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.508 [0.439,0.588] | 0.423 [0.355,0.489] | 0.619 [0.565,0.670] | 0.578 [0.427,0.735] | 0.380 [0.247,0.508] | 0.005 [-0.047,0.050] | 0.698 [0.656,0.736] | 13.887 [11.672,16.397] | 0.118 [0.091,0.141] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.650 [0.598,0.701] | 0.197 [0.187,0.206] | 0.502 [0.444,0.557] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.549 [0.461,0.642] | 5.500 [4.250,6.833] | 0.548 | 146 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
