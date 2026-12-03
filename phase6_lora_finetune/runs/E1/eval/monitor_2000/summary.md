# monitor_2000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 22.315 [20.127,24.420] | 0.582 [0.528,0.639] | 0.315 [0.278,0.357] | 0.683 [0.610,0.744] | 0.184 [0.165,0.203] | 0.228 [0.213,0.243] | 0.420 [0.354,0.489] | 0.725 [0.690,0.764] | 0.179 [0.146,0.209] | 0.097 [0.072,0.125] | 0.386 [0.331,0.444] | 0.527 [0.438,0.608] | -2.076 [-6.352,1.926] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.527 [0.438,0.608] | 0.477 [0.400,0.551] | 0.569 [0.507,0.626] | 0.658 [0.535,0.783] | 0.429 [0.297,0.563] | 0.062 [-0.009,0.140] | 0.721 [0.682,0.759] | 18.869 [16.558,21.364] | 0.099 [0.074,0.124] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.693 [0.634,0.748] | 0.214 [0.201,0.229] | 0.478 [0.409,0.552] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.691 [0.536,0.816] | 2.500 [1.417,3.667] | 0.681 | 94 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
