"""Record Stage-0 PASS only after validating actual pilot artifacts."""
import argparse
import json
from pathlib import Path
import sys
from importlib.metadata import version

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from phase3.audit_flir_phase3 import sha256,write_json
from phase3.integrity import verify_generation


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output-root',type=Path,required=True)
    args=p.parse_args(); out=args.output_root.resolve()
    read=lambda name:json.loads((out/name).read_text(encoding='utf-8'))
    split=read('manifests/split_manifest.json'); audit=read('manifests/source_audit.json')
    mapping=read('manifests/class_mapping.json'); gen=read('stage0/generator_pilot.json')
    detector=read('stage0/detector_pilot.json'); e2e=read('stage0/end_to_end_pilot.json')
    if split['split_counts']!={'train':3716,'val':413,'test':1013}: raise ValueError('Unexpected split counts')
    for name,report in [('generator',gen),('detector',detector),('end-to-end',e2e)]:
        if report['status']!='PASS': raise ValueError(f'{name} pilot failed')
    for report,script in [(gen,'generate_phase3_synthetic.py'),(detector,'train_detector_phase3.py'),(e2e,'evaluate_phase3_detector.py')]:
        if report['code_sha256']!=sha256(out.parent/'phase3'/script): raise ValueError('Pilot wrapper changed: '+script)
    verify_generation(out,gen,[r for r in split['samples'] if r['split']=='val'][:100],split['run_id'],
                      read('configs/thermalgen_config.json')['checkpoint_sha256'],mode='pilot')
    sig=detector['run_signature']
    if sig['split_sha256']!=sha256(out/'manifests/split_manifest.json') or sig['class_sha256']!=sha256(out/'manifests/class_mapping.json'):
        raise ValueError('Detector pilot dataset changed')
    if sig['initializer_sha256']!=sha256(out/'detector_checkpoints/yolo11s_coco.pt'): raise ValueError('Initializer changed')
    if e2e['detector_checkpoint_sha256']!=detector['best_sha256']: raise ValueError('E2E pilot checkpoint mismatch')
    if gen['count']!=100 or any(r['actual_nfe_model_calls']!=20 for r in gen['records']):
        raise ValueError('Invalid generator pilot count/NFE')
    if not all(r['deterministic_rerun_equal'] for r in gen['records'][:3]):
        raise ValueError('Missing deterministic pilot evidence')
    for rec in gen['records']:
        if sha256(rec['synthetic_output_path'])!=rec['prediction_file_sha256']: raise ValueError('Pilot output changed')
    if detector['epochs_completed']!=10 or detector['final_train_loss_sum']>=detector['first_train_loss_sum']:
        raise ValueError('Invalid detector pilot training')
    if sha256(detector['best_path'])!=detector['best_sha256']: raise ValueError('Pilot checkpoint changed')
    if any(b['sample_count']!=100 for b in e2e['branches'].values()): raise ValueError('Pilot branch counts differ')
    code_files=['audit_flir_phase3.py','prepare_yolo_flir.py','generate_phase3_synthetic.py',
                'train_detector_phase3.py','evaluate_phase3_detector.py','protocol.py','freeze_stage0.py','integrity.py']
    frozen=['manifests/split_manifest.json','manifests/class_mapping.json','configs/thermalgen_config.json',
            'configs/detector_config.yaml','configs/flir_real.yaml','configs/environment.json',
            'detector_checkpoints/yolo11s_coco.pt']
    frozen += ['../phase3/'+name for name in code_files]
    frozen += ['../thermalgen_demo.py','../eval_phase2_generalization.py']
    hashes={name:sha256(out/name) for name in frozen}
    prepared={str(path.relative_to(out)):sha256(path) for path in sorted((out/'yolo_real').rglob('*'))
              if path.is_file() and path.suffix in {'.png','.txt'}}
    if len(prepared)!=10284: raise ValueError('Canonical detector data count changed')
    write_json(out/'manifests/prepared_data_hashes.json',prepared)
    hashes['manifests/prepared_data_hashes.json']=sha256(out/'manifests/prepared_data_hashes.json')
    pilot_ids={r['sample_id'] for r in gen['records']}
    if pilot_ids & {r['sample_id'] for r in split['samples'] if r['split']=='test'}: raise ValueError('Pilot used TEST')
    metadata={'run_id':split['run_id'],'status':'PASS','hashes':hashes,'pilot_test_used':False,
              'runtime_versions':{n:version(n) for n in ['torch','torchvision','numpy','ultralytics','pandas','Pillow','diffusers','huggingface-hub']},
              'registered_primary_seed':42,'conditional_extra_seeds':[123,456],
              'generator_checkpoint_sha256':gen['checkpoint_sha256'],
              'detector_batch':16,'training_precision':'AMP FP16','evaluation_precision':'FP32',
              'nms_iou':.7,'max_det':300,'agnostic_nms':False,'map_score_floor':.001,
              'confidence_selection_rule':'Unique-score maximum macro F1 on Real Thermal VAL; highest threshold on ties; select again with full checkpoint',
              'training_checkpoint_selection':'Real Thermal VAL mAP50-95 alone via explicit Metric.fitness override',
              'duplicate_annotation_note':'Two repeated car boxes in TRAIN only: FLIR_07226, FLIR_07525. Ultralytics loader deduplicates; nominal TRAIN car boxes18282, effective18280.',
              'grouping_limitation':'100-frame numeric-ID groups are sequence proxies; true capture metadata absent',
              'alignment_review':'20 predeclared pair panels inspected across source populations; corresponding objects, residual registration displacement and RGB black borders',
              'generator_pilot_seconds':gen['seconds'],'detector_pilot_seconds':detector['seconds'],
              'full_training_estimate_seconds':100*27.7,'full_generation_estimate_seconds':1013*1.2}
    write_json(out/'stage0/gates.json',metadata)
    class_rows=[]
    for name in mapping['names']:
        vals=[]
        for s in ['train','val','test']:
            vals.append(str(mapping['support'][s]['images'].get(name,0)))
        for s in ['train','val','test']:
            vals.append(str(mapping['support'][s]['boxes'].get(name,0)))
        class_rows.append('| '+name+' | '+' | '.join(vals)+' | KEEP | '+('Low support' if name=='dog' else 'Valid native labels')+' |')
    table='| Class | Train images | Val images | Test images | Train boxes | Val boxes | Test boxes | Decision | Note |\n|---|---:|---:|---:|---:|---:|---:|---|---|\n'+'\n'.join(class_rows)
    text=f'''# PHASE 3 STAGE-0 FREEZE

Run: {split['run_id']}. **Stage 0: PASS.** Full experiment may begin.

Project: `{out.parents[1]}`. Implementation: `{out.parent}`. Data: `{audit['local_root']}`.
Variant: local Zhang et al. ICIP2020 aligned FLIR, 4,129 source train / 1,013 source test pairs; VOC XML annotations.
Source: [original paper Section 4.1](https://arxiv.org/html/2009.12664v1). Existing project-local data reused for research under original FLIR terms; no redistribution.

TRAIN / VAL / TEST = 3,716 / 413 / 1,013. Original test list unchanged. Validation is exact rounded 10% of original training via whole 100-frame ID groups, subset-sum seed42. True capture sequence metadata unavailable.

{table}

Nominal train car boxes include two duplicates automatically removed by the loader (effective count18,280). One 1-pixel source annotation overflow was repaired only in derived labels before freezing. Source data preserved.

All 10,284 images decoded. RGB640x512/RGB, thermal640x512/L/8-bit. No exact decoded-pixel duplicates or sample-ID leakage. Twenty deterministic RGB/thermal GT overlays inspected. Corresponding object locations are usable, with residual camera displacement and some night RGB registration borders; no perfect-registration claim.

ThermalGen has known prior association with FLIR and the test population, including 361 Phase1 evaluation samples. This is a known-domain substitution benchmark. External detector source search found no trustworthy YOLO11s thermal checkpoint with auditable test provenance; fallback is local real-thermal training from official COCO weights.

Generator: L/2, revision a57367b490e6dd0eacbd415cd8594b601ca259fe; SHA256 `{gen['checkpoint_sha256']}`. CFG4, FLIR index21, fixed Euler20 (21 sampler time points), float32, batch1, output256x256. Project direct tensor bilinear-antialiased RGB resize; normalization (x-.5)/.5. Thermal output clamp((x+1)/2,0,1), round to uint8 intensity PNG. Sample seed42 + original test list index. Both detector branches use replicated single-intensity RGB256x256 with the same spatial box transform, x*.4, y*.5; no pseudocolor.

Detector: YOLO11s, local training seed42 (conditional123/456), batch16, AMP, input256x256. See configs/detector_config.yaml and full training args. All selection uses real VAL. Current pilot and full checkpoint selection use mAP50-95 alone via explicit Metric.fitness override. The earlier archived pilot used upstream mixed fitness and is not a core detector.

Evaluation: Ultralytics8.3.180, FP32, NMS IoU.7, max_det300, class-aware, no TTA. Ranked-score AP uses shared score floor.001. P/R uses one Real-VAL maximum-macro-F1 threshold with highest-threshold tie break and correct-class confidence-first matching at IoU>=.5, frozen for both test branches. The actual full-checkpoint threshold is selected after training and recorded in configs/evaluation_config.json.

Generator pilot: 100 non-test VAL images, exact NFE20, first3 deterministic reruns tensor-identical; {gen['seconds']:.2f}s, peak allocated {gen['peak_vram_bytes']/2**30:.3f}GiB. Detector pilot: 10epochs, {detector['seconds']:.2f}s, aggregate train loss {detector['first_train_loss_sum']:.5f}→{detector['final_train_loss_sum']:.5f}, peak allocated {detector['peak_vram_bytes']/2**30:.3f}GiB; checkpoints verified. Paired real/synthetic pilot:100 matching validation samples, both evaluations valid; no test decision made.

Planning estimates from pilot: full training100epochs ~46minutes if no early stop; generation1,013samples ~20minutes. These are estimates, not measured full runtimes.

No Git metadata exists. File SHA256 provenance replaces commit IDs. Frozen config/manifests/code hashes below are enforced by full-run scripts. Original failed Polars pilot and logs retained; Windows Application Control was not changed. Environment pinned to pandas-based Ultralytics before full execution.

```json
{json.dumps(hashes,indent=2)}
```
'''
    for filename,content in [('PHASE3_STAGE0_FREEZE.md',text),
                             ('dataset_audit.md',table+'\n\n'+metadata['alignment_review']+'\n'+metadata['duplicate_annotation_note']+'\n'),
                             ('checkpoint_audit.md','External thermal checkpoint rejected: no verified training/split/class/license provenance found in time-boxed local/source search.\n\nFallback: official COCO YOLO11s initializer SHA256 '+detector['initializer_sha256']+'; train on real TRAIN, select mAP50-95 on real VAL only. Generator checkpoint load and deterministic pilot passed.\n'),
                             ('pilot_report.md',text.split('Generator pilot:')[1].split('No Git metadata')[0])]:
        with (out/'stage0'/filename).open('x',encoding='utf-8') as stream: stream.write(content)
    (out/'manifests/SHA256SUMS').rename(out/'manifests/SHA256SUMS.initial_audit')
    with (out/'manifests/SHA256SUMS').open('x',encoding='utf-8') as stream:
        for relative,digest in hashes.items(): stream.write(f'{digest}  {relative}\n')
    print('PASS: Stage-0 frozen',flush=True)


if __name__=='__main__': main()
