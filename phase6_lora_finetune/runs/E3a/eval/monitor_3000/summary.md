# monitor_3000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.820 [19.597,24.015] | 0.584 [0.533,0.636] | 0.314 [0.281,0.351] | 0.657 [0.580,0.719] | 0.192 [0.174,0.210] | 0.233 [0.221,0.246] | 0.399 [0.339,0.467] | 0.700 [0.659,0.746] | 0.174 [0.142,0.204] | 0.126 [0.098,0.157] | 0.332 [0.283,0.382] | 0.485 [0.384,0.573] | -1.644 [-6.137,2.604] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.485 [0.384,0.573] | 0.449 [0.370,0.522] | 0.573 [0.506,0.631] | 0.629 [0.493,0.762] | 0.342 [0.169,0.508] | 0.061 [0.006,0.120] | 0.694 [0.654,0.734] | 19.300 [16.676,22.278] | 0.108 [0.084,0.132] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.676 [0.617,0.732] | 0.217 [0.204,0.231] | 0.470 [0.407,0.541] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.572 [0.459,0.684] | 4.667 [2.833,6.750] | 0.513 | 115 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
