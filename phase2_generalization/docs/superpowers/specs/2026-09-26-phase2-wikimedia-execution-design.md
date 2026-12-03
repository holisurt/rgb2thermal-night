# Phase 2 Wikimedia Commons Execution Design

**Protocol ID:** `thermalgen_phase2_commons_solo_v2.0`  
**Frozen:** 2026-09-26, before image download  
**Supersedes:** the source-selection and multi-rater sections of `MOC_THUC_NGHIEM_PHASE_2_GENERALIZATION.md`  
**Execution mode:** native, continuous after a successful pilot; stop only on a real data, license, network, or inference blocker

## 1. Outcome

Build and execute a reproducible Phase 2A package containing 175 traceable Wikimedia Commons RGB photographs, ThermalGen-L/2 Euler-20 outputs for every image, a 50-image Euler/Dopri5 reference comparison, heuristic-only OpenCV diagnostics, and a 60-image human-verification package. Phase 2B is skipped unless an eligible external paired dataset is separately approved.

The experiment evaluates cross-domain preservation and failure patterns. It does not claim physical thermal accuracy, and it does not use PSNR, SSIM, LPIPS, or FID as unpaired ground-truth evidence.

## 2. Fixed sample design

| Condition | Count | Definition |
|---|---:|---|
| Day | 35 | Ordinary outdoor daylight with normal visibility |
| Night | 35 | Outdoor scene after dark; not merely dusk and not selected for fog/rain |
| Indoor | 35 | Enclosed indoor environment with recognizable room/object context |
| Low-light | 35 | Twilight, dawn, dusk, or blue-hour scene that is visibly under-illuminated but is not ordinary full night |
| Fog/Rain | 35 | Fog, mist, rain, wet-weather, or strongly degraded atmospheric visibility visibly defines the scene |
| **Total** | **175** | Mutually exclusive assignment |

Assignment priority for ambiguous metadata is `Fog/Rain > Indoor > Night > Low-light > Day`. Ambiguous files are rejected rather than forced into a condition. Labels are frozen from source/query metadata and acquisition review before ThermalGen inference; model output cannot affect labeling.

The pilot contains five accepted images per condition (25 total). Pilot images remain in the final manifest.

## 3. Commons acquisition protocol

### 3.1 Source and API

- Source: Wikimedia Commons only.
- API endpoint: `https://commons.wikimedia.org/w/api.php`.
- File page: `https://commons.wikimedia.org/wiki/<canonical-file-title>`.
- API requests use `format=json`, `formatversion=2`, namespace 6, and a descriptive user agent containing `RGB2Thermal-Phase2/2.0`.
- Search results and image metadata are snapshotted before image download. The raw response snapshots and SHA-256 hashes are retained.
- Acquired pixels use the API-provided scaled image URL with maximum width 1600. The original file URL, Commons SHA-1, and original resolution are still recorded.

### 3.2 Frozen search matrix

Every query implicitly adds `filetype:bitmap`. Within a condition, rows are ordered as listed. The acquisition record stores the exact query and its row index.

| Condition | Scene bucket | Query | Target |
|---|---|---|---:|
| Day | urban_street | `daytime urban street` | 5 |
| Day | people | `people outdoors daylight` | 5 |
| Day | vehicles | `vehicles outdoors daylight` | 5 |
| Day | buildings | `buildings daylight exterior` | 5 |
| Day | vegetation | `vegetation landscape daylight` | 5 |
| Day | roads | `road daylight outdoor` | 5 |
| Day | viewpoints | `daylight outdoor wide angle` | 5 |
| Night | urban_street | `night urban street` | 5 |
| Night | people | `people outdoors at night` | 5 |
| Night | vehicles | `vehicles at night` | 5 |
| Night | buildings | `buildings at night exterior` | 5 |
| Night | vegetation | `park vegetation at night` | 5 |
| Night | roads | `road at night` | 5 |
| Night | viewpoints | `night cityscape waterfront` | 5 |
| Indoor | home | `home room interior` | 5 |
| Indoor | public_space | `indoor public space interior` | 5 |
| Indoor | retail | `shop cafe interior` | 5 |
| Indoor | work_learning | `office classroom interior` | 5 |
| Indoor | transport | `train bus interior` | 5 |
| Indoor | cultural | `museum church interior` | 5 |
| Indoor | industrial | `workshop industrial interior` | 5 |
| Low-light | urban | `twilight urban scene` | 5 |
| Low-light | street | `blue hour street` | 5 |
| Low-light | people | `people outdoors at dusk` | 5 |
| Low-light | vehicles | `vehicles at dusk` | 5 |
| Low-light | buildings | `buildings at dusk exterior` | 5 |
| Low-light | landscape | `dawn landscape low light` | 5 |
| Low-light | vegetation | `twilight vegetation landscape` | 5 |
| Fog/Rain | fog_people | `people in fog` | 3 |
| Fog/Rain | fog_vehicles | `vehicles in fog` | 3 |
| Fog/Rain | fog_buildings | `buildings in fog` | 3 |
| Fog/Rain | fog_roads | `road in fog` | 3 |
| Fog/Rain | fog_vegetation | `vegetation landscape fog` | 3 |
| Fog/Rain | fog_cityscape | `fog cityscape` | 3 |
| Fog/Rain | rain_people | `people in rain` | 3 |
| Fog/Rain | rain_vehicles | `vehicles in rain` | 3 |
| Fog/Rain | rain_buildings | `buildings in rain` | 3 |
| Fog/Rain | rain_roads | `road in rain` | 3 |
| Fog/Rain | wet_street | `wet weather street` | 3 |
| Fog/Rain | rain_cityscape | `rain cityscape` | 2 |

If a bucket lacks enough valid files, its unfilled slots move only within the same condition, in frozen row order, using the next valid candidates. Counts may not move between conditions.

### 3.3 License whitelist

A file is eligible only when Commons `extmetadata` provides an author/artist and an explicit reusable license matching one of:

- Public domain or CC0;
- CC BY 2.0, 2.5, 3.0, or 4.0;
- CC BY-SA 2.0, 2.5, 3.0, or 4.0.

The manifest stores the exact `LicenseShortName`, `LicenseUrl`, `UsageTerms`, `AttributionRequired`, cleaned `Artist`, and the raw metadata snapshot. Missing or ambiguous author/license metadata is a rejection. Attribution must accompany review assets.

### 3.4 Metadata and pixel eligibility

Accept only photographic JPEG files with:

- Commons media type `BITMAP` and MIME `image/jpeg`;
- original shortest side at least 720 pixels and longest side at least 960 pixels;
- a successfully decoded three-channel color image;
- at least one condition-positive term in title, description, categories, or search provenance;
- no exclusion keyword or category conflict.

Reject files whose metadata contains thermal/infrared/thermogram/night-vision/false-color signals, or diagram/illustration/render/screenshot/collage/composite/painting/drawing/map signals. Reject true grayscale sources when 99.9% of pixels have maximum channel difference no greater than one intensity value. Fog scenes are not rejected merely for low saturation.

Exact duplicates are detected by acquired-file SHA-256 and Commons SHA-1. Near duplicates are detected with a 64-bit DCT perceptual hash at Hamming distance no greater than six; the earlier deterministic candidate wins. At most three selected images per normalized author per condition are permitted.

### 3.5 Deterministic ordering

For each frozen query, request up to 100 file results. Candidate identity is `(pageid, canonical_title)`. De-duplicate candidate identities across queries by keeping their first query occurrence. Order by `(condition_order, query_order, pageid, canonical_title.casefold())`.

Pixel downloads and validation follow that order. Each bucket fills its target from the first eligible candidates. Selection never uses ThermalGen output or heuristic scores. The final global manifest order is Day, Night, Indoor, Low-light, Fog/Rain, then bucket order, then candidate order.

## 4. Provenance schema

Every selected sample records:

- `sample_id`, global index, condition, condition index, scene bucket;
- exact search query, query index, search result rank, API snapshot hash;
- Commons page ID, canonical title, file page URL, original direct URL, acquired scaled URL;
- author, exact license, license URL, usage terms, attribution requirement;
- API metadata timestamp and local acquisition timestamp in UTC;
- original filename, Commons SHA-1, acquired SHA-256;
- original width/height, acquired width/height, MIME/media type;
- raw and cleaned description/category evidence used for assignment;
- every validation result and exclusion reason;
- perceptual hash and duplicate audit;
- preprocessing policy and output hash;
- model, style condition, CFG, solver, NFE/output points, seed, code/environment provenance.

The canonical JSON manifest uses sorted keys, two-space indentation, LF line endings, and one final newline. Its SHA-256 is stored in a sidecar file.

## 5. Preprocessing and inference

Preprocessing policy ID: `rgb_srgb_shorter256_bilinear_antialias_centercrop256_norm0.5_v1`.

1. Correct EXIF orientation and convert to sRGB RGB.
2. Resize the shorter side to 256 with bilinear antialiasing while preserving aspect ratio.
3. Take a deterministic 256×256 center crop.
4. Convert to float `[0,1]` and normalize each channel with mean/std `0.5`.
5. Save the exact 256×256 RGB input used by the model.

Primary inference is ThermalGen-L/2, MSRS style `dataset_idx=10`, CFG 2.0, Euler with 20 integration intervals/actual NFE 20, and seed `42 + global_sample_index`. The policy is fixed across conditions and is not claimed globally optimal.

Resume skips only samples whose input hash, output hash, manifest hash, seed, model, style, CFG, solver, NFE, and output dimension all validate. Writes are temporary then atomic. Any silent fallback to another condition, style, or solver is prohibited.

## 6. Pilot gate

Download and preprocess five samples per condition. The pilot passes only if:

- all 25 files have explicit whitelisted license and non-empty author metadata;
- all provenance fields and hashes validate;
- no thermal/infrared, grayscale, non-photographic, exact-duplicate, or near-duplicate file remains;
- condition contact sheets show interpretable condition assignment;
- all preprocessed inputs are 256×256;
- one sample per condition completes Euler-20 inference with exact NFE 20;
- outputs are 256×256 and finite;
- latency, VRAM, seed, and resume metadata validate;
- heuristic screening and review-pair generation complete.

A failure blocks full acquisition until fixed. A passed pilot automatically continues to N=175.

## 7. Dopri5 reference subset

Within each condition's ordered 35 samples, select ten positions using `floor(j * 34 / 9)` for `j=0..9`. Run the same inputs and seeds under Euler-20 and adaptive Dopri5 with 50 output points, `atol=1e-6`, and `rtol=1e-3`. Measure actual Dopri5 NFE, synchronized model-only latency, end-to-end latency, peak allocated CUDA memory, and peak reserved CUDA memory. Dopri5-50 output points is not described as Euler-50 or fixed NFE 50.

## 8. Heuristic diagnostic layer

No VLM or semantic judge is available. OpenCV diagnostics are explicitly non-semantic warning signals:

- RGB luminance/output Pearson correlation and normalized RMSE: grayscale-copy warning;
- Canny edge precision/recall/F1 and edge-centroid displacement: structural-preservation warning;
- output global/local RMS contrast and entropy: contrast-collapse warning;
- clipped-pixel fraction, flat-region fraction, Laplacian high-frequency ratio, and 8-pixel block-boundary excess: artifact warning;
- input luminance/contrast/blur: difficulty descriptors.

True thermal plausibility, object identity/location correctness, and hallucination cannot be established by these proxies. Those fields remain `not_semantically_assessed`; structural anomaly flags may prioritize human review but may not be renamed as semantic scores.

All continuous diagnostics are converted to within-condition robust z-scores using median/MAD. A non-ground-truth `review_priority` ranks anomalies only; higher means “inspect sooner,” not lower quality with certainty.

## 9. Human-verification subset and assets

Select 12 samples per condition (60 total), without replacement:

- five suspicious cases with highest `review_priority`;
- four representative cases nearest the condition median diagnostic vector;
- three difficult-input cases with the largest input-difficulty score among remaining samples.

Ties use ascending `sample_id`. Each selected record includes its selection stratum, reason, raw diagnostics, limitations, and attribution.

Create condition folders, RGB and thermal files, side-by-side `RGB | Generated TIR` pairs, per-condition contact sheets, a full 60-image contact-sheet index, `phase2_human_review_manifest.json`, and `phase2_human_review_template.csv`. The CSV contains blank manual 1–5 fields for geometry, object position, thermal plausibility, contrast, artifact freedom, hallucination freedom, non-grayscale transformation, overall quality, and comments.

## 10. Execution outputs and reports

All artifacts live under `ThermalGen/results_phase2/`. The required execution log is `ThermalGen/MOC_THUC_NGHIEM_PHASE_2_GENERALIZATION.md`. After successful execution, update the Phase 2 section of the main roadmap and append a Phase 2 status section to `CHATGPT_WEB_PROJECT_REPORT.md`; do not rewrite historical Phase 1 results.

The final report separates measured facts, heuristic diagnostics, manual-review fields, and unresolved limitations. Phase 2B is explicitly marked not used unless separately executed.

