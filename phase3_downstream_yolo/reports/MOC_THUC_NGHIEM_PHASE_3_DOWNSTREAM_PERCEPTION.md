# Phase 3 — Downstream Perception

Run: phase3_20261001T173922Z

## 1. Executive Summary

**Phase 3: COMPLETE.** All 1,013 frozen TEST pairs passed paired evaluation and fresh result verification. Primary detector seed42; no conditional extra seeds triggered. This is a known-domain thermal substitution benchmark, not unseen-domain generalization. Synthetic thermal retains 30.56% of mAP50 and 26.81% of mAP50–95 under this real-thermal-trained detector. It is not a performance-equivalent replacement for real thermal in this protocol. Overall baseline remains pending Phase2A owner human closure.

| metric | real | synthetic | delta | absolute_gap | retention_percent |
| --- | --- | --- | --- | --- | --- |
| mAP50 | 0.433316 | 0.132410 | -0.300906 | 0.300906 | 30.557452 |
| mAP50-95 | 0.225948 | 0.060568 | -0.165380 | 0.165380 | 26.806275 |
| Precision | 0.441356 | 0.228819 | -0.212537 | 0.212537 | 51.844489 |
| Recall | 0.429911 | 0.138461 | -0.291450 | 0.291450 | 32.206854 |

## 2. Research Question and Scope

How much detection performance survives replacing real FLIR thermal with corresponding ThermalGen output? Same weights, labels, preprocessing, class mapping, NMS and metric implementation. No fusion, RGB-only baseline, synthetic training, generator retuning or TEST threshold selection.

## 3. Frozen Protocol

See [Stage-0 freeze](results_phase3/stage0/PHASE3_STAGE0_FREEZE.md). Training selection is real VAL mAP50-95 alone. AP uses ranked predictions above shared fixed floor0.001, IoU0.50:0.95. Macro P/R uses one real-VAL-selected maximum-macro-F1 threshold per detector seed, shared by both TEST branches; confidence-first correct-class matching at IoU>=0.50. Evaluation FP32, NMS IoU0.7, max_det300, class-aware, no TTA.

## 4. FLIR Aligned Dataset Audit

Existing local Zhang et al. ICIP2020 aligned FLIR VOC variant:4,129 source training and1,013 source test pairs. All10,284 images decoded; RGB and 8-bit thermal640x512. No exact decoded-pixel duplicates or sample-ID leakage. Twenty predeclared paired overlays inspected; residual displacement and night RGB borders remain. Original source data preserved. One1-pixel x overflow clipped in derived labels only. Existing research use under original FLIR terms; no redistribution.

## 5. Split and Class Audit

TRAIN/VAL/TEST=3,716/413/1,013. Original source test unchanged; deterministic whole100-frame numeric-ID proxy groups, subset-sum seed42, split training only. True sequence metadata absent. All four native classes retained before training. Two duplicate TRAIN car boxes removed by Ultralytics: nominal18,282/effective18,280. Dog13 TEST positives is low-support.

| class | train_boxes | val_boxes | test_boxes |
| --- | --- | --- | --- |
| bicycle | 2093 | 473 | 360 |
| car | 18282 | 2326 | 4124 |
| dog | 88 | 7 | 13 |
| person | 7717 | 1270 | 4107 |

## 6. ThermalGen Configuration

L/2, CFG4, fixed Euler20, actual NFE20, FLIR style index21, FP32 batch1,256x256. Seed42+original TEST list index. Direct bilinear-antialiased tensor RGB resize, normalization(x-.5)/.5. Clamp((prediction+1)/2), round255, intensity PNG; replicate grayscale channels for detector. Generator revision a57367b490e6dd0eacbd415cd8594b601ca259fe; SHA256 `fe205a8c2e62f941a54c27cb653512c42ac674d83b090ab4758fff96ebf27a53`.

## 7. Detector Checkpoint / Training Protocol

No trustworthy thermal YOLO11s checkpoint with auditable provenance was found. Local real-thermal training from official COCO YOLO11s initializer; no synthetic images used for training. Ultralytics8.3.180, AdamW lr0.001, weight_decay0.0005, batch16,256 input, AMP, max100epochs, patience20, cosine schedule. Full exact augmentation/settings in configs/detector_config.yaml and checkpoint provenance. Seeds [42].

| seed | epochs | best_VAL_mAP95 | checkpoint_SHA256 |
| --- | --- | --- | --- |
| 42 | 100 | 0.196880 | f858eb1ff4d608c27483b50184adcbfb99e5228cd53b1620971eb1aef72af6c3 |

## 8. Stage-0 Pilot Results

Current wrappers:100 VAL generator images, exact NFE20, first3 tensor-identical reruns;10-epoch detector loss 4.133960 to 2.898430;100 paired VAL evaluation PASS. Earlier attempts archived. Verified pilot startup briefly overlapped GPU usage; runtimes not uncontended latency estimates. Windows Application Control blocked Polars; recovered using pandas-based Ultralytics without changing security policy. All65 repository tests passed before full execution.

## 9. Real Thermal Evaluation

All1013 frozen TEST samples. t*=0.244085491, selected exclusively on real VAL.

| mAP50 | mAP50-95 | Precision | Recall |
| --- | --- | --- | --- |
| 0.433316 | 0.225948 | 0.441356 | 0.429911 |

## 10. Synthetic Thermal Evaluation

All1013 corresponding synthetic samples with file hashes validated before either branch. Same frozen checkpoint SHA256 `f858eb1ff4d608c27483b50184adcbfb99e5228cd53b1620971eb1aef72af6c3`.

| mAP50 | mAP50-95 | Precision | Recall |
| --- | --- | --- | --- |
| 0.132410 | 0.060568 | 0.228819 | 0.138461 |

## 11. Core Metric Comparison

| metric | real | synthetic | delta | absolute_gap | retention_percent |
| --- | --- | --- | --- | --- | --- |
| mAP50 | 0.433316 | 0.132410 | -0.300906 | 0.300906 | 30.557452 |
| mAP50-95 | 0.225948 | 0.060568 | -0.165380 | 0.165380 | 26.806275 |
| Precision | 0.441356 | 0.228819 | -0.212537 | 0.212537 | 51.844489 |
| Recall | 0.429911 | 0.138461 | -0.291450 | 0.291450 | 32.206854 |

Delta=Synthetic−Real; absolute gap=|delta|. Retention=100×Synthetic/Real; N/A for zero real metric. Primary seed42 remains the registered headline. Figures: [metrics](results_phase3/figures/aggregate_metrics.png), [retention](results_phase3/figures/retention_percent.png).

## 12. Per-Class Analysis

| class_name | GT_test_boxes | real_AP50 | synthetic_AP50 | real_AP50_95 | synthetic_AP50_95 | delta_AP50_95 | retention_percent | low_support |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bicycle | 360 | 0.273871 | 0.037743 | 0.091960 | 0.012124 | -0.079836 | 13.183716 | False |
| car | 4124 | 0.811933 | 0.373314 | 0.521810 | 0.194143 | -0.327667 | 37.205719 | False |
| dog | 13 | 0.002030 | 0.001906 | 0.000863 | 0.000358 | -0.000505 | 41.529491 | True |
| person | 4107 | 0.645431 | 0.116679 | 0.289160 | 0.035648 | -0.253512 | 12.328109 | False |

## 13. Conditional Multi-Seed Analysis

{
  "triggered": false,
  "reasons": [],
  "additional_seeds": [],
  "rules": "Guide Sec24; qualitative materiality implemented as opposite >=.02 aggregate directions or opposing >=.05 per-class AP50:95",
  "run_id": "phase3_20261001T173922Z",
  "seed": 42,
  "detector_checkpoint_sha256": "f858eb1ff4d608c27483b50184adcbfb99e5228cd53b1620971eb1aef72af6c3",
  "split_manifest_sha256": "0159eca01aa9e085c4ae9242f36673408ed9f58bf66f52c6978c3added903bd4",
  "class_mapping_sha256": "ea638c4dded6c6f16f3794869cce0afc626e21cdb6c16fc9570ac73e9c4ca6ac",
  "analysis_code_sha256": "d5711e7c84cb7265ea3f548c1236de86c546b68b990c6cffe099e170a4256605",
  "generator_checkpoint_sha256": "fe205a8c2e62f941a54c27cb653512c42ac674d83b090ab4758fff96ebf27a53",
  "thermalgen_config_sha256": "4430c2f98f07a24a62c618009fbbd0235c2110a6ff57d0d3159a32f174fda1ab",
  "timestamp_utc": "2026-10-01T19:34:41.702357+00:00"
}

| metric | seeds | real_mean | synthetic_mean | real_sample_std | synthetic_sample_std | paired_delta_mean | paired_delta_sample_std |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mAP50 | [42] | 0.433316 | 0.132410 | N/A (zero denominator or not measured) | N/A (zero denominator or not measured) | -0.300906 | N/A (zero denominator or not measured) |
| mAP50-95 | [42] | 0.225948 | 0.060568 | N/A (zero denominator or not measured) | N/A (zero denominator or not measured) | -0.165380 | N/A (zero denominator or not measured) |
| Precision | [42] | 0.441356 | 0.228819 | N/A (zero denominator or not measured) | N/A (zero denominator or not measured) | -0.212537 | N/A (zero denominator or not measured) |
| Recall | [42] | 0.429911 | 0.138461 | N/A (zero denominator or not measured) | N/A (zero denominator or not measured) | -0.291450 | N/A (zero denominator or not measured) |

No standard deviation is claimed for a single seed. Additional seeds reuse the exact frozen synthetic image set; only detector training seed changes.

## 14. Per-Image / Failure Analysis

All1,013 TEST images have paired CSV diagnostics. Confidence/IoU object deltas compare the same GT object matched in both branches; image-level mean differences can compare different matched subsets and must not be conflated. Deterministic failure-panel groups:10 lost-detection,10 confidence-degradation,10 localization-degradation,10 gained-detection and3 stable-reference panels: **43 unique samples total**. Only3 cases meet the registered stable-reference criterion after cross-group deduplication; the count was not padded or the criterion weakened. Conditions are unavailable rather than inferred.

At the shared threshold, real/synthetic TP counts are5,900/1,989;4,010 GT detections are lost and99 gained. For1,890 GT objects matched in both branches, mean/median confidence deltas are−0.093689/−0.038048; mean/median IoU deltas are−0.101270/−0.091122. Negative fractions are78.15%/82.12%, respectively. This conditional matched-object population excludes objects missed by one or both branches.

AI-assisted visual review inspected the first and last saved panel in each group (10 samples; IDs and findings in [qualitative review](results_phase3/metrics/qualitative_seed_review.json)). Broad layout remains recognizable in these examples, while some people/vehicles show weakened intensity separation and blurred boundaries. Isolated gains and stable matched objects coexist with substantial aggregate losses. Stable refers to matched GT confidence/IoU, not equality of every prediction; false positives can remain. This is qualitative linkage, not a formal physical or causal analysis. See [selection](results_phase3/failure_cases/selection.json) and per-image CSVs.

## 15. Relationship to Phase 2 Findings

Phase2A automated Wikimedia evaluation is frozen, but owner human visual verification and H1–H7 remain unresolved. Prior geometry-versus-thermal-semantics observations are provisional AI preassessment, not accepted human findings. Phase3 paired known-domain detection cannot validate Phase2 unseen-condition generalization or physical thermal correctness. Any linkage is qualitative; no formal cross-dataset correlation was conducted.

## 16. Research Questions RQ1-RQ6

RQ1: Synthetic−Real gaps are−0.300906 AP50 and−0.165380 AP50–95. RQ2: retention is30.56%/26.81%; precision/recall retention51.84%/32.21%. RQ3: car has the largest absolute AP50–95 loss (−0.327667); person/bicycle retain only12.33%/13.18%, with4,107/360 positives. Dog has13 positives and near-zero AP, so its41.53% ratio is not evidence of useful or stable dog detection. RQ4: strict-IoU retention is lower than AP50 retention, and common-GT IoU decreases on average by0.10127; both general detection loss and localization sensitivity are present. Their physical causes are not identified. RQ5: inspected examples qualitatively link weakened object separation/boundaries to missed or degraded detections, but no formal cross-dataset correlation exists. RQ6: this measured reference can benchmark future lightweight approaches; it does not validate ThermalGen as a high-fidelity perception teacher or establish Jetson Nano realtime deployment.

## 17. Hypotheses Evaluation

No inferential hypothesis test was preregistered. The operational expectation of performance-equivalent substitution is not supported by the large observed gaps. Partial detection information survives, especially for cars, but recognizable broad geometry is insufficient for preserving this detector's performance. These are descriptive findings, not statistical hypothesis-test conclusions or proof of a thermal-semantic mechanism. Phase2 H1–H7 remain unresolved pending owner ratings.

## 18. Limitations

Known-domain/pretraining overlap; prior Phase1 subset of361 FLIR TEST images; sequence grouping proxies; residual registration displacement;8-bit intensity rather than calibrated temperature;256² small-object loss; dog low-support; one detector family and dataset/camera domain; correlated frames; AP confidence floor; macro P/R interpretation; conditional detector seeds do not constitute a large statistical sample. No perfect geometry, semantic, physical-temperature, generalization or realtime claim. Ultralytics code/models carry AGPL-3.0 by default; see [official license](https://www.ultralytics.com/license). This local run does not establish permission for proprietary/commercial deployment or redistribute weights. Future deployment/distribution requires separate license review; project licensing was not changed.

## 19. Reproducibility / Provenance

No Git metadata available. SHA256 identifies code, configs, source/split/prepared data, generator and detector weights, synthetic PNGs and results. Stage-0 gate enforces runtime versions and frozen artifacts. Actual generator weights are hashed before loading. Training resume requires identical mode/seed/config/split/class/weights/code/gate. Commands retained in logs. [Generation manifest](results_phase3/manifests/phase3_flir_manifest.json), [metrics](results_phase3/metrics/phase3_metrics.json), [freeze](results_phase3/stage0/PHASE3_STAGE0_FREEZE.md).

## 20. Runtime / VRAM

{
  "run_id": "phase3_20261001T173922Z",
  "timestamp_utc": "2026-10-01T19:37:08.182680+00:00",
  "audit_seconds": 59.71412409999175,
  "generator_pilot_seconds": 131.69667489999847,
  "detector_pilot_seconds": 343.2850487000105,
  "pilot_runtime_caveat": "Verified pilots briefly overlapped on the GPU; not uncontended latency benchmarks",
  "full_training_seconds": {
    "42": 2557.6609869999957
  },
  "full_generation_seconds": 1225.277633100006,
  "full_generation_peak_vram_bytes": 3498827264,
  "evaluation_seconds": {
    "42": {
      "real_thermal": 36.22923150000861,
      "synthetic_thermal": 39.7832122999971
    }
  },
  "analysis_seconds": 3.046069299991359,
  "detector_checkpoint_audit_seconds": null,
  "unmeasured_note": "Checkpoint search was time-boxed but wall time not instrumented",
  "generator_checkpoint_sha256": "fe205a8c2e62f941a54c27cb653512c42ac674d83b090ab4758fff96ebf27a53",
  "split_sha256": "0159eca01aa9e085c4ae9242f36673408ed9f58bf66f52c6978c3added903bd4",
  "code_sha256": "b9f634840a881d145ae07205a25b015eebdd4b51cba3ae1864736b71f69740be"
}

RTX5060Ti8GB. Full training42.63 minutes; full generation20.42 minutes; real/synthetic complete evaluation36.23/39.78 seconds. Analysis3.05 seconds and initial report rendering22.57 seconds are measured; interactive interpretation/editing wall time was not separately instrumented. Generator records distinguish model-only and end-to-end time. Evaluation records AP-stage speed separately from complete validation/prediction export. Uninstrumented checkpoint-audit duration is explicitly unavailable. The initial renderer source is preserved in `results_phase3/provenance/build_phase3_report.initial.py`; the audit time presentation was corrected from its dedicated runtime artifact after initial rendering.

## 21. Phase 3 Conclusion

**Phase 3: COMPLETE.** Frozen paired evaluation reveals substantial degradation: synthetic thermal is not a performance-equivalent substitute under this detector/protocol. Cars preserve more performance than persons/bicycles, but all retained classes decline. The absolute AP50–95 gap0.16538 is not borderline; AP50/AP50–95 and per-class directions agree, and panel review revealed no material opposing trend plausibly requiring extra detector seeds. Conditional seeds123/456 were therefore not run; no multi-seed standard deviation or statistical significance is claimed. No generator selection, class policy or TEST threshold was reopened. Fresh result verification passed; final checksum/checklist artifact is `results_phase3/stage0/final_integrity_checklist.json`.

## 22. Baseline Closure Status

**Phase 3: COMPLETE. Overall ThermalGen baseline: PENDING PHASE 2A OWNER HUMAN CLOSURE.** Phase2B remains optional/not activated. No Phase2 owner ratings were supplied or fabricated by Phase3. Future lightweight/distillation/deployment studies must treat these measured perception losses as part of their acceptance criteria, not assume that matching the teacher's appearance alone preserves detection.
