# Phase 2 Wikimedia Execution Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and execute the deterministic Wikimedia Commons Phase 2A pipeline through a ready-to-review 60-image human-verification package.

**Architecture:** Separate source acquisition, deterministic image validation/manifesting, ThermalGen inference, heuristic diagnostics, and review packaging into testable command-line modules. External HTTP and GPU calls sit behind narrow interfaces; pure selection, preprocessing, resume, diagnostic, and reporting behavior is covered with standard-library `unittest` tests before real execution.

**Tech Stack:** Python 3.10, standard library, Pillow, NumPy, OpenCV, PyTorch/Torchvision, existing ThermalGen modules.

**Spec:** `docs/superpowers/specs/2026-09-26-phase2-wikimedia-execution-design.md`

## Global Constraints

- Phase 2A contains 35 images per condition and 175 total; pilot contains five per condition.
- Wikimedia Commons is the only RGB source; every file needs an explicit whitelisted reusable license and author.
- Phase 1 data cannot be reused as Phase 2 cross-domain evidence.
- ThermalGen-L/2, MSRS `dataset_idx=10`, CFG 2.0, 256×256, Euler-20, seed `42 + global_sample_index`.
- Dopri5 reference is 10 per condition with 50 output points, `atol=1e-6`, `rtol=1e-3`, and measured NFE.
- OpenCV outputs are heuristic diagnostics, never semantic or ground-truth scores.
- No new package dependency is required; tests use `python -m unittest`.
- No Git repository exists, so work executes in place and decisions/tests are recorded in `docs/superpowers/plans/2026-09-26-phase2-wikimedia-execution-ledger.md`.

## Review Focus

- Commons entries with missing/HTML-only artist or ambiguous licenses must fail closed; Task 2 tests the normalized metadata contract.
- Low-saturation fog photos must not be misclassified as grayscale; Task 3 tests channel equality separately from saturation.
- Duplicate files returned by multiple queries and near-duplicate crops must not enter the manifest; Task 3 tests SHA-256, Commons SHA-1, and pHash rejection.
- Resume must not skip stale output produced with another seed/config/manifest; Task 5 tests configuration signatures and output integrity.
- Heuristic anomalies must not be emitted under semantic names such as thermal realism or hallucination score; Task 6 tests schema and labels.

---

### Task 1: Frozen protocol configuration and canonical serialization

**Files:**
- Create: `ThermalGen/phase2_common.py`
- Create: `ThermalGen/configs/phase2_wikimedia.yml`
- Create: `ThermalGen/tests/test_phase2_common.py`

**Interfaces:**
- Produces `load_protocol(path)`, `canonical_json(data)`, `sha256_file(path)`, `atomic_write_text(path, text)`, `uniform_positions(n, k)`, and protocol validation.

- [ ] Write tests for exact condition counts/order, query targets, license whitelist, canonical JSON, reference positions, and invalid count rejection.
- [ ] Run the Task 1 tests and verify RED because `phase2_common` does not exist.
- [ ] Implement the minimal configuration/serialization module and frozen YAML.
- [ ] Run Task 1 tests and the complete test suite; verify GREEN.
- [ ] Record the command/result in the execution ledger.

### Task 2: Commons API metadata normalization and eligibility

**Files:**
- Create: `ThermalGen/phase2_commons.py`
- Create: `ThermalGen/tests/fixtures/commons_search.json`
- Create: `ThermalGen/tests/fixtures/commons_imageinfo.json`
- Create: `ThermalGen/tests/test_phase2_commons.py`

**Interfaces:**
- Consumes protocol query/license rules.
- Produces `CommonsClient.search(query, limit)`, `CommonsClient.image_info(titles)`, `normalize_commons_record(raw, query_context)`, and `metadata_eligibility(record, protocol)`.

- [ ] Write fixture-backed tests for URLs, author HTML cleanup, exact license capture, resolution/MIME gates, exclusion keywords, missing metadata, and deterministic candidate ordering.
- [ ] Run Task 2 tests and verify RED for missing Commons interfaces.
- [ ] Implement API requests, response snapshots, normalization, and fail-closed eligibility.
- [ ] Run Task 2 tests and the complete suite; verify GREEN.
- [ ] Record the command/result in the ledger.

### Task 3: Pixel validation, preprocessing, and duplicate detection

**Files:**
- Create: `ThermalGen/phase2_images.py`
- Create: `ThermalGen/tests/test_phase2_images.py`

**Interfaces:**
- Produces `validate_rgb_photo(path)`, `perceptual_hash(image)`, `hamming_distance(a,b)`, `preprocess_rgb(path)`, and `DuplicateIndex`.

- [ ] Write synthetic-image tests for true grayscale rejection, low-saturation color acceptance, corrupt input, resolution gates, center-crop dimensions, deterministic output hash, exact duplicates, and pHash near duplicates.
- [ ] Run Task 3 tests and verify RED.
- [ ] Implement minimal Pillow/OpenCV validation, pHash, duplicate index, and preprocessing.
- [ ] Run Task 3 tests and the complete suite; verify GREEN.
- [ ] Record the command/result in the ledger.

### Task 4: Candidate snapshot, pilot/full acquisition, and manifests

**Files:**
- Create: `ThermalGen/prepare_phase2_manifest.py`
- Create: `ThermalGen/tests/test_prepare_phase2_manifest.py`

**Interfaces:**
- Consumes Tasks 1–3.
- Produces candidate registry, exclusion log, pilot manifest, full manifest, preprocessed inputs, SHA-256 sidecars, and `validate_manifest(manifest, protocol, stage)`.

- [ ] Write local-fixture integration tests for first-query retention, per-bucket fill/within-condition redistribution, author cap, pilot/full counts, seed/index assignment, byte-identical regeneration, and incomplete-condition failure.
- [ ] Run Task 4 tests and verify RED.
- [ ] Implement `snapshot`, `pilot`, `full`, and `validate` CLI modes with atomic writes and resumable downloads.
- [ ] Run Task 4 tests and the complete suite; verify GREEN.
- [ ] Record the command/result in the ledger.

### Task 5: Unpaired ThermalGen inference and profiler

**Files:**
- Create: `ThermalGen/eval_phase2_generalization.py`
- Create: `ThermalGen/tests/test_eval_phase2_generalization.py`

**Interfaces:**
- Consumes a validated manifest and existing `ThermalGenSIT`/profiling helpers.
- Produces one prediction, one metadata JSON, and run summaries per sample/configuration.

- [ ] Write fake-model tests for per-sample seed, Euler interval translation to sampler points, Dopri5 output-point semantics, exact NFE checks, atomic output, and resume rejection on stale signatures/hashes.
- [ ] Run Task 5 tests and verify RED.
- [ ] Implement the inference CLI without paired metrics.
- [ ] Run Task 5 tests and the complete suite; verify GREEN.
- [ ] Record the command/result in the ledger.

### Task 6: Heuristic screening and human-subset selection

**Files:**
- Create: `ThermalGen/screen_phase2_outputs.py`
- Create: `ThermalGen/tests/test_screen_phase2_outputs.py`

**Interfaces:**
- Produces per-image diagnostic CSV/JSON, within-condition robust scores, summaries, and deterministic 12-per-condition selection records.

- [ ] Write synthetic-pair tests for correlation, edge displacement, contrast collapse, clipping, flatness, deterministic ranking, 5/4/3 subset composition, and schema prohibition of semantic-score claims.
- [ ] Run Task 6 tests and verify RED.
- [ ] Implement diagnostic extraction, robust normalization, review priority, and subset selection.
- [ ] Run Task 6 tests and the complete suite; verify GREEN.
- [ ] Record the command/result in the ledger.

### Task 7: Review assets and execution reporting

**Files:**
- Create: `ThermalGen/build_phase2_review_assets.py`
- Create: `ThermalGen/tests/test_build_phase2_review_assets.py`
- Create during execution: `ThermalGen/MOC_THUC_NGHIEM_PHASE_2_GENERALIZATION.md`

**Interfaces:**
- Consumes manifests, predictions, diagnostics, and telemetry.
- Produces condition folders, side-by-side pairs, contact sheets, attribution file, human-review manifest/CSV, runtime summaries, and technical log inputs.

- [ ] Write tests for pair dimensions/labels, condition paths, blank manual-score columns, attribution fields, contact-sheet completeness, and missing-output failure.
- [ ] Run Task 7 tests and verify RED.
- [ ] Implement review asset generation and machine-readable summary assembly.
- [ ] Run Task 7 tests and the complete suite; verify GREEN.
- [ ] Record the command/result in the ledger.

### Task 8: Execute pilot, full Phase 2A, reference run, and handoff

**Files:**
- Create/update only result and report files required by the spec.
- Modify: `LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_DE_XUAT_MOI.md`
- Modify: `CHATGPT_WEB_PROJECT_REPORT.md`

**Interfaces:**
- Consumes Tasks 1–7 and the cached ThermalGen-L/2 checkpoint.
- Produces the complete `ThermalGen/results_phase2/` package and final reports.

- [x] Snapshot Commons candidates and run the 25-image pilot acquisition.
- [x] Validate pilot licenses, provenance, duplicates, contact sheets, preprocessing, one Euler-20 inference per condition, diagnostics, profiler, and resume behavior.
- [x] If and only if the pilot passes, acquire and validate the 175-image full manifest.
- [x] Run Euler-20 for all 175 samples and validate every output/telemetry record.
- [x] Generate the fixed 50-image reference manifest and run Dopri5-50 on it; compare against the existing Euler outputs.
- [x] Run heuristic screening and build the deterministic 60-image review package.
- [x] Generate summaries and technical log; update roadmap and main report without altering Phase 1 history.
- [x] Run the complete unit suite and the end-to-end validator; record exact pass counts, hashes, runtime, warnings, and blockers.
