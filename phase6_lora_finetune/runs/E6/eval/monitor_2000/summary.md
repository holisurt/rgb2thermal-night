# monitor_2000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.987 [20.076,23.986] | 0.568 [0.512,0.627] | 0.307 [0.274,0.343] | 0.692 [0.639,0.740] | 0.188 [0.172,0.204] | 0.229 [0.218,0.239] | 0.445 [0.379,0.510] | 0.715 [0.677,0.755] | 0.163 [0.134,0.192] | 0.122 [0.088,0.159] | 0.342 [0.288,0.398] | 0.560 [0.500,0.631] | -1.321 [-4.311,1.589] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.560 [0.500,0.631] | 0.471 [0.376,0.555] | 0.582 [0.536,0.627] | 0.630 [0.501,0.755] | 0.407 [0.250,0.551] | 0.056 [0.012,0.107] | 0.706 [0.662,0.747] | 19.624 [16.171,23.070] | 0.085 [0.062,0.107] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.696 [0.639,0.750] | 0.214 [0.202,0.225] | 0.489 [0.423,0.558] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.640 [0.559,0.719] | 3.250 [2.167,4.500] | 0.639 | 108 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
