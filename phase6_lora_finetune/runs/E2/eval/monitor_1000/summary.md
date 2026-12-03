# monitor_1000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.383 [19.429,23.376] | 0.578 [0.526,0.629] | 0.312 [0.280,0.350] | 0.654 [0.581,0.712] | 0.193 [0.177,0.208] | 0.232 [0.218,0.247] | 0.411 [0.350,0.477] | 0.706 [0.668,0.749] | 0.165 [0.134,0.194] | 0.129 [0.103,0.155] | 0.332 [0.290,0.379] | 0.476 [0.391,0.563] | -2.823 [-7.271,1.490] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.476 [0.391,0.563] | 0.427 [0.352,0.499] | 0.549 [0.500,0.599] | 0.547 [0.430,0.669] | 0.320 [0.161,0.475] | -0.012 [-0.056,0.035] | 0.704 [0.666,0.740] | 18.122 [15.709,20.794] | 0.094 [0.065,0.127] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.674 [0.613,0.731] | 0.210 [0.197,0.224] | 0.450 [0.389,0.522] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.446 [0.330,0.565] | 6.083 [4.250,7.917] | 0.430 | 128 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
