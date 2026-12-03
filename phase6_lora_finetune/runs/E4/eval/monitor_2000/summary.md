# monitor_2000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 22.357 [20.165,24.487] | 0.568 [0.512,0.627] | 0.320 [0.284,0.361] | 0.681 [0.610,0.743] | 0.185 [0.166,0.205] | 0.230 [0.214,0.248] | 0.398 [0.331,0.470] | 0.728 [0.692,0.768] | 0.176 [0.144,0.207] | 0.096 [0.072,0.122] | 0.384 [0.331,0.437] | 0.524 [0.434,0.608] | -2.504 [-6.810,1.445] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.524 [0.434,0.608] | 0.478 [0.407,0.548] | 0.569 [0.505,0.625] | 0.706 [0.595,0.815] | 0.464 [0.323,0.604] | 0.077 [0.001,0.164] | 0.721 [0.684,0.759] | 18.440 [16.373,20.494] | 0.093 [0.069,0.118] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.693 [0.633,0.749] | 0.219 [0.205,0.234] | 0.475 [0.408,0.548] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.671 [0.515,0.797] | 2.833 [1.333,4.750] | 0.642 | 95 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
