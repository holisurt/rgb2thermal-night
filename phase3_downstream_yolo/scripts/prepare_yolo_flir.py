"""Create canonical thermal YOLO inputs and freeze a train-only validation split."""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from phase3.audit_flir_phase3 import sha256, write_json


def grouped_validation(groups, target, seed):
    keys = sorted(groups)
    random.Random(seed).shuffle(keys)
    # Subset sum: reach the exact rounded target when whole groups permit it.
    attainable = {0: ()}
    for key in keys:
        for count, chosen in list(attainable.items()):
            new = count + len(groups[key])
            if new not in attainable:
                attainable[new] = chosen + (key,)
        if target in attainable:
            break
    best = min(attainable, key=lambda n: (abs(n-target), n))
    return {sample for key in attainable[best] for sample in groups[key]}


def yolo_labels(labels, mapping):
    lines = []
    for label in labels:
        x1,y1,x2,y2 = label['xyxy']
        if label['class_name'] in mapping:
            values = [(x1+x2)/1280, (y1+y2)/1024, (x2-x1)/640, (y2-y1)/512]
            lines.append(str(mapping[label['class_name']]) + ' ' + ' '.join(f'{v:.8f}' for v in values))
    return '\n'.join(lines) + ('\n' if lines else '')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output-root', type=Path, required=True)
    args = p.parse_args()
    out = args.output_root.resolve()
    manifest_path = out/'manifests/split_manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    if manifest['status'] != 'PROVISIONAL_UNTIL_VISUAL_GATE':
        raise ValueError('Split already frozen; do not regenerate')
    samples = manifest['samples']
    groups = defaultdict(list)
    for rec in samples:
        if rec['source_split']=='source_train':
            groups[rec['frame_group_proxy']].append(rec['sample_id'])
    val_ids = grouped_validation(groups, round(sum(len(v) for v in groups.values())*.1), 42)
    support = {s:{'boxes':Counter(),'images':Counter()} for s in ['train','val','test']}
    for rec in samples:
        rec['split']='test' if rec['source_split']=='test' else ('val' if rec['sample_id'] in val_ids else 'train')
        names = [l['class_name'] for l in rec['labels']]
        support[rec['split']]['boxes'].update(names)
        support[rec['split']]['images'].update(set(names))
    manifest['status']='SPLIT_FROZEN_STAGE0_PILOT_PENDING'
    manifest['policy']='Case B: original test unchanged; exact rounded 10% train-only validation by whole 100-frame ID proxy groups; subset-sum seed42'
    manifest['split_counts']=dict(Counter(r['split'] for r in samples))
    manifest['visual_review']='20 deterministic original GT overlays inspected; corresponding object locations; residual displacement and RGB borders are limitations'
    manifest['preparation_code_sha256']=sha256(__file__)
    # Preserve preliminary audit artifacts before replacing them with the frozen split.
    manifest_path.rename(out/'manifests/split_manifest.provisional.json')
    write_json(manifest_path, manifest)
    mapping_path = out/'manifests/class_mapping.json'
    mapping = json.loads(mapping_path.read_text(encoding='utf-8'))
    mapping['support']=support
    mapping['split_manifest_sha256']=sha256(manifest_path)
    mapping_path.rename(out/'manifests/class_mapping.provisional.json')
    write_json(mapping_path,mapping)
    from PIL import Image
    import torchvision.transforms.v2 as v2
    from torchvision.transforms.functional import to_pil_image
    transform=v2.Compose([v2.ToImage(),v2.Resize((256,256),interpolation=v2.InterpolationMode.BILINEAR,antialias=True)])
    dataset=out/'yolo_real'
    for rec in samples:
        split=rec['split']
        image_dir=dataset/'images'/split
        label_dir=dataset/'labels'/split
        image_dir.mkdir(parents=True,exist_ok=True)
        label_dir.mkdir(parents=True,exist_ok=True)
        dest=image_dir/(rec['sample_id']+'.png')
        if dest.exists():
            raise FileExistsError(dest)
        with Image.open(rec['real_thermal_path']) as im:
            to_pil_image(transform(im.convert('RGB'))).save(dest)
        (label_dir/(rec['sample_id']+'.txt')).write_text(yolo_labels(rec['labels'],mapping['class_to_id']),encoding='utf-8')
    import yaml
    cfg={'path':str(dataset),'train':'images/train','val':'images/val','test':'images/test','names':mapping['names']}
    with (out/'configs/flir_real.yaml').open('x',encoding='utf-8') as stream:
        yaml.safe_dump(cfg,stream,sort_keys=False)
    write_json(out/'stage0/preparation.json',{'split_counts':manifest['split_counts'],'support':support,
               'split_manifest_sha256':sha256(manifest_path),'class_mapping_sha256':sha256(mapping_path),
               'code_sha256':sha256(__file__),'run_id':manifest['run_id'],
               'detector_representation':'256x256 RGB with 3 identical intensity channels; tensor bilinear antialiased direct resize',
               'annotation_geometry':'zero-based continuous xyxy scaled x=256/640, y=256/512; normalized YOLO xywh'})
    print(json.dumps({'split_counts':manifest['split_counts'],'support':support},indent=2))


if __name__=='__main__':
    main()
