# eval_val12  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.158 [19.276,22.961] | 0.565 [0.517,0.609] | 0.333 [0.308,0.363] | 0.602 [0.528,0.661] | 0.210 [0.198,0.225] | 0.239 [0.230,0.251] | 0.344 [0.280,0.416] | 0.663 [0.626,0.699] | 0.135 [0.109,0.159] | 0.202 [0.181,0.225] | 0.242 [0.203,0.284] | 0.386 [0.285,0.488] | -1.601 [-5.793,2.454] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.386 [0.285,0.488] | 0.400 [0.313,0.484] | 0.558 [0.491,0.615] | 0.531 [0.387,0.673] | 0.250 [0.084,0.415] | 0.096 [0.024,0.180] | 0.634 [0.590,0.673] | 19.343 [16.802,22.050] | 0.123 [0.096,0.152] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.633 [0.577,0.687] | 0.224 [0.212,0.239] | 0.395 [0.328,0.471] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.400 [0.272,0.525] | 8.583 [6.333,11.000] | 0.398 | 171 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
