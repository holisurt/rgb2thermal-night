# t2_r0  (n=20, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\C1\msrs\ir_all` · RGB `W:\RGB2Thermal\P4\C1\msrs\rgb_all` · manifest `W:\RGB2Thermal\P4\C1\msrs\manifest_night152.json` cond `None` · names-dir `W:\RGB2Thermal\audit\cp1\speed_names20`

GT reference: mean_int 16.04 · road_ratio 0.167 · hot blobs 177 in 20/20 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TG | model | nan | 26.726 [25.495,28.103] | 0.783 [0.745,0.818] | 0.196 [0.171,0.223] | 0.828 [0.797,0.856] | 0.128 [0.117,0.139] | 0.186 [0.174,0.200] | 0.507 [0.423,0.581] | 0.821 [0.781,0.853] | 0.070 [0.054,0.090] | 0.110 [0.091,0.132] | 0.387 [0.357,0.421] | 0.631 [0.580,0.677] | -2.526 [-4.344,-0.815] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| TG | 0.631 [0.580,0.677] | 0.612 [0.525,0.679] | 0.676 [0.636,0.712] | 0.648 [0.568,0.732] | 0.495 [0.379,0.613] | 0.028 [-0.003,0.063] | 0.821 [0.802,0.840] | 13.515 [12.435,14.856] | 0.165 [0.133,0.202] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| TG | 0.798 [0.771,0.824] | 0.169 [0.159,0.181] | 0.560 [0.493,0.621] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| TG | 0.699 [0.618,0.779] | 2.800 [1.950,3.700] | 0.689 | 180 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
