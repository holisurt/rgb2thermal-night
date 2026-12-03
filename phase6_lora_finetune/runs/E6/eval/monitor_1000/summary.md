# monitor_1000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 20.471 [18.795,22.342] | 0.574 [0.523,0.624] | 0.318 [0.292,0.350] | 0.653 [0.603,0.698] | 0.206 [0.190,0.219] | 0.232 [0.223,0.241] | 0.420 [0.355,0.484] | 0.712 [0.680,0.749] | 0.159 [0.129,0.188] | 0.129 [0.102,0.157] | 0.371 [0.311,0.430] | 0.506 [0.427,0.587] | -0.665 [-4.614,3.056] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.506 [0.427,0.587] | 0.402 [0.294,0.496] | 0.528 [0.475,0.584] | 0.563 [0.420,0.709] | 0.292 [0.110,0.456] | 0.025 [-0.019,0.072] | 0.693 [0.651,0.734] | 20.279 [17.264,23.468] | 0.077 [0.057,0.098] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.679 [0.620,0.734] | 0.213 [0.201,0.224] | 0.454 [0.384,0.521] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.503 [0.415,0.591] | 5.250 [3.667,7.333] | 0.515 | 130 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
