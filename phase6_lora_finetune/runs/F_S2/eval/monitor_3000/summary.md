# monitor_3000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.502 [19.158,23.889] | 0.607 [0.563,0.654] | 0.306 [0.273,0.343] | 0.669 [0.586,0.734] | 0.186 [0.168,0.206] | 0.225 [0.211,0.240] | 0.426 [0.356,0.501] | 0.742 [0.716,0.772] | 0.161 [0.133,0.186] | 0.097 [0.078,0.118] | 0.387 [0.334,0.439] | 0.505 [0.392,0.606] | 0.322 [-3.781,4.490] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.505 [0.392,0.606] | 0.483 [0.407,0.560] | 0.575 [0.502,0.636] | 0.600 [0.491,0.707] | 0.383 [0.218,0.546] | 0.070 [0.014,0.145] | 0.710 [0.667,0.751] | 21.267 [18.237,24.625] | 0.108 [0.082,0.135] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.698 [0.639,0.754] | 0.213 [0.196,0.233] | 0.483 [0.397,0.567] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.652 [0.528,0.776] | 3.417 [2.083,4.833] | 0.613 | 106 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
