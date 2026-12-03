# monitor_8000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.466 [19.133,23.898] | 0.603 [0.552,0.651] | 0.312 [0.278,0.350] | 0.660 [0.584,0.724] | 0.192 [0.172,0.211] | 0.227 [0.213,0.243] | 0.406 [0.338,0.478] | 0.733 [0.700,0.764] | 0.171 [0.140,0.203] | 0.096 [0.078,0.115] | 0.339 [0.293,0.389] | 0.521 [0.417,0.615] | 0.480 [-3.932,4.833] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.521 [0.417,0.615] | 0.476 [0.395,0.552] | 0.577 [0.507,0.639] | 0.647 [0.529,0.766] | 0.438 [0.277,0.583] | 0.114 [0.049,0.187] | 0.700 [0.657,0.741] | 21.424 [18.051,25.266] | 0.122 [0.093,0.151] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.689 [0.628,0.748] | 0.212 [0.197,0.228] | 0.482 [0.405,0.566] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.674 [0.585,0.767] | 3.250 [2.000,4.500] | 0.645 | 110 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
