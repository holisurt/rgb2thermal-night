# monitor_4000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.880 [19.769,24.100] | 0.602 [0.554,0.649] | 0.307 [0.275,0.344] | 0.675 [0.602,0.736] | 0.187 [0.168,0.206] | 0.228 [0.213,0.245] | 0.418 [0.347,0.496] | 0.730 [0.694,0.763] | 0.168 [0.138,0.199] | 0.102 [0.081,0.123] | 0.349 [0.294,0.398] | 0.519 [0.414,0.616] | -0.758 [-4.995,3.585] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.519 [0.414,0.616] | 0.474 [0.400,0.546] | 0.581 [0.515,0.639] | 0.634 [0.505,0.758] | 0.398 [0.236,0.550] | 0.068 [0.002,0.149] | 0.706 [0.665,0.744] | 20.187 [17.499,22.977] | 0.120 [0.090,0.150] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.694 [0.634,0.750] | 0.211 [0.196,0.227] | 0.495 [0.426,0.569] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.631 [0.483,0.758] | 3.833 [2.333,5.333] | 0.603 | 116 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
