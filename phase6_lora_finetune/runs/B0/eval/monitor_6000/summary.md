# monitor_6000  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.308 [18.951,23.772] | 0.600 [0.551,0.647] | 0.315 [0.284,0.352] | 0.658 [0.586,0.720] | 0.194 [0.174,0.213] | 0.231 [0.218,0.245] | 0.404 [0.340,0.472] | 0.724 [0.686,0.758] | 0.176 [0.143,0.214] | 0.100 [0.081,0.118] | 0.337 [0.293,0.380] | 0.521 [0.423,0.613] | 0.209 [-4.368,4.726] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.521 [0.423,0.613] | 0.478 [0.396,0.552] | 0.577 [0.509,0.635] | 0.672 [0.563,0.781] | 0.463 [0.305,0.607] | 0.125 [0.059,0.198] | 0.700 [0.662,0.739] | 21.154 [17.682,25.043] | 0.117 [0.089,0.143] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.689 [0.629,0.745] | 0.212 [0.198,0.228] | 0.474 [0.399,0.556] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.682 [0.578,0.784] | 3.333 [2.083,4.667] | 0.636 | 110 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
