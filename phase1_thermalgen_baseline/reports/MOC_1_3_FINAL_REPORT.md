# Phase 1.3 Final Report - Solver and Compute-Budget Ablation

**Date:** 2026-09-19  
**Status:** Complete  
**Model:** `xjh19972/ThermalGen-L-2`  
**Hardware:** NVIDIA GeForce RTX 5060 Ti, CUDA 12.8, PyTorch 2.11.0+cu128  
**Seeds:** 42, 123, 456 for shortlisted Euler budgets  

## 1. Executive finding

The registered efficiency objective selects **Euler-20 for all three datasets**. It remains within the frozen FID and LPIPS quality limits for every individual seed while using the least compute among the validated budgets.

- **MSRS:** Euler-20 is best or effectively tied for best on all four quality metrics and is the clear selection.
- **FLIR:** Euler-20 is the efficiency selection and gives the best PSNR/SSIM, but Euler-50 remains the quality-first alternative because it gives consistently better FID/LPIPS.
- **Boson mixed Flights 1/3/5:** Euler-20 gives the best FID/PSNR/SSIM. Euler-30 improves aggregate LPIPS by only 0.074% while taking 46.8% longer per image.

This does not establish that Euler is universally a better numerical solver. It establishes the quality-compute trade-off for this model, these frozen datasets, CFG values, preprocessing, and metrics.

## 2. Experimental design

The two protocols remain explicitly separate:

1. **Author-reference anchor:** adaptive Dopri5, 50 output points, `atol=1e-6`, `rtol=1e-3`, seed 42. The requested output grid is not an NFE budget; actual NFE is measured.
2. **Fixed-compute ablation:** Euler with exactly 20/30/50/75/100 integration intervals and equal measured NFE. Stage A used seed 42. Stage B validated the frozen shortlists with seeds 123 and 456 and reused seed 42.

| Dataset | CFG | Evaluation population | Frozen Stage-B shortlist |
|---|---:|---:|---|
| MSRS | 2.0 | 361 | Euler-20/30/50 |
| FLIR | 4.0 | 361 | Euler-20/30/50 |
| Boson mixed Flights 1/3/5 | 2.0 | 1,200 (400/flight) | Euler-20/30 |

All reported standard deviations below are sample standard deviations across the three generation seeds, not uncertainty over dataset resampling.

## 3. Source artifacts and integrity audit

Stage-B transcript:

```text
results_sampling_steps/phase_1_3_stage_b_20260919_142153.log
```

Stage-B run directories:

```text
results_sampling_steps/sweep_msrs_ThermalGen-L-2_euler_cfg2_seed123_20260919_142208/
results_sampling_steps/sweep_flir_ThermalGen-L-2_euler_cfg4_seed123_20260919_145813/
results_sampling_steps/sweep_boson_mixed_flights_ThermalGen-L-2_euler_cfg2_seed123_20260919_153428/
results_sampling_steps/sweep_msrs_ThermalGen-L-2_euler_cfg2_seed456_20260919_163455/
results_sampling_steps/sweep_flir_ThermalGen-L-2_euler_cfg4_seed456_20260919_171101/
results_sampling_steps/sweep_boson_mixed_flights_ThermalGen-L-2_euler_cfg2_seed456_20260919_174718/
```

Machine-readable aggregate:

```text
results_sampling_steps/phase_1_3_stage_b_multiseed_summary.csv
```

The audit parsed all nine relevant Euler JSON files (Stage-A seed 42 plus Stage-B seeds 123/456) and all 31 stored budget results. Checks passed for:

- model ID, resolution, CFG, solver, tolerances, requested budgets, and exact NFE;
- manifest path/hash and sample count;
- identical ordered sample IDs and provenance across seeds and matching budgets;
- `sample_seed = seed + sample_index` for every image;
- finite aggregate metrics and complete per-image records;
- no duplicate sample IDs or prediction hashes within any validated result;
- identical software/GPU environment across all nine runs.

Manifest hashes remained:

```text
MSRS:  2234a2d053defa831aeb7e2c19aef2a2a93cebe77e178c4e5e61da2a711c95b3
FLIR:  b6c46e42cd64e013d98dff446b1e8d52b0494bed0d4bda35995e79a097999b0f
Boson: 30ed645a4ab45b4e294df9d4135809d470927c9896d2ee3fbca897da8086efbc
```

The saved runtime metadata has `git_commit = null` because the working directory is not a Git repository. Reproducibility therefore relies on the saved result metadata, manifests, source files, and artifact hashes rather than a commit identifier.

## 4. Three-seed results

Higher PSNR/SSIM is better; lower FID/LPIPS/latency is better. Latency is synchronized model-only time and excludes metric computation.

### 4.1 MSRS

| Euler NFE | PSNR | SSIM | FID | LPIPS | Time/image |
|---:|---:|---:|---:|---:|---:|
| **20** | **24.21908 ± 0.02135** | **0.760769 ± 0.000564** | **49.7917 ± 0.2804** | **0.210686 ± 0.000353** | **1.1781 ± 0.0074 s** |
| 30 | 24.19070 ± 0.02192 | 0.759059 ± 0.000576 | 50.1274 ± 0.2037 | 0.210691 ± 0.000353 | 1.7371 ± 0.0140 s |
| 50 | 24.16531 ± 0.02245 | 0.757546 ± 0.000586 | 50.5457 ± 0.2418 | 0.210952 ± 0.000353 | 2.8499 ± 0.0222 s |

Euler-20 is stable across seeds. It has the best FID/PSNR/SSIM for all three seeds and the best LPIPS for seeds 42 and 123; at seed 456, Euler-30 improves LPIPS by only 0.0086% relative to Euler-20. Across all 1,083 seed-image pairs, Euler-20 beats Euler-50 on PSNR for 82.18%, SSIM for 87.35%, and LPIPS for 52.72%.

### 4.2 FLIR

| Euler NFE | PSNR | SSIM | FID | LPIPS | Time/image |
|---:|---:|---:|---:|---:|---:|
| **20** | **16.82879 ± 0.03720** | **0.507209 ± 0.000076** | 92.5170 ± 0.2110 | 0.341917 ± 0.000668 | **1.1793 ± 0.0077 s** |
| 30 | 16.80282 ± 0.03766 | 0.504656 ± 0.000125 | 92.1527 ± 0.1132 | 0.340987 ± 0.000724 | 1.7340 ± 0.0109 s |
| **50** | 16.78012 ± 0.03734 | 0.502484 ± 0.000164 | **91.9195 ± 0.1680** | **0.340492 ± 0.000719** | 2.8406 ± 0.0130 s |

The trade-off reproduces at every seed: fewer Euler steps favor pixel/structural fidelity, while more steps favor distributional/perceptual metrics. Relative to Euler-50, Euler-20 is 58.48% faster, improves aggregate PSNR by 0.04867 dB and SSIM by 0.004724, but worsens FID by 0.650% and LPIPS by 0.419%. Across all 1,083 seed-image pairs, Euler-20 beats Euler-50 on PSNR for 86.15% and SSIM for 99.82%, but on LPIPS for only 28.62%.

### 4.3 Boson-night mixed-flight evaluation subset

| Euler NFE | PSNR | SSIM | FID | LPIPS | Time/image |
|---:|---:|---:|---:|---:|---:|
| **20** | **6.91068 ± 0.00254** | **0.100991 ± 0.000137** | **191.0450 ± 0.9000** | 0.772257 ± 0.000121 | **1.1772 ± 0.0080 s** |
| 30 | 6.89940 ± 0.00246 | 0.099008 ± 0.000150 | 193.3604 ± 0.9300 | **0.771683 ± 0.000161** | 1.7285 ± 0.0054 s |

Euler-20 wins FID/PSNR/SSIM at all three seeds. Euler-30 improves aggregate LPIPS by 0.0744%, but costs 46.8% more latency. Across all 3,600 seed-image pairs, Euler-20 beats Euler-30 on PSNR for 78.72%, SSIM for 99.69%, and LPIPS for 40.00%.

The population is the balanced **Boson-night mixed-flight evaluation subset (Flights 1/3/5, N=1,200)**, not the full Boson-night dataset and not the legacy Flight-1-only N=500 protocol.

## 5. Boson flight-level analysis

Values are means of per-image metrics within each 400-image flight, summarized across three seeds. Per-flight FID is not available and is not inferred from aggregate FID.

| NFE | Flight | PSNR | SSIM | LPIPS |
|---:|---:|---:|---:|---:|
| 20 | 1 | 7.57703 ± 0.02149 | 0.17578 ± 0.00056 | 0.67844 ± 0.00021 |
| 20 | 3 | 6.68535 ± 0.01090 | 0.06823 ± 0.00024 | 0.80105 ± 0.00027 |
| 20 | 5 | 6.68651 ± 0.01566 | 0.05896 ± 0.00008 | 0.83728 ± 0.00027 |
| 30 | 1 | 7.56570 ± 0.02170 | 0.17230 ± 0.00058 | 0.67635 ± 0.00014 |
| 30 | 3 | 6.67575 ± 0.01105 | 0.06696 ± 0.00024 | 0.80068 ± 0.00033 |
| 30 | 5 | 6.67607 ± 0.01544 | 0.05776 ± 0.00010 | 0.83801 ± 0.00034 |

The difficulty ordering is stable: Flight 1 is much easier than Flights 3 and 5, and Flight 5 has the worst perceptual score. The small aggregate LPIPS benefit at Euler-30 is heterogeneous: it improves Flights 1 and 3 but slightly worsens Flight 5.

## 6. Registered selection decision

The Stage-A rule selected the lowest budget satisfying:

```text
FID degradation <= 2% from the best tested Euler setting
LPIPS degradation <= 1% (the stricter registered bound)
latency reduction >= 25% relative to Euler-100
```

Stage B did not rerun Euler-75/100; it validated only the frozen shortlists. Within those shortlists, Euler-20 produced:

| Dataset | FID degradation vs best shortlist mean | LPIPS degradation vs best shortlist mean | Latency reduction vs highest shortlisted budget | Maximum per-seed FID degradation | Maximum per-seed LPIPS degradation |
|---|---:|---:|---:|---:|---:|
| MSRS | 0.000% | 0.000% | 58.664% vs E50 | 0.000% | 0.0086% |
| FLIR | 0.650% | 0.419% | 58.484% vs E50 | 0.9092% | 0.4340% |
| Boson mixed | 0.000% | 0.074% | 31.895% vs E30 | 0.000% | 0.0799% |

All values remain comfortably inside the frozen FID/LPIPS limits at every seed. The Stage-A latency reductions of Euler-20 relative to Euler-100 were 79.08% (MSRS), 79.10% (FLIR), and 79.20% (Boson), also well above the 25% requirement.

Final recommendations:

- **Registered efficiency configuration:** Euler-20 for MSRS, FLIR, and Boson mixed.
- **FLIR quality-first alternative:** Euler-50 when a 0.650% FID and 0.419% LPIPS advantage is worth approximately 2.41x model latency over Euler-20.
- **Boson perceptual-only alternative:** Euler-30 only if the 0.074% aggregate LPIPS improvement is operationally meaningful; the evidence otherwise favors Euler-20.

## 7. Relation to the author-reference anchor

The Dopri5 anchor was run at seed 42 only, so it must not be presented as a three-seed comparison. The paired seed-42 Stage-A result remains the valid direct anchor comparison:

| Dataset | Dopri5 mean actual NFE | Dopri5 time/image | Euler-20 time/image | Seed-42 qualitative conclusion |
|---|---:|---:|---:|---|
| MSRS | 44.233 | 2.5432 s | 1.1699 s | Euler-20 improves all four quality metrics |
| FLIR | 51.579 | 2.9497 s | 1.1704 s | Euler-20 improves PSNR/SSIM; Dopri5 improves FID/LPIPS |
| Boson mixed | 51.995 | 2.9729 s | 1.1709 s | Euler-20 improves FID/PSNR/SSIM; Dopri5 improves LPIPS |

Euler-50 is not equivalent to Dopri5 with 50 output points. Dopri5 actual NFE is adaptive and input-dependent; fixed Euler NFE is exact.

## 8. Runtime and memory

Stage B ran from 14:21:53 to 18:47:07 on 2026-09-19:

```text
wall-clock: 4 h 25 min 14 s
summed model-only time: 4.2596 h
non-model overhead: approximately 9 min 39 s
```

The observed wall time fell within the pre-run 4.3-4.6 h estimate. Peak allocated memory was deterministic by budget across all datasets and seeds: 3312.87 MiB at Euler-20, 3313.18 MiB at Euler-30, and 3314.21 MiB at Euler-50. Peak reserved memory was 3630 MiB at Euler-20/30 and 3628 MiB at Euler-50. Additional Euler steps change latency, not practically meaningful VRAM.

## 9. Interpretation limits

- Three seeds are enough to expose gross instability but remain a small sample for formal inference; the report therefore uses descriptive mean ± standard deviation and seed-consistency checks rather than significance claims.
- Seed variance is measured on one frozen subset per dataset. It does not quantify uncertainty from selecting a different FLIR or Boson subset.
- The Stage-B shortlist was chosen using Stage-A results on the same evaluation populations. This is benchmark characterization, not independent validation on unseen datasets.
- FID is distributional and subset-sensitive. Small differences should not be overinterpreted, especially on FLIR.
- The Boson mixed subset improves flight coverage but is not confirmed to match the paper's evaluation population; the paper discrepancy remains unresolved.
- Solver family and compute budget both differ between fixed Euler and the Dopri5 anchor. Causal claims about solver order alone are unsupported.

## 10. Roadmap decision

Phase 1.3 is complete. The next experimental phase is **Phase 2: in-the-wild / cross-domain generalization**. Before GPU execution, freeze the source-image license/provenance, condition strata, sample counts, evaluation rubric, blinded rating procedure, and the selected inference configuration. Use Euler-20 as the registered efficient configuration and retain the Dopri5 anchor for a small qualitative reference subset if compute permits.

## 11. Final status

- [x] Six Stage-B runs completed
- [x] Seeds 42/123/456 combined without rerunning seed 42
- [x] Protocol, manifests, ordered samples, provenance, RNG, NFE, and environment verified
- [x] Mean ± sample standard deviation reported for all shortlisted budgets
- [x] Boson flight-level stability examined
- [x] Registered selection rule applied without post-hoc threshold changes
- [x] Euler-20 selected for the efficiency objective on all three datasets
- [x] Phase 1.3 final report and machine-readable summary created
- [x] Full Stage-B analysis complete; no additional experiment started
