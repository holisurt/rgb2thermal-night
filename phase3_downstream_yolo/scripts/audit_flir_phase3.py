"""Audit the existing aligned FLIR population without modifying source data."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import random
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def write_json(path, data):
    with Path(path).open('x', encoding='utf-8') as stream:
        json.dump(data, stream, indent=2, ensure_ascii=False)
        stream.write('\n')


def validate_splits(train, test):
    if not train or not test:
        raise ValueError('Empty source split')
    if len(set(train)) != len(train) or len(set(test)) != len(test):
        raise ValueError('Duplicate sample ID')
    if set(train) & set(test):
        raise ValueError('Source train/test overlap')


def parse_annotation(root, sample_id):
    width, height = float(root.findtext('size/width')), float(root.findtext('size/height'))
    if (width, height) != (640, 512):
        raise ValueError(f'{sample_id}: unexpected source annotation geometry')
    labels, repairs = [], []
    for obj in root.findall('object'):
        name = obj.findtext('name')
        if name not in {'bicycle', 'car', 'dog', 'person'}:
            raise ValueError(f'{sample_id}: unknown class {name}')
        raw = [float(obj.findtext('bndbox/' + k)) for k in ('xmin','ymin','xmax','ymax')]
        x1, y1, x2, y2 = raw
        if not (0 <= x1 < x2 <= width + 1 and 0 <= y1 < y2 <= height + 1):
            raise ValueError(f'{sample_id}: invalid box {raw}')
        clipped = [x1, y1, min(x2, width), min(y2, height)]
        if clipped[0] >= clipped[2] or clipped[1] >= clipped[3]:
            raise ValueError(f'{sample_id}: empty clipped box')
        if clipped != raw:
            repairs.append({'sample_id': sample_id, 'class_name': name,
                            'original_xyxy': raw, 'repaired_xyxy': clipped,
                            'reason': 'one-pixel source overflow; clip derived box to image bounds'})
        labels.append({'class_name': name, 'xyxy': clipped})
    return labels, repairs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-root', type=Path, required=True)
    parser.add_argument('--output-root', type=Path, required=True)
    parser.add_argument('--checkpoint', type=Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()
    data, out = args.data_root.resolve(), args.output_root.resolve()
    run_id = 'phase3_' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    if (out / 'manifests/source_audit.json').exists():
        raise FileExistsError('Audit already exists; use a separate output root for a new run')
    meta = {'run_id': run_id, 'timestamp_utc': datetime.now(timezone.utc).isoformat(),
            'code_sha256': sha256(__file__), 'seed': 42}
    train = (data / 'align_train.txt').read_text().split()
    test = (data / 'align_validation.txt').read_text().split()
    validate_splits(train, test)
    records, repairs, sizes, modes = [], [], Counter(), Counter()
    pixel_hashes = defaultdict(list)
    for split, keys in [('source_train', train), ('test', test)]:
        for index, key in enumerate(keys):
            rgb = data / 'JPEGImages' / ('_'.join(key.split('_')[:2]) + '_RGB.jpg')
            thermal = data / 'JPEGImages' / (key + '.jpeg')
            annotation = data / 'Annotations' / (key + '.xml')
            labels, fixes = parse_annotation(ET.parse(annotation).getroot(), key)
            repairs.extend(fixes)
            hashes = {}
            for role, path in [('rgb', rgb), ('thermal', thermal)]:
                with Image.open(path) as im:
                    im.load()
                    if im.size != (640,512) or im.mode != ('RGB' if role == 'rgb' else 'L'):
                        raise ValueError(f'{key}: incompatible {role} geometry/mode')
                    sizes[str(im.size)] += 1
                    modes[role + ':' + im.mode] += 1
                    decoded_hash = hashlib.sha256(im.tobytes()).hexdigest()
                    pixel_hashes[(role,decoded_hash)].append((split,key))
                    hashes[role + '_sha256'] = sha256(path)
            records.append({'sample_id': key, 'source_split': split, 'source_index': index,
                            'rgb_path': str(rgb), 'real_thermal_path': str(thermal),
                            'annotation_path': str(annotation), 'annotation_sha256': sha256(annotation),
                            'labels': labels, **hashes})
        print(f'Audited {split}: {len(keys)} pairs', flush=True)
    duplicates = [v for v in pixel_hashes.values() if len(v) > 1]
    if duplicates:
        write_json(out / 'stage0/duplicate_pixels.json', duplicates)
        raise ValueError('Duplicate decoded image content; investigate before freezing splits')
    # Original paper documents 4129 train / 1013 test; local test list is named validation.
    # True capture sequence identifiers are unavailable: conservatively group consecutive IDs.
    groups = defaultdict(list)
    for rec in records:
        if rec['source_split'] == 'source_train':
            groups[int(rec['sample_id'].split('_')[1]) // 100].append(rec['sample_id'])
    ordered_groups = sorted(groups)
    random.Random(42).shuffle(ordered_groups)
    val_ids = set()
    target = round(len(train) * .1)
    for group in ordered_groups:
        candidate = val_ids | set(groups[group])
        if not val_ids or abs(len(candidate)-target) < abs(len(val_ids)-target):
            val_ids = candidate
    counts = Counter()
    support = {split: {'boxes':Counter(), 'images':Counter()} for split in ['train','val','test']}
    for rec in records:
        rec['split'] = 'test' if rec['source_split'] == 'test' else ('val' if rec['sample_id'] in val_ids else 'train')
        counts[rec['split']] += 1
        rec['frame_group_proxy'] = int(rec['sample_id'].split('_')[1]) // 100
        if rec['split'] == 'test':
            rec['generator_seed'] = 42 + rec['source_index']
        names = [label['class_name'] for label in rec['labels']]
        support[rec['split']]['boxes'].update(names)
        support[rec['split']]['images'].update(set(names))
    class_names = sorted(name for name in support['test']['boxes'] if support['test']['boxes'][name] > 0)
    mapping = {'names': class_names, 'class_to_id': {c:i for i,c in enumerate(class_names)},
               'support': support, 'excluded_classes': [c for c in ['bicycle','car','dog','person'] if c not in class_names],
               'exclusion_rule': 'No test positives: AP undefined; decided before training', **meta}
    audit = {**meta, 'dataset_name': 'FLIR aligned', 'local_root': str(data),
             'variant_description': 'Zhang et al. ICIP2020 aligned FLIR; local VOC XML variant, 4129/1013 source split',
             'source': 'https://arxiv.org/html/2009.12664v1',
             'license_notes': 'Existing project-local data reused for research; FLIR original terms apply; no redistribution.',
             'rgb_count':len(records), 'thermal_count':len(records), 'paired_count':len(records),
             'annotation_count':len(records), 'image_sizes':dict(sizes), 'thermal_bit_depths':{'8':len(records)},
             'image_modes':dict(modes), 'annotation_format':'VOC XML; zero-based continuous xyxy bounds',
             'pairing_rule':'sample_ID.jpeg ↔ FLIR_frameID_RGB.jpg ↔ sample_ID.xml',
             'documented_split':'4129 train / 1013 test (local test filename align_validation.txt)',
             'split_counts':dict(counts), 'duplicate_pixel_groups':0, 'annotation_repairs':repairs,
             'source_list_hashes':{p.name:sha256(p) for p in [data/'align_train.txt',data/'align_validation.txt']},
             'integrity_status':'NUMERIC_CHECKS_PASS_VISUAL_ALIGNMENT_PENDING',
             'near_duplicate_limitation':'Capture sequence metadata absent. Numeric 100-frame blocks are grouping proxies, not verified sequences.',
             'thermalgen_prior_overlap':'Entire source test population was previously available for generator evaluation; 361 subset used in Phase 1. No unseen-domain claim.'}
    write_json(out/'manifests/source_audit.json',audit)
    write_json(out/'manifests/split_manifest.json',{'status':'PROVISIONAL_UNTIL_VISUAL_GATE', 'policy':'Case B; documented test unchanged; closest to 10% train-only grouped validation, seed42; 100-frame ID proxies', 'split_counts':dict(counts),'samples':records,**meta})
    write_json(out/'manifests/class_mapping.json',mapping)
    ckpt = args.checkpoint.resolve()
    checkpoint_info = {'path':str(ckpt),'sha256':sha256(ckpt),'bytes':ckpt.stat().st_size,'load_status':'NOT_YET_CHECKED',**meta}
    write_json(out/'stage0/generator_checkpoint.json',checkpoint_info)
    import torch
    packages = {}
    for name in ['torch','torchvision','numpy','opencv-python','pillow','ultralytics','pycocotools','matplotlib','huggingface_hub']:
        try: packages[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError: packages[name] = None
    env = {**meta,'os':platform.platform(),'python':sys.version,'python_executable':sys.executable,
           'packages':packages,'cuda_runtime':torch.version.cuda,'cuda_available':torch.cuda.is_available(),
           'gpu':subprocess.check_output(['nvidia-smi','--query-gpu=name,memory.total,driver_version','--format=csv,noheader'],text=True).strip(),
           'repository_state':'No Git metadata; file hashes used','project_root':str(Path(__file__).resolve().parents[2]),
           'implementation_root':str(Path(__file__).resolve().parents[1])}
    write_json(out/'configs/environment.json',env)
    (out/'logs/pip_freeze_stage0.txt').write_text(subprocess.check_output([sys.executable,'-m','pip','freeze'],text=True),encoding='utf-8')
    # Deterministic stratified sample: 7 train, 6 val, 7 test panels.
    selected = []
    rng = random.Random(42)
    for split,n in [('train',7),('val',6),('test',7)]:
        selected += rng.sample([r for r in records if r['split']==split],n)
    colors = {'car':'lime','person':'red','bicycle':'cyan','dog':'yellow'}
    for rec in selected:
        panel = Image.new('RGB',(1280,552),'black')
        for x,role in [(0,'rgb_path'),(640,'real_thermal_path')]:
            with Image.open(rec[role]) as im:
                im = im.convert('RGB')
                draw = ImageDraw.Draw(im)
                for label in rec['labels']:
                    draw.rectangle(label['xyxy'],outline=colors[label['class_name']],width=2)
                panel.paste(im,(x,40))
        ImageDraw.Draw(panel).text((10,10),f"{rec['split']} | {rec['sample_id']} | RGB / thermal with identical GT",fill='white')
        panel.save(out/'stage0'/f"pair_{rec['split']}_{rec['sample_id']}.png")
    write_json(out/'stage0/visual_audit_samples.json',{'sample_ids':[r['sample_id'] for r in selected],**meta})
    write_json(out/'metrics/stage0_audit_runtime.json',{'seconds':time.perf_counter()-started,**meta})
    with (out/'manifests/SHA256SUMS').open('x',encoding='utf-8') as stream:
        for path in sorted(out.rglob('*')):
            if path.is_file() and path.name != 'SHA256SUMS':
                stream.write(f'{sha256(path)}  {path.relative_to(out).as_posix()}\n')
    print(json.dumps({'run_id':run_id,'split_counts':dict(counts),'class_names':class_names,'support':support,'checkpoint':checkpoint_info,'repairs':repairs},indent=2))


if __name__ == '__main__':
    main()
