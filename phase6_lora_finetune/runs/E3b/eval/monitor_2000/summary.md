# monitor_2000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 22.204 [20.117,24.224] | 0.576 [0.522,0.631] | 0.322 [0.288,0.361] | 0.680 [0.612,0.740] | 0.185 [0.167,0.205] | 0.234 [0.218,0.251] | 0.408 [0.344,0.479] | 0.739 [0.708,0.774] | 0.170 [0.138,0.198] | 0.091 [0.066,0.121] | 0.415 [0.360,0.468] | 0.521 [0.430,0.608] | -1.444 [-5.441,2.333] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.521 [0.430,0.608] | 0.479 [0.411,0.547] | 0.569 [0.507,0.623] | 0.696 [0.581,0.807] | 0.461 [0.326,0.593] | 0.067 [-0.006,0.158] | 0.724 [0.687,0.761] | 19.501 [17.736,21.225] | 0.098 [0.071,0.126] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.698 [0.637,0.754] | 0.223 [0.208,0.240] | 0.490 [0.418,0.563] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.624 [0.447,0.789] | 2.667 [1.333,4.167] | 0.640 | 89 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
