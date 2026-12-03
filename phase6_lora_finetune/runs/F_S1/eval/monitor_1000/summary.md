# monitor_1000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.814 [19.683,24.052] | 0.588 [0.531,0.642] | 0.304 [0.268,0.343] | 0.672 [0.597,0.734] | 0.183 [0.166,0.200] | 0.227 [0.209,0.248] | 0.410 [0.322,0.491] | 0.697 [0.650,0.747] | 0.174 [0.143,0.209] | 0.129 [0.102,0.156] | 0.320 [0.285,0.360] | 0.507 [0.422,0.595] | -3.476 [-8.033,0.978] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.507 [0.422,0.595] | 0.452 [0.369,0.530] | 0.574 [0.507,0.639] | 0.636 [0.511,0.754] | 0.412 [0.257,0.563] | 0.022 [-0.037,0.097] | 0.723 [0.687,0.757] | 17.469 [14.926,20.127] | 0.099 [0.066,0.130] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.681 [0.619,0.740] | 0.207 [0.195,0.221] | 0.490 [0.411,0.568] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.575 [0.426,0.714] | 3.167 [2.000,4.500] | 0.553 | 85 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
