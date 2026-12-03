"""Export predictions, freeze real-VAL macro-F1 threshold, compare identical branches."""
from __future__ import annotations
import argparse
from collections import Counter
import json
import os
from pathlib import Path
import shutil
import sys
import time
from datetime import datetime,timezone
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from phase3.audit_flir_phase3 import sha256,write_json
from phase3.protocol import require_stage0_pass
from phase3.integrity import verify_generation


def match_predictions(predictions, gt):
    predictions=np.asarray(predictions,dtype=float).reshape(-1,6)
    gt=np.asarray(gt,dtype=float).reshape(-1,5)
    used=set()
    matches=[None]*len(predictions)
    for pi in np.argsort(-predictions[:,4],kind='stable'):
        pred=predictions[pi]
        candidates=[]
        for gi,target in enumerate(gt):
            if gi in used or int(pred[5])!=int(target[4]): continue
            w=max(0,min(pred[2],target[2])-max(pred[0],target[0]))
            h=max(0,min(pred[3],target[3])-max(pred[1],target[1]))
            intersection=w*h
            union=(pred[2]-pred[0])*(pred[3]-pred[1])+(target[2]-target[0])*(target[3]-target[1])-intersection
            iou=intersection/union if union>0 else 0
            if iou>=.5: candidates.append((iou,gi))
        if candidates:
            iou,gi=max(candidates,key=lambda pair:(pair[0],-pair[1]))
            used.add(gi)
        else: gi,iou=-1,0.
        matches[pi]={'prediction_index':int(pi),'gt_index':int(gi),'iou':float(iou),
                     'confidence':float(pred[4]),'class_id':int(pred[5]),'tp':gi>=0}
    return matches


def select_threshold(rows,gt_counts):
    nc=len(gt_counts)
    tp=np.zeros(nc,dtype=int)
    fp=np.zeros(nc,dtype=int)
    grouped={}
    for row in rows: grouped.setdefault(row['confidence'],[]).append(row)
    best_threshold,best_score=1.,-1.
    for score in sorted(grouped,reverse=True):
        for row in grouped[score]:
            (tp if row['tp'] else fp)[row['class_id']]+=1
        denom=tp+fp+np.asarray(gt_counts)
        macro=float(np.divide(2*tp,denom,out=np.zeros(nc),where=denom>0).mean())
        if macro>best_score:
            best_score=macro
            best_threshold=float(score)
    return best_threshold,max(best_score,0.)


def retention(real,synthetic):
    return None if real==0 else synthetic/real*100


def ground_truth(rec,mapping):
    return np.array([[l['xyxy'][0]*.4,l['xyxy'][1]*.5,l['xyxy'][2]*.4,l['xyxy'][3]*.5,
                      mapping[l['class_name']]] for l in rec['labels'] if l['class_name'] in mapping],dtype=float).reshape(-1,5)


def predict_records(model,records,path_for,nc,mapping):
    results=[]
    for i,rec in enumerate(records):
        image_path=path_for(rec)
        pred=model.predict(source=str(image_path),imgsz=256,conf=.001,iou=.7,max_det=300,
                           agnostic_nms=False,augment=False,rect=False,device=0,half=False,verbose=False)[0]
        array=pred.boxes.data.detach().cpu().numpy().astype(float)
        gt=ground_truth(rec,mapping)
        results.append({'sample_id':rec['sample_id'],'predictions':array.tolist(),'gt':gt.tolist(),
                        'matches':match_predictions(array,gt),'image_path':str(image_path)})
        if i%100==0: print(f'predictions {i+1}/{len(records)}',flush=True)
    return results


def operating_metrics(raw,threshold,nc):
    tp=np.zeros(nc,dtype=int); fp=tp.copy(); gt_counts=tp.copy()
    per_image=[]
    for rec in raw:
        for target in rec['gt']: gt_counts[int(target[4])]+=1
        kept=[m for m in rec['matches'] if m['confidence']>=threshold]
        for m in kept: (tp if m['tp'] else fp)[m['class_id']]+=1
        correct=[m for m in kept if m['tp']]
        per_image.append({'sample_id':rec['sample_id'],'GT_object_count':len(rec['gt']),
                          'TP':len(correct),'FP':len(kept)-len(correct),'FN':len(rec['gt'])-len(correct),
                          'mean_matched_confidence':float(np.mean([m['confidence'] for m in correct])) if correct else None,
                          'mean_matched_IoU':float(np.mean([m['iou'] for m in correct])) if correct else None,
                          'matched_objects':correct})
    precision=np.divide(tp,tp+fp,out=np.zeros(nc),where=tp+fp>0)
    recall=np.divide(tp,gt_counts,out=np.zeros(nc),where=gt_counts>0)
    return {'Precision':float(precision.mean()),'Recall':float(recall.mean()),
            'per_class_precision':precision.tolist(),'per_class_recall':recall.tolist(),
            'TP':tp.tolist(),'FP':fp.tolist(),'FN':(gt_counts-tp).tolist(),
            'aggregation':'macro across all retained classes at the same real-VAL-selected threshold',
            'threshold':threshold},per_image


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output-root',type=Path,required=True)
    p.add_argument('--mode',choices=['pilot','threshold','test'],required=True)
    p.add_argument('--checkpoint',type=Path,required=True)
    p.add_argument('--seed',type=int,default=42)
    args=p.parse_args(); out=args.output_root.resolve()
    os.environ['YOLO_CONFIG_DIR']=str(out/'ultralytics_settings')
    os.environ['YOLO_AUTOINSTALL']='False'
    os.environ['MPLCONFIGDIR']=str(out/'matplotlib_cache')
    from ultralytics import YOLO
    import torch
    import yaml
    manifest=json.loads((out/'manifests/split_manifest.json').read_text(encoding='utf-8'))
    mapping=json.loads((out/'manifests/class_mapping.json').read_text(encoding='utf-8'))
    nc=len(mapping['names'])
    model=YOLO(str(args.checkpoint.resolve()))
    if list(model.names.values())!=mapping['names']: raise ValueError('Detector class mapping mismatch')
    checkpoint_hash=sha256(args.checkpoint)
    config_path=out/('configs/evaluation_config.json' if args.seed==42 else f'configs/evaluation_config_seed{args.seed}.json')
    meta={'run_id':manifest['run_id'],'seed':args.seed,'timestamp_utc':datetime.now(timezone.utc).isoformat(),
          'generator_checkpoint_sha256':json.loads((out/'configs/thermalgen_config.json').read_text())['checkpoint_sha256'],
          'thermalgen_config_sha256':sha256(out/'configs/thermalgen_config.json'),
          'detector_checkpoint_sha256':checkpoint_hash,
          'split_manifest_sha256':sha256(out/'manifests/split_manifest.json'),
          'class_mapping_sha256':sha256(out/'manifests/class_mapping.json'),'code_sha256':sha256(__file__)}
    if args.mode in {'threshold','pilot'}:
        val=[r for r in manifest['samples'] if r['split']=='val']
        raw=predict_records(model,val,lambda r:out/'yolo_real/images/val'/(r['sample_id']+'.png'),nc,mapping['class_to_id'])
        gt_counts=Counter(int(g[4]) for rec in raw for g in rec['gt'])
        threshold,f1=select_threshold([m for rec in raw for m in rec['matches']],[gt_counts[c] for c in range(nc)])
        config={**meta,'status':'FROZEN_REAL_VAL_ONLY','confidence_threshold':threshold,'val_macro_F1':f1,
                'confidence_selection':'maximum macro F1 across unique real-VAL prediction scores; highest threshold wins ties',
                'imgsz':256,'nms_iou':.7,'max_det':300,'agnostic_nms':False,'precision':'float32',
                'map_prediction_floor':.001,'map_implementation':'Ultralytics DetMetrics, standard IoU 0.50:0.95',
                'pr_implementation':'correct-class confidence-first greedy matching at IoU>=0.50; macro over retained classes',
                'map_vs_pr':'AP uses the full ranked score range above fixed 0.001 floor; P/R uses frozen t* for both branches'}
        write_json(out/('stage0/pilot_evaluation_config.json' if args.mode=='pilot' else config_path.relative_to(out)),config)
        write_json(out/('stage0/pilot_real_val_predictions.json' if args.mode=='pilot' else f'detector_predictions/real_val_seed{args.seed}.json'),{**meta,'records':raw})
        if args.mode=='threshold':
            print(json.dumps(config,indent=2)); return
    else:
        config=json.loads(config_path.read_text(encoding='utf-8'))
        if config['detector_checkpoint_sha256']!=checkpoint_hash or config['split_manifest_sha256']!=meta['split_manifest_sha256']:
            raise ValueError('Frozen checkpoint/split signature mismatch')
        threshold=config['confidence_threshold']
    if args.mode=='pilot':
        pilot=json.loads((out/'stage0/generator_pilot.json').read_text(encoding='utf-8'))
        ids={r['sample_id'] for r in pilot['records']}
        records=[r for r in manifest['samples'] if r['sample_id'] in ids]
        if any(r['split']!='val' for r in records): raise ValueError('Pilot must use VAL only')
        verify_generation(out,pilot,records,manifest['run_id'],
                          json.loads((out/'configs/thermalgen_config.json').read_text())['checkpoint_sha256'],mode='pilot')
    else:
        require_stage0_pass(out)
        generated=json.loads((out/'manifests/phase3_flir_manifest.json').read_text(encoding='utf-8'))
        records=[r for r in manifest['samples'] if r['split']=='test']
        verify_generation(out,generated,records,manifest['run_id'],
                          json.loads((out/'configs/thermalgen_config.json').read_text())['checkpoint_sha256'])
    comparisons={}
    for branch in ['real_thermal','synthetic_thermal']:
        started=time.perf_counter()
        torch.cuda.reset_peak_memory_stats()
        base=out/('stage0/end_to_end_pilot' if args.mode=='pilot' else f'evaluation_seed{args.seed}')/branch
        if base.exists(): raise FileExistsError(base)
        for rec in records:
            image=base/'images'/(rec['sample_id']+'.png')
            label=base/'labels'/(rec['sample_id']+'.txt')
            image.parent.mkdir(parents=True,exist_ok=True); label.parent.mkdir(parents=True,exist_ok=True)
            if branch=='real_thermal':
                src=out/'yolo_real/images'/rec['split']/(rec['sample_id']+'.png')
                shutil.copy2(src,image)
            else:
                from PIL import Image
                src=out/('stage0/generator_pilot' if args.mode=='pilot' else 'synthetic_thermal/test')/(rec['sample_id']+'.png')
                with Image.open(src) as im:
                    if im.mode!='L' or im.size!=(256,256): raise ValueError('Invalid frozen synthetic image')
                    im.convert('RGB').save(image)
            shutil.copy2(out/'yolo_real/labels'/rec['split']/(rec['sample_id']+'.txt'),label)
        data=base/'data.yaml'
        data.write_text(yaml.safe_dump({'path':str(base),'train':'images','val':'images','test':'images','names':mapping['names']}),encoding='utf-8')
        metrics=model.val(data=str(data),split='test',imgsz=256,batch=16,conf=.001,iou=.7,max_det=300,
                          agnostic_nms=False,augment=False,rect=False,device=0,half=False,
                          plots=True,project=str(base),name='ap_validation')
        raw=predict_records(model,records,lambda r:base/'images'/(r['sample_id']+'.png'),nc,mapping['class_to_id'])
        pr,per_image=operating_metrics(raw,threshold,nc)
        per_class={mapping['names'][int(c)]:{'AP50':float(metrics.box.all_ap[i,0]),
                  'AP50_95':float(metrics.box.all_ap[i].mean())} for i,c in enumerate(metrics.box.ap_class_index)}
        if set(per_class)!=set(mapping['names']): raise ValueError('Missing AP for retained class')
        if sha256(args.checkpoint)!=checkpoint_hash: raise ValueError('Detector checkpoint changed')
        payload={**meta,'branch':branch,'mAP50':float(metrics.box.map50),'mAP50-95':float(metrics.box.map),
                 **pr,'per_class':per_class,'seconds':time.perf_counter()-started,'sample_count':len(records),
                 'ap_speed_ms':metrics.speed,'per_image':per_image,
                 'peak_vram_bytes':torch.cuda.max_memory_allocated()}
        destination=out/('stage0' if args.mode=='pilot' else f'detector_predictions/{branch}')
        write_json(destination/(f'pilot_{branch}.json' if args.mode=='pilot' else f'seed{args.seed}_metrics.json'),payload)
        write_json(destination/(f'pilot_{branch}_predictions.json' if args.mode=='pilot' else f'seed{args.seed}_predictions.json'),{**meta,'records':raw})
        comparisons[branch]=payload
    write_json(out/('stage0/end_to_end_pilot.json' if args.mode=='pilot' else f'metrics/comparison_seed{args.seed}.json'),
               {**meta,'status':'PASS','mode':args.mode,'branches':comparisons})
    print(f'PASS: {args.mode} paired evaluation; threshold {threshold:.6f}',flush=True)


if __name__=='__main__': main()
