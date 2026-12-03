# monitor_3000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.948 [19.792,24.162] | 0.612 [0.566,0.662] | 0.300 [0.269,0.334] | 0.677 [0.603,0.738] | 0.181 [0.166,0.197] | 0.221 [0.206,0.237] | 0.423 [0.347,0.501] | 0.714 [0.665,0.765] | 0.176 [0.141,0.214] | 0.110 [0.084,0.137] | 0.397 [0.353,0.444] | 0.514 [0.411,0.609] | 0.430 [-3.794,4.367] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.514 [0.411,0.609] | 0.476 [0.406,0.546] | 0.589 [0.519,0.651] | 0.675 [0.547,0.795] | 0.427 [0.299,0.548] | 0.024 [-0.035,0.098] | 0.720 [0.682,0.758] | 21.374 [18.877,23.956] | 0.125 [0.096,0.152] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.693 [0.634,0.748] | 0.209 [0.193,0.226] | 0.485 [0.404,0.565] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.636 [0.443,0.808] | 2.167 [1.000,3.500] | 0.662 | 77 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
