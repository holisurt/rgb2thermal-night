"""Render measured Phase-3 artifacts; leave human interpretation explicitly pending."""
import argparse
from datetime import datetime,timezone
import json
from pathlib import Path
import sys
import time
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from phase3.audit_flir_phase3 import sha256,write_json
from phase3.protocol import require_stage0_pass
from phase3.integrity import verify_generation


def table(rows,columns):
    def value(v):
        if v is None: return 'N/A (zero denominator or not measured)'
        if isinstance(v,float): return f'{v:.6f}'
        return str(v)
    return '| '+' | '.join(columns)+' |\n| '+' | '.join(['---']*len(columns))+' |\n'+'\n'.join(
        '| '+' | '.join(value(row[c]) for c in columns)+' |' for row in rows)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root',type=Path,required=True)
    args=parser.parse_args(); out=args.output_root.resolve(); started=time.perf_counter()
    read=lambda name:json.loads((out/name).read_text(encoding='utf-8'))
    gate=require_stage0_pass(out); split=read('manifests/split_manifest.json')
    test=[r for r in split['samples'] if r['split']=='test']
    generation=read('manifests/phase3_flir_manifest.json')
    verify_generation(out,generation,test,split['run_id'],gate['generator_checkpoint_sha256'])
    metrics=read('metrics/phase3_metrics.json'); comparison=read('metrics/comparison_seed42.json')
    real=comparison['branches']['real_thermal']; synth=comparison['branches']['synthetic_thermal']
    mapping=read('manifests/class_mapping.json'); genpilot=read('stage0/generator_pilot.json')
    detpilot=read('stage0/detector_pilot.json'); config=read('configs/evaluation_config.json')
    selection=read('failure_cases/selection.json')
    seeds=[42]+metrics['multi_seed']['additional_seeds']
    training=[read(f'detector_checkpoints/seed{s}_provenance.json') for s in seeds]
    for seed,provenance in zip(seeds,training):
        if provenance['best_sha256']!=sha256(out/f'detector_checkpoints/yolo11s_flir_seed{seed}.pt'):
            raise ValueError('Frozen detector changed')
    support=[{'class':name,**{s+'_boxes':mapping['support'][s]['boxes'].get(name,0) for s in ['train','val','test']}}
             for name in mapping['names']]
    runtime={'run_id':split['run_id'],'timestamp_utc':datetime.now(timezone.utc).isoformat(),
             'audit_seconds':read('manifests/source_audit.json').get('audit_seconds'),
             'generator_pilot_seconds':genpilot['seconds'],'detector_pilot_seconds':detpilot['seconds'],
             'pilot_runtime_caveat':'Verified pilots briefly overlapped on the GPU; not uncontended latency benchmarks',
             'full_training_seconds':{str(s):p['seconds'] for s,p in zip(seeds,training)},
             'full_generation_seconds':generation['seconds'],'full_generation_peak_vram_bytes':generation['peak_vram_bytes'],
             'evaluation_seconds':{str(s):{b:read(f'metrics/comparison_seed{s}.json')['branches'][b]['seconds'] for b in ['real_thermal','synthetic_thermal']} for s in seeds},
             'analysis_seconds':read('metrics/analysis_runtime.json')['seconds'],
             'detector_checkpoint_audit_seconds':None,'unmeasured_note':'Checkpoint search was time-boxed but wall time not instrumented',
             'generator_checkpoint_sha256':generation['checkpoint_sha256'],'split_sha256':sha256(out/'manifests/split_manifest.json'),
             'code_sha256':sha256(__file__)}
    sections=[]
    def add(title,body): sections.append('## '+title+'\n\n'+body+'\n')
    add('1. Executive Summary',f'Numeric execution passed on all {len(test)} frozen TEST pairs. Primary detector seed42; evaluated seeds {seeds}. Report interpretation and final integrity sign-off remain pending at initial rendering. This is a known-domain thermal substitution benchmark, not unseen-domain generalization.\n\n'+table(metrics['rows'],['metric','real','synthetic','delta','absolute_gap','retention_percent']))
    add('2. Research Question and Scope','How much detection performance survives replacing real FLIR thermal with corresponding ThermalGen output? Same weights, labels, preprocessing, class mapping, NMS and metric implementation. No fusion, RGB-only baseline, synthetic training, generator retuning or TEST threshold selection.')
    add('3. Frozen Protocol','See [Stage-0 freeze](results_phase3/stage0/PHASE3_STAGE0_FREEZE.md). Training selection is real VAL mAP50-95 alone. AP uses ranked predictions above shared fixed floor0.001, IoU0.50:0.95. Macro P/R uses one real-VAL-selected maximum-macro-F1 threshold per detector seed, shared by both TEST branches; confidence-first correct-class matching at IoU>=0.50. Evaluation FP32, NMS IoU0.7, max_det300, class-aware, no TTA.')
    add('4. FLIR Aligned Dataset Audit','Existing local Zhang et al. ICIP2020 aligned FLIR VOC variant:4,129 source training and1,013 source test pairs. All10,284 images decoded; RGB and 8-bit thermal640x512. No exact decoded-pixel duplicates or sample-ID leakage. Twenty predeclared paired overlays inspected; residual displacement and night RGB borders remain. Original source data preserved. One1-pixel x overflow clipped in derived labels only. Existing research use under original FLIR terms; no redistribution.')
    add('5. Split and Class Audit','TRAIN/VAL/TEST=3,716/413/1,013. Original source test unchanged; deterministic whole100-frame numeric-ID proxy groups, subset-sum seed42, split training only. True sequence metadata absent. All four native classes retained before training. Two duplicate TRAIN car boxes removed by Ultralytics: nominal18,282/effective18,280. Dog13 TEST positives is low-support.\n\n'+table(support,['class','train_boxes','val_boxes','test_boxes']))
    add('6. ThermalGen Configuration','L/2, CFG4, fixed Euler20, actual NFE20, FLIR style index21, FP32 batch1,256x256. Seed42+original TEST list index. Direct bilinear-antialiased tensor RGB resize, normalization(x-.5)/.5. Clamp((prediction+1)/2), round255, intensity PNG; replicate grayscale channels for detector. Generator revision a57367b490e6dd0eacbd415cd8594b601ca259fe; SHA256 `'+generation['checkpoint_sha256']+'`.')
    add('7. Detector Checkpoint / Training Protocol','No trustworthy thermal YOLO11s checkpoint with auditable provenance was found. Local real-thermal training from official COCO YOLO11s initializer; no synthetic images used for training. Ultralytics8.3.180, AdamW lr0.001, weight_decay0.0005, batch16,256 input, AMP, max100epochs, patience20, cosine schedule. Full exact augmentation/settings in configs/detector_config.yaml and checkpoint provenance. Seeds '+str(seeds)+'.\n\n'+table([{'seed':p['seed'],'epochs':p['epochs_completed'],'best_VAL_mAP95':p['best_val_mAP50_95'],'checkpoint_SHA256':p['best_sha256']} for p in training],['seed','epochs','best_VAL_mAP95','checkpoint_SHA256']))
    add('8. Stage-0 Pilot Results',f'Current wrappers:100 VAL generator images, exact NFE20, first3 tensor-identical reruns;10-epoch detector loss {detpilot["first_train_loss_sum"]:.6f} to {detpilot["final_train_loss_sum"]:.6f};100 paired VAL evaluation PASS. Earlier attempts archived. Verified pilot startup briefly overlapped GPU usage; runtimes not uncontended latency estimates. Windows Application Control blocked Polars; recovered using pandas-based Ultralytics without changing security policy. All65 repository tests passed before full execution.')
    add('9. Real Thermal Evaluation',f'All{real["sample_count"]} frozen TEST samples. t*={config["confidence_threshold"]:.9f}, selected exclusively on real VAL.\n\n'+table([real],['mAP50','mAP50-95','Precision','Recall']))
    add('10. Synthetic Thermal Evaluation',f'All{synth["sample_count"]} corresponding synthetic samples with file hashes validated before either branch. Same frozen checkpoint SHA256 `{synth["detector_checkpoint_sha256"]}`.\n\n'+table([synth],['mAP50','mAP50-95','Precision','Recall']))
    add('11. Core Metric Comparison',table(metrics['rows'],['metric','real','synthetic','delta','absolute_gap','retention_percent'])+'\n\nDelta=Synthetic−Real; absolute gap=|delta|. Retention=100×Synthetic/Real; N/A for zero real metric. Primary seed42 remains the registered headline. Figures: [metrics](results_phase3/figures/aggregate_metrics.png), [retention](results_phase3/figures/retention_percent.png).')
    add('12. Per-Class Analysis',table(metrics['per_class'],['class_name','GT_test_boxes','real_AP50','synthetic_AP50','real_AP50_95','synthetic_AP50_95','delta_AP50_95','retention_percent','low_support']))
    add('13. Conditional Multi-Seed Analysis',json.dumps(metrics['multi_seed'],indent=2)+'\n\n'+table(metrics['seed_summary'],['metric','seeds','real_mean','synthetic_mean','real_sample_std','synthetic_sample_std','paired_delta_mean','paired_delta_sample_std'])+'\n\nNo standard deviation is claimed for a single seed. Additional seeds reuse the exact frozen synthetic image set; only detector training seed changes.')
    add('14. Per-Image / Failure Analysis',f'All{len(test)} TEST images have paired CSV diagnostics. Confidence/IoU object deltas compare the same GT object matched in both branches; image-level mean differences can compare different matched subsets and must not be conflated. Deterministic failure-panel groups: '+str({k:len(v) for k,v in selection['groups'].items()})+'. Up to10 each, deduplicated across groups. Missing common matches produce N/A. Conditions unavailable rather than inferred. Panel review/qualitative annotation pending at initial rendering. See results_phase3/per_image/ and failure_cases/.')
    add('15. Relationship to Phase 2 Findings','Phase2A automated Wikimedia evaluation is frozen, but owner human visual verification and H1–H7 remain unresolved. Prior geometry-versus-thermal-semantics observations are provisional AI preassessment, not accepted human findings. Phase3 paired known-domain detection cannot validate Phase2 unseen-condition generalization or physical thermal correctness. Any linkage is qualitative; no formal cross-dataset correlation was conducted.')
    add('16. Research Questions RQ1-RQ6','RQ1: exact paired performance gaps are in Section11. RQ2: retention ratios are in Section11. RQ3: class-specific changes and support in Section12. RQ4: compare AP50/AP50:95 and common-GT IoU changes; these are evidence of sensitivity, not causal proof. RQ5: qualitative failure linkage requires panel review and cannot establish physical causes. RQ6: this benchmark supplies a measurable teacher/reference for future lightweight work; no Jetson Nano realtime/deployment claim.')
    add('17. Hypotheses Evaluation','No inferential hypothesis test was preregistered for this paired substitution run. Observed retention and localization changes are descriptive evidence only. Phase2 H1–H7 are not accepted/rejected here; owner ratings remain pending. Mechanistic claims require controlled ablations beyond this frozen scope.')
    add('18. Limitations','Known-domain/pretraining overlap; prior Phase1 subset of361 FLIR TEST images; sequence grouping proxies; residual registration displacement;8-bit intensity rather than calibrated temperature;256² small-object loss; dog low-support; one detector family and dataset/camera domain; correlated frames; AP confidence floor; macro P/R interpretation; conditional detector seeds do not constitute a large statistical sample. No perfect geometry, semantic, physical-temperature, generalization or realtime claim. Ultralytics code/models carry AGPL-3.0 by default; see [official license](https://www.ultralytics.com/license). This local run does not establish permission for proprietary/commercial deployment or redistribute weights. Future deployment/distribution requires separate license review; project licensing was not changed.')
    add('19. Reproducibility / Provenance','No Git metadata available. SHA256 identifies code, configs, source/split/prepared data, generator and detector weights, synthetic PNGs and results. Stage-0 gate enforces runtime versions and frozen artifacts. Actual generator weights are hashed before loading. Training resume requires identical mode/seed/config/split/class/weights/code/gate. Commands retained in logs. [Generation manifest](results_phase3/manifests/phase3_flir_manifest.json), [metrics](results_phase3/metrics/phase3_metrics.json), [freeze](results_phase3/stage0/PHASE3_STAGE0_FREEZE.md).')
    add('20. Runtime / VRAM',json.dumps(runtime,indent=2)+'\n\nRTX5060Ti8GB. Generator records distinguish model-only and end-to-end time. Evaluation records AP stage speed separately from complete validation/prediction export. Uninstrumented checkpoint-audit duration is explicitly unavailable.')
    add('21. Phase 3 Conclusion','Numeric execution passed. Final qualitative interpretation and integrity checklist must be completed before assigning Phase3 COMPLETE. No generator selection was reopened based on TEST.')
    add('22. Baseline Closure Status','Overall ThermalGen baseline: PENDING PHASE2A OWNER HUMAN CLOSURE. Phase2B remains optional/not activated. Phase3 status remains REPORT/FINAL VERIFICATION PENDING at initial rendering; do not treat numeric artifact existence alone as completion.')
    report=out.parent/'MOC_THUC_NGHIEM_PHASE_3_DOWNSTREAM_PERCEPTION.md'
    with report.open('x',encoding='utf-8') as stream:
        stream.write('# Phase 3 — Downstream Perception\n\nRun: '+split['run_id']+'\n\n'+'\n'.join(sections))
    runtime['report_render_seconds']=time.perf_counter()-started
    write_json(out/'metrics/phase3_runtime.json',runtime)
    print('Report rendered; final review and checklist pending',flush=True)


if __name__=='__main__': main()
