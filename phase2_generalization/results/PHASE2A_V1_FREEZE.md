# Phase 2A v1.0 Freeze Ledger

**Freeze date:** 2026-09-30  
**Scope:** automated Phase 2A artifacts only  
**Human evaluation:** continues separately under an append-only policy

## Frozen boundary

The following are frozen for Phase 2A v1.0 and must not be regenerated, replaced, relabeled, or edited in place:

- Wikimedia acquisition registry, API cache, and exclusion ledger;
- downloaded source images;
- preprocessed 256 x 256 inputs;
- pilot, full, and Dopri5-reference manifests;
- Euler-20 and Dopri5 prediction images, metadata, and telemetry;
- automated heuristic and solver-comparison summaries;
- deterministic human-review selection, blinded assets, contact sheets, review pairs, attribution, and blank templates;
- `configs/phase2_wikimedia.yml`.

New human ratings and human-derived summaries must be added separately. Existing human ratings must not be silently overwritten.

## Canonical digest method

For every group below:

1. recursively enumerate regular files;
2. sort case-insensitively by path relative to `ThermalGen/`;
3. compute each file's SHA-256;
4. create one UTF-8 line per file as `relative/path<TAB>byte_size<TAB>sha256<LF>`;
5. compute SHA-256 over the concatenated lines.

Paths use `/` separators. The digest excludes this ledger and excludes the mutable owner-rating CSV.

| Frozen group | Files | Bytes | Tree SHA-256 |
|---|---:|---:|---|
| `results_phase2/source_registry/` | 108 | 48,106,124 | `e1f80b822c6bfec31f542056cd9a31819320b60e44ae6415507da460a2fb97a5` |
| `results_phase2/source_images/` | 363 | 253,260,681 | `cb3740ea9417ba5bfb9ad7e2233eb5147f3f5f5432e95b893fbe971945149bed` |
| `results_phase2/inputs_preprocessed/` | 335 | 35,377,757 | `ee901e73127792b3506e1883ae3e717f3111fd1b5fa55d34172c62fc79977881` |
| `results_phase2/manifests/` | 6 | 2,202,976 | `73f71b1a079f73f8fd4a3525db57bcd41d9a7c46cef55d6b9e15d2a0482e9420` |
| `results_phase2/predictions/` | 454 | 6,677,779 | `fc3456b3ac5d4615947e53867034e3fdea4a446f27cae51df55e8c82aea440ec` |
| `results_phase2/summaries/` automated state | 6 | 558,905 | `cfe0242ae30c3d8f33d20eb3e2c7eb49f605e5b651056758aaf59280c875c762` |
| Frozen review assets listed below | 253 | 41,711,530 | `240ea7252e894d9097cbea305987e27ceaafe2ea19203904df457b2a0a1fba33` |

The frozen review-assets group contains:

```text
results_phase2/human_evaluation/blinded_pass1/
results_phase2/human_evaluation/contact_sheets/
results_phase2/human_evaluation/review_pairs/
results_phase2/human_evaluation/ATTRIBUTION.csv
results_phase2/human_evaluation/phase2_condition_consistency_template.csv
results_phase2/human_evaluation/phase2_human_review_manifest.json
results_phase2/human_evaluation/phase2_human_review_template.csv
```

## Key file hashes

| File | SHA-256 |
|---|---|
| `configs/phase2_wikimedia.yml` | `087916b43d9bb3b96fe2b05e8c953a1489a40e5d00ff88ef2f9ffe4734f62024` |
| `results_phase2/manifests/phase2_full_manifest.json` | `50bc9be45ce6f1ed9f1a59248d8df8284bbdff03bd0ae59a04e444639e36e80b` |
| `results_phase2/manifests/phase2_pilot_manifest.json` | `d802fe1ff6c893ee97bafa14aa925cd19f758db055c1663b5f98fba891d49787` |
| `results_phase2/manifests/phase2_reference_manifest.json` | `1e57d6bbb89f034e96be08c19ee6c1b6e7e3f49c4b774eab96c354464aee53be` |

## Mutable human-evaluation boundary

`results_phase2/human_evaluation/phase2_human_review_owner01.csv` is intentionally excluded from the frozen tree. At freeze time it had:

```text
rows:             60
bytes:            21,496
SHA-256 snapshot: 2bd5c741b4724a17b7fa9f98f1f55338d52dc5f35403c5fe47a019f06407c983
```

All 60 current comments identify themselves as `AI preassessment`. Those entries are preserved but must not be reported as owner-human ratings unless the owner personally reviews and validates them. The owner should record validation or revised scores in an append-only audit trail rather than silently replacing prior values.

Inter-rater agreement is `N/A` because the approved protocol has one human owner-rater. H1-H7 remain pending until valid owner-human review is complete.

## Phase 2B

Phase 2B is optional and not activated. It is outside this freeze ledger and does not block Phase 3.
