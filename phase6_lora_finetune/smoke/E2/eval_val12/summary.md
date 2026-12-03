# eval_val12  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.555 [19.470,23.546] | 0.561 [0.508,0.613] | 0.325 [0.297,0.363] | 0.614 [0.537,0.676] | 0.203 [0.188,0.221] | 0.233 [0.220,0.247] | 0.345 [0.277,0.420] | 0.662 [0.626,0.696] | 0.136 [0.110,0.163] | 0.203 [0.183,0.223] | 0.242 [0.208,0.276] | 0.387 [0.287,0.488] | -3.639 [-7.832,0.389] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.387 [0.287,0.488] | 0.390 [0.304,0.469] | 0.560 [0.488,0.620] | 0.561 [0.431,0.691] | 0.238 [0.083,0.386] | 0.070 [-0.003,0.149] | 0.652 [0.608,0.691] | 17.306 [14.820,19.894] | 0.118 [0.089,0.147] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.638 [0.582,0.693] | 0.219 [0.206,0.234] | 0.388 [0.324,0.463] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.382 [0.269,0.491] | 8.417 [6.083,10.917] | 0.365 | 159 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
