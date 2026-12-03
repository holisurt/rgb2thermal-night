"""Train only real thermal; test is never passed to the trainer as validation."""
from __future__ import annotations
import argparse
import csv
import json
import os
from pathlib import Path
import shutil
import sys
import time

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from phase3.audit_flir_phase3 import sha256,write_json
from phase3.protocol import require_stage0_pass
from phase3.integrity import validate_run_signature


def configure_map_only_fitness():
    from ultralytics.utils.metrics import Metric
    # v8.3 mixes AP50 and AP50:95 by default; the registered rule selects AP50:95 alone.
    Metric.fitness=lambda self: float(self.map)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output-root',type=Path,required=True)
    p.add_argument('--mode',choices=['pilot','full'],required=True)
    p.add_argument('--seed',type=int,default=42,choices=[42,123,456])
    p.add_argument('--resume',action='store_true')
    p.add_argument('--run-name',help='Explicit new run name for a recorded recovery attempt')
    args=p.parse_args()
    out=args.output_root.resolve()
    os.environ['YOLO_CONFIG_DIR']=str(out/'ultralytics_settings')
    os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
    os.environ['YOLO_AUTOINSTALL']='False'
    os.environ['MPLCONFIGDIR']=str(out/'matplotlib_cache')
    import torch
    import yaml
    from ultralytics import YOLO,settings
    configure_map_only_fitness()
    settings.update({'sync':False,'weights_dir':str(out/'detector_checkpoints')})
    cfg=yaml.safe_load((out/'configs/detector_config.yaml').read_text(encoding='utf-8'))
    if args.mode=='full':
        require_stage0_pass(out)
    name=args.run_name or f'{args.mode}_seed{args.seed}'
    run=out/'detector_training'/name
    initializer=out/'detector_checkpoints/yolo11s_coco.pt'
    if not initializer.is_file(): raise FileNotFoundError(initializer)
    if sha256(initializer)!='85a76fe86dd8afe384648546b56a7a78580c7cb7b404fc595f97969322d502d5':
        raise ValueError('Official registered COCO initializer changed')
    if run.exists() and not args.resume: raise FileExistsError('Training run exists; --resume or use new output root')
    cfg.update({'model':str(initializer),'data':str(out/'configs/flir_real.yaml'),
                'project':str(out/'detector_training'),'name':name,'exist_ok':False,'seed':args.seed})
    if args.mode=='pilot': cfg.update({'epochs':10,'patience':20,'close_mosaic':0})
    signature={'mode':args.mode,'seed':args.seed,'training_config':cfg,
               'initializer_sha256':sha256(initializer),'code_sha256':sha256(__file__),
               'split_sha256':sha256(out/'manifests/split_manifest.json'),
               'class_sha256':sha256(out/'manifests/class_mapping.json'),
               'gate_sha256':sha256(out/'stage0/gates.json') if args.mode=='full' else None}
    signature_path=out/'detector_training'/(name+'.signature.json')
    if args.resume:
        validate_run_signature(json.loads(signature_path.read_text(encoding='utf-8')),signature)
    else:
        write_json(signature_path,signature)
    record_path=out/('stage0/detector_pilot.json' if args.mode=='pilot' else f'detector_checkpoints/seed{args.seed}_provenance.json')
    if record_path.exists(): raise FileExistsError(record_path)
    started=time.perf_counter()
    torch.cuda.reset_peak_memory_stats()
    model=YOLO(str(run/'weights/last.pt') if args.resume else str(initializer))
    if args.resume:
        model.train(resume=True)
    else:
        model.train(**cfg)
    best,last=run/'weights/best.pt',run/'weights/last.pt'
    if not best.is_file() or not last.is_file(): raise RuntimeError('Expected checkpoints missing')
    with (run/'results.csv').open(encoding='utf-8') as stream:
        rows=[{k.strip():float(v) for k,v in row.items()} for row in csv.DictReader(stream)]
    import math
    if not rows or any(not math.isfinite(v) for row in rows for v in row.values()):
        raise ValueError('Missing or nonfinite training results')
    loss_keys=['train/box_loss','train/cls_loss','train/dfl_loss']
    first_loss=sum(rows[0][k] for k in loss_keys)
    final_loss=sum(rows[-1][k] for k in loss_keys)
    if args.mode=='pilot' and final_loss >= first_loss:
        raise ValueError('Pilot aggregate training loss did not decrease')
    loaded=YOLO(str(best))
    expected=json.loads((out/'manifests/class_mapping.json').read_text(encoding='utf-8'))['names']
    if list(loaded.names.values())!=expected: raise ValueError('Checkpoint class mismatch')
    provenance={'run_id':json.loads((out/'manifests/split_manifest.json').read_text(encoding='utf-8'))['run_id'],
                'status':'PASS','seed':args.seed,'mode':args.mode,'epochs_completed':len(rows),
                'best_path':str(best),'best_sha256':sha256(best),'last_path':str(last),'last_sha256':sha256(last),
                'initializer_sha256':sha256(initializer),'training_config':cfg,
                'selection_metric':'real thermal VAL mAP50-95 only; Ultralytics fitness weights [0,0,0,1]',
                'best_val_mAP50_95':max(row['metrics/mAP50-95(B)'] for row in rows),
                'first_train_loss_sum':first_loss,'final_train_loss_sum':final_loss,
                'seconds':time.perf_counter()-started,'peak_vram_bytes':torch.cuda.max_memory_allocated(),
                'split_sha256':signature['split_sha256'],'code_sha256':signature['code_sha256'],
                'run_signature':signature}
    if args.mode=='full':
        frozen=out/f'detector_checkpoints/yolo11s_flir_seed{args.seed}.pt'
        if frozen.exists(): raise FileExistsError(frozen)
        shutil.copy2(best,frozen)
        if sha256(frozen)!=provenance['best_sha256']: raise ValueError('Checkpoint copy hash mismatch')
        provenance['frozen_path']=str(frozen)
    write_json(record_path,provenance)
    print(json.dumps(provenance,indent=2),flush=True)


if __name__=='__main__': main()
