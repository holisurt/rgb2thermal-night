# eval_val12  (n=12, 256px, tol 2, mean [95% CI])

GT `W:\RGB2Thermal\P4\P5\C1\val30_night\ir_all` · RGB `W:\RGB2Thermal\P4\P5\C1\val30_night\rgb_all` · manifest `None` cond `None` · names-dir `W:\RGB2Thermal\P4\P6\val12\rgb_all`

GT reference: mean_int 20.94 · road_ratio 0.194 · hot blobs 102 in 12/12 images

| model | kind | KID | psnr | ssim | lpips | ms_ssim | gmsd | dists | mef1 | c_kept | c_leak | c_hall | c_lost | pcc | mean_gap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LoRA | model | nan | 21.509 [19.436,23.487] | 0.557 [0.504,0.609] | 0.326 [0.298,0.363] | 0.612 [0.533,0.674] | 0.204 [0.189,0.222] | 0.233 [0.220,0.247] | 0.345 [0.278,0.418] | 0.655 [0.621,0.689] | 0.136 [0.109,0.162] | 0.209 [0.190,0.229] | 0.236 [0.203,0.271] | 0.385 [0.286,0.487] | -3.623 [-7.831,0.430] |

v2 columns (hotfrac definitions; mean_int/road_ratio = P5 extra):

| model | pearson | spearman | mef1_stretch | hot_frac | hot_z_med | rgb_likeness | ssim_s | mean_int | road_ratio |
|---|---|---|---|---|---|---|---|---|---|
| LoRA | 0.385 [0.286,0.487] | 0.389 [0.302,0.469] | 0.560 [0.488,0.619] | 0.561 [0.431,0.691] | 0.238 [0.080,0.387] | 0.073 [-0.001,0.152] | 0.648 [0.604,0.688] | 17.321 [14.855,19.913] | 0.116 [0.088,0.145] |

ORACLE hist-normalized (diagnostic only):

| model | ssim_hist | dists_hist | mef1_hist |
|---|---|---|---|
| LoRA | 0.636 [0.579,0.691] | 0.219 [0.205,0.235] | 0.388 [0.324,0.461] |

P2c pred-blob precision (pred blobs by the GT-blob rule; real = GT ring z > 0.25):

| model | hot_precision | false_hot_per_img | hot_precision_pooled | n_hot_pred |
|---|---|---|---|---|
| LoRA | 0.396 [0.299,0.496] | 8.250 [6.000,10.583] | 0.377 | 159 |

Notes: *_hist = ORACLE diagnostic (pred histogram-matched to GT per image), does NOT replace raw metrics · BL_GTmean uses GT statistics (oracle floor) · KID subset_size=min(50,n): with n<=50 every subset is the full set -> kid_std=0 · FID not reported (n<=30) · v2 columns copied from diag_eval_claude_v1_hotfrac.py; hot_frac/hot_z_med NaN (dropped from mean) on images without GT hot blobs · road_ratio = mean(bottom 28% rows)/p99, mean_int = mean(pred) (P5 extra)
