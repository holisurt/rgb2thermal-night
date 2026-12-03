# Phase 1.3 Stage-A Results — Solver and Compute-Budget Ablation

**Date:** 2026-09-19  
**Status:** Stage A and Stage B complete; see `MOC_1_3_FINAL_REPORT.md`  
**Model:** `xjh19972/ThermalGen-L-2`  
**Hardware:** NVIDIA GeForce RTX 5060 Ti, CUDA 12.8, PyTorch 2.11.0+cu128  
**Stage-A seed:** 42  

## 1. Scope

Stage A compared two explicitly different protocols:

1. **Author-reference anchor:** adaptive Dopri5, 50 output points, `atol=1e-6`, `rtol=1e-3`; actual NFE was measured.
2. **Compute-budget ablation:** fixed Euler with exactly 20/30/50/75/100 integration intervals and therefore the same exact NFE values.

Euler-50 is not equivalent to the released Dopri5-50-output-point protocol.

Frozen evaluation populations:

| Dataset | Samples | CFG | Manifest SHA-256 |
|---|---:|---:|---|
| MSRS | 361 | 2.0 | `2234a2d053defa831aeb7e2c19aef2a2a93cebe77e178c4e5e61da2a711c95b3` |
| FLIR | 361 | 4.0 | `b6c46e42cd64e013d98dff446b1e8d52b0494bed0d4bda35995e79a097999b0f` |
| Boson mixed Flights 1/3/5 | 1,200 | 2.0 | `30ed645a4ab45b4e294df9d4135809d470927c9896d2ee3fbca897da8086efbc` |

All counts within a dataset used identical ordered sample IDs and identical `seed + sample_index` values. No run contained duplicate prediction hashes.

## 2. Source artifacts

```text
results_sampling_steps/sweep_msrs_ThermalGen-L-2_dopri5_cfg2_seed42_20260919_023816/
results_sampling_steps/sweep_msrs_ThermalGen-L-2_euler_cfg2_seed42_20260919_025414/
results_sampling_steps/sweep_flir_ThermalGen-L-2_dopri5_cfg4_seed42_20260919_042941/
results_sampling_steps/sweep_flir_ThermalGen-L-2_euler_cfg4_seed42_20260919_044803/
results_sampling_steps/sweep_boson_mixed_flights_ThermalGen-L-2_dopri5_cfg2_seed42_20260919_062352/
results_sampling_steps/sweep_boson_mixed_flights_ThermalGen-L-2_euler_cfg2_seed42_20260919_072448/
```

Console transcript:

```text
results_sampling_steps/phase_1_3_stage_a_20260919_023755.log
```

The transcript records six successful runs from 02:37:55 through 12:40:44, a wall time of approximately 10.05 hours. Summed model-only time was 9.84 hours; loading, metrics, serialization, and command transitions accounted for the remaining time.

## 3. Complete Stage-A results

Higher PSNR/SSIM is better. Lower FID/LPIPS/latency is better. VRAM is peak allocated CUDA memory.

### 3.1 MSRS

| Protocol | Actual mean NFE | PSNR | SSIM | FID | LPIPS | Time/image | Peak VRAM MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dopri5-50 anchor | 44.233 | 24.1067 | 0.7557 | 51.3575 | 0.211520 | 2.5432 s | 3314.21 |
| Euler-20 | 20 | **24.2068** | **0.7614** | **49.8305** | **0.210420** | **1.1699 s** | 3312.87 |
| Euler-30 | 30 | 24.1774 | 0.7597 | 50.2667 | 0.210443 | 1.7210 s | 3313.18 |
| Euler-50 | 50 | 24.1511 | 0.7582 | 50.6454 | 0.210715 | 2.8243 s | 3314.21 |
| Euler-75 | 75 | 24.1370 | 0.7574 | 50.9570 | 0.210944 | 4.2053 s | 3314.59 |
| Euler-100 | 100 | 24.1297 | 0.7570 | 51.0306 | 0.211083 | 5.5927 s | 3315.37 |

Euler-20 is the best tested MSRS setting on all four quality metrics and is 54.0% faster than the Dopri5 anchor. Against Dopri5, Euler-20 improves FID by 2.97%, lowers LPIPS by 0.52%, and improves PSNR/SSIM. On paired images it improves PSNR on 82.27% and SSIM on 87.26% of samples.

### 3.2 FLIR

| Protocol | Actual mean NFE | PSNR | SSIM | FID | LPIPS | Time/image | Peak VRAM MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dopri5-50 anchor | 51.579 | 16.7188 | 0.4990 | 91.8980 | **0.340420** | 2.9497 s | 3314.21 |
| Euler-20 | 20 | **16.8052** | **0.5072** | 92.4697 | 0.342223 | **1.1704 s** | 3312.87 |
| Euler-30 | 30 | 16.7789 | 0.5046 | 92.2204 | 0.341285 | 1.7227 s | 3313.18 |
| Euler-50 | 50 | 16.7563 | 0.5025 | 92.0912 | 0.340762 | 2.8258 s | 3314.21 |
| Euler-75 | 75 | 16.7445 | 0.5014 | **91.8593** | 0.340581 | 4.2081 s | 3314.59 |
| Euler-100 | 100 | 16.7384 | 0.5008 | 91.9449 | 0.340510 | 5.5986 s | 3315.37 |

FLIR shows a metric trade-off. Euler-20 gives the best PSNR/SSIM and is 60.3% faster than Dopri5, but Dopri5 has the best overall LPIPS and Euler-75 has the best Euler FID. Euler-20 remains close: relative to the best Euler values, its FID degradation is 0.664% and LPIPS degradation is 0.503%. On paired images, Euler-20 improves SSIM over Dopri5 on 99.72% of samples, while it improves LPIPS on only 34.90%.

### 3.3 Boson mixed Flights 1/3/5

| Protocol | Actual mean NFE | PSNR | SSIM | FID | LPIPS | Time/image | Peak VRAM MiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dopri5-50 anchor | 51.995 | 6.8785 | 0.0945 | 200.2604 | **0.769687** | 2.9729 s | 3314.21 |
| Euler-20 | 20 | **6.9136** | **0.1009** | **191.4949** | 0.772118 | **1.1709 s** | 3312.87 |
| Euler-30 | 30 | 6.9022 | 0.0989 | 193.9159 | 0.771501 | 1.7237 s | 3313.18 |
| Euler-50 | 50 | 6.8922 | 0.0972 | 196.0972 | 0.770882 | 2.8295 s | 3314.21 |
| Euler-75 | 75 | 6.8871 | 0.0963 | 197.4363 | 0.770530 | 4.2103 s | 3314.59 |
| Euler-100 | 100 | 6.8845 | 0.0959 | 198.1109 | 0.770349 | 5.6281 s | 3315.37 |

Euler-20 improves Boson FID by 4.38% relative to Dopri5 and is 60.6% faster. It also improves PSNR and SSIM, but LPIPS is 0.316% worse. More Euler steps monotonically improve LPIPS but worsen FID, PSNR, and SSIM; no single setting is best on all metrics.

## 4. Solver-compute findings

### 4.1 Actual adaptive cost

| Dataset | Mean Dopri5 NFE | Standard deviation | Min | Median | 95th percentile | Max |
|---|---:|---:|---:|---:|---:|---:|
| MSRS | 44.233 | 5.995 | 32 | 44 | 56 | 62 |
| FLIR | 51.579 | 7.416 | 32 | 50 | 62 | 80 |
| Boson mixed | 51.995 | 8.894 | 32 | 50 | 68 | 98 |

Dopri5's 50 output points do not imply 50 NFE. Actual cost is input- and dataset-dependent, with the widest range on Boson.

### 4.2 Fixed Euler scaling

Euler latency is effectively linear in NFE:

| Dataset | Seconds per additional NFE | Linear-fit R² | Euler-100 / Euler-20 latency |
|---|---:|---:|---:|
| MSRS | 0.055276 | 0.999998 | 4.781× |
| FLIR | 0.055335 | 0.999997 | 4.784× |
| Boson mixed | 0.055640 | 0.999968 | 4.807× |

Peak allocated VRAM changes by only about 2.5 MiB from Euler-20 to Euler-100. Compute budget primarily changes latency, not memory.

## 5. Boson flight-level insight

The mixed-flight protocol reveals a large difficulty shift hidden by the previous Flight-1-only evaluation.

| Protocol | Flight | PSNR | SSIM | LPIPS | Mean NFE |
|---|---:|---:|---:|---:|---:|
| Dopri5 | 1 | 7.5220 | 0.1641 | 0.6720 | 51.770 |
| Dopri5 | 3 | 6.6681 | 0.0644 | 0.7988 | 52.400 |
| Dopri5 | 5 | 6.6674 | 0.0551 | 0.8382 | 51.815 |
| Euler-20 | 1 | 7.5572 | 0.1752 | 0.6785 | 20 |
| Euler-20 | 3 | 6.6973 | 0.0685 | 0.8008 | 20 |
| Euler-20 | 5 | 6.7001 | 0.0590 | 0.8371 | 20 |

Flight 1 is substantially easier than Flights 3 and 5. Flight 5 is the hardest perceptually, while Flights 3 and 5 have similarly low PSNR. This confirms that the mixed subset is more representative than Flight 1 alone and also explains why mixed-flight aggregate scores should not be compared directly with the earlier Flight-1-only benchmark.

Per-flight FID is not available because predictions were not saved and FID is an aggregate feature-distribution metric. No per-flight FID values are invented.

## 6. Pre-registered Stage-B selection

Selection rule:

```text
FID degradation <= 2% from the best tested Euler setting,
LPIPS degradation <= 1% (the stricter end of the registered 1–2% range),
latency reduction >= 25% relative to Euler-100.
```

| Dataset | Euler NFE | FID degradation | LPIPS degradation | Latency reduction vs Euler-100 | Eligible |
|---|---:|---:|---:|---:|---|
| MSRS | 20 | 0.000% | 0.000% | 79.082% | Yes |
| MSRS | 30 | 0.875% | 0.011% | 69.227% | Yes |
| MSRS | 50 | 1.635% | 0.140% | 49.501% | Yes |
| MSRS | 75 | 2.260% | 0.249% | 24.807% | No |
| MSRS | 100 | 2.408% | 0.315% | 0.000% | No |
| FLIR | 20 | 0.664% | 0.503% | 79.096% | Yes |
| FLIR | 30 | 0.393% | 0.228% | 69.230% | Yes |
| FLIR | 50 | 0.252% | 0.074% | 49.527% | Yes |
| FLIR | 75 | 0.000% | 0.021% | 24.837% | No |
| FLIR | 100 | 0.093% | 0.000% | 0.000% | No |
| Boson mixed | 20 | 0.000% | 0.230% | 79.196% | Yes |
| Boson mixed | 30 | 1.264% | 0.150% | 69.373% | Yes |
| Boson mixed | 50 | 2.403% | 0.069% | 49.725% | No |
| Boson mixed | 75 | 3.103% | 0.023% | 25.192% | No |
| Boson mixed | 100 | 3.455% | 0.000% | 0.000% | No |

Frozen Stage-B shortlists:

```text
MSRS: Euler-20 / Euler-30 / Euler-50
FLIR: Euler-20 / Euler-30 / Euler-50
Boson mixed Flights 1/3/5: Euler-20 / Euler-30
```

Stage-A seed 42 will be reused. Stage B runs only seeds 123 and 456, producing three-seed results over `42 / 123 / 456` without redundant computation.

## 7. Stage-B execution and outcome

Prepared runner:

```text
ThermalGen/run_phase_1_3_stage_b.ps1
```

Run from PowerShell:

```powershell
Set-Location W:\RGB2Thermal\ThermalGen
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
.\run_phase_1_3_stage_b.ps1
```

Stage B completed seeds 123 and 456 on 2026-09-19 and reused seed 42 from Stage A. All six new runs passed protocol, manifest, ordered-sample, provenance, paired-RNG, NFE, metric-finiteness, and environment checks. Three-seed tables, the final registered selection, and interpretation are recorded in:

```text
ThermalGen/MOC_1_3_FINAL_REPORT.md
```

The machine-readable aggregate is:

```text
ThermalGen/results_sampling_steps/phase_1_3_stage_b_multiseed_summary.csv
```

The pre-run model-only estimate for seeds 123 and 456 was:

| Dataset | Shortlist | Model-only time per new seed |
|---|---|---:|
| MSRS | 20/30/50 | 34.39 min |
| FLIR | 20/30/50 | 34.41 min |
| Boson mixed | 20/30 | 57.89 min |
| **Total, two new seeds** |  | **4.223 h** |

Practical expected wall time was approximately 4.3–4.6 hours based on the Stage-A overhead ratio. Observed Stage-B wall time was 4 h 25 min 14 s, with 4.2596 h of summed model-only time.

## 8. Interpretation boundaries

- The Dopri5 author anchor remains a single-seed result. Shortlisted Euler budgets have three-seed results, so cross-protocol comparisons to Dopri5 remain descriptive rather than three-seed inferential comparisons.
- The budget was selected on the same fixed evaluation subsets used for reporting. Treat this as benchmark characterization, not evidence that the selected budget generalizes to unseen datasets.
- FID is aggregate and subset-sensitive. Small differences, especially FLIR Euler-75 versus Euler-100, must not be overinterpreted before multi-seed analysis.
- Boson mixed-flight results are not directly comparable to the earlier Flight-1-only N=500 values because the evaluation population changed.
- The Euler ablation changes both solver family and compute budget relative to Dopri5. It supports deployment trade-off claims, not a claim that Euler-20 is universally superior as a numerical solver.

## 9. Status

- [x] Six Stage-A runs completed
- [x] Protocol and manifest metadata verified
- [x] Paired sample order and RNG seeds verified
- [x] Complete quality, latency, VRAM, and NFE tables recorded
- [x] Pre-registered selection rule applied without post-hoc exceptions
- [x] Stage-B shortlists frozen
- [x] Stage-B runner prepared
- [x] Seeds 123 and 456 executed
- [x] Three-seed mean ± standard deviation reported
- [x] Final registered efficiency selection: Euler-20 on all three datasets
- [x] Final report created at `ThermalGen/MOC_1_3_FINAL_REPORT.md`
