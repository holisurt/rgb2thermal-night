# monitor_4000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.352 [19.111,23.762] | 0.612 [0.565,0.659] | 0.316 [0.281,0.354] | 0.658 [0.584,0.720] | 0.191 [0.171,0.211] | 0.229 [0.212,0.246] | 0.399 [0.327,0.475] | 0.730 [0.692,0.765] | 0.176 [0.139,0.215] | 0.094 [0.077,0.111] | 0.355 [0.312,0.398] | 0.509 [0.404,0.605] | 1.466 [-3.227,6.078] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.509 [0.404,0.605] | 0.475 [0.398,0.547] | 0.574 [0.505,0.635] | 0.615 [0.492,0.742] | 0.426 [0.276,0.570] | 0.078 [0.012,0.159] | 0.700 [0.660,0.740] | 22.410 [19.096,26.023] | 0.133 [0.101,0.166] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.689 [0.627,0.747] | 0.210 [0.196,0.227] | 0.486 [0.410,0.567] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.613 [0.464,0.735] | 3.500 [2.417,4.583] | 0.615 | 109 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
