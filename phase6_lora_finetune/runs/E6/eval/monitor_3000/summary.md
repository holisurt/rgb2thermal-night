# monitor_3000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.275 [19.693,23.059] | 0.573 [0.528,0.622] | 0.313 [0.289,0.338] | 0.670 [0.624,0.711] | 0.200 [0.186,0.214] | 0.228 [0.218,0.240] | 0.426 [0.359,0.492] | 0.693 [0.652,0.736] | 0.165 [0.134,0.197] | 0.142 [0.108,0.182] | 0.308 [0.258,0.354] | 0.557 [0.492,0.629] | 0.787 [-2.360,4.173] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.557 [0.492,0.629] | 0.458 [0.353,0.547] | 0.590 [0.539,0.634] | 0.615 [0.481,0.741] | 0.425 [0.280,0.559] | 0.045 [-0.004,0.097] | 0.683 [0.643,0.722] | 21.731 [18.390,25.105] | 0.094 [0.071,0.117] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.690 [0.634,0.742] | 0.207 [0.197,0.216] | 0.486 [0.414,0.558] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.625 [0.546,0.702] | 3.667 [2.667,4.750] | 0.642 | 123 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
