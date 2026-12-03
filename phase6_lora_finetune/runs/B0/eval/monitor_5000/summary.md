# monitor_5000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.535 [19.199,23.971] | 0.616 [0.566,0.663] | 0.312 [0.276,0.353] | 0.667 [0.591,0.731] | 0.191 [0.170,0.211] | 0.228 [0.212,0.245] | 0.402 [0.338,0.471] | 0.743 [0.709,0.774] | 0.171 [0.140,0.203] | 0.086 [0.072,0.101] | 0.365 [0.322,0.410] | 0.509 [0.409,0.601] | -1.016 [-5.775,3.674] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.509 [0.409,0.601] | 0.464 [0.374,0.541] | 0.571 [0.502,0.631] | 0.648 [0.529,0.769] | 0.418 [0.260,0.566] | 0.132 [0.071,0.210] | 0.710 [0.674,0.746] | 19.929 [16.523,23.737] | 0.124 [0.094,0.155] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.686 [0.626,0.743] | 0.209 [0.194,0.226] | 0.474 [0.399,0.554] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.608 [0.505,0.701] | 3.833 [2.831,4.833] | 0.610 | 118 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
