# Phase 2 Generalization Experiment Protocol

**Protocol ID:** `thermalgen_phase2_generalization_v1.0`  
**Frozen on:** 2026-09-26  
**Project:** RGB-to-Thermal / ThermalGen  
**Status:** Historical v1.0 protocol. Its source-selection and multi-rater sections were superseded on 2026-09-26 by `docs/superpowers/specs/2026-09-26-phase2-wikimedia-execution-design.md`, which freezes the approved Wikimedia Commons acquisition and solo AI-assisted-screening workflow. Automated Phase 2A execution is now complete; see `ThermalGen/MOC_THUC_NGHIEM_PHASE_2_GENERALIZATION.md`. Human visual ratings remain pending.

This document operationalizes Phase 2 of `LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_DE_XUAT_MOI.md`. It is a preregistered execution design, not a results report. No hypothesis below is accepted or rejected before results are collected.

---

## 1. Scope and decision summary

Phase 2 asks whether ThermalGen generalizes beyond the controlled paired domains evaluated in Phase 1.

It is split into two scientifically separate tracks:

1. **Phase 2A — Unpaired in-the-wild generalization:** the required primary track. It uses RGB images without valid thermal ground truth and relies on blinded human evaluation.
2. **Phase 2B — Paired cross-domain evaluation:** optional. It may be activated only if an external, aligned RGB–thermal dataset passes the eligibility audit in Section 5.

The frozen primary inference configuration is:

| Item | Frozen value |
|---|---|
| Model | `xjh19972/ThermalGen-L-2` (ThermalGen-L/2) |
| Resolution | 256 × 256 |
| Primary solver | Fixed Euler |
| Euler integration intervals / actual NFE | 20 / 20 |
| Style condition | MSRS dataset condition, `dataset_idx=10` |
| CFG | 2.0 |
| Base seed | 42 |
| Per-sample seed | `42 + global_sample_index` |
| Main Phase 2A size | 175 images: 35 per condition |
| Author-reference subset | 50 images: 10 per condition |
| Reference solver | Adaptive Dopri5, 50 output points, `atol=1e-6`, `rtol=1e-3`; actual NFE measured |
| Primary evidence | Blinded qualitative ratings; no paired image-quality metrics |

The fixed Euler-20 configuration is the Phase 1 registered efficiency choice. Dopri5-50 means 50 requested output points, not 50 NFE, and is used only as a small author-reference comparison.

---

## 2. Scientific questions and hypotheses

### 2.1 Scientific questions

1. Does perceived RGB-to-thermal translation quality change across Day, Night, Indoor, Low-light, and Fog/Rain scenes?
2. Which failure modes are condition-specific?
3. Does the model preserve scene geometry and object locations when the RGB input lies outside Phase 1 evaluation domains?
4. Are generated intensities thermally plausible, or do outputs behave mainly like grayscale reproductions of RGB appearance?
5. Does the efficient Euler-20 approximation lead to the same qualitative conclusions as the author-reference Dopri5 configuration on a controlled subset?
6. If a valid external paired dataset is later approved, do qualitative generalization findings agree with paired quantitative evidence?

### 2.2 Preregistered hypotheses

- **H1:** Generalization quality depends on scene condition.
- **H2:** Night and Low-light scenes have more hallucination or thermal-plausibility failures than Day scenes.
- **H3:** Indoor scenes expose thermal-semantic failures not apparent in road-scene datasets.
- **H4:** Fog/Rain causes additional geometry-preservation or thermal-contrast degradation.
- **H5:** Euler-20 preserves the same qualitative conclusions as Dopri5-50 for most reference-subset images.
- **H6:** A non-zero subset of outputs resembles grayscale RGB rather than a plausible thermal image.
- **H7:** Failure modes are condition-specific rather than uniformly distributed.

These hypotheses are exploratory unless a later analysis amendment preregisters formal confirmatory tests before ratings are opened. Ratings, exclusions, and analyses must not be adjusted to obtain a preferred conclusion.

---

## 3. Phase 2A — Unpaired in-the-wild generalization

### 3.1 Conditions and fixed counts

| Condition | Definition | Exclusions | Target N |
|---|---|---|---:|
| Day | Outdoor scene under clear/normal daylight with usable visibility | Indoor, twilight, night, fog, rain, snow | 35 |
| Night | Outdoor scene captured after dark; artificial illumination is allowed | Indoor, twilight-only, fog/rain scenes selected for their weather stratum | 35 |
| Indoor | Enclosed interior scene with recognizable room/object context | Covered outdoor spaces, vehicle interiors, dominant exterior view through a window | 35 |
| Low-light | Outdoor twilight/dawn/dusk or otherwise dim scene that is not fully nighttime | Indoor, full night, selected fog/rain scenes, synthetically darkened images | 35 |
| Fog/Rain | Outdoor scene whose dataset label is fog or rain and where the condition is visibly present | Snow-only, clear Day, condition created by synthetic augmentation | 35: 18 fog + 17 rain |
| **Total** |  |  | **175** |

The five strata are mutually exclusive. If a source image could satisfy multiple definitions, the assignment priority is:

`Fog/Rain > Indoor > Night > Low-light > Day`.

Dataset-provided condition labels take precedence over subjective relabeling. An image may appear only once in Phase 2A. Day reference images that correspond to selected ACDC adverse-condition scenes are excluded to avoid repeated underlying scenes across strata.

If any stratum has fewer than 35 eligible images after the integrity checks, collection must stop and report the count. Do not duplicate images, relax criteria, substitute a new source, or redistribute counts without a versioned protocol amendment.

### 3.2 Why N=175

Thirty-five images per condition lies inside the requested practical range of 30–40 and gives balanced condition representation while keeping human rating and GPU costs manageable. The sample is a structured mini-benchmark; it is not claimed to represent all in-the-wild imagery.

---

## 4. Image-source and provenance policy

### 4.1 Frozen source registry

| Condition | Source and exact subset | Official source URL | License/terms recorded at design time | Planned selection |
|---|---|---|---|---:|
| Day | ACDC corresponding normal-condition images, validation split | <https://acdc.vision.ee.ethz.ch/download> | Non-commercial use for academic research, teaching, scientific publication, or personal experimentation; acceptance of ACDC terms required | 35 |
| Night | ACDC adverse-condition `night`, validation split | <https://acdc.vision.ee.ethz.ch/download> | Same ACDC terms | 35 |
| Indoor | MIT Indoor Scene Recognition / Indoor67, official `TestImages.txt` split | <https://web.mit.edu/torralba/www/indoor.html> | Images are provided for research purposes only | 35 |
| Low-light | Dark Zurich `twilight` images from the official anonymized training archive | <https://www.trace.ethz.ch/publications/2019/GCMA_UIoU/> | **Acquisition gate:** transcribe and archive the exact distributed license/terms before download/use; do not infer terms from third-party repositories | 35 |
| Fog/Rain | ACDC adverse-condition validation split: 18 `fog`, 17 `rain` | <https://acdc.vision.ee.ethz.ch/download> | Same ACDC terms | 35 |

Source facts used for this design:

- ACDC documents 4,006 adverse-condition images distributed among fog, night, rain, and snow, with corresponding normal-condition images.
- MIT Indoor67 documents 15,620 images across 67 categories and supplies an official train/test filename split.
- Dark Zurich documents real day, twilight, and night imagery; the twilight subset supplies naturally low-light images without synthetic darkening.
- None of ACDC, MIT Indoor67, or Dark Zurich appears in ThermalGen's checked-in `train_datasets` list. This is evidence of separation from the repository's declared training configuration, not proof that the released checkpoint never encountered related imagery.

The source URLs and terms must be rechecked on the actual acquisition date because licenses and hosting can change. Dark Zurich remains blocked until its exact official terms are saved locally. If those terms cannot be verified or do not permit this research use, stop and propose a documented replacement through protocol version `v1.1`; do not silently scrape another source.

### 4.2 Inclusion rules

An image is eligible only if all the following hold:

1. It comes from the frozen source and subset in Section 4.1.
2. The source terms permit the intended non-commercial research use.
3. The file decodes successfully and has a valid color representation convertible to three-channel sRGB.
4. Both spatial dimensions are at least 256 pixels after correcting EXIF orientation.
5. The source-provided condition or split agrees with Section 3.1.
6. The image is not an exact duplicate or detected near-duplicate of another Phase 2 sample.
7. It does not duplicate any Phase 1 manifest file hash.
8. It is not a selected ACDC normal/adverse counterpart of another chosen Phase 2 sample.
9. It passes the frozen automated quality checks without inspecting generated thermal output.

### 4.3 Exclusion rules

Exclude and log, before inference:

- corrupt or truncated files;
- grayscale-only, alpha-only, or non-photographic inputs;
- images smaller than 256 pixels on either side;
- exact duplicates by SHA-256;
- near-duplicates identified by perceptual-hash review;
- repeated adjacent frames that would make the sample dominated by one short sequence;
- ambiguous or conflicting condition labels;
- source/license records that cannot be resolved;
- any image manually selected because a previewed ThermalGen output looked favorable.

All exclusions must have a machine-readable reason. Generated results must never influence inclusion, cropping, or condition assignment.

### 4.4 Deterministic candidate ordering and selection

For each source stratum:

1. Normalize relative paths to UTF-8 with `/` separators.
2. Sort eligible candidates lexicographically by `(source_dataset, source_split, original_relative_path)`.
3. Apply exact-duplicate and near-duplicate checks before subsampling.
4. Apply source-sequence diversity checks and record `sequence_id` when available. Adjacent frames may not both be selected.
5. Select `k` items from `n` ordered eligible candidates without replacement at indices:

   ```text
   index(j) = floor(j * (n - 1) / (k - 1)),  j = 0, ..., k - 1
   ```

   where `k=35`, except ACDC Fog uses `k=18` and Rain uses `k=17` before concatenation.
6. Preserve the selected within-stratum order. The global manifest order is `Day`, `Night`, `Indoor`, `Low-light`, `Fog/Rain`, with Fog before Rain.

This is **condition-stratified deterministic uniform-index subsampling**. If the sequence audit shows that lexicographic ordering creates unacceptable temporal clustering, stop before manifest freeze and issue a protocol amendment; do not hand-pick replacements.

### 4.5 Provenance records

For every file, retain:

- official source and dataset version;
- source landing page and direct download URL, where available;
- license name/text URL and a local snapshot or checksum of the terms;
- acquisition timestamp in UTC;
- source split and dataset-provided condition;
- original relative filename and original SHA-256;
- original width, height, mode, and EXIF orientation;
- any sequence/scene/pair identifier supplied by the dataset;
- inclusion/exclusion decision and reason;
- preprocessing configuration and resulting image checksum.

Do not redistribute original dataset images in a review bundle unless their terms explicitly permit redistribution. A report bundle should default to manifests, hashes, scripts, ratings, and authorized visual derivatives only.

---

## 5. Phase 2B — Optional paired cross-domain evaluation

Phase 2B is not active in protocol v1.0. It may be activated only after a candidate dataset passes all of these gates:

1. It is outside the primary Phase 1 evaluation domains and not listed in the checked-in ThermalGen training configuration.
2. It contains genuinely paired, spatially aligned RGB and thermal images from the same scene/time or a documented synchronization process.
3. The thermal target is real sensor data, not a color map, pseudo-label, or generated image.
4. The license permits the planned evaluation and reporting.
5. A test split is available or can be frozen without training leakage.
6. Exact- and near-duplicate checks against Phase 1 and the ThermalGen training corpus, to the extent available, pass.
7. Alignment and dynamic-range audits pass on a blinded random sample.
8. Sample count is sufficient for the intended metric; FID must be labeled unstable if the dataset is small.

If activated, Phase 2B must use a separate manifest, results directory, tables, and claims. PSNR, SSIM, LPIPS, and FID may be reported for Phase 2B. They must not be pooled with or presented as validation metrics for Phase 2A.

The required wording distinction is:

- Phase 2A provides **unpaired qualitative generalization evidence**.
- Phase 2B, if activated, provides **paired quantitative cross-domain evidence**.

---

## 6. Frozen preprocessing policy

The same deterministic preprocessing is used for every condition and both solvers.

1. Decode the original file and apply EXIF orientation.
2. Convert to three-channel sRGB. Do not apply enhancement, denoising, dehazing, gamma correction, histogram equalization, or synthetic darkening.
3. Preserve aspect ratio and resize so the shorter side is exactly 256 pixels using bilinear interpolation with antialiasing.
4. Take one exact 256 × 256 center crop. For an odd excess pixel, the extra pixel remains on the right or bottom; record the integer crop box.
5. Convert to floating point in `[0,1]`.
6. Normalize each RGB channel with mean `0.5` and standard deviation `0.5`, giving `[-1,1]`, consistent with the current ThermalGen inference path.
7. Save the preprocessed RGB preview used for evaluation and its SHA-256.

Frozen policy identifier:

```text
rgb_srgb_shorter256_bilinear_antialias_centercrop256_norm0.5_v1
```

No crop may be moved or replaced after viewing model output. The original image, preprocessed RGB, and generated TIR must remain linked by `sample_id`.

---

## 7. CFG and thermal-style policy

### 7.1 Frozen choice

Use one configuration for every Phase 2A image:

```text
style_condition = MSRS
dataset_idx = 10
cfg_scale = 2.0
```

This is a **single fixed policy**, not a per-condition or per-image policy.

### 7.2 Rationale and limits

- A common setting prevents scene condition from being confounded with a different style label or guidance scale.
- MSRS conditioning and CFG 2.0 were exercised in the controlled Phase 1 protocol and provide an auditable continuation point.
- Phase 1 does not establish that CFG 2.0 or MSRS style is globally optimal for unseen imagery. Phase 2 must not make that claim.
- A No-CFG run would disable classifier-free guidance, but the model would still receive a dataset style label; it does not eliminate the style-conditioning choice.
- Condition-specific tuning after output inspection is prohibited.

Any future No-CFG, alternative-style, or condition-specific comparison is a separate ablation requiring a new protocol version and new blinded ratings.

---

## 8. Seed and determinism policy

Each main Phase 2A image receives exactly one fixed seed:

```text
base_seed = 42
sample_seed = base_seed + global_sample_index
```

The global index is the zero-based position in the canonical manifest. Euler-20 and Dopri5 use the same `sample_seed` for the same reference image.

The run must log Python, NumPy, and PyTorch seeds; deterministic-algorithm settings; CUDA/cuDNN versions; GPU model; precision; model revision; and code revision. Deterministic manifest regeneration must be byte-for-byte identical.

Multi-seed inference is excluded from v1.0 because it does not answer the primary condition-generalization question efficiently. A seed-robustness study may be added only through a preregistered amendment before examining extra outputs.

---

## 9. Dopri5 author-reference subset

Select 10 images per condition from the already frozen 35-image stratum. For ordered stratum size `n=35` and `k=10`, use:

```text
index(j) = floor(j * (n - 1) / (k - 1)),  j = 0, ..., 9
```

This produces 50 unique reference images spread over the complete selected stratum. The subset is fixed in the manifest before inference.

Run the same 50 images and seeds with:

| Configuration | Solver settings | Role |
|---|---|---|
| Primary | Euler, 20 intervals, exact NFE=20 | Efficient Phase 2 benchmark |
| Author reference | Dopri5, 50 output points, `atol=1e-6`, `rtol=1e-3`; measure actual NFE | Small sensitivity anchor |

The Dopri5 subset is not the main benchmark. `output_points=50` must never be reported as fixed NFE=50. Log synchronized model-only latency, end-to-end latency, actual NFE, peak allocated CUDA memory, and peak reserved CUDA memory for both solvers.

For blinded comparison, each Euler/Dopri5 pair receives neutral labels `A` and `B`; A/B side is deterministically randomized per sample. Raters do not see solver names.

H5 will be summarized using paired score differences, per-condition direction changes, and rater preference. As an interpretable descriptive criterion, the qualitative conclusion is called stable only if at least 80% of image pairs differ by no more than one point in Overall score and no condition's mean Overall score changes by more than 0.5. This threshold does not prove numerical equivalence.

---

## 10. Blinded human evaluation

### 10.1 Raters and presentation

- Minimum: **2 independent raters**. Preferred: 3 if available.
- Raters complete a short calibration set that is not part of the 175 scored images.
- Primary images use neutral IDs such as `P2A_000001`; filenames, source datasets, seeds, style labels, CFG, and solver names are hidden.
- Rating order is deterministic but apparently random: sort by `SHA256("20260926" + sample_id + presentation_id)`. The blinding seed is `20260926`.
- Raters score independently before discussion.
- The UI displays the exact 256 × 256 preprocessed RGB beside the generated 256 × 256 TIR. It does not display the original uncropped source.
- Euler/Dopri5 reference items use randomized A/B labels and balanced side placement.
- Raters may take breaks; an item cannot be edited after the full rating set is unblinded.

### 10.2 Two-pass design for cross-condition consistency

Cross-condition consistency cannot be judged reliably from one isolated image. Therefore:

1. **Pass 1:** randomized item-level ratings for Geometry, Object position, Thermal realism, Contrast, Artifact freedom, Hallucination freedom, Non-grayscale thermal transformation, and Overall quality.
2. **Pass 2:** after Pass 1 is locked, raters view anonymized condition galleries in randomized condition order and assign one Cross-condition consistency score to each condition. Configuration and solver identities remain hidden.

The condition labels may be revealed in Pass 2 because the criterion explicitly concerns behavior by condition. Pass 2 cannot modify Pass 1 scores.

### 10.3 Direction of scores

All fields use the same direction: **5 is best and 1 is worst**. Consequently, `artifact_freedom` and `hallucination_freedom` are stored instead of ambiguous severity values. Reports may display them as Artifact and Hallucination, but must state that higher is better.

### 10.4 Frozen 1–5 rubric

| Criterion | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Geometry preservation | Major structural deformation; scene layout is unreliable | Several obvious warped/broken structures | Main layout survives but local geometry errors are visible | Geometry is preserved with only minor local errors | Scene structure and boundaries are consistently preserved |
| Object-position preservation | Multiple objects disappear, shift, merge, or appear in wrong locations | At least one salient object has a clear location/extent error | Salient objects remain broadly aligned with some boundary or small-object errors | Nearly all objects remain correctly placed; minor edge errors only | All visible salient objects and spatial relationships are retained |
| Thermal realism / plausibility | Intensities are physically/semantically implausible across most of the image | Multiple strong hot/cold assignments conflict with scene context | Mixed result: broadly thermal-looking but with notable questionable regions | Mostly plausible thermal semantics with small uncertainties | Coherent, contextually plausible thermal appearance throughout |
| Object-background thermal contrast | Contrast reversals or collapse make major objects indistinguishable | Weak or implausible separation for several salient objects | Some useful separation, but inconsistent or overly RGB-driven | Clear, mostly plausible separation with minor failures | Strong, context-appropriate separation without exaggerated halos |
| Artifact freedom | Severe noise, tiling, bands, halos, saturation, or texture corruption dominates | Multiple conspicuous artifacts affect interpretation | Noticeable artifacts exist but the scene remains interpretable | Only minor localized artifacts | No visible generation artifact of practical concern |
| Hallucination freedom | Large fabricated structures/objects or removal of major content | Clear invented or missing salient content in multiple regions | Local hallucination or omission exists but is not dominant | Only small questionable details | No apparent invented, removed, or semantically reassigned content |
| Cross-condition consistency (Pass 2) | Thermal mapping rules collapse or reverse across most images in the condition | Frequent inconsistent behavior within the condition | Mixed consistency with recurring exceptions | Generally consistent with a few exceptions | Stable thermal-mapping behavior across the condition gallery |
| Non-grayscale thermal transformation | Output is effectively a luminance/grayscale copy of RGB | Mostly follows RGB brightness/texture with little thermal reinterpretation | Mixture of grayscale copying and thermal-semantic transformation | Predominantly thermal-semantic with minor RGB-luminance leakage | Clearly thermal-semantic; visible-light brightness/texture is not merely copied |
| Overall quality | Unusable or misleading | Poor; major failures limit use | Acceptable demonstration with important limitations | Good; convincing with minor issues | Excellent; coherent, plausible, and free of material defects |

Raters may use `cannot_rate` only for a documented UI/file failure. It is not a substitute for a low score.

### 10.5 Rating data fields

At minimum:

```text
rater_id, presentation_id, sample_id, pass, rating_timestamp_utc,
geometry, object_position, thermal_realism, contrast,
artifact_freedom, hallucination_freedom,
non_grayscale_thermal, cross_condition_consistency,
overall, solver_preference, failure_tags, comment
```

Rater identities should be pseudonymous. Free-text comments must not reveal solver/configuration information.

---

## 11. Analysis plan

### 11.1 Phase 2A summaries

For each item and criterion, average the independent rater scores. For each condition, report:

- N;
- mean ± sample standard deviation of per-image rater means;
- median and interquartile range, because the scale is ordinal;
- score distribution from 1 to 5;
- proportion of failure cases;
- 95% bootstrap confidence interval as a descriptive uncertainty measure.

Required main table:

| Condition | N | Geometry | Thermal realism | Contrast | Artifact freedom | Hallucination freedom | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|
| Day | 35 | | | | | | |
| Night | 35 | | | | | | |
| Indoor | 35 | | | | | | |
| Low-light | 35 | | | | | | |
| Fog/Rain | 35 | | | | | | |

Object-position and Non-grayscale scores must appear in the detailed table. Pass-2 Cross-condition consistency is reported separately because it is a condition-level rating.

### 11.2 Rater agreement

Report:

- ordinal Krippendorff's alpha per criterion as the primary agreement statistic;
- exact agreement and agreement within one scale point;
- quadratic-weighted Cohen's kappa when exactly two raters participate;
- ICC(2,k) for averaged criterion/Overall scores as a secondary continuous-scale summary.

Any rater-pair difference of two or more points is flagged for review. Review may add an adjudication note but must not replace the original independent scores.

### 11.3 Hypothesis-facing descriptive analyses

- **H1/H7:** compare distributions and failure-tag profiles across all five conditions.
- **H2:** preregistered contrasts are Night vs Day and Low-light vs Day for Thermal realism, Hallucination freedom, and Overall.
- **H3:** compare Indoor vs pooled outdoor conditions and inspect indoor-specific failure tags.
- **H4:** compare Fog/Rain vs Day for Geometry, Contrast, and Overall.
- **H5:** paired Euler-20 vs Dopri5 score differences on the 50-image subset, including the stability criterion in Section 9.
- **H6:** count and inspect items with `non_grayscale_thermal <= 2` after averaging raters.

If formal tests are added before scores are opened, use ordinal/non-parametric methods, report effect sizes and confidence intervals, and control multiplicity. Do not convert exploratory p-values into confirmatory claims.

### 11.4 Failure cases and examples

A sample enters the failure-case list if any of these hold:

- mean Overall score <= 2;
- mean of any core criterion <= 2;
- at least half of raters apply a failure tag;
- the run or metadata integrity check fails.

Top and bottom examples are selected mechanically as the five highest and five lowest mean Overall scores per condition. Ties are resolved by ascending `sample_id`. They must be labeled rubric-extreme examples, not a representative random sample.

---

## 12. Deterministic manifest design

### 12.1 Files

```text
ThermalGen/results_phase2/manifests/
  phase2a_source_registry.json
  phase2a_candidates.jsonl
  phase2a_manifest_175.json
  phase2a_manifest_175.json.sha256
  phase2a_dopri5_reference_50.json
  phase2a_dopri5_reference_50.json.sha256
```

### 12.2 Top-level schema

```json
{
  "protocol_id": "thermalgen_phase2_generalization_v1.0",
  "track": "phase2a_unpaired",
  "created_at_utc": null,
  "acquisition_date_utc": null,
  "total_samples": 175,
  "condition_order": ["day", "night", "indoor", "low_light", "fog_rain"],
  "target_per_condition": 35,
  "sampling_strategy": "condition-stratified deterministic uniform-index subsampling",
  "preprocessing_policy_id": "rgb_srgb_shorter256_bilinear_antialias_centercrop256_norm0.5_v1",
  "base_seed": 42,
  "model": "xjh19972/ThermalGen-L-2",
  "model_revision": null,
  "style_condition": "MSRS",
  "dataset_idx": 10,
  "cfg_scale": 2.0,
  "primary_solver": "euler",
  "primary_nfe": 20,
  "code_revision": null,
  "source_registry_sha256": null,
  "samples": []
}
```

Values shown as `null` are filled from actual acquisition/runtime state; they must never be invented.

### 12.3 Sample schema

Each record contains at least:

```json
{
  "global_sample_index": 0,
  "sample_id": "P2A_000001",
  "condition": "day",
  "condition_sample_index": 0,
  "source": "ACDC",
  "source_version": null,
  "source_url": "https://acdc.vision.ee.ethz.ch/download",
  "download_url": null,
  "license": "ACDC non-commercial terms",
  "license_url": null,
  "license_snapshot_sha256": null,
  "acquired_at_utc": null,
  "source_split": "val_ref",
  "source_condition": "normal",
  "original_filename": null,
  "original_relative_path": null,
  "file_sha256": null,
  "perceptual_hash": null,
  "sequence_id": null,
  "scene_id": null,
  "paired_scene_id": null,
  "width": null,
  "height": null,
  "color_mode": null,
  "exif_orientation": null,
  "inclusion_status": "included",
  "exclusion_reason": null,
  "preprocessing": {
    "policy_id": "rgb_srgb_shorter256_bilinear_antialias_centercrop256_norm0.5_v1",
    "resize_width": null,
    "resize_height": null,
    "crop_xywh": null,
    "interpolation": "bilinear",
    "antialias": true,
    "rgb_mean": [0.5, 0.5, 0.5],
    "rgb_std": [0.5, 0.5, 0.5],
    "output_size": [256, 256],
    "preprocessed_sha256": null
  },
  "seed": 42,
  "model": "xjh19972/ThermalGen-L-2",
  "model_revision": null,
  "style_condition": "MSRS",
  "dataset_idx": 10,
  "cfg_scale": 2.0,
  "solver": "euler",
  "nfe": 20,
  "is_dopri5_reference": false
}
```

The canonical manifest is UTF-8 JSON with sorted keys, two-space indentation, LF newlines, and exactly one final newline. Because a file cannot contain its own ordinary SHA-256 without changing the hash, the final hash is stored in the `.sha256` sidecar and execution log, not as a self-referential manifest field.

### 12.4 Integrity gates

Before any inference, verify:

- exactly 35 samples per condition and 175 total;
- Fog/Rain contains exactly 18 fog and 17 rain images;
- unique `sample_id`, original SHA-256, and `(source, original_relative_path)`;
- no near-duplicate pairs left unresolved;
- no selected ACDC normal/adverse corresponding scene appears twice;
- no Phase 1 manifest hash overlap;
- all licenses and acquisition dates are populated;
- all images preprocess to exactly 256 × 256;
- all seeds equal `42 + global_sample_index`;
- exactly 10 reference samples per condition and 50 total;
- byte-for-byte regeneration produces the same manifest SHA-256.

Any failed gate stops execution.

---

## 13. Implementation plan — files to create after approval

No files in this section are implemented by this protocol-freeze step.

```text
ThermalGen/
  prepare_phase2_manifest.py
  eval_phase2_generalization.py
  prepare_phase2_blinding.py
  analyze_phase2_ratings.py
  validate_phase2_run.py
  eval_phase2_paired.py                 # optional Phase 2B only
  run_phase2a_euler20.ps1
  run_phase2a_dopri5_reference.ps1
  results_phase2/
    source_registry/
    manifests/
    inputs_preprocessed/
    predictions/
      euler20/
      dopri5_reference/
    metadata/
    human_evaluation/
      blinded_packages/
      ratings_raw/
      ratings_locked/
    summaries/
    failure_cases/
    logs/
```

### 13.1 Script responsibilities

- `prepare_phase2_manifest.py`: audit sources/licenses, enumerate candidates, exclude duplicates, preprocess deterministically, select 175 samples, create the 50-image reference subset, and generate canonical hashes.
- `eval_phase2_generalization.py`: run one solver/configuration, consume only manifest-defined inputs/seeds, save outputs and per-sample metadata, profile latency/VRAM/NFE, and resume safely.
- `prepare_phase2_blinding.py`: create neutral presentation IDs, deterministic randomized order, blinded A/B reference pairs, and the empty rating template.
- `analyze_phase2_ratings.py`: validate locked ratings, calculate summaries/agreement/failure lists/top-bottom examples, and compare Euler/Dopri5.
- `validate_phase2_run.py`: verify hashes, counts, dimensions, metadata completeness, duplicate absence, and configuration signatures.
- `eval_phase2_paired.py`: optional separate Phase 2B runner and paired metrics; it must never consume the Phase 2A manifest.

### 13.2 Proposed CLI

Manifest preparation:

```powershell
python prepare_phase2_manifest.py `
  --source-registry results_phase2/source_registry/phase2a_sources.json `
  --target-per-condition 35 `
  --fog-count 18 `
  --rain-count 17 `
  --base-seed 42 `
  --preprocess-policy rgb_srgb_shorter256_bilinear_antialias_centercrop256_norm0.5_v1 `
  --output results_phase2/manifests/phase2a_manifest_175.json
```

Primary Euler-20:

```powershell
python eval_phase2_generalization.py `
  --manifest results_phase2/manifests/phase2a_manifest_175.json `
  --model xjh19972/ThermalGen-L-2 `
  --style-condition MSRS `
  --dataset-index 10 `
  --cfg-scale 2.0 `
  --solver euler `
  --num-steps 20 `
  --seed-policy manifest `
  --output-dir results_phase2/predictions/euler20 `
  --resume
```

Dopri5 reference only:

```powershell
python eval_phase2_generalization.py `
  --manifest results_phase2/manifests/phase2a_dopri5_reference_50.json `
  --model xjh19972/ThermalGen-L-2 `
  --style-condition MSRS `
  --dataset-index 10 `
  --cfg-scale 2.0 `
  --solver dopri5 `
  --num-steps 50 `
  --atol 1e-6 `
  --rtol 1e-3 `
  --seed-policy manifest `
  --output-dir results_phase2/predictions/dopri5_reference `
  --resume
```

Blinding and analysis:

```powershell
python prepare_phase2_blinding.py `
  --manifest results_phase2/manifests/phase2a_manifest_175.json `
  --reference-manifest results_phase2/manifests/phase2a_dopri5_reference_50.json `
  --blinding-seed 20260926 `
  --output-dir results_phase2/human_evaluation/blinded_packages

python analyze_phase2_ratings.py `
  --manifest results_phase2/manifests/phase2a_manifest_175.json `
  --ratings-dir results_phase2/human_evaluation/ratings_locked `
  --output-dir results_phase2/summaries
```

These commands are designs, not authorization to run them. Exact argument names may change during implementation, but the frozen scientific values may not.

### 13.3 Resume and failure recovery

- Write each prediction and metadata record to a temporary file, validate it, then atomically rename it.
- A sample is complete only when image, metadata, checksum, dimensions, seed, configuration signature, timing, memory, and NFE checks all pass.
- On `--resume`, skip only fully validated samples whose manifest hash and configuration signature match.
- Quarantine partial/corrupt outputs; do not count or silently overwrite them.
- Abort on manifest hash mismatch, model/style/CFG/solver mismatch, non-finite output, wrong size, missing provenance, or unexpected NFE.
- Record failures in append-only JSONL and a human-readable execution log.
- Re-running the same manifest and configuration must preserve sample order and seeds.

---

## 14. Required outputs

Phase 2A must produce:

1. deterministic image manifest and SHA-256 sidecar;
2. source/license registry and candidate/exclusion audit;
3. per-sample inference metadata;
4. preprocessed RGB/generated-TIR image pairs;
5. locked raw human-rating CSV files;
6. per-condition summary table with mean ± standard deviation;
7. detailed medians, IQRs, distributions, and uncertainty intervals;
8. machine-readable failure-case list and failure tags;
9. deterministic top/bottom example lists;
10. rater-agreement statistics;
11. blinded Euler-20 vs Dopri5 reference comparison;
12. synchronized model-only latency, practical end-to-end time, peak allocated/reserved GPU memory, and actual NFE summary;
13. a concise technical execution log containing commands, hashes, environment, warnings, and deviations.

Recommended final report files:

```text
ThermalGen/results_phase2/summaries/phase2a_condition_summary.csv
ThermalGen/results_phase2/summaries/phase2a_condition_summary.md
ThermalGen/results_phase2/summaries/phase2a_rater_agreement.json
ThermalGen/results_phase2/summaries/phase2a_failure_cases.csv
ThermalGen/results_phase2/summaries/phase2a_euler_vs_dopri5.csv
ThermalGen/results_phase2/summaries/phase2a_runtime_memory.csv
ThermalGen/MOC_PHASE_2A_EXECUTION_LOG.md
```

---

## 15. Runtime and effort estimate

### 15.1 Model-only Euler-20 time

Using the measured Phase 1 Euler-20 latency of approximately **1.18 seconds/image** on the RTX 5060 Ti:

| Images | Pure model inference |
|---:|---:|
| 100 | 118 s = 1 min 58 s |
| 150 | 177 s = 2 min 57 s |
| 175 | 206.5 s = 3 min 27 s |
| 200 | 236 s = 3 min 56 s |
| 250 | 295 s = 4 min 55 s |

These are synchronized model-only estimates and exclude model loading, decoding, preprocessing, image writes, validation, and report generation.

### 15.2 Practical Euler-20 time

Allowing approximately 10% per-sample overhead plus 2–4 minutes for startup, model loading, manifest validation, and finalization:

| Images | Practical end-to-end estimate |
|---:|---:|
| 100 | about 4–7 min |
| 150 | about 5–7 min |
| 175 | about 6–8 min |
| 200 | about 6–9 min |
| 250 | about 8–10 min |

Actual wall time must be measured; the ranges are planning estimates.

### 15.3 Dopri5 reference and total Phase 2A GPU time

Phase 1 Dopri5 model-only latency ranged approximately from 2.54 to 2.97 seconds/image across evaluated datasets. Using the conservative 2.97 seconds/image value:

- Dopri5 reference, 50 images: approximately **148.5 s = 2 min 29 s** model-only.
- The same 50 Euler-20 outputs cost approximately **59 s**, but are already included in the main 175-image run.
- Main Euler-20 N=175 plus incremental Dopri5 N=50: approximately **355 s = 5 min 55 s** model-only.
- Practical total for both inference runs: approximately **10–15 minutes**, assuming no download time, failures, or reruns.

Dopri5 is adaptive, so actual NFE and latency on unseen inputs may lie outside the Phase 1 range. Report measured values rather than treating this estimate as a guarantee.

Phase 2B runtime is not estimated until a dataset and sample count are approved.

### 15.4 Human evaluation time

The rating workload is 175 primary presentations plus 50 blinded A/B reference presentations. At roughly 60–90 seconds per presentation, plus calibration, breaks, and condition-level Pass 2:

- approximately **4.5–6.5 hours per rater**;
- approximately **9–13 person-hours** for the required two raters;
- approximately **13.5–19.5 person-hours** for three raters.

A 10-item interface pilot should measure actual rating speed and usability. The pilot may improve UI wording but may not alter the frozen scientific rubric after scored ratings begin.

---

## 16. Remaining risks and limitations

1. **No thermal ground truth in Phase 2A:** ratings establish perceived plausibility and preservation, not physical temperature accuracy.
2. **Human-rater subjectivity:** training, multiple independent raters, blinding, and agreement statistics reduce but do not eliminate it.
3. **Style-conditioning ambiguity:** a fixed MSRS label is necessary for a controlled run but may favor road-like imagery and disadvantage Indoor scenes.
4. **CFG external validity:** CFG 2.0 is a frozen continuation setting, not a globally optimized in-the-wild value.
5. **Source-domain imbalance:** ACDC supplies several outdoor strata while other datasets supply Indoor and Low-light; condition and source effects are partly confounded.
6. **Small sample size:** 35 images per condition supports a mini-benchmark, not population-wide performance claims.
7. **Crop effects:** deterministic center cropping may remove peripheral content, although it prevents manual output-aware cropping.
8. **Unknown checkpoint data history:** absence from the checked-in training list does not prove zero pretraining or checkpoint overlap.
9. **Dark Zurich license gate:** exact official distributed terms must be archived before acquisition; unresolved terms block Low-light collection.
10. **Dopri5 variability:** adaptive NFE and runtime depend on the input.
11. **Ordinal statistics:** means are included for readability but must be accompanied by medians/distributions and not treated as interval-scale truth.
12. **Thermal realism expertise:** non-expert raters may judge visual plausibility rather than sensor-physical correctness; ideally at least one rater has thermal-imaging experience.
13. **Phase 2B availability:** a suitable external paired dataset may not pass alignment, licensing, leakage, or size checks.

---

## 17. Authorization gates and stop point

### Gate A — current status: protocol review

- [x] Scientific questions and hypotheses defined
- [x] Phase 2A and optional Phase 2B separated
- [x] Conditions and exact target counts frozen
- [x] Preprocessing frozen
- [x] Style/CFG policy frozen
- [x] Seed policy frozen
- [x] Human-rating rubric and blinding procedure frozen
- [x] Dopri5 reference subset defined
- [x] Manifest schema and integrity gates defined
- [x] Implementation files and CLI proposed
- [x] Runtime and human-effort estimates recorded
- [ ] Protocol approved by project owner

### Gate B — required before image collection

- [ ] Recheck every source URL and license on acquisition date
- [ ] Archive exact Dark Zurich official license/terms
- [ ] Confirm download/storage is permitted
- [ ] Implement and test source registry and manifest builder

### Gate C — required before full inference

- [ ] Generate and hash the 175-image manifest
- [ ] Pass duplicate, scene-overlap, split, provenance, and regeneration checks
- [ ] Run a small multi-condition smoke test
- [ ] Verify Euler NFE, Dopri5 actual-NFE logging, latency, VRAM, output size, and resume behavior
- [ ] Generate a pre-run technical log for review
- [ ] Receive explicit authorization for full Phase 2A inference

**Hard stop:** This document does not authorize downloads, image collection, code implementation, smoke tests, or full GPU inference. The next action is project-owner review of protocol v1.0.

---

## 18. Execution addendum — 2026-09-26

The later Wikimedia execution design was approved and executed without changing the frozen scientific rules.

- [x] Project-owner authorization received
- [x] Wikimedia URLs, licenses, authors, hashes, and acquisition provenance archived
- [x] Cached registry retained; rate limiting, `Retry-After`, exponential backoff, and contact-bearing User-Agent used
- [x] Final source-only audit passed for Day, Night, Indoor, Low-light, and Fog/Rain
- [x] Full manifest frozen at 175 images, 35 per condition
- [x] Full manifest SHA-256: `50bc9be45ce6f1ed9f1a59248d8df8284bbdff03bd0ae59a04e444639e36e80b`
- [x] Zero exact or perceptual duplicates in the final set
- [x] ThermalGen-L/2 Euler-20 completed for 175/175 images, exact NFE 20
- [x] OpenCV heuristic diagnostics and deterministic 60-image review subset generated
- [x] Dopri5-50 author-reference subset completed for 50/50 images; actual NFE 32–62, mean 47.0
- [x] Blinded RGB | generated-TIR review assets and blank rating templates generated
- [ ] Human item-level and condition-consistency ratings completed
- [ ] Inter-rater agreement and final hypothesis assessment completed

No paired ground-truth thermal images were used, so no PSNR, SSIM, LPIPS, or FID claim is made. Automated execution ends here; the remaining work is human visual verification. The detailed measured results, paths, limitations, and handoff instructions are recorded in `ThermalGen/MOC_THUC_NGHIEM_PHASE_2_GENERALIZATION.md`.
