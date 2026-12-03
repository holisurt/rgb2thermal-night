# monitor_3000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 20.745 [18.874,22.689] | 0.564 [0.521,0.610] | 0.330 [0.305,0.358] | 0.636 [0.570,0.689] | 0.203 [0.187,0.218] | 0.232 [0.219,0.246] | 0.386 [0.321,0.457] | 0.700 [0.665,0.736] | 0.174 [0.143,0.206] | 0.126 [0.102,0.151] | 0.303 [0.258,0.353] | 0.506 [0.415,0.593] | 1.989 [-2.586,6.483] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.506 [0.415,0.593] | 0.475 [0.403,0.541] | 0.583 [0.522,0.636] | 0.610 [0.508,0.709] | 0.416 [0.277,0.559] | 0.057 [0.000,0.123] | 0.674 [0.633,0.712] | 22.933 [19.727,26.168] | 0.103 [0.082,0.122] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.684 [0.625,0.740] | 0.206 [0.193,0.221] | 0.465 [0.398,0.544] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.587 [0.448,0.709] | 4.417 [2.833,6.000] | 0.566 | 122 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
