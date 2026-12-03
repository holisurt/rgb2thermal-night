# monitor_1000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.427 [19.554,23.363] | 0.581 [0.530,0.631] | 0.311 [0.279,0.348] | 0.656 [0.586,0.713] | 0.192 [0.176,0.207] | 0.229 [0.215,0.245] | 0.412 [0.351,0.479] | 0.699 [0.662,0.741] | 0.166 [0.135,0.195] | 0.135 [0.108,0.164] | 0.327 [0.280,0.378] | 0.486 [0.399,0.571] | -2.630 [-7.157,1.729] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.486 [0.399,0.571] | 0.422 [0.343,0.501] | 0.553 [0.506,0.602] | 0.558 [0.440,0.681] | 0.327 [0.175,0.476] | -0.011 [-0.060,0.037] | 0.706 [0.668,0.741] | 18.315 [15.589,21.380] | 0.101 [0.069,0.136] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.675 [0.614,0.733] | 0.209 [0.196,0.224] | 0.462 [0.403,0.531] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.512 [0.406,0.613] | 4.833 [3.500,6.250] | 0.487 | 113 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
