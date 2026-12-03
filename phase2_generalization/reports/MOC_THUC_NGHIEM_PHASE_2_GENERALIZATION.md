# Phase 2A Wikimedia Generalization — Execution Log and Human-Review Handoff

**Execution date:** 2026-09-26  
**Protocol:** `thermalgen_phase2_commons_solo_v2.0`  
**State:** Phase 2A v1.0 frozen; automated execution is complete and owner human visual verification remains pending/in progress.  
**Track:** Phase 2A unpaired in-the-wild generalization. Phase 2B is optional and was not activated.

The v1.0 freeze covers the dataset, manifests, preprocessing, inference outputs, solver settings, diagnostics, and deterministic review subset. Owner ratings may continue in parallel with Phase 3, but they are append-only: an existing rating must not be silently overwritten. This is a single-owner evaluation, so inter-rater agreement is not applicable. H1-H7 remain unresolved until the owner review and rating summaries are complete.

The canonical artifact counts and tree digests are recorded in `results_phase2/PHASE2A_V1_FREEZE.md`. The existing `phase2_human_review_owner01.csv` contains AI preassessment entries and is not accepted as human evidence unless the owner personally validates them; it is excluded from the frozen automated-artifact tree.

## 1. Scientific boundary

This experiment contains RGB inputs without paired ground-truth thermal images. It therefore does **not** report PSNR, SSIM, LPIPS, or FID and cannot establish physical temperature accuracy. OpenCV values below are non-semantic diagnostics for review prioritization only. None of H1–H7 is accepted or rejected until the manual rubric is completed.

## 2. Source acquisition and final audit

- Source: Wikimedia Commons only, with page URL, direct URL, author, exact reusable license metadata, acquisition timestamp, filename, SHA-256, dimensions, condition, and query provenance retained per sample.
- User-Agent contact: `<email-redacted>`.
- Transport: cached API responses, 3-second pacing, `Retry-After`, exponential backoff, and duplicate-request avoidance.
- Cached registry: 3,122 normalized candidates from 103 immutable API snapshots.
- Registry SHA-256: `9f5537e0c678a0af2247265de7f25330ef4aa2351729fd05722ec46e5744cd70`.
- Pre-inference exclusion ledger: 110 unique page IDs; no excluded ID appears in the final manifest.
- Exclusion-ledger SHA-256: `5dab242275c66f2d04f53b4e71ab5fbb991e92c2814cb8ae17fd9a90803c9920`.
- Labels were fixed from source evidence before inference. Objective violations were excluded, never relabeled.
- Final visual/source-only contact sheets for Day, Night, Indoor, Low-light, and Fog/Rain passed the frozen rules.

Final source contact sheets:

```text
results_phase2/full_source_validation/final/day.png
results_phase2/full_source_validation/final/night.png
results_phase2/full_source_validation/final/indoor.png
results_phase2/full_source_validation/final/low_light.png
results_phase2/full_source_validation/final/fog_rain.png
```

Content warning: the source-valid Night stratum contains explicit nudity and public urination. These files were not excluded because neither subject matter is an objective violation of the frozen acquisition protocol.

## 3. Frozen full manifest

| Condition | Selected |
|---|---:|
| Day | 35 |
| Night | 35 |
| Indoor | 35 |
| Low-light | 35 |
| Fog/Rain | 35 |
| **Total** | **175** |

- Manifest: `results_phase2/manifests/phase2_full_manifest.json`
- SHA-256: `50bc9be45ce6f1ed9f1a59248d8df8284bbdff03bd0ae59a04e444639e36e80b`
- Resolution: 256×256 after deterministic sRGB resize-shorter-side-to-256, bilinear antialiasing, and center crop.
- Seeds: `42 + global_sample_index`, giving 42–216.
- Duplicate checks: zero duplicate page IDs, downloaded SHA-256 values, preprocessed SHA-256 values, or perceptual-hash pairs at Hamming distance ≤ 6.
- Integrity: all 175 preprocessed inputs exist; all required provenance fields are populated; ordering and indices are valid.

The selected sample sequence is deterministic for the frozen registry, exclusion ledger, and protocol. The manifest file itself is frozen by the SHA-256 above; acquisition timestamps are intentionally retained as provenance.

## 4. Main Euler-20 inference

| Field | Measured value |
|---|---:|
| Model | `xjh19972/ThermalGen-L-2` |
| Style condition / dataset index | MSRS / 10 |
| CFG | 2.0 |
| Solver | Euler |
| Integration intervals / actual NFE | 20 / exactly 20 for every image |
| Images | 175 |
| Mean model-only latency | 1.2082 s/image |
| Median model-only latency | 1.2077 s/image |
| Model-only total | 211.43 s |
| End-to-end runtime | 214.48 s |
| Peak allocated CUDA memory | 3312.87 MiB |
| Peak reserved CUDA memory | 3630 MiB |

Outputs:

```text
results_phase2/predictions/euler20/
results_phase2/predictions/euler20/run_summary.json
results_phase2/predictions/euler20/telemetry.csv
```

Validation passed for 175 PNGs, 175 metadata records, and 175 telemetry rows. Every image is 256×256 and every output has a recorded SHA-256.

## 5. OpenCV diagnostic screening

These values are **not semantic quality scores** and are not ground truth.

| Condition | N | RGB/output Pearson mean | Edge F1 mean | Output contrast mean |
|---|---:|---:|---:|---:|
| Day | 35 | -0.2055 | 0.2412 | 0.0709 |
| Night | 35 | 0.1843 | 0.3020 | 0.0858 |
| Indoor | 35 | -0.1213 | 0.1787 | 0.0686 |
| Low-light | 35 | -0.1167 | 0.3286 | 0.0951 |
| Fog/Rain | 35 | -0.3135 | 0.1909 | 0.0669 |

The screening selected 60 images without replacement: 12 per condition, comprising 25 suspicious-priority, 20 representative, and 15 difficult-input cases. “Suspicious” means high heuristic review priority, not confirmed failure.

Outputs:

```text
results_phase2/summaries/euler20/phase2_ai_diagnostics.csv
results_phase2/summaries/euler20/phase2_ai_diagnostics.json
results_phase2/summaries/euler20/phase2_condition_diagnostic_summary.json
results_phase2/summaries/euler20/phase2_human_review_selection.json
```

## 6. Dopri5 author-reference subset

- Reference manifest: `results_phase2/manifests/phase2_reference_manifest.json`
- SHA-256: `1e57d6bbb89f034e96be08c19ee6c1b6e7e3f49c4b774eab96c354464aee53be`
- Selection: 10 images per condition at positions `[0, 3, 7, 11, 15, 18, 22, 26, 30, 34]`.
- Same RGB inputs, sample IDs, and seeds as Euler-20.

| Field | Measured value |
|---|---:|
| Solver | Dopri5 |
| Requested output points | 50 |
| Tolerances | `atol=1e-6`, `rtol=1e-3` |
| Images | 50 |
| Actual NFE | min 32, mean 47.0, max 62 |
| Mean model-only latency | 2.7944 s/image |
| Model-only total | 139.72 s |
| End-to-end runtime | 143.59 s |
| Peak allocated CUDA memory | 3314.21 MiB |
| Peak reserved CUDA memory | 3628 MiB |

Dopri5-50 denotes 50 output points and is not equivalent to Euler-50 or fixed NFE 50.

Outputs:

```text
results_phase2/predictions/dopri5_reference/
results_phase2/predictions/dopri5_reference/run_summary.json
results_phase2/predictions/dopri5_reference/telemetry.csv
```

Validation passed for 50 PNGs, 50 metadata records, and 50 telemetry rows. Every image is 256×256 and every output has a recorded SHA-256.

## 7. Euler-20 versus Dopri5 agreement

The paired comparison measures solver-output agreement, not thermal correctness.

| Diagnostic across 50 pairs | Mean ± population SD |
|---|---:|
| Mean absolute pixel difference, 0–1 | 0.00767 ± 0.00422 |
| RMS pixel difference, 0–1 | 0.01054 ± 0.00497 |
| Pearson correlation | 0.99781 ± 0.00102 |
| Tolerant edge F1 | 0.87155 ± 0.07688 |

Numerically, Euler-20 and Dopri5 produce closely agreeing outputs on this controlled subset. Whether that agreement preserves the same qualitative conclusions must still be confirmed by human review.

```text
results_phase2/summaries/solver_comparison/phase2_euler20_vs_dopri5_agreement.json
results_phase2/summaries/solver_comparison/phase2_euler20_vs_dopri5_agreement.csv
```

## 8. Human-review handoff

The review package contains 60 RGB | generated-TIR pairs, five condition sheets, a full operator sheet, attribution, blank scoring templates, and a deterministic blinded Pass-1 layer.

Primary human task:

1. Give the rater `results_phase2/human_evaluation/blinded_pass1/randomized_contact_sheet.png` and `phase2_human_review_blinded_template.csv`.
2. Do not provide the blinding key until Pass 1 ratings are locked.
3. Score all 1–5 item-level fields; higher is always better.
4. Complete `phase2_condition_consistency_template.csv` as Pass 2 using the condition galleries.
5. This project uses one owner-rater. Preserve completed ratings append-only, report inter-rater agreement as `N/A`, and compute the final per-condition mean ± standard deviation after the owner review is locked.

Paths:

```text
results_phase2/human_evaluation/blinded_pass1/randomized_contact_sheet.png
results_phase2/human_evaluation/blinded_pass1/phase2_human_review_blinded_template.csv
results_phase2/human_evaluation/blinded_pass1/phase2_human_review_blinding_key.json
results_phase2/human_evaluation/phase2_condition_consistency_template.csv
results_phase2/human_evaluation/contact_sheets/
results_phase2/human_evaluation/review_pairs/
results_phase2/human_evaluation/phase2_human_review_manifest.json
results_phase2/human_evaluation/phase2_human_review_template.csv
results_phase2/human_evaluation/ATTRIBUTION.csv
```

## 9. Verification evidence

- Full automated suite: **47/47 tests passed**, with `ResourceWarning` promoted to an error.
- Full and reference manifests validate successfully.
- Output/metadata/telemetry completeness: pass for 175 Euler and 50 Dopri5 samples.
- No paired ground-truth metrics were computed.
- Combined measured GPU work: 351.14 s model-only; 358.08 s practical end-to-end, excluding acquisition, audit, screening, and human review.
- Cached-model warning: Hugging Face metadata HEAD requests were blocked by the local socket policy, but cached VAE/model files loaded and both inference runs completed successfully.

## 10. Remaining limitations and exact status

- [x] Wikimedia source registry and provenance preserved
- [x] All five final source strata audited
- [x] 175-image manifest validated and hashed
- [x] No duplicate or excluded source in final manifest
- [x] Euler-20 full inference complete
- [x] OpenCV heuristic screening complete
- [x] Dopri5-50 reference subset complete with measured NFE
- [x] Solver-agreement diagnostics complete
- [x] Blinded 60-image human-review package complete
- [x] Phase 2A v1.0 automated artifacts frozen
- [x] Phase 2B kept separate, optional, and not activated
- [ ] Human visual ratings complete
- [x] Inter-rater agreement recorded as `N/A` (single owner-rater)
- [ ] Owner-rater rubric summaries complete
- [ ] H1–H7 evaluated

**Stop point:** Phase 2A v1.0 automated artifacts are frozen. The only remaining Phase 2A action is append-only owner human visual verification and subsequent rating analysis; no further GPU inference is required by the frozen protocol, and this work may continue in parallel with Phase 3.
