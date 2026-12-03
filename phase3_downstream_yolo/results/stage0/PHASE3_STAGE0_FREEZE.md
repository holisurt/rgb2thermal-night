# PHASE 3 STAGE-0 FREEZE

Run: phase3_20261001T173922Z. **Stage 0: PASS.** Full experiment may begin.

Project: `W:\RGB2Thermal`. Implementation: `W:\RGB2Thermal\ThermalGen`. Data: `W:\RGB2Thermal\ThermalGen\datasets_raw\FLIR\align`.
Variant: local Zhang et al. ICIP2020 aligned FLIR, 4,129 source train / 1,013 source test pairs; VOC XML annotations.
Source: [original paper Section 4.1](https://arxiv.org/html/2009.12664v1). Existing project-local data reused for research under original FLIR terms; no redistribution.

TRAIN / VAL / TEST = 3,716 / 413 / 1,013. Original test list unchanged. Validation is exact rounded 10% of original training via whole 100-frame ID groups, subset-sum seed42. True capture sequence metadata unavailable.

| Class | Train images | Val images | Test images | Train boxes | Val boxes | Test boxes | Decision | Note |
|---|---:|---:|---:|---:|---:|---:|---|---|
| bicycle | 826 | 131 | 265 | 2093 | 473 | 360 | KEEP | Valid native labels |
| car | 3500 | 387 | 971 | 18282 | 2326 | 4124 | KEEP | Valid native labels |
| dog | 83 | 7 | 13 | 88 | 7 | 13 | KEEP | Low support |
| person | 2391 | 373 | 894 | 7717 | 1270 | 4107 | KEEP | Valid native labels |

Nominal train car boxes include two duplicates automatically removed by the loader (effective count18,280). One 1-pixel source annotation overflow was repaired only in derived labels before freezing. Source data preserved.

All 10,284 images decoded. RGB640x512/RGB, thermal640x512/L/8-bit. No exact decoded-pixel duplicates or sample-ID leakage. Twenty deterministic RGB/thermal GT overlays inspected. Corresponding object locations are usable, with residual camera displacement and some night RGB registration borders; no perfect-registration claim.

ThermalGen has known prior association with FLIR and the test population, including 361 Phase1 evaluation samples. This is a known-domain substitution benchmark. External detector source search found no trustworthy YOLO11s thermal checkpoint with auditable test provenance; fallback is local real-thermal training from official COCO weights.

Generator: L/2, revision a57367b490e6dd0eacbd415cd8594b601ca259fe; SHA256 `fe205a8c2e62f941a54c27cb653512c42ac674d83b090ab4758fff96ebf27a53`. CFG4, FLIR index21, fixed Euler20 (21 sampler time points), float32, batch1, output256x256. Project direct tensor bilinear-antialiased RGB resize; normalization (x-.5)/.5. Thermal output clamp((x+1)/2,0,1), round to uint8 intensity PNG. Sample seed42 + original test list index. Both detector branches use replicated single-intensity RGB256x256 with the same spatial box transform, x*.4, y*.5; no pseudocolor.

Detector: YOLO11s, local training seed42 (conditional123/456), batch16, AMP, input256x256. See configs/detector_config.yaml and full training args. All selection uses real VAL. Current pilot and full checkpoint selection use mAP50-95 alone via explicit Metric.fitness override. The earlier archived pilot used upstream mixed fitness and is not a core detector.

Evaluation: Ultralytics8.3.180, FP32, NMS IoU.7, max_det300, class-aware, no TTA. Ranked-score AP uses shared score floor.001. P/R uses one Real-VAL maximum-macro-F1 threshold with highest-threshold tie break and correct-class confidence-first matching at IoU>=.5, frozen for both test branches. The actual full-checkpoint threshold is selected after training and recorded in configs/evaluation_config.json.

Generator pilot: 100 non-test VAL images, exact NFE20, first3 deterministic reruns tensor-identical; 131.70s, peak allocated 3.259GiB. Detector pilot: 10epochs, 343.29s, aggregate train loss 4.13396→2.89843, peak allocated 0.841GiB; checkpoints verified. Paired real/synthetic pilot:100 matching validation samples, both evaluations valid; no test decision made.

Planning estimates from pilot: full training100epochs ~46minutes if no early stop; generation1,013samples ~20minutes. These are estimates, not measured full runtimes.

No Git metadata exists. File SHA256 provenance replaces commit IDs. Frozen config/manifests/code hashes below are enforced by full-run scripts. Original failed Polars pilot and logs retained; Windows Application Control was not changed. Environment pinned to pandas-based Ultralytics before full execution.

```json
{
  "manifests/split_manifest.json": "0159eca01aa9e085c4ae9242f36673408ed9f58bf66f52c6978c3added903bd4",
  "manifests/class_mapping.json": "ea638c4dded6c6f16f3794869cce0afc626e21cdb6c16fc9570ac73e9c4ca6ac",
  "configs/thermalgen_config.json": "4430c2f98f07a24a62c618009fbbd0235c2110a6ff57d0d3159a32f174fda1ab",
  "configs/detector_config.yaml": "1e6a96bde4a50f0b5fb5d9f776b266f924e63bd4ba9d894c1fb698946045632e",
  "configs/flir_real.yaml": "f47a307fb3d98b92dc5ae4c12b17a848a1fc8f871e160bc90510d17be4d67a4c",
  "configs/environment.json": "67d62bf379b76dd06df994fa7a6805f4b6bca18423978fd259b2daead673383f",
  "detector_checkpoints/yolo11s_coco.pt": "85a76fe86dd8afe384648546b56a7a78580c7cb7b404fc595f97969322d502d5",
  "../phase3/audit_flir_phase3.py": "e6fdf214db07fd01292d672b8b9140d0b4e7c95b924151490c0f82f299feb8d6",
  "../phase3/prepare_yolo_flir.py": "eefdb039f19fce921c62e255694e54a8711de3f724df6945191206e89b86c49b",
  "../phase3/generate_phase3_synthetic.py": "f3372416c0d92b1a215d76cc60bad86c5b905eb703b305e1130132a27f314144",
  "../phase3/train_detector_phase3.py": "d105f23d8304b4a8e01c677c396a2f524fcf0c81c3e6d2ca71f79408ff0b1bf9",
  "../phase3/evaluate_phase3_detector.py": "e12797a82fc706ee0d65a1e953d62469fce14c02aa4e18a52ae04288a7538725",
  "../phase3/protocol.py": "42f380600fcbe4dec032b8696d6c15f4b2a2500afb326edaffc8dc20c10a91ec",
  "../phase3/freeze_stage0.py": "a37b7c2b2c59204981975bc2a20274c99e2831e2acd20418f1c4b49583fceef1",
  "../phase3/integrity.py": "7cb1a7bc0b494d0b55997c1005a6c3a1f5d4f0ae0b3c753902de9dc8da1916a5",
  "../thermalgen_demo.py": "87385fddb5e43f3fec080ba3444cddf83a97124850d060f30d7774a5efa658ec",
  "../eval_phase2_generalization.py": "4f73b850b85478b00f129b1a63cc99eaf2ebffb3dd4c2dfbeafd15099161170e",
  "manifests/prepared_data_hashes.json": "c8aa0e4efe21274715f0866fdae76a5218efe1a50d3da5bb95b5d9895251261e"
}
```
