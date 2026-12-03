# night152_hotprec_sanityGT  (n=152, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\C1\msrs\ir_all` · RGB `W:\RGB2Thermal\P4\C1\msrs\rgb_all` · manifest `W:\RGB2Thermal\P4\C1\msrs\manifest_night152.json` cond `None` · names-dir `None`

GT reference: mean_int 19.36 · road_ratio 0.218 · hot blobs 1333 in 152/152 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GT_as_pred | model | nan | 100.000 [100.000,100.000] | 1.000 [1.000,1.000] | 0.000 [0.000,0.000] | 1.000 [1.000,1.000] | 0.000 [0.000,0.000] | 0.000 [0.000,0.000] | 1.000 [1.000,1.000] | 1.000 [1.000,1.000] | 0.000 [0.000,0.000] | 0.000 [0.000,0.000] | 0.000 [0.000,0.000] | 1.000 [1.000,1.000] | 0.000 [0.000,0.000] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| GT_as_pred | 1.000 [1.000,1.000] | 1.000 [1.000,1.000] | 1.000 [1.000,1.000] | 0.998 [0.996,1.000] | 1.626 [1.580,1.673] | 0.000 [0.000,0.000] | 1.000 [1.000,1.000] | 19.361 [18.241,20.458] | 0.218 [0.203,0.233] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| GT_as_pred | 1.000 [1.000,1.000] | 0.000 [0.000,0.000] | 1.000 [1.000,1.000] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| GT_as_pred | 0.998 [0.996,1.000] | 0.020 [0.000,0.046] | 0.998 | 1333 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
