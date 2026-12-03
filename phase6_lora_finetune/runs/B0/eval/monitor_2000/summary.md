# monitor_2000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 22.299 [20.111,24.399] | 0.564 [0.506,0.626] | 0.321 [0.285,0.362] | 0.678 [0.607,0.739] | 0.186 [0.168,0.205] | 0.232 [0.216,0.248] | 0.417 [0.353,0.483] | 0.726 [0.690,0.766] | 0.174 [0.141,0.205] | 0.100 [0.076,0.126] | 0.365 [0.317,0.415] | 0.525 [0.439,0.603] | -2.510 [-6.591,1.244] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.525 [0.439,0.603] | 0.474 [0.400,0.546] | 0.573 [0.515,0.625] | 0.686 [0.559,0.805] | 0.456 [0.315,0.597] | 0.090 [0.019,0.166] | 0.714 [0.673,0.753] | 18.435 [16.377,20.592] | 0.093 [0.068,0.117] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.688 [0.627,0.746] | 0.219 [0.206,0.233] | 0.489 [0.422,0.561] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.635 [0.532,0.724] | 3.667 [2.250,5.500] | 0.621 | 116 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
