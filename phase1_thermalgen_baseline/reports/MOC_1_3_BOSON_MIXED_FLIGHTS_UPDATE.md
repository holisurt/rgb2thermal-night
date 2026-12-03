# Boson Mixed-Flight Protocol Update — Phase 1.3

**Date:** 2026-09-18  
**Scope:** Dataset audit, backward-compatible implementation, N=1,200 manifest, 3+3+3 smoke test, integrity checks, and runtime estimate.  
**Full N=1,200 Stage-A benchmark:** Completed on 2026-09-19.  
**Stage-B multi-seed validation:** Completed on 2026-09-19. See `ThermalGen/MOC_1_3_FINAL_REPORT.md` for the final three-seed decision.

## 1. Previous state

Phase 1.2 and the original Phase 1.3 Boson path used only:

```text
mapping: thermalmappingBosonNight_0
source map: boson_region1_flight1_night_test.png
available patches: 7,632
selected samples: 500
manifest: ThermalGen/results_sampling_steps/sample_manifests/boson_500.json
manifest file SHA-256: f82cf64943a3b93fac0cb1625f27a14cddea86deabced977d4f54a8fbed54c37
```

That legacy manifest and the default `--boson-protocol flight1` behavior are preserved. The new protocol is opt-in and does not overwrite or reinterpret previous results.

## 2. Dataset audit

| Flight | Mapping | Source map | Available test patches |
|---:|---|---|---:|
| 1 | `thermalmappingBosonNight_0` | `boson_region1_flight1_night_test.png` | 7,632 |
| 3 | `thermalmappingBosonNight_2` | `boson_region1_flight3_night_test.png` | 11,660 |
| 5 | `thermalmappingBosonNight_4` | `boson_region1_flight5_night_test.png` | 7,276 |
| **Total** |  |  | **26,568** |

These mappings were resolved from the `test` entries in `configs/datasets/Boson_night.yml`, then dereferenced through `datasets_preprocess/STGL/folder_config.yml`. They are not inferred from numeric naming alone. The train mappings are `_1`, `_3`, `_5`; validation mappings are `_6`, `_7`, `_8`; none of the selected test mappings occurs in train or validation configuration.

`STGLDataset.grid_sample()` intersects the RGB database and thermal query valid regions, insets every side by 256 pixels because `sample_width=512`, and creates row-major center coordinates with stride 35 using `np.arange` and `np.meshgrid`. It assigns the same center to the query and database patch. At evaluation, `_find_img_in_map()` crops 256×256 around that center because `image_size=256`.

RGB resolves to the shared `satellite_0` map:

```text
datasets_preprocess/STGL/maps/satellite/20201117_BingSatellite.png
```

Thermal resolves independently to the selected flight's Boson raster. All four source rasters are 23,744×9,088. The flights use separate thermal files but the same aligned coordinate reference frame; their coordinate spaces are therefore not independent. Exact generated query-center intersection was zero for every flight pair (`1&3`, `1&5`, `3&5`), both for the complete grids and for the selected N=1,200 subset. The three thermal files also have different file hashes.

## 3. Code changes

### Modified

- `ThermalGen/eval_sampling_steps.py`
  - Added explicit `--boson-protocol {flight1,mixed_flights}` with `flight1` as the backward-compatible default.
  - Resolves Flights 1/3/5 from the real test configuration and stops on missing or train/validation-overlapping mappings.
  - Added balanced per-flight uniform-index selection, rich sample provenance, duplicate checks, split checks, deterministic manifest serialization, and source-map validation.
  - Materializes each flight with its own STGL mapping and validates coordinates, tensor finiteness, 256×256 RGB/thermal shapes, and yielded counts.
  - Includes the Boson protocol in run names and saved protocol metadata.
- `MOC_THUC_NGHIEM_1_3_SAMPLING_ABLATION.md`
  - Replaced the Phase 1.3 Boson Stage-A target and commands with the explicit mixed-flight N=1,200 protocol while retaining the legacy manifest note.
- `LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_DE_XUAT_MOI.md`
  - Updated the Phase 1.3 roadmap to identify the mixed-flight population and legacy reproduction path.

### Created

- `ThermalGen/results_sampling_steps/sample_manifests/boson_mixed_flights_1200.json`
- `ThermalGen/results_sampling_steps/sample_manifests/boson_mixed_flights_9.json` (smoke-only manifest)
- `ThermalGen/results_sampling_steps/audit_boson_mixed_flights_ThermalGen-L-2_dopri5_cfg2_seed42_20260918_221028/results_full.json`
- `ThermalGen/results_sampling_steps/audit_boson_mixed_flights_ThermalGen-L-2_dopri5_cfg2_seed42_20260918_221028/results_summary.csv`
- `ThermalGen/MOC_1_3_BOSON_MIXED_FLIGHTS_UPDATE.md`

## 4. New sampling protocol

Protocol label:

```text
Boson-night mixed-flight evaluation subset (Flights 1/3/5, N=1200)
```

This is not the full Boson-night dataset.

| Flight | Available | Selected | First original index | Last original index |
|---:|---:|---:|---:|---:|
| 1 | 7,632 | 400 | 0 | 7,612 |
| 3 | 11,660 | 400 | 0 | 11,630 |
| 5 | 7,276 | 400 | 0 | 7,257 |
| **Total** | **26,568** | **1,200** |  |  |

Within each flight, the implementation uses:

```python
step = total_available / 400
selected_indices = [int(i * step) for i in range(400)]
```

This is **flight-stratified deterministic uniform-index subsampling**: no replacement, ascending original indices, and complete-flight coverage. Manifest order is the Flight 1 block, then Flight 3, then Flight 5. Global RNG remains `seed + global_sample_index`.

## 5. Manifest provenance

```text
Path: ThermalGen/results_sampling_steps/sample_manifests/boson_mixed_flights_1200.json
Final file SHA-256: 30ed645a4ab45b4e294df9d4135809d470927c9896d2ee3fbca897da8086efbc
Embedded canonical logical SHA-256: abe86cd485e93a4a3a8990b46ca3e75896be3611a947aa9187347160f811c87d
Total: 1,200
Allocation: 400 / 400 / 400
```

The embedded `manifest_sha256` hashes canonical compact sorted-key JSON with that self-referential field omitted; `manifest_sha256_scope` records this rule. The final file hash above is the SHA-256 of the actual pretty-printed file bytes.

Every sample records:

```text
global_sample_index
flight
flight_sample_index
mapping_name
source_map
original_dataset_index
query_coordinate
database_coordinate
rgb_source
thermal_source
sample_id
```

Integrity results:

```text
duplicate (flight, original_dataset_index) pairs: 0
duplicate query coordinates within a flight: 0
exact cross-flight query-coordinate overlaps: 0
all records from configured test mappings: yes
sample order deterministic: yes
immediate regeneration status: reused
byte-for-byte regeneration: yes
regenerated file SHA-256: 30ed645a4ab45b4e294df9d4135809d470927c9896d2ee3fbca897da8086efbc
```

## 6. Smoke-test results

Command scope: Dopri5, 50 output points, ThermalGen-L/2, CFG 2.0, seed 42, three samples per flight, N=9 total. Full FID/LPIPS/PSNR/SSIM and profiler paths were enabled.

| Flight | Tested samples | Load OK | Pair OK | Inference OK | Metrics OK | NFE logging OK |
|---:|---:|---|---|---|---|---|
| 1 | 3 | Yes | Yes | Yes | Yes | Yes |
| 3 | 3 | Yes | Yes | Yes | Yes | Yes |
| 5 | 3 | Yes | Yes | Yes | Yes | Yes |

Validation evidence:

```text
all three expected mappings present: yes
all three expected source maps present: yes
unique smoke sample IDs: 9/9
RGB tensor shape: 1×3×256×256
thermal tensor shape: 1×1×256×256
finite RGB/thermal values: yes
mean actual NFE: 54.6667
NFE range: 38–74
mean synchronized model-only latency: 3.7480 s/image
peak allocated CUDA memory: 3314.2104 MiB
peak reserved CUDA memory: 3628.0 MiB
```

Smoke metrics were PSNR 6.4451, SSIM 0.0596, FID 283.0588, and LPIPS 0.8370. These N=9 values validate the metric pipeline only; they are not benchmark estimates and must not be used as scientific conclusions.

Warnings observed:

- Hugging Face reported that `local_dir_use_symlinks` is deprecated and ignored.
- PyTorch reported a future `torch.meshgrid` requirement for an explicit `indexing` argument.
- Neither warning prevented loading, inference, profiling, or metrics.

## 7. Phase 1.3 protocol after update

Frozen Boson mixed-flight controls:

```text
model: xjh19972/ThermalGen-L-2
CFG: 2.0
resolution: 256×256
samples: 1,200 (400 each from Flights 1/3/5)
Stage-A seed: 42
paired RNG: seed + global_sample_index
preprocessing and metrics: unchanged from the current Phase 1.2/1.3 path
metrics: FID, LPIPS, PSNR, SSIM
profiler: synchronized model-only latency; metrics excluded; peak allocated/reserved CUDA memory; actual NFE
```

The protocols remain distinct:

- **Author-reference anchor:** adaptive Dopri5, 50 output points, `atol=1e-6`, `rtol=1e-3`; report measured actual NFE.
- **Compute-budget ablation:** fixed Euler with exactly 20/30/50/75/100 integration intervals and therefore 20/30/50/75/100 measured NFE.

Euler-50 is not equivalent to the released adaptive Dopri5-50-output-point protocol.

## 8. Runtime estimate

Dopri5 uses the mixed-flight N=9 smoke mean of 3.7480 model-only seconds/image. Euler estimates use a linear fit through the existing Stage-0 synchronized measurements: 1.3651 s/image at Euler-20 and 3.3124 s/image at Euler-50. Euler-30/75/100 are interpolations or extrapolations, not measured N=1,200 times.

| Protocol | Estimated model-only time, N=1,200 | Practical end-to-end estimate |
|---|---:|---:|
| Dopri5-50 anchor | 74.96 min (1.249 h) | about 1.4 h |
| Euler-20 | 27.30 min (0.455 h) | about 0.55 h |
| Euler-30 | 40.28 min (0.671 h) | about 0.8 h |
| Euler-50 | 66.25 min (1.104 h) | about 1.3 h |
| Euler-75 | 98.71 min (1.645 h) | about 1.9 h |
| Euler-100 | 131.16 min (2.186 h) | about 2.5 h |
| **Complete Stage A** | **438.66 min (7.311 h)** | **approximately 8–9 h** |

Practical estimates include allowance for metric passes, model/source-map loading, serialization, and normal runtime variation. They exclude operator delays and reruns.

## 9. Remaining risks / open issues

- The mixed Flights 1/3/5 subset is not confirmed to be identical to the paper's Boson evaluation population.
- FID and the other metrics remain sensitive to subset composition; do not compare mixed-flight values to Flight-1-only values without labeling the changed evaluation population.
- Flight distributions and available patch counts are unequal even though the selected strata are balanced.
- The three flights share one aligned RGB map and coordinate frame. No exact query centers overlap, but nearby geographic content can still be correlated.
- Adaptive Dopri5 NFE is input-dependent; the N=9 range was 38–74, so the full-anchor runtime can move relative to the extrapolation.
- The Euler sweep retains predictions for deferred metrics and can require roughly 1.5–2 GB of additional CPU memory at N=1,200.
- The project uv environment currently points to an unsigned uv-managed CPython that Windows Application Control blocks in this Codex session (`os error 4551`). The smoke used a temporary official signed Python.org 3.10.11 runtime with the existing venv packages. Rebuild the venv from an Application-Control-approved Python before the authorized full run if the normal command remains blocked.
- The paper/protocol mismatch remains unresolved; broadening the evaluation is a protocol improvement, not proof of the mismatch's cause.

## 10. Exact commands to run next

Do not run these until the full experiment is authorized. Run from `W:\RGB2Thermal\ThermalGen`.

Author-reference anchor:

```powershell
.\.venv\Scripts\python.exe .\eval_sampling_steps.py `
  --mode sweep --dataset boson --boson-protocol mixed_flights `
  --model xjh19972/ThermalGen-L-2 --cfg 2.0 `
  --solver dopri5 --counts 50 --atol 1e-6 --rtol 1e-3 `
  --samples 1200 --seed 42 --warmup 2
```

Fixed compute-budget sweep:

```powershell
.\.venv\Scripts\python.exe .\eval_sampling_steps.py `
  --mode sweep --dataset boson --boson-protocol mixed_flights `
  --model xjh19972/ThermalGen-L-2 --cfg 2.0 `
  --solver euler --counts 20 30 50 75 100 `
  --samples 1200 --seed 42 --warmup 2
```

## 11. Final status

- [x] Flight mappings verified
- [x] 1,200-sample manifest generated
- [x] No duplicate `(flight, original_dataset_index)` pairs
- [x] No duplicate query coordinates within any flight
- [x] Test-only split provenance verified
- [x] Deterministic byte-for-byte regeneration verified
- [x] 3+3+3 smoke test passed
- [x] Old Flight-1 protocol and manifest preserved
- [x] Runtime estimated
- [x] Full N=1,200 Stage-A anchor and Euler sweep completed
- [x] Stage-B seeds 123 and 456 completed
- [x] Three-seed Boson Euler-20/30 results reported
- [x] Final registered Boson efficiency selection: Euler-20
