# monitor_1000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.359 [19.434,23.338] | 0.582 [0.530,0.631] | 0.313 [0.282,0.349] | 0.654 [0.585,0.709] | 0.195 [0.179,0.209] | 0.230 [0.217,0.244] | 0.409 [0.347,0.475] | 0.702 [0.663,0.745] | 0.168 [0.136,0.197] | 0.130 [0.103,0.158] | 0.339 [0.292,0.391] | 0.486 [0.406,0.567] | -2.089 [-6.690,2.268] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.486 [0.406,0.567] | 0.422 [0.344,0.499] | 0.552 [0.507,0.598] | 0.584 [0.469,0.701] | 0.342 [0.182,0.493] | -0.006 [-0.051,0.039] | 0.701 [0.663,0.737] | 18.855 [16.107,22.151] | 0.100 [0.070,0.134] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.674 [0.613,0.731] | 0.211 [0.198,0.225] | 0.465 [0.410,0.528] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.493 [0.402,0.585] | 4.917 [3.583,6.333] | 0.487 | 115 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
