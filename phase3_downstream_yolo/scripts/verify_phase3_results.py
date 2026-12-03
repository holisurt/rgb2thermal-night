"""Fresh full-result integrity verification; never marks the overall baseline closed."""
import argparse
from datetime import datetime,timezone
import json
import math
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from phase3.audit_flir_phase3 import sha256,write_json
from phase3.protocol import require_stage0_pass
from phase3.integrity import verify_generation,verify_checkpoint
from phase3.evaluate_phase3_detector import operating_metrics,ground_truth


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root',type=Path,required=True)
    parser.add_argument('--report-reviewed',action='store_true')
    parser.add_argument('--check-only',action='store_true',help='Validate results before completion labels and final checksum sealing')
    args=parser.parse_args(); out=args.output_root.resolve()
    read=lambda name:json.loads((out/name).read_text(encoding='utf-8'))
    gate=require_stage0_pass(out); split=read('manifests/split_manifest.json')
    records=[r for r in split['samples'] if r['split']=='test']; by_id={r['sample_id']:r for r in records}
    generation=read('manifests/phase3_flir_manifest.json')
    verify_checkpoint(Path(generation['loaded_checkpoint_path']).parent,gate['generator_checkpoint_sha256'],
                      read('stage0/generator_checkpoint.json'))
    verify_generation(out,generation,records,split['run_id'],gate['generator_checkpoint_sha256'])
    if generation['count']!=1013: raise ValueError('Incomplete generation')
    for rec in generation['records']:
        source=by_id[rec['sample_id']]
        if rec['seed']!=source['generator_seed'] or rec['rgb_sha256']!=source['rgb_sha256']:
            raise ValueError('Generator seed/input mismatch')
    metrics=read('metrics/phase3_metrics.json'); mapping=read('manifests/class_mapping.json')
    seeds=[42]+metrics['multi_seed']['additional_seeds']; checks=[]
    for seed in seeds:
        provenance=read(f'detector_checkpoints/seed{seed}_provenance.json')
        checkpoint=out/f'detector_checkpoints/yolo11s_flir_seed{seed}.pt'
        digest=sha256(checkpoint)
        if digest!=provenance['best_sha256'] or provenance['run_signature']['mode']!='full':
            raise ValueError('Detector checkpoint/provenance mismatch')
        config=read('configs/evaluation_config.json' if seed==42 else f'configs/evaluation_config_seed{seed}.json')
        comparison=read(f'metrics/comparison_seed{seed}.json')
        for branch in ['real_thermal','synthetic_thermal']:
            data=comparison['branches'][branch]
            raw=read(f'detector_predictions/{branch}/seed{seed}_predictions.json')['records']
            if len(raw)!=1013 or {r['sample_id'] for r in raw}!=set(by_id) or data['detector_checkpoint_sha256']!=digest:
                raise ValueError('Prediction population/checkpoint mismatch')
            for rec in raw:
                expected=ground_truth(by_id[rec['sample_id']],mapping['class_to_id'])
                if not np.array_equal(np.asarray(rec['gt']),expected): raise ValueError('Branch GT changed')
            recomputed,_=operating_metrics(raw,config['confidence_threshold'],len(mapping['names']))
            for metric in ['Precision','Recall']:
                if abs(recomputed[metric]-data[metric])>1e-12: raise ValueError('P/R recomputation mismatch')
            for metric in ['mAP50','mAP50-95','Precision','Recall']:
                if not math.isfinite(data[metric]) or not 0<=data[metric]<=1: raise ValueError('Invalid metric')
            if data['sample_count']!=1013 or data['threshold']!=config['confidence_threshold']:
                raise ValueError('Evaluation sample count/operating point changed')
            checks.append(f'seed{seed}:{branch}:exact TEST, GT, checkpoint, threshold and recomputed P/R PASS')
    primary=comparison if seeds==[42] else read('metrics/comparison_seed42.json')
    for row in metrics['rows']:
        real=primary['branches']['real_thermal'][row['metric']]
        synth=primary['branches']['synthetic_thermal'][row['metric']]
        expected=None if real==0 else 100*synth/real
        if abs(row['delta']-(synth-real))>1e-12 or abs(row['absolute_gap']-abs(synth-real))>1e-12:
            raise ValueError('Gap arithmetic mismatch')
        if expected!=row['retention_percent'] and (expected is None or abs(expected-row['retention_percent'])>1e-10):
            raise ValueError('Retention arithmetic mismatch')
    if not args.report_reviewed: raise ValueError('Final report/qualitative review not yet signed off')
    report=out.parent/'MOC_THUC_NGHIEM_PHASE_3_DOWNSTREAM_PERCEPTION.md'
    content=report.read_text(encoding='utf-8')
    if any(f'## {i}.' not in content for i in range(1,23)): raise ValueError('Missing required report section')
    required=['metrics/phase3_metrics.csv','per_class/phase3_per_class.csv','per_image/phase3_per_image.csv',
              'metrics/phase3_runtime.json','failure_cases/selection.json']
    for name in required:
        if not (out/name).is_file(): raise FileNotFoundError(name)
    roadmap=out.parents[1]/'LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_BASELINE_PHASE3.md'
    roadmap_text=roadmap.read_text(encoding='utf-8')
    if not args.check_only and ('Phase 3: COMPLETE' not in roadmap_text or 'PENDING PHASE 2A OWNER HUMAN CLOSURE' not in roadmap_text):
        raise ValueError('Roadmap closure status not updated correctly')
    checks+=['Frozen Stage-0 config/code/runtime/prepared data PASS','Actual generator checkpoint and all1013 PNG hashes PASS',
             'All retained native classes reported; exact paired populations PASS','Gap/retention arithmetic PASS',
             'Required22-section report and outputs PASS','Overall baseline remains pending Phase2A owner human closure']
    if args.check_only:
        write_json(out/'stage0/results_pre_handoff_verification.json',{
            'run_id':split['run_id'],'timestamp_utc':datetime.now(timezone.utc).isoformat(),
            'status':'PASS','phase3_status':'RESULTS_VERIFIED_HANDOFF_PENDING','checks':checks,'seeds':seeds,
            'code_sha256':sha256(__file__)})
        print('PASS: result verification before completion handoff',flush=True)
        return
    ledger={str(p.relative_to(out)):sha256(p) for p in sorted(out.rglob('*'))
            if p.is_file() and p.suffix in {'.json','.yaml','.csv','.pt','.png','.md','.txt'}
            and 'matplotlib_cache' not in p.parts and 'ultralytics_settings' not in p.parts}
    ledger['../MOC_THUC_NGHIEM_PHASE_3_DOWNSTREAM_PERCEPTION.md']=sha256(report)
    ledger['../../LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_BASELINE_PHASE3.md']=sha256(roadmap)
    for path in sorted((out.parent/'phase3').glob('*.py')):
        ledger['../phase3/'+path.name]=sha256(path)
    write_json(out/'manifests/final_artifact_hashes.json',ledger)
    write_json(out/'stage0/final_integrity_checklist.json',{'run_id':split['run_id'],'timestamp_utc':datetime.now(timezone.utc).isoformat(),
               'status':'PASS','phase3_status':'COMPLETE','overall_baseline_status':'PENDING_PHASE2A_OWNER_HUMAN_CLOSURE',
               'checks':checks,'seeds':seeds,'final_artifact_hashes_sha256':sha256(out/'manifests/final_artifact_hashes.json'),
               'code_sha256':sha256(__file__)})
    print('PASS: final Phase3 integrity checklist',flush=True)


if __name__=='__main__': main()
