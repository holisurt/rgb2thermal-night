# monitor_2000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.475 [19.385,23.363] | 0.592 [0.524,0.656] | 0.351 [0.306,0.399] | 0.606 [0.524,0.676] | 0.199 [0.181,0.219] | 0.253 [0.231,0.275] | 0.331 [0.252,0.416] | 0.747 [0.719,0.780] | 0.185 [0.149,0.222] | 0.067 [0.042,0.093] | 0.517 [0.450,0.592] | 0.361 [0.269,0.471] | -0.854 [-5.233,3.302] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.361 [0.269,0.471] | 0.231 [0.112,0.339] | 0.499 [0.427,0.563] | 0.475 [0.327,0.623] | 0.252 [0.084,0.435] | 0.124 [0.090,0.155] | 0.710 [0.671,0.745] | 20.091 [17.659,22.744] | 0.156 [0.105,0.211] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.599 [0.522,0.668] | 0.236 [0.220,0.253] | 0.392 [0.318,0.476] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.493 [0.359,0.620] | 4.500 [3.250,5.833] | 0.509 | 110 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
