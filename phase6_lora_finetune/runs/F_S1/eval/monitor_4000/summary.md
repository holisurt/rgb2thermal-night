# monitor_4000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 22.134 [20.040,24.283] | 0.612 [0.565,0.663] | 0.297 [0.266,0.333] | 0.681 [0.604,0.742] | 0.179 [0.163,0.196] | 0.220 [0.204,0.238] | 0.435 [0.359,0.513] | 0.722 [0.672,0.769] | 0.176 [0.139,0.217] | 0.102 [0.078,0.127] | 0.381 [0.334,0.428] | 0.521 [0.420,0.615] | -0.228 [-4.366,3.599] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.521 [0.420,0.615] | 0.489 [0.415,0.563] | 0.596 [0.528,0.655] | 0.689 [0.574,0.796] | 0.424 [0.295,0.543] | 0.024 [-0.036,0.098] | 0.719 [0.681,0.757] | 20.717 [18.375,23.117] | 0.123 [0.093,0.149] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.697 [0.636,0.754] | 0.206 [0.189,0.224] | 0.493 [0.414,0.573] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.598 [0.446,0.738] | 3.083 [1.833,4.500] | 0.602 | 93 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
