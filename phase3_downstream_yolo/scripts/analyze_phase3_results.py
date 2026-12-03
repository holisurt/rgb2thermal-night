"""Build registered retention tables, per-image diagnostics and deterministic figures."""
from __future__ import annotations
import argparse
import csv
import json
import os
from pathlib import Path
import random
import sys
import time
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from phase3.audit_flir_phase3 import sha256,write_json
from phase3.evaluate_phase3_detector import retention


def write_csv(path,rows):
    if not rows: raise ValueError('No rows to export')
    with Path(path).open('x',newline='',encoding='utf-8') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output-root',type=Path,required=True)
    p.add_argument('--mode',choices=['primary','final'],required=True)
    args=p.parse_args(); out=args.output_root.resolve(); started=time.perf_counter()
    read=lambda f:json.loads((out/f).read_text(encoding='utf-8'))
    registration=read('configs/analysis_registration.json')
    if registration['analysis_code_sha256']!=sha256(__file__):
        raise ValueError('Pre-TEST registered analysis code changed')
    comparison=read('metrics/comparison_seed42.json')
    real=comparison['branches']['real_thermal']; synth=comparison['branches']['synthetic_thermal']
    mapping=read('manifests/class_mapping.json')
    meta={k:comparison[k] for k in ['run_id','seed','detector_checkpoint_sha256','split_manifest_sha256','class_mapping_sha256']}
    meta['analysis_code_sha256']=sha256(__file__)
    meta['generator_checkpoint_sha256']=read('configs/thermalgen_config.json')['checkpoint_sha256']
    meta['thermalgen_config_sha256']=sha256(out/'configs/thermalgen_config.json')
    meta['timestamp_utc']=comparison['timestamp_utc']
    metric_names=['mAP50','mAP50-95','Precision','Recall']
    rows=[{'metric':m,'real':real[m],'synthetic':synth[m],'delta':synth[m]-real[m],
           'absolute_gap':abs(synth[m]-real[m]),'retention_percent':retention(real[m],synth[m]),**meta} for m in metric_names]
    classes=[]
    for name in mapping['names']:
        a,b=real['per_class'][name],synth['per_class'][name]
        classes.append({'class_name':name,'GT_test_boxes':mapping['support']['test']['boxes'].get(name,0),
                        'real_AP50':a['AP50'],'synthetic_AP50':b['AP50'],
                        'real_AP50_95':a['AP50_95'],'synthetic_AP50_95':b['AP50_95'],
                        'delta_AP50_95':b['AP50_95']-a['AP50_95'],
                        'retention_percent':retention(a['AP50_95'],b['AP50_95']),
                        'low_support':mapping['support']['test']['boxes'].get(name,0)<100,**meta})
    delta50=synth['mAP50']-real['mAP50']; delta95=synth['mAP50-95']-real['mAP50-95']
    reasons=[]
    if abs(delta95)<.02: reasons.append('abs(delta mAP50-95)<0.02')
    if delta50*delta95<0 and abs(delta50)>=.02 and abs(delta95)>=.02:
        reasons.append('mAP50 and mAP50-95 have opposite material directions')
    opposing=[c for c in classes if c['delta_AP50_95']*delta95<0 and abs(c['delta_AP50_95'])>=.05]
    if opposing and abs(delta95)>=.02:
        reasons.append('At least one retained class has AP50-95 change>=0.05 opposing aggregate direction; training-seed sensitivity plausible')
    qualitative_path=out/'metrics/qualitative_seed_trigger.json'
    if qualitative_path.exists():
        qualitative=read('metrics/qualitative_seed_trigger.json')
        if qualitative.get('triggered'):
            if not qualitative.get('evidence') or qualitative.get('run_id')!=meta['run_id']:
                raise ValueError('Qualitative seed trigger lacks run-bound evidence')
            reasons.append('Final qualitative review: '+qualitative['evidence'])
    trigger={'triggered':bool(reasons),'reasons':reasons,'additional_seeds':[123,456] if reasons else [],
             'rules':'Guide Sec24; qualitative materiality implemented as opposite >=.02 aggregate directions or opposing >=.05 per-class AP50:95',**meta}
    if args.mode=='primary':
        write_json(out/'metrics/multi_seed_decision.json',trigger)
        write_json(out/'metrics/phase3_primary_metrics.json',{'rows':rows,'per_class':classes,'multi_seed':trigger,**meta})
        print(json.dumps({'rows':rows,'multi_seed':trigger},indent=2)); return
    seeds=[42]+trigger['additional_seeds']
    all_runs=[read(f'metrics/comparison_seed{s}.json') for s in seeds]
    for run in all_runs:
        if run['status']!='PASS' or run['split_manifest_sha256']!=meta['split_manifest_sha256']:
            raise ValueError('Inconsistent multi-seed results')
        if run['branches']['real_thermal']['detector_checkpoint_sha256']!=run['branches']['synthetic_thermal']['detector_checkpoint_sha256']:
            raise ValueError('Branches use different checkpoints')
    variance=[]
    for m in metric_names:
        a=[run['branches']['real_thermal'][m] for run in all_runs]
        b=[run['branches']['synthetic_thermal'][m] for run in all_runs]
        variance.append({'metric':m,'seeds':seeds,'real_mean':float(np.mean(a)),'synthetic_mean':float(np.mean(b)),
                         'real_sample_std':float(np.std(a,ddof=1)) if len(a)>1 else None,
                         'synthetic_sample_std':float(np.std(b,ddof=1)) if len(b)>1 else None,
                         'paired_delta_mean':float(np.mean(np.array(b)-a)),
                         'paired_delta_sample_std':float(np.std(np.array(b)-a,ddof=1)) if len(a)>1 else None})
    write_json(out/'metrics/phase3_metrics.json',{'status':'RESULTS_COMPUTED_REPORT_PENDING','primary_seed':42,
               'rows':rows,'per_class':classes,'multi_seed':trigger,'seed_summary':variance,**meta})
    write_csv(out/'metrics/phase3_metrics.csv',rows)
    write_csv(out/'per_class/phase3_per_class.csv',classes)
    write_json(out/'per_class/phase3_per_class.json',{'rows':classes,**meta})
    a={r['sample_id']:r for r in real['per_image']}; b={r['sample_id']:r for r in synth['per_image']}
    manifest=read('manifests/split_manifest.json'); samples={r['sample_id']:r for r in manifest['samples'] if r['split']=='test'}
    if set(a)!=set(b) or set(a)!=set(samples): raise ValueError('Per-image population mismatch')
    image_rows=[]; object_rows=[]; rankings=[]
    for sid in samples:
        r,s=a[sid],b[sid]
        rm={m['gt_index']:m for m in r['matched_objects']}; sm={m['gt_index']:m for m in s['matched_objects']}
        common=set(rm)&set(sm); lost=set(rm)-set(sm); gained=set(sm)-set(rm)
        differences=[]; iou_differences=[]
        for gi in sorted(common):
            dc=sm[gi]['confidence']-rm[gi]['confidence']; di=sm[gi]['iou']-rm[gi]['iou']
            differences.append(dc); iou_differences.append(di)
            object_rows.append({'sample_id':sid,'GT_index':gi,'class_id':rm[gi]['class_id'],
                                'real_confidence':rm[gi]['confidence'],'synthetic_confidence':sm[gi]['confidence'],
                                'confidence_delta':dc,'real_IoU':rm[gi]['iou'],'synthetic_IoU':sm[gi]['iou'],
                                'IoU_delta':di,**meta})
        row={'sample_id':sid,'condition':'not_available','frame_group_proxy':samples[sid]['frame_group_proxy'],
             'GT_object_count':r['GT_object_count']}
        for branch,rec in [('Real',r),('Synthetic',s)]:
            for key in ['TP','FP','FN','mean_matched_confidence','mean_matched_IoU']: row[branch+'_'+key]=rec[key]
        row['confidence_delta']=s['mean_matched_confidence']-r['mean_matched_confidence'] if s['mean_matched_confidence'] is not None and r['mean_matched_confidence'] is not None else None
        row['IoU_delta']=s['mean_matched_IoU']-r['mean_matched_IoU'] if s['mean_matched_IoU'] is not None and r['mean_matched_IoU'] is not None else None
        row.update({'lost_GT_count':len(lost),'gained_GT_count':len(gained),**meta}); image_rows.append(row)
        rankings.append({'sample_id':sid,'lost':len(lost),'gained':len(gained),
                         'confidence_delta':min(differences) if differences else None,
                         'IoU_delta':min(iou_differences) if iou_differences else None,
                         'lost_confidence_sum':sum(rm[gi]['confidence'] for gi in lost),
                         'stable':bool(common) and not lost and not gained and all(abs(d)<.05 for d in differences) and all(abs(d)<.05 for d in iou_differences)})
    write_csv(out/'per_image/phase3_per_image.csv',image_rows)
    if object_rows: write_csv(out/'per_image/phase3_matched_objects.csv',object_rows)
    group_candidates={
        'real_correct_synthetic_missed':sorted([r for r in rankings if r['lost']],key=lambda r:(-r['lost'],-r['lost_confidence_sum'],r['sample_id'])),
        'confidence_degradation':sorted([r for r in rankings if r['confidence_delta'] is not None and r['confidence_delta']<0],key=lambda r:(r['confidence_delta'],r['sample_id'])),
        'localization_degradation':sorted([r for r in rankings if r['IoU_delta'] is not None and r['IoU_delta']<0],key=lambda r:(r['IoU_delta'],r['sample_id'])),
        'synthetic_correct_real_missed':sorted([r for r in rankings if r['gained']],key=lambda r:(-r['gained'],r['sample_id'])),
        'both_correct_stable':sorted([r for r in rankings if r['stable']],key=lambda r:r['sample_id'])}
    random.Random(42).shuffle(group_candidates['both_correct_stable'])
    selected={}; used=set()
    for group,candidates in group_candidates.items():
        selected[group]=[]
        for candidate in candidates:
            if candidate['sample_id'] not in used:
                selected[group].append(candidate); used.add(candidate['sample_id'])
                if len(selected[group])==10: break
    write_json(out/'failure_cases/selection.json',{'groups':selected,'selection_seed':42,**meta})
    os.environ['MPLCONFIGDIR']=str(out/'matplotlib_cache')
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    def bars(filename,labels,values_a,values_b=None,percent=False):
        fig,ax=plt.subplots(figsize=(8,4)); x=np.arange(len(labels))
        if values_b is None: ax.bar(x,values_a,color='steelblue')
        else:
            ax.bar(x-.18,values_a,.36,label='Real'); ax.bar(x+.18,values_b,.36,label='Synthetic'); ax.legend()
        ax.set_xticks(x,labels); ax.set_ylabel('Percent' if percent else 'Metric (0–1)')
        if values_b is not None: ax.set_ylim(0,1)
        elif min(values_a,default=0)>=0: ax.set_ylim(0,max(100 if percent else 1,max(values_a,default=0)*1.1))
        else: ax.axhline(0,color='black',linewidth=.7)
        fig.tight_layout(); fig.savefig(out/'figures'/filename,dpi=180); plt.close(fig)
    bars('aggregate_metrics.png',metric_names,[real[m] for m in metric_names],[synth[m] for m in metric_names])
    bars('retention_percent.png',metric_names,[r['retention_percent'] if r['retention_percent'] is not None else np.nan for r in rows],percent=True)
    bars('per_class_AP50_95.png',mapping['names'],[c['real_AP50_95'] for c in classes],[c['synthetic_AP50_95'] for c in classes])
    bars('per_class_AP_delta.png',mapping['names'],[c['delta_AP50_95'] for c in classes])
    for key,filename in [('confidence_delta','matched_confidence_drop.png'),('IoU_delta','matched_localization_drop.png')]:
        if object_rows:
            fig,ax=plt.subplots(figsize=(7,4)); ax.hist([r[key] for r in object_rows],bins=30); ax.axvline(0,color='black')
            ax.set_xlabel('Synthetic − Real '+key); ax.set_ylabel('Same GT objects matched in both'); fig.tight_layout()
            fig.savefig(out/'figures'/filename,dpi=180); plt.close(fig)
    from PIL import Image,ImageDraw
    predictions={branch:{r['sample_id']:r for r in read(f'detector_predictions/{branch}/seed42_predictions.json')['records']}
                 for branch in ['real_thermal','synthetic_thermal']}
    threshold=read('configs/evaluation_config.json')['confidence_threshold']
    for group,candidates in selected.items():
        folder=out/'failure_cases'/group; folder.mkdir()
        for index,rank in enumerate(candidates):
            sid=rank['sample_id']; rec=samples[sid]
            panel=Image.new('RGB',(768,572),'black'); draw=ImageDraw.Draw(panel)
            draw.text((8,8),f'{group}: {sid} | lost{rank["lost"]} gained{rank["gained"]}',fill='white')
            draw.text((8,20),f'Worst common-GT deltas: confidence={rank["confidence_delta"]}, IoU={rank["IoU_delta"]}',fill='white')
            images=[]
            for role,path in [('RGB',rec['rgb_path']),('Real',out/'yolo_real/images/test'/(sid+'.png')),('Synthetic',out/'synthetic_thermal/test'/(sid+'.png'))]:
                with Image.open(path) as im: images.append(im.convert('RGB').resize((256,256)))
            for col,im in enumerate(images):
                gt_im=im.copy(); gt_draw=ImageDraw.Draw(gt_im)
                for label in rec['labels']:
                    x1,y1,x2,y2=label['xyxy']; gt_draw.rectangle([x1*.4,y1*.5,x2*.4,y2*.5],outline='lime',width=1)
                panel.paste(gt_im,(col*256,32))
                pred_im=im.copy(); pd=ImageDraw.Draw(pred_im)
                if col:
                    branch='real_thermal' if col==1 else 'synthetic_thermal'
                    for pred in predictions[branch][sid]['predictions']:
                        if pred[4]>=threshold:
                            pd.rectangle(pred[:4],outline='red',width=1)
                            pd.text((pred[0],pred[1]),f'{mapping["names"][int(pred[5])]} {pred[4]:.2f}',fill='yellow')
                panel.paste(pred_im,(col*256,312))
            draw.text((8,292),'RGB / REAL / SYNTHETIC | top: GT (green); bottom: predictions (red), frozen threshold',fill='white')
            panel.save(folder/f'{index:02d}_{sid}.png')
    write_json(out/'metrics/analysis_runtime.json',{'seconds':time.perf_counter()-started,**meta})
    print(json.dumps({'seed_summary':variance,'multi_seed':trigger,'test_samples':len(image_rows),'failure_panels':len(used)},indent=2))


if __name__=='__main__': main()
