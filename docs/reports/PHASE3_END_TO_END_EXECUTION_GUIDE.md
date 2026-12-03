# PHASE 3 END-TO-END EXECUTION GUIDE

## Downstream Perception & ThermalGen Baseline Closure

### Execution target: GPT-5.1-Sol ( Medium reasoning)

**Project:** RGB-to-Thermal / ThermalGen baseline
**Phase:** Phase 3
**Execution mode:** End-to-end, autonomous where possible
**Primary hardware target:** RTX 5060 Ti 8 GB
**Primary OS context:** Windows project workspace, but scripts should remain path-robust
**Status:** Research configuration frozen; Stage 0 engineering audit must run before the full experiment

---

# 0. MISSION

Run Phase 3 from audit to final report without changing the frozen research question.

The experiment must answer:

> **When a detector trained to recognize objects in real FLIR thermal imagery is exposed to ThermalGen-generated thermal imagery from the corresponding RGB observations, how much downstream object-detection performance is retained relative to real thermal input?**

Phase 3 is **not** a new RGB-to-Thermal architecture search, a detector benchmark, a fusion study, or a generator hyperparameter sweep.

The only intended core comparison is:

```text
Real FLIR Thermal TEST
        ↓
Frozen YOLO11s
        ↓
Detection metrics

vs.

Corresponding FLIR RGB TEST
        ↓
ThermalGen-L/2
CFG = 4.0
Fixed Euler
NFE = 20
256 × 256
        ↓
Synthetic Thermal
        ↓
THE SAME frozen YOLO11s weights
        ↓
Detection metrics
```

The experimental variable is **Real Thermal vs ThermalGen Synthetic Thermal**. Everything else must be held constant wherever technically possible.

---

# 1. NON-NEGOTIABLE RESEARCH FREEZE

Do not change the following after seeing any Phase 3 test result.

```yaml
dataset:
  primary: FLIR aligned
  secondary: none
  m3fd: deferred

thermalgen:
  model: ThermalGen-L/2
  output_resolution: 256x256
  cfg_scale: 4.0
  solver: fixed_euler
  nfe: 20
  deterministic_generation: true

object_detector:
  architecture: YOLO11s
  detector_input_resolution: 256x256
  source_policy:
    priority_1: trustworthy thermal-trained YOLO11s-compatible checkpoint
    fallback: COCO-pretrained YOLO11s fine-tuned on Real FLIR Thermal TRAIN
  primary_training_seed: 42
  conditional_extra_training_seeds: [123, 456]

comparison:
  branch_a: Real FLIR Thermal TEST
  branch_b: ThermalGen Synthetic Thermal generated from corresponding FLIR RGB TEST
  same_detector_weights: true
  same_annotations: true
  same_class_mapping: true
  same_detector_input_resolution: true
  same_nms: true
  same_metric_implementation: true

metrics:
  primary:
    - mAP50
    - mAP50-95
    - Precision
    - Recall
  secondary:
    - per-class AP
    - absolute metric gap
    - retention ratio
```

Do **not** add to the core Phase 3 experiment:

- TherA;
- M3FD;
- AVIID;
- Boson-night;
- MSRS detection;
- RGB-only detector baseline;
- RGB + thermal fusion;
- RGB + synthetic fusion;
- detector training on synthetic thermal;
- synthetic-data augmentation;
- detector fine-tuning specifically for Synthetic Thermal;
- CFG sweep;
- NFE sweep;
- model-size sweep;
- post-hoc class removal based on low test AP;
- post-hoc confidence-threshold tuning on test;
- any generator retuning based on downstream test performance.

If an optional analysis is desirable, finish and freeze the core experiment first. Do not mix optional results into the core claim.

---

# 2. CONTINUITY WITH EARLIER PHASES

Phase 3 must inherit the conclusions already established in the project:

- ThermalGen-L/2 is the practical capacity/quality operating point.
- FLIR previously selected **CFG = 4.0** under the project CFG protocol.
- Phase 1.3 selected **Fixed Euler-20** as the registered efficiency operating point for FLIR.
- Phase 2 evaluated in-the-wild generalization and showed that geometry/object position appeared stronger than thermal-semantic assignment; Phase 3 now tests whether useful detection information is retained.

Therefore Phase 3 must not reopen generator configuration selection.

---

# 3. AGENT OPERATING RULES

The executing agent should work autonomously and only ask the user for help when there is a true hard blocker such as:

- a dataset license requiring manual acceptance;
- missing credentials that cannot be obtained programmatically;
- the required local dataset does not exist and no legally accessible source can be downloaded automatically;
- corrupted or incomplete source data that cannot be repaired without choosing a different research dataset;
- a missing ThermalGen checkpoint that cannot be recovered from the existing project or its documented source.

For ordinary engineering decisions, do not ask the user. Apply this guide, record the decision, and continue.

For every stage:

1. inspect before modifying;
2. preserve existing Phase 0-2 results;
3. never overwrite prior raw results silently;
4. write machine-readable configs and manifests;
5. log exact commands, software versions, hashes, runtime, and hardware;
6. fail loudly on data-integrity violations;
7. do not infer success from process exit code alone—validate outputs.

---

# 4. EXPECTED PROJECT ROOT

Default project root:

```text
W:\RGB2Thermal
```

Expected ThermalGen root:

```text
W:\RGB2Thermal\ThermalGen
```

However, do not blindly assume these paths. At startup:

1. discover the actual repository root;
2. verify that it contains the ThermalGen implementation and prior Phase 1/2 artifacts;
3. resolve all paths to absolute paths;
4. store the resolved paths in the Stage-0 freeze ledger.

If the default paths do not exist but the repository is clearly available elsewhere, adapt automatically.

---

# 5. OUTPUT DIRECTORY — CREATE BEFORE EXECUTION

Create the following structure without deleting earlier Phase 3 content if it already exists:

```text
ThermalGen/
└── results_phase3/
    ├── manifests/
    │   ├── phase3_flir_manifest.json
    │   ├── split_manifest.json
    │   ├── class_mapping.json
    │   └── SHA256SUMS
    ├── configs/
    │   ├── thermalgen_config.json
    │   ├── detector_config.yaml
    │   ├── evaluation_config.json
    │   └── environment.json
    ├── stage0/
    │   ├── dataset_audit.md
    │   ├── checkpoint_audit.md
    │   ├── pilot_report.md
    │   └── PHASE3_STAGE0_FREEZE.md
    ├── synthetic_thermal/
    │   └── test/
    ├── detector_checkpoints/
    ├── detector_predictions/
    │   ├── real_thermal/
    │   └── synthetic_thermal/
    ├── metrics/
    ├── per_class/
    ├── per_image/
    ├── failure_cases/
    ├── figures/
    ├── logs/
    └── summaries/
```

Do not overwrite a previous completed run. If a Phase 3 run already exists, inspect it first. Use run IDs or timestamps for reruns when needed.

---

# 6. STAGE 0 — REPOSITORY AND ENVIRONMENT AUDIT

## 6.1 Inspect the existing project

Before installing or changing anything, locate and inspect:

- ThermalGen inference entry points;
- FLIR dataset loader/preprocessing used in Phase 1;
- Phase 1.2 CFG scripts/results;
- Phase 1.3 Euler/NFE scripts/results;
- Phase 2 deterministic generation code;
- current Python environment or requirements;
- ThermalGen-L/2 checkpoint path;
- any existing FLIR aligned data path;
- any existing annotation conversion utilities;
- any existing object-detection environment.

Prefer reusing the project's existing ThermalGen code and environment. Do not rewrite the generator unless required by a verified bug.

## 6.2 Record environment

Record at minimum:

```text
OS
Python version
PyTorch version
CUDA runtime
NVIDIA driver
GPU name
GPU VRAM
ThermalGen git commit / repository state
Ultralytics version
NumPy
OpenCV
Pillow
pycocotools if used
Git commit of any added Phase 3 scripts
```

Save to:

```text
results_phase3/configs/environment.json
```

Also save `pip freeze` or equivalent to `results_phase3/logs/`.

---

# 7. STAGE 0 — RESOLVE THE EXACT FLIR ALIGNED VARIANT

This is a mandatory gate.

Do not assume that every dataset called "FLIR" is equivalent.

The Phase 3 dataset must provide:

- RGB images;
- corresponding real thermal images;
- usable object-detection annotations;
- sufficiently reliable RGB ↔ thermal pairing/alignment;
- a reproducible train/validation/test policy;
- legal/project-appropriate usage.

## 7.1 Prefer the variant already used by the project

First inspect the FLIR data already used in Phase 1. The existing project previously worked with an aligned FLIR evaluation population. Determine whether the local data also includes training data and annotations suitable for detector training.

Do not replace a valid local aligned variant with a different Internet copy merely because the latter is easier to download.

## 7.2 Dataset audit fields

Create a manifest with at least:

```json
{
  "dataset_name": "FLIR aligned",
  "source": "...",
  "local_root": "...",
  "variant_description": "...",
  "license_notes": "...",
  "rgb_count": 0,
  "thermal_count": 0,
  "paired_count": 0,
  "annotation_count": 0,
  "image_sizes": {},
  "thermal_bit_depths": {},
  "annotation_format": "...",
  "pairing_rule": "...",
  "documented_split": "...",
  "integrity_status": "PASS/FAIL"
}
```

## 7.3 Pair-integrity checks

For every retained pair:

- RGB file exists;
- thermal file exists;
- annotation exists or the split legitimately contains no labels only where expected;
- image can be decoded;
- width/height are valid;
- bounding boxes are inside image bounds;
- class IDs map to known class names;
- duplicate file IDs are rejected;
- pair mapping is one-to-one unless the dataset explicitly documents otherwise.

Randomly visualize at least 20 pairs with GT boxes, covering train/val/test where possible, to detect systematic registration or annotation errors.

If alignment is clearly incompatible with shared annotations, stop Phase 3 and report the blocker. Do not silently continue with invalid pairing.

---

# 8. TRAIN / VALIDATION / TEST SPLIT POLICY

Apply the following decision tree **before detector training**.

## Case A — Exact aligned variant provides a documented train/val/test split

Use it unchanged if:

- provenance is clear;
- no duplicate leakage is detected;
- pairing/annotation integrity passes.

## Case B — Exact aligned variant provides train/test but no validation split

Keep the official/documented test split untouched.

Create validation from the training portion only:

```text
validation fraction = 10% of the documented training population
seed = 42
```

Prefer group-aware or sequence-aware splitting if sequence IDs exist. Otherwise use deterministic stratification by available class presence where feasible.

## Case C — No documented split exists

Use the deterministic fallback:

```text
Train = 70%
Val   = 10%
Test  = 20%
seed  = 42
```

Prefer group/sequence-aware splitting to prevent adjacent or near-duplicate frames leaking across splits.

## Split freeze requirements

Save every sample ID and path in:

```text
results_phase3/manifests/split_manifest.json
```

Hash the manifest.

After this point:

> **TEST IS READ-ONLY FOR PROTOCOL DECISIONS.**

Do not use test results to choose classes, detector hyperparameters, checkpoints, confidence thresholds, augmentation, generator settings, or stopping criteria.

---

# 9. CLASS POLICY

The research decision is:

> Keep native FLIR detection classes that are valid and supportable in the exact aligned variant. Do not invent a new class taxonomy for Phase 3.

Create the audit table:

| Class | Train images | Val images | Test images | Train boxes | Val boxes | Test boxes | Keep/Exclude | Reason |
| ----- | -----------: | ---------: | ----------: | ----------: | --------: | ---------: | ------------ | ------ |

## Deterministic handling rules

1. Keep a native class if its mapping is valid and the annotation is usable.
2. Do not remove a class because its AP is low.
3. Do not merge classes after seeing test results.
4. A class may be excluded only before training if:
   - its label mapping is inconsistent/unrecoverable;
   - annotations are systematically missing or invalid;
   - it has no positive examples in the evaluation split, making AP undefined.
5. If a class has low support but valid labels, keep it and report the exact support count. Mark its AP as low-support rather than silently dropping it.

Save the final mapping to:

```text
results_phase3/manifests/class_mapping.json
```

---

# 10. LEAKAGE AND OVERLAP AUDIT

Phase 3 is a **known-domain downstream substitution benchmark**, not an unseen-domain generalization claim.

Still audit:

- duplicate images across detector train/val/test;
- near-duplicate frames when sequence information is available;
- whether the selected FLIR test images overlap any ThermalGen training/evaluation material known from the project;
- whether an external detector checkpoint was trained on the same Phase 3 test split.

If ThermalGen has prior association with FLIR, record this explicitly. Do not call Phase 3 an unseen-domain benchmark.

Any detector checkpoint with unresolved Phase 3 test leakage must be rejected.

---

# 11. FREEZE THE THERMALGEN PATH

The generator configuration is fixed:

```yaml
model: ThermalGen-L/2
dataset_condition: FLIR
cfg_scale: 4.0
solver: fixed_euler
nfe: 20
resolution: [256, 256]
deterministic: true
```

## 11.1 Reuse the exact project preprocessing

Reuse the same FLIR conditioning, normalization, style/dataset index, and output conversion already used by the project during Phase 1 whenever possible.

Do not invent a new preprocessing path if the existing one is valid.

## 11.2 Generator seed policy

Reuse the deterministic generation-seed rule already established in Phase 1/2.

If no explicit reusable rule exists, use the fallback:

```text
base_seed = 42
sample_seed = base_seed + ordered_test_manifest_index
```

Log every sample seed in `phase3_flir_manifest.json`.

The Synthetic Thermal TEST set is generated once and then treated as frozen for all detector-seed comparisons.

---

# 12. FAIR PREPROCESSING FOR REAL VS SYNTHETIC DETECTOR INPUT

Core detector input resolution is fixed to:

```text
256 × 256
```

Both branches must enter YOLO11s under the same spatial convention.

## 12.1 Real Thermal path

```text
Real FLIR Thermal
→ frozen geometric preprocessing
→ 256 × 256
→ detector input representation
```

## 12.2 Synthetic Thermal path

```text
Corresponding FLIR RGB
→ exact ThermalGen FLIR preprocessing
→ ThermalGen-L/2 CFG4 Euler20
→ Synthetic Thermal 256 × 256
→ detector input representation
```

## 12.3 Bounding boxes

Apply the exact same geometric resize/crop/letterbox transform to the GT boxes used by the detector.

Do not compare:

```text
high-resolution Real Thermal
vs.
256x256 Synthetic Thermal upscaled to high resolution
```

as the core experiment. That would add a resolution confound.

## 12.4 Channels and bit depth

Audit real and synthetic channel layout/bit depth.

Preferred canonical detector representation:

- one thermal-intensity image;
- represented as 3 identical channels when required by YOLO11s;
- identical detector-side normalization for Real and Synthetic.

If the project's generated thermal PNGs are already channel-identical 3-channel images, preserve that. If the channels differ materially, convert both branches to a single deterministic intensity representation and replicate to 3 channels. Document the conversion.

Do not use pseudo-color palettes.

---

# 13. DETECTOR CHECKPOINT DECISION TREE

The research policy is checkpoint-first, then reproducible local fine-tuning if checkpoint provenance is inadequate.

## 13.1 Priority 1 — trustworthy thermal-trained YOLO11s-compatible checkpoint

A candidate checkpoint is acceptable only if all of the following are known:

- YOLO11s or architecture-compatible with the exact evaluation code;
- training dataset;
- class mapping;
- training split;
- no Phase 3 test leakage;
- checkpoint source/provenance;
- usage/license compatibility.

Prefer original repository/model release provenance over mirrored weights.

Time-box the audit. Do not spend excessive time hunting for an uncertain checkpoint. If a clean checkpoint cannot be verified, use the fallback.

Save the audit to:

```text
results_phase3/stage0/checkpoint_audit.md
```

## 13.2 Fallback — local fine-tuning

Use:

```text
YOLO11s COCO-pretrained
→ fine-tune on REAL FLIR THERMAL TRAIN
→ select checkpoint on REAL FLIR THERMAL VAL only
→ freeze
```

COCO weights are only an initializer. The final detector must be adapted to real thermal before Phase 3 test comparison.

Never train on Synthetic Thermal in the core experiment.

---

# 14. YOLO11s LOCAL FINE-TUNING DEFAULT CONFIG

Use these as the pre-registered engineering defaults unless the existing local project already contains a justified frozen detector config.

```yaml
model: yolo11s.pt
imgsz: 256
epochs: 100
batch: 16
seed: 42
deterministic: true
amp: true
optimizer: AdamW
lr0: 0.001
weight_decay: 0.0005
cos_lr: true
warmup_epochs: 3
patience: 20
save: true
plots: true
cache: false
```

### Conservative thermal-safe augmentation defaults

```yaml
hsv_h: 0.0
hsv_s: 0.0
hsv_v: 0.0
degrees: 0.0
translate: 0.05
scale: 0.20
shear: 0.0
perspective: 0.0
flipud: 0.0
fliplr: 0.5
mosaic: 0.20
mixup: 0.0
copy_paste: 0.0
```

If the installed Ultralytics version changes argument names or defaults, adapt syntax but preserve the intended behavior and record the exact final config.

Do not use detector TEST performance to alter these values.

---

# 15. STAGE-0 PILOT

The pilot is an engineering validation, not a hyperparameter search.

## 15.1 Detector pilot

If local fine-tuning is required:

```text
~10 epochs
seed = 42
imgsz = 256
batch = 16 initially
```

Pilot goals:

- verify dataset conversion;
- verify class IDs;
- verify loss decreases;
- verify validation runs;
- measure VRAM;
- measure epoch time;
- detect NaNs or dataloader failures;
- verify checkpoint saving.

### Batch-size rule

Start at 16.

Only increase batch size if the pilot demonstrates comfortable VRAM headroom and no instability. Once the full-run batch size is chosen, freeze it for all detector seeds.

If batch 16 OOMs, reduce to 8 and freeze 8.

Do not select batch size based on test accuracy.

## 15.2 ThermalGen pilot

Generate approximately 100 deterministic TEST pairs or a separate non-test sanity subset if one is available.

Verify:

- exact pair mapping;
- correct FLIR style/dataset conditioning;
- 256×256 output;
- expected value range;
- no corrupt output;
- deterministic rerun equality/tolerance;
- runtime and VRAM;
- output filenames map one-to-one to the frozen manifest.

Do not use pilot visual quality to retune CFG or NFE.

## 15.3 End-to-end pilot

Run the frozen/temporary detector on pilot Real and Synthetic inputs to ensure the evaluation path produces valid predictions and metrics.

The goal is pipeline validation only.

---

# 16. STAGE-0 FREEZE LEDGER

After all Stage-0 checks pass, write:

```text
results_phase3/stage0/PHASE3_STAGE0_FREEZE.md
```

It must contain:

- exact FLIR aligned variant;
- absolute dataset root;
- source/provenance;
- exact pair counts;
- split counts;
- class table and retained classes;
- leakage findings;
- ThermalGen config;
- ThermalGen checkpoint identifier/hash;
- exact preprocessing;
- detector source decision;
- external checkpoint provenance OR local training config;
- detector input size;
- detector batch size;
- detector precision;
- seed policy;
- confidence-threshold selection rule;
- NMS IoU / max_det;
- evaluation library/version;
- pilot runtime;
- expected full runtime;
- hash of all Stage-0 configs/manifests.

Once this file is written, treat the protocol as frozen.

Do not start the full run if any Stage-0 gate is still marked unresolved.

---

# 17. FULL DETECTOR TRAINING — ONLY IF REQUIRED

If an approved thermal-trained checkpoint exists, skip training and go to Section 18 after validating the checkpoint on Real Thermal VAL.

Otherwise run the frozen YOLO11s configuration on:

```text
REAL FLIR THERMAL TRAIN
```

Validate on:

```text
REAL FLIR THERMAL VAL
```

Select the checkpoint using:

```text
validation mAP50-95 only
```

Never select the checkpoint using TEST.

Store:

- `best.pt`;
- `last.pt`;
- training CSV;
- training plots;
- exact Ultralytics args;
- training runtime;
- peak VRAM if available;
- seed;
- git/software provenance.

Copy/freeze the selected checkpoint under:

```text
results_phase3/detector_checkpoints/
```

Compute a SHA256 hash of the frozen checkpoint.

---

# 18. FREEZE DETECTOR EVALUATION SETTINGS

## 18.1 mAP

Compute:

- `mAP@0.50`;
- `mAP@0.50:0.95`;
- per-class AP where valid.

Use the same implementation for both Real and Synthetic branches.

## 18.2 Precision / Recall operating point

Do not choose separate confidence thresholds for Real and Synthetic TEST.

Choose a single confidence threshold `t*` using **Real Thermal VAL only**.

Preferred deterministic rule:

```text
select t* that maximizes macro F1 on Real Thermal VAL
```

Freeze `t*` and then use it for both TEST branches.

If the evaluation framework cannot expose the threshold needed for P/R, export predictions and compute P/R with a small deterministic evaluator.

## 18.3 NMS

Freeze one NMS configuration before test evaluation:

```text
same NMS IoU
same max_det
same class-aware/class-agnostic behavior
same score threshold t*
```

Record all values in:

```text
results_phase3/configs/evaluation_config.json
```

---

# 19. GENERATE THE FULL SYNTHETIC THERMAL TEST SET

Generate Synthetic Thermal **only for the frozen TEST RGB samples** required by the core comparison.

For every sample log:

```text
sample_id
rgb_path
real_thermal_path
annotation_path
synthetic_output_path
generator_seed
model
checkpoint hash
CFG
solver
NFE
input resolution
output resolution
runtime
status
```

Save to:

```text
results_phase3/manifests/phase3_flir_manifest.json
```

Generation config must be exactly:

```text
ThermalGen-L/2
FLIR conditioning
CFG = 4.0
Fixed Euler
NFE = 20
256 × 256
deterministic seed policy
```

Validate output count against the frozen TEST manifest.

Expected:

```text
synthetic_count == retained_test_pair_count
```

Any mismatch is a hard failure until resolved.

---

# 20. EVALUATE BRANCH A — REAL THERMAL TEST

Run the frozen detector on the frozen Real Thermal TEST set.

Store:

- raw predictions;
- per-image predictions;
- aggregate metrics;
- per-class metrics;
- runtime;
- evaluation config hash.

Output location:

```text
results_phase3/detector_predictions/real_thermal/
```

Do not modify the detector after this evaluation.

---

# 21. EVALUATE BRANCH B — SYNTHETIC THERMAL TEST

Run **the exact same detector weights** on the frozen Synthetic Thermal TEST set.

Use exactly the same:

- sample IDs;
- GT annotations;
- class mapping;
- detector input size;
- confidence threshold;
- NMS;
- metric implementation;
- software version.

Output location:

```text
results_phase3/detector_predictions/synthetic_thermal/
```

---

# 22. COMPUTE CORE METRICS

Report at minimum:

```text
mAP50
mAP50-95
Precision
Recall
per-class AP
```

Definitions:

```text
Delta(metric) = metric_synthetic - metric_real

Retention(metric, %) = metric_synthetic / metric_real * 100
```

Primary interpretation order:

1. `mAP50-95` gap and retention;
2. `mAP50` gap and retention;
3. Recall gap;
4. Precision gap;
5. per-class AP degradation/retention.

Do not use PSNR/SSIM/FID/LPIPS as the primary Phase 3 outcome.

They may be referenced only as prior image-quality context.

---

# 23. REQUIRED RESULT TABLES

## Table A — Core downstream comparison

| Input domain                | Detector            | mAP50 | mAP50-95 | Precision | Recall |
| --------------------------- | ------------------- | ----: | -------: | --------: | -----: |
| Real FLIR Thermal           | Frozen YOLO11s      |       |          |           |        |
| ThermalGen-L/2 CFG4 Euler20 | Same frozen YOLO11s |       |          |           |        |

## Table B — Performance retention

| Metric    | Real Thermal | Synthetic Thermal | Absolute Gap | Retention |
| --------- | -----------: | ----------------: | -----------: | --------: |
| mAP50     |              |                   |              |           |
| mAP50-95  |              |                   |              |           |
| Precision |              |                   |              |           |
| Recall    |              |                   |              |           |

## Table C — Per-class AP

| Class | GT test boxes | Real AP | Synthetic AP | Delta AP | Retention |
| ----- | ------------: | ------: | -----------: | -------: | --------: |
| ...   |               |         |              |          |           |

Save machine-readable versions as CSV and JSON.

---

# 24. CONDITIONAL MULTI-SEED RULE

Primary detector training seed:

```text
42
```

Trigger additional detector training seeds `123` and `456` if **any** of the following holds after the seed-42 core comparison:

1. `abs(Delta mAP50-95) < 0.02`;
2. mAP50 and mAP50-95 lead to materially different qualitative interpretations;
3. aggregate metrics and per-class metrics produce strongly conflicting conclusions that could plausibly be training-seed sensitive.

The `0.02` threshold is a **project decision rule**, not a universal significance threshold.

## If local fine-tuning was already used

Train the same frozen detector protocol again with seeds:

```text
123
456
```

Do not change any other training setting.

Reuse the **same frozen Synthetic Thermal TEST images** generated under the fixed generator seed policy.

Report mean ± sample standard deviation across detector seeds 42/123/456.

## If an external thermal checkpoint was used

A single external checkpoint has no reproducible local training-seed series.

If the ambiguity trigger fires:

1. keep the external-checkpoint result as the core checkpoint result;
2. run a reproducible local YOLO11s fine-tuning sensitivity analysis using seeds 42/123/456 under the frozen fallback training protocol;
3. clearly label this as a robustness analysis, not the same checkpoint family.

Do not fabricate seed variance for an external checkpoint.

---

# 25. PER-IMAGE ANALYSIS

Create one row per TEST sample in:

```text
results_phase3/per_image/phase3_per_image.csv
```

Include at minimum:

```text
sample_id
condition/sequence if available
GT object count
Real TP
Real FP
Real FN
Synthetic TP
Synthetic FP
Synthetic FN
Real mean matched confidence
Synthetic mean matched confidence
confidence delta
Real mean matched IoU
Synthetic mean matched IoU
IoU delta
```

Use correct-class matching with IoU >= 0.50 for deterministic case categorization unless the evaluation library already provides an equivalent explicit matching output.

---

# 26. DETERMINISTIC FAILURE-CASE SELECTION

Do not cherry-pick visually interesting examples.

Select deterministic panels using the frozen per-image metrics.

Create these groups:

1. **Real correct → Synthetic missed**Rank by the number of GT objects lost, then confidence drop.
2. **Largest confidence degradation**Rank matched GT objects by `confidence_synthetic - confidence_real` ascending.
3. **Largest localization degradation**Rank matched objects by `IoU_synthetic - IoU_real` ascending.
4. **Synthetic correct → Real missed**Keep as a separate diagnostic group.
5. **Both correct / stable reference**
   Deterministically sample stable examples using seed 42.

Default visualization count:

```text
up to 10 unique samples per group
```

Avoid duplicate samples across groups where possible.

Each panel should contain:

```text
RGB
Real Thermal
Synthetic Thermal
GT boxes
Real detector predictions
Synthetic detector predictions
sample ID
key metric deltas
```

Save under:

```text
results_phase3/failure_cases/
```

---

# 27. FIGURES

Create at minimum:

1. Real vs Synthetic aggregate metric bar chart;
2. retention percentage chart;
3. per-class AP Real vs Synthetic;
4. per-class AP delta;
5. confidence-drop distribution if per-image matching is available;
6. localization-IoU-drop distribution if available;
7. representative deterministic failure panels.

Do not exaggerate small differences by misleading axis truncation.

---

# 28. SCIENTIFIC INTERPRETATION RULES

Interpret results conservatively.

## RQ1 — Performance gap

Report the exact Real vs Synthetic gap.

Do not label the synthetic result "good" or "bad" without the quantitative context.

## RQ2 — Perception retention

Use retention ratios to describe how much detector performance survives substitution.

## RQ3 — Class-specific gap

Identify which retained FLIR classes lose the most AP and report their support counts.

## RQ4 — Localization sensitivity

Compare mAP50 vs mAP50-95:

- smaller mAP50 drop but larger mAP50-95 drop suggests localization/boundary degradation;
- similar drops suggest more general detection/semantic loss.

Do not claim causality from this alone.

## RQ5 — Failure-mode link

Compare Phase 3 failure examples with Phase 2 observations such as:

- low thermal contrast;
- geometry distortion;
- small-object loss;
- background confusion;
- hallucination-like artifacts.

Treat this as qualitative linkage unless a formal correlation analysis is performed.

## RQ6 — Future edge baseline value

Phase 3 may justify using ThermalGen-L/2 as a teacher/reference for future lightweight work.

Do **not** claim that ThermalGen-L/2 itself is realtime-deployable on Jetson Nano B01 4GB unless separately measured.

---

# 29. DO NOT MAKE THESE CLAIMS

Do not claim:

- Phase 3 is unseen-domain generalization;
- FLIR results generalize to every thermal camera;
- a single detector proves all downstream tasks;
- low mAP automatically means ThermalGen is visually poor;
- high mAP automatically means synthetic thermal is physically correct;
- mAP50-95 differences establish a physical cause without further evidence;
- CFG=4 is universally optimal outside the frozen FLIR protocol;
- Euler-20 is universally the best solver;
- the external checkpoint is unbiased if its training provenance is unknown;
- low-support per-class AP is statistically stable without qualification.

---

# 30. RUNTIME LOGGING

Log model-only and end-to-end times separately where practical.

Track:

```text
Stage-0 audit time
Detector checkpoint audit time
Detector pilot time
Detector full-training time
ThermalGen generation time
Real evaluation time
Synthetic evaluation time
Analysis/report time
Peak VRAM where available
```

Initial planning estimate on RTX 5060 Ti 8 GB:

```text
Trusted thermal checkpoint available : approximately 1–2.5 hours
Need local YOLO11s fine-tuning       : approximately 4–7 hours
```

Treat these as planning estimates only. Report measured runtime in the final report.

---

# 31. MACHINE-READABLE OUTPUTS

At minimum produce:

```text
results_phase3/manifests/phase3_flir_manifest.json
results_phase3/manifests/split_manifest.json
results_phase3/manifests/class_mapping.json
results_phase3/manifests/SHA256SUMS

results_phase3/configs/thermalgen_config.json
results_phase3/configs/detector_config.yaml
results_phase3/configs/evaluation_config.json
results_phase3/configs/environment.json

results_phase3/metrics/phase3_metrics.json
results_phase3/metrics/phase3_metrics.csv
results_phase3/per_class/phase3_per_class.csv
results_phase3/per_image/phase3_per_image.csv
results_phase3/metrics/phase3_runtime.json
```

Every result file should contain or be traceable to:

- run ID;
- timestamp;
- dataset/split hash;
- detector checkpoint hash;
- generator checkpoint hash;
- code commit/version;
- seed;
- config hash.

---

# 32. FINAL REPORT

Create:

```text
ThermalGen/MOC_THUC_NGHIEM_PHASE_3_DOWNSTREAM_PERCEPTION.md
```

Required structure:

```text
1. Executive Summary
2. Research Question and Scope
3. Frozen Protocol
4. FLIR Aligned Dataset Audit
5. Split and Class Audit
6. ThermalGen Configuration
7. Detector Checkpoint / Training Protocol
8. Stage-0 Pilot Results
9. Real Thermal Evaluation
10. Synthetic Thermal Evaluation
11. Core Metric Comparison
12. Per-Class Analysis
13. Conditional Multi-Seed Analysis, if triggered
14. Per-Image / Failure Analysis
15. Relationship to Phase 2 Findings
16. Research Questions RQ1-RQ6
17. Hypotheses Evaluation
18. Limitations
19. Reproducibility / Provenance
20. Runtime / VRAM
21. Phase 3 Conclusion
22. Baseline Closure Status
```

The report must clearly distinguish:

- measured facts;
- analysis/inference;
- limitations;
- unresolved issues.

---

# 33. ROADMAP UPDATE AFTER EXECUTION

After Phase 3 is complete, update the project roadmap with:

- exact FLIR aligned variant;
- exact retained classes;
- exact detector source;
- exact split;
- measured core metrics;
- retention ratios;
- whether multi-seed was triggered;
- final Phase 3 status;
- links/paths to generated artifacts.

Do not mark the **overall ThermalGen baseline** complete if Phase 2A owner human evaluation is still pending.

Correct state if Phase 3 finishes first:

```text
Phase 3: COMPLETE
Overall ThermalGen baseline: PENDING PHASE 2A OWNER HUMAN CLOSURE
```

Only after Phase 2A owner human verification is also closed:

```text
PHASE 0  COMPLETE
PHASE 1  COMPLETE
PHASE 2A COMPLETE
PHASE 3  COMPLETE
        ↓
THERMALGEN BASELINE COMPLETE
```

---

# 34. HARD STOP CONDITIONS

Stop the full experiment and produce a blocker report if any of the following occurs:

1. No valid paired/aligned FLIR RGB ↔ thermal dataset can be resolved.
2. Detection annotations cannot be mapped reliably to the retained thermal/RGB pairs.
3. Test leakage is detected and cannot be removed without redefining the protocol.
4. The exact test split cannot be frozen reproducibly.
5. ThermalGen-L/2 checkpoint is unavailable/corrupt.
6. ThermalGen output cannot be generated deterministically under the frozen FLIR CFG4 Euler20 configuration.
7. Real and Synthetic branches cannot share the exact same GT annotation geometry after preprocessing.
8. Detector checkpoint provenance indicates Phase 3 test leakage and the local fine-tuning fallback cannot be executed.
9. Generated Synthetic Thermal count does not equal the frozen paired TEST count.
10. Evaluation code applies different class mappings or different detector weights between branches.

A hard stop report must state:

```text
blocker
why it invalidates the experiment
what was verified
what is missing
exact action required to resume
```

Do not silently weaken the protocol to get a result.

---

# 35. SOFT ERROR RECOVERY

These do not require user intervention unless recovery repeatedly fails:

## OOM during detector training

```text
batch 16 → batch 8
```

Record the change before full training and use the same batch size for all detector seeds.

## OOM during ThermalGen generation

Reduce generation batch size only. Do not change model, CFG, NFE, solver, or resolution.

## One corrupt pair

Investigate first. If clearly corrupt source data:

- exclude it before the final split freeze if still in Stage 0;
- record the sample ID and reason;
- regenerate manifests/hashes.

Do not exclude test samples after results are known unless there is a documented data-integrity defect, and report any such exception prominently.

## External checkpoint cannot be verified

Use the local COCO-pretrained → Real FLIR Thermal fine-tuning fallback.

## Ultralytics API changes

Adapt command syntax, not scientific behavior.

---

# 36. RECOMMENDED IMPLEMENTATION SCRIPTS

Create/reuse small modular scripts rather than one monolithic script.

Suggested files:

```text
ThermalGen/phase3/
├── audit_flir_phase3.py
├── build_phase3_splits.py
├── prepare_yolo_flir.py
├── audit_detector_checkpoint.py
├── train_detector_phase3.py
├── generate_phase3_synthetic.py
├── evaluate_phase3_detector.py
├── compute_phase3_retention.py
├── analyze_phase3_per_image.py
├── render_phase3_failure_cases.py
├── build_phase3_report.py
└── run_phase3.ps1
```

Each script should:

- accept explicit CLI arguments;
- support `--help`;
- write logs;
- exit non-zero on validation failure;
- avoid hidden global paths;
- be restartable/idempotent where practical;
- never silently overwrite frozen artifacts.

---

# 37. OPTIONAL POWERSHELL ORCHESTRATION FLOW

`run_phase3.ps1` should conceptually execute:

```text
STEP 0  Preflight repository/environment
STEP 1  FLIR aligned audit
STEP 2  Split/class/pair freeze
STEP 3  Detector checkpoint audit
STEP 4  Prepare YOLO dataset
STEP 5  Stage-0 detector + ThermalGen pilot
STEP 6  Write PHASE3_STAGE0_FREEZE.md
STEP 7  Train/freeze detector if required
STEP 8  Generate full Synthetic Thermal TEST
STEP 9  Evaluate Real Thermal TEST
STEP 10 Evaluate Synthetic Thermal TEST
STEP 11 Compute retention / per-class / per-image outputs
STEP 12 Apply conditional multi-seed rule
STEP 13 Failure-case analysis + figures
STEP 14 Write final report
STEP 15 Update roadmap
STEP 16 Run final integrity checklist
```

The orchestrator should stop immediately if a required previous step fails validation.

---

# 38. FINAL INTEGRITY CHECKLIST

Phase 3 is complete only if all are true:

- [ ] Exact FLIR aligned variant resolved and documented.
- [ ] RGB ↔ thermal pairing integrity passed.
- [ ] Train/val/test split frozen and hashed.
- [ ] Native class policy audited before training.
- [ ] ThermalGen config frozen to `L/2 + CFG4 + Euler20 + 256²`.
- [ ] YOLO11s architecture frozen.
- [ ] Detector checkpoint/training provenance frozen.
- [ ] Detector input frozen to 256×256.
- [ ] Training/evaluation configs frozen without TEST tuning.
- [ ] Stage-0 pilot passed.
- [ ] Synthetic Thermal TEST generation complete.
- [ ] Synthetic count exactly matches frozen TEST pair count.
- [ ] Real Thermal TEST evaluated.
- [ ] Synthetic Thermal TEST evaluated using THE SAME detector weights.
- [ ] mAP50 computed.
- [ ] mAP50-95 computed.
- [ ] Precision computed at the same frozen operating point.
- [ ] Recall computed at the same frozen operating point.
- [ ] Per-class AP computed for retained classes.
- [ ] Absolute gaps computed.
- [ ] Retention ratios computed.
- [ ] Conditional seed rule applied correctly.
- [ ] Deterministic failure-case analysis complete.
- [ ] All configs/manifests/hashes saved.
- [ ] Runtime saved.
- [ ] Final report created.
- [ ] Roadmap updated.

---

# 39. END-OF-RUN RESPONSE TEMPLATE FOR THE AGENT

When execution finishes, respond with a concise structured summary containing:

```text
PHASE 3 STATUS: COMPLETE / BLOCKED

Dataset:
- exact FLIR aligned variant
- train/val/test counts
- retained classes

Detector:
- YOLO11s
- external thermal checkpoint OR local fine-tuned checkpoint
- checkpoint hash
- seed(s)

ThermalGen:
- L/2
- CFG4
- Euler20
- 256x256

Core Results:
- Real mAP50
- Synthetic mAP50
- Delta mAP50
- mAP50 retention
- Real mAP50-95
- Synthetic mAP50-95
- Delta mAP50-95
- mAP50-95 retention
- Precision gap
- Recall gap

Multi-seed:
- triggered / not triggered
- reason

Main Findings:
- 3-6 evidence-based bullets

Important Limitations:
- 2-5 bullets

Artifacts:
- final report path
- metrics path
- manifest path
- failure-case path
- roadmap path

Overall ThermalGen baseline status:
- COMPLETE
or
- PENDING PHASE 2A OWNER HUMAN CLOSURE
```

Do not report Phase 3 as complete unless the integrity checklist passes.

---

# 40. ONE-SENTENCE EXECUTION PRINCIPLE

> **Audit and freeze the exact paired FLIR detection protocol first, obtain or train one real-thermal YOLO11s detector, freeze it, generate ThermalGen-L/2 CFG4 Euler20 thermal images only for the matching test RGB samples, evaluate Real vs Synthetic with identical detector conditions, compute retention and deterministic failure analysis, then report without test-set retuning.**
