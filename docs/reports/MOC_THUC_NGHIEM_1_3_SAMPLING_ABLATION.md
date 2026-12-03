# Phase 1.3 — Solver and Compute-Budget Ablation

**Project:** RGB-to-Thermal Image Translation with ThermalGen  
**Status:** Phase 1.3 complete  
**Last updated:** 2026-09-19  
**Hardware:** NVIDIA GeForce RTX 5060 Ti, 8150.6 MiB, CUDA 12.8  

## 1. Scientific question

How does actual numerical integration compute affect RGB-to-thermal quality, latency, and memory, and what is the lowest compute budget that remains close to the best tested quality?

This replaces the ambiguous question “How many denoising steps?” because the released ThermalGen inference path uses an adaptive ODE solver.

## 2. Critical protocol finding

The released code calls `Sampler.sample_ode()` without overrides. Its defaults are:

```text
solver = dopri5
num_steps = 50
atol = 1e-6
rtol = 1e-3
```

For adaptive Dopri5, `num_steps` controls the requested output/interpolation grid. It does not control the number of internal integration steps or model evaluations. The ThermalGen paper describes evaluation with `T=50`, but the released implementation makes those 50 values output points under adaptive Dopri5.

Therefore, a direct Dopri5 sweep over `20 / 30 / 50 / 75 / 100` would not be a compute-budget or denoising-step ablation.

## 3. Stage 0 results

### 3.1 Toy ODE semantic check

For the same scalar ODE and tolerances:

| Solver | Points passed to solver | Actual RHS evaluations | Final value |
|---|---:|---:|---:|
| Dopri5 | 20 | 14 | 0.3682082 |
| Dopri5 | 100 | 14 | 0.3682082 |
| Euler | 21 points = 20 intervals | 20 | 0.3584860 |

This confirms that a larger Dopri5 output grid does not necessarily increase NFE, while fixed Euler gives one RHS evaluation per integration interval.

### 3.2 Real ThermalGen audit

Protocol:

```text
Model: ThermalGen-L/2
Dataset: MSRS
Samples: 2 paired smoke-test samples
CFG: 2.0
Seed: 42, paired as seed + sample_index
Resolution: 256 x 256
Warm-up: 1 inference per requested count
Timing: synchronized model-only forward; metrics excluded
```

#### Adaptive Dopri5 output-grid audit

| Output points | Mean NFE | NFE range | Effective CFG paths | Mean latency | Peak allocated VRAM | Output comparison |
|---:|---:|---:|---:|---:|---:|---|
| 20 | 47 | 44–50 | 94 | 3.1518 s | 3312.84 MiB | reference |
| 100 | 47 | 44–50 | 94 | 3.1961 s | 3315.34 MiB | bitwise identical |

The final predictions for both samples were bitwise identical. PSNR, SSIM, FID, and LPIPS were also identical. The N=2 FID and other quality values are smoke-test diagnostics only and must not be reported as benchmark results.

Conclusion: changing Dopri5 from 20 to 100 output points does not change the final result or actual model compute under this test. It only adds a small output-grid storage/timing overhead.

#### Fixed-Euler smoke audit

| Euler integration intervals | Actual NFE | Mean latency | Output comparison |
|---:|---:|---:|---|
| 20 | 20 | 1.3651 s | reference |
| 50 | 50 | 3.3124 s | differs from Euler-20 |

Maximum absolute output difference between Euler-20 and Euler-50 was `0.043798685` on the two-sample audit. This confirms that the fixed-grid protocol changes both compute and output.

## 4. Protocol decision

Phase 1.3 will use two clearly separated protocols.

### 4.1 Author-reference anchor

```text
solver: Dopri5 adaptive
output points: 50
atol: 1e-6
rtol: 1e-3
reported compute: measured NFE
```

This preserves the released inference behavior and links the new study to prior Phase 0–1.2 results.

### 4.2 Compute-budget ablation

```text
solver: fixed Euler
actual integration intervals: 20 / 30 / 50 / 75 / 100
actual NFE: 20 / 30 / 50 / 75 / 100
```

Euler is chosen because one interval corresponds to one SiT RHS/model evaluation. This makes the independent variable transparent and avoids conflating solver order with NFE.

This is a new protocol. Euler-50 must not be described as equivalent to the author’s Dopri5-50-output-point baseline.

## 5. Frozen controls

| Dataset | Model | CFG | Stage-A samples | Manifest |
|---|---|---:|---:|---|
| MSRS | ThermalGen-L/2 | 2.0 | 361/361 | `results_sampling_steps/sample_manifests/msrs_361.txt` |
| FLIR | ThermalGen-L/2 | 4.0 | 361/1,013 | `results_sampling_steps/sample_manifests/flir_361.txt` |
| Boson-night mixed Flights 1/3/5 | ThermalGen-L/2 | 2.0 | 1,200/26,568 (400/flight) | `results_sampling_steps/sample_manifests/boson_mixed_flights_1200.json` |

Manifest hashes:

```text
MSRS  SHA-256 2234a2d053defa831aeb7e2c19aef2a2a93cebe77e178c4e5e61da2a711c95b3
FLIR  SHA-256 b6c46e42cd64e013d98dff446b1e8d52b0494bed0d4bda35995e79a097999b0f
Boson mixed-flight file SHA-256 30ed645a4ab45b4e294df9d4135809d470927c9896d2ee3fbca897da8086efbc
```

Important Boson provenance: Phase 1.3 now uses the explicitly selected `mixed_flights` protocol with `thermalmappingBosonNight_0`, `_2`, and `_4`, resolving to Flights 1, 3, and 5 test maps. The original Flight-1-only manifest remains at `boson_500.json` (SHA-256 `f82cf64943a3b93fac0cb1625f27a14cddea86deabced977d4f54a8fbed54c37`) for Phase 1.2 and legacy reproduction. The mixed subset is not the full Boson-night dataset.

Other frozen controls:

```text
resolution: 256 x 256
Stage-A seed: 42
paired RNG rule: seed + sample_index
same preprocessing and metric implementation as Phase 1.2
timing excludes data transfer and metric computation
CFG doubles the ODE batch into conditional and null-style paths
```

## 6. Implemented files

```text
ThermalGen/eval_sampling_steps.py
ThermalGen/utils/profiling.py
ThermalGen/thermalgen_demo.py
ThermalGen/results_sampling_steps/sample_manifests/
```

`thermalgen_demo.py` retains the released Dopri5 defaults, but now exposes explicit sampler configuration and records:

```text
solver
output points / fixed-grid points
atol / rtol
actual NFE/model calls
CFG enabled
CFG batch multiplier
effective conditional-path count
```

The profiler records synchronized model-only latency and peak allocated/reserved CUDA memory before metrics are computed.

## 7. Stage A commands — do not conflate the protocols

Run from `W:\RGB2Thermal\ThermalGen`.

### 7.1 MSRS

Author anchor:

```powershell
.\.venv\Scripts\python.exe .\eval_sampling_steps.py `
  --mode sweep --dataset msrs --model xjh19972/ThermalGen-L-2 `
  --cfg 2.0 --solver dopri5 --counts 50 --samples 361 --seed 42 --warmup 2
```

Fixed compute budgets:

```powershell
.\.venv\Scripts\python.exe .\eval_sampling_steps.py `
  --mode sweep --dataset msrs --model xjh19972/ThermalGen-L-2 `
  --cfg 2.0 --solver euler --counts 20 30 50 75 100 `
  --samples 361 --seed 42 --warmup 2
```

### 7.2 FLIR

```powershell
.\.venv\Scripts\python.exe .\eval_sampling_steps.py `
  --mode sweep --dataset flir --model xjh19972/ThermalGen-L-2 `
  --cfg 4.0 --solver dopri5 --counts 50 --samples 361 --seed 42 --warmup 2

.\.venv\Scripts\python.exe .\eval_sampling_steps.py `
  --mode sweep --dataset flir --model xjh19972/ThermalGen-L-2 `
  --cfg 4.0 --solver euler --counts 20 30 50 75 100 `
  --samples 361 --seed 42 --warmup 2
```

### 7.3 Boson-night

```powershell
.\.venv\Scripts\python.exe .\eval_sampling_steps.py `
  --mode sweep --dataset boson --boson-protocol mixed_flights `
  --model xjh19972/ThermalGen-L-2 --cfg 2.0 --solver dopri5 `
  --counts 50 --samples 1200 --seed 42 --warmup 2

.\.venv\Scripts\python.exe .\eval_sampling_steps.py `
  --mode sweep --dataset boson --boson-protocol mixed_flights `
  --model xjh19972/ThermalGen-L-2 --cfg 2.0 --solver euler `
  --counts 20 30 50 75 100 --samples 1200 --seed 42 --warmup 2
```

## 8. Stage A outputs

Each run creates a timestamped directory under:

```text
ThermalGen/results_sampling_steps/
```

with:

```text
results_full.json
results_summary.csv
```

The JSON contains protocol provenance, environment versions, manifest hash, actual NFE, per-image model latency, model-only peak VRAM, aggregate metrics, per-image metrics, prediction hashes, and original dataset provenance.

## 9. Stage-A outcome and Stage-B rule

Stage A completed all six planned runs on 2026-09-19. Full tables, paired audits, dataset-level interpretation, and source paths are recorded in:

```text
ThermalGen/MOC_1_3_STAGE_A_RESULTS.md
```

Increasing Euler NFE did not monotonically improve every metric. MSRS favors Euler-20; FLIR has a pixel/perceptual trade-off; Boson FID/PSNR/SSIM favor Euler-20 while LPIPS improves slightly with more steps. Euler latency is linear in NFE and peak VRAM is nearly invariant.

After Stage A, shortlist only two or three Euler budgets. Pre-registered selection rule:

```text
choose the lowest budget with:
FID degradation <= 2% from the best tested Euler setting,
LPIPS degradation <= 1–2%,
and latency reduction >= 25% relative to Euler-100.
```

Then validate the shortlist with seeds `42 / 123 / 456`. Do not run the full CFG × solver-step grid.

Applying the rule with the stricter 1% LPIPS limit gives:

```text
MSRS: 20 / 30 / 50
FLIR: 20 / 30 / 50
Boson mixed Flights 1/3/5: 20 / 30
```

Seed 42 was reused from Stage A. Seeds `123 / 456` were completed with `ThermalGen/run_phase_1_3_stage_b.ps1`, and the final analysis reports mean ± sample standard deviation over `42 / 123 / 456`.

## 10. Stage-B outcome and final selection

All six planned Stage-B runs completed on 2026-09-19. The audit verified the model/configuration, manifests, identical ordered samples and provenance, `seed + sample_index` RNG rule, exact Euler NFE, complete metrics, and a consistent software/GPU environment.

| Dataset | Final efficiency budget | FID | LPIPS | Model-only time/image |
|---|---:|---:|---:|---:|
| MSRS | Euler-20 | 49.7917 ± 0.2804 | 0.210686 ± 0.000353 | 1.1781 ± 0.0074 s |
| FLIR | Euler-20 | 92.5170 ± 0.2110 | 0.341917 ± 0.000668 | 1.1793 ± 0.0077 s |
| Boson mixed Flights 1/3/5 | Euler-20 | 191.0450 ± 0.9000 | 0.772257 ± 0.000121 | 1.1772 ± 0.0080 s |

Euler-20 satisfies the registered FID/LPIPS bounds at every seed and is therefore selected for the efficiency objective on all three datasets. FLIR Euler-50 remains a quality-first alternative because its three-seed FID/LPIPS are better, at approximately 2.41× Euler-20 latency.

Full evidence:

```text
ThermalGen/MOC_1_3_FINAL_REPORT.md
ThermalGen/results_sampling_steps/phase_1_3_stage_b_multiseed_summary.csv
```

## 11. Remaining cautions

- The Stage 0 quality metrics use only two samples and are not scientific benchmark estimates.
- The author paper’s `T=50` wording and released adaptive implementation are semantically inconsistent; report both paper wording and measured released-code behavior.
- Current `time_per_img` values from Phase 1.2 include metric computation and are not comparable with the new model-only profiler.
- Current multi-seed statistics measure generation stochasticity on a fixed subset, not subset uncertainty.
- Boson paper mismatch remains unexplained. The mixed Flights 1/3/5 subset improves representation but is not necessarily identical to the paper protocol and does not establish the cause of the mismatch.
