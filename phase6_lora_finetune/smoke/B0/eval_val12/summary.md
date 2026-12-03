# eval_val12  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.475 [19.412,23.421] | 0.563 [0.511,0.613] | 0.327 [0.299,0.363] | 0.611 [0.534,0.673] | 0.204 [0.190,0.223] | 0.233 [0.221,0.247] | 0.343 [0.277,0.416] | 0.659 [0.625,0.692] | 0.137 [0.110,0.164] | 0.204 [0.184,0.224] | 0.242 [0.207,0.277] | 0.384 [0.284,0.486] | -3.255 [-7.451,0.782] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.384 [0.284,0.486] | 0.391 [0.305,0.471] | 0.559 [0.488,0.617] | 0.556 [0.425,0.688] | 0.236 [0.077,0.388] | 0.073 [0.000,0.152] | 0.649 [0.605,0.688] | 17.690 [15.232,20.269] | 0.119 [0.092,0.149] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.638 [0.582,0.692] | 0.219 [0.206,0.235] | 0.386 [0.323,0.461] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.400 [0.306,0.500] | 8.333 [6.083,10.750] | 0.383 | 162 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
