"""Run the frozen FLIR generator; pilot uses validation, full requires Stage-0 PASS."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import sys
import time

os.environ.setdefault('HF_HUB_OFFLINE','1')
os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG',':4096:8')
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from phase3.audit_flir_phase3 import sha256, write_json
from phase3.protocol import require_stage0_pass
from phase3.integrity import verify_checkpoint
from eval_phase2_generalization import run_single_sample, save_inference_artifacts


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output-root',type=Path,required=True)
    p.add_argument('--model-directory',type=Path,required=True)
    p.add_argument('--mode',choices=['pilot','full'],required=True)
    args=p.parse_args()
    out=args.output_root.resolve()
    manifest=json.loads((out/'manifests/split_manifest.json').read_text(encoding='utf-8'))
    config=json.loads((out/'configs/thermalgen_config.json').read_text(encoding='utf-8'))
    checkpoint=verify_checkpoint(args.model_directory,config['checkpoint_sha256'],
        json.loads((out/'stage0/generator_checkpoint.json').read_text(encoding='utf-8')))
    if args.mode=='full':
        require_stage0_pass(out)
    selected=[r for r in manifest['samples'] if r['split']==('val' if args.mode=='pilot' else 'test')]
    if args.mode=='pilot': selected=selected[:100]
    dest_dir=out/('stage0/generator_pilot' if args.mode=='pilot' else 'synthetic_thermal/test')
    dest_dir.mkdir(parents=True,exist_ok=True)
    report=out/('stage0/generator_pilot.json' if args.mode=='pilot' else 'manifests/phase3_flir_manifest.json')
    if report.exists(): raise FileExistsError('Completed generation already recorded')
    from PIL import Image
    import torch
    import torchvision.transforms.v2 as v2
    from thermalgen_demo import ThermalGenSIT
    transform=v2.Compose([v2.ToImage(),v2.Resize((256,256),interpolation=v2.InterpolationMode.BILINEAR,antialias=True),
                         v2.ToDtype(torch.float32,scale=True),v2.Normalize([.5,.5,.5],[.5,.5,.5])])
    model=ThermalGenSIT.from_pretrained(str(args.model_directory.resolve()),local_files_only=True).to('cuda').eval()
    if model.model_config['arch']!='L' or model.model_config['patch_size']!=2:
        raise ValueError('Wrong generator architecture')
    model.model_config['cfg_scale']=4.0
    model.use_cfg=True
    torch.backends.cudnn.benchmark=False
    torch.backends.cudnn.deterministic=True
    torch.cuda.reset_peak_memory_stats()
    started=time.perf_counter()
    records=[]
    for i,rec in enumerate(selected):
        output=dest_dir/(rec['sample_id']+'.png')
        sidecar=output.with_suffix('.json')
        expected={'sample_id':rec['sample_id'],'seed':42+i if args.mode=='pilot' else rec['generator_seed'],
                  'rgb_sha256':rec['rgb_sha256'],'generator_checkpoint_sha256':config['checkpoint_sha256'],
                  'thermalgen_config_sha256':sha256(out/'configs/thermalgen_config.json'),
                  'split_manifest_sha256':sha256(out/'manifests/split_manifest.json')}
        if output.exists():
            saved=json.loads(sidecar.read_text(encoding='utf-8'))
            if any(saved.get(k)!=v for k,v in expected.items()) or saved['prediction_file_sha256']!=sha256(output):
                raise ValueError('Invalid generation resume signature')
            records.append(saved)
            continue
        with Image.open(rec['rgb_path']) as im:
            if sha256(rec['rgb_path'])!=rec['rgb_sha256']: raise ValueError('Source RGB changed')
            rgb=transform(im.convert('RGB')).unsqueeze(0)
        sample={'sample_id':rec['sample_id'],'seed':expected['seed']}
        prediction,telemetry=run_single_sample(model,rgb,sample,21,'euler',20,'cuda')
        if not torch.isfinite(prediction).all() or prediction.shape!=(1,1,256,256):
            raise ValueError('Nonfinite or wrong-shape generator output')
        equality=None
        if args.mode=='pilot' and i<3:
            repeated,_=run_single_sample(model,rgb,sample,21,'euler',20,'cuda')
            equality=bool(torch.equal(prediction,repeated))
            if not equality: raise ValueError('Deterministic rerun failed exact tensor equality')
        saved=save_inference_artifacts(output,sidecar,prediction,{**expected,**telemetry,
              'rgb_path':rec['rgb_path'],'real_thermal_path':rec['real_thermal_path'],
              'annotation_path':rec['annotation_path'],'run_id':manifest['run_id'],
              'synthetic_output_path':str(output),'status':'PASS','deterministic_rerun_equal':equality,
              'intensity_min':float(prediction.min()),'intensity_max':float(prediction.max()),
              'model':'ThermalGen-L/2','cfg_scale':4.0,'resolution':[256,256],'code_sha256':sha256(__file__)})
        records.append(saved)
        if i%10==0: print(f'{args.mode} {i+1}/{len(selected)}; {telemetry["model_only_seconds"]:.3f}s; NFE20',flush=True)
    if len(list(dest_dir.glob('*.png')))!=len(selected): raise ValueError('Generated count mismatch')
    write_json(report,{'run_id':manifest['run_id'],'mode':args.mode,'status':'PASS','count':len(records),
                      'seconds':time.perf_counter()-started,'peak_vram_bytes':torch.cuda.max_memory_allocated(),
                      'records':records,'config_sha256':sha256(out/'configs/thermalgen_config.json'),
                      'checkpoint_sha256':checkpoint['sha256'],'loaded_checkpoint_path':checkpoint['path'],
                      'code_sha256':sha256(__file__)})
    print(f'PASS: {args.mode}, {len(records)} outputs',flush=True)


if __name__=='__main__': main()
