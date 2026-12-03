"""Bind execution to the registered artifacts, not merely matching architectures."""
import json
from importlib.metadata import version
from pathlib import Path
from phase3.audit_flir_phase3 import sha256


def verify_checkpoint(directory, expected, audit):
    path=Path(directory).resolve()/'model.safetensors'
    actual=sha256(path)
    if actual!=expected or audit['sha256']!=expected:
        raise ValueError('Actual generator checkpoint differs from registered weights')
    return {'path':str(path),'sha256':actual}


def validate_run_signature(saved, expected):
    if saved!=expected:
        raise ValueError('Training resume signature differs from registered run')


def verify_environment(expected, actual=None):
    actual=actual if actual is not None else {name:version(name) for name in expected}
    if any(actual.get(name)!=value for name,value in expected.items()):
        raise ValueError('Installed runtime versions differ from frozen environment')


def verify_generation(out, payload, records, run_id, checkpoint, mode='full'):
    out=Path(out).resolve()
    config_hash=sha256(out/'configs/thermalgen_config.json')
    split_hash=sha256(out/'manifests/split_manifest.json')
    ids=[r['sample_id'] for r in payload['records']]
    expected=[r['sample_id'] for r in records]
    if (payload.get('status')!='PASS' or payload.get('mode')!=mode or
        payload.get('count')!=len(expected) or len(ids)!=len(set(ids)) or set(ids)!=set(expected) or
        payload.get('run_id')!=run_id or payload.get('config_sha256')!=config_hash or
        payload.get('checkpoint_sha256')!=checkpoint):
        raise ValueError('Generated manifest does not match registered run/protocol')
    directory=out/('synthetic_thermal/test' if mode=='full' else 'stage0/generator_pilot')
    for rec in payload['records']:
        path=directory/(rec['sample_id']+'.png')
        if (Path(rec['synthetic_output_path']).resolve()!=path.resolve() or
            rec.get('status')!='PASS' or rec.get('actual_nfe_model_calls')!=20 or
            rec.get('split_manifest_sha256')!=split_hash or
            rec.get('thermalgen_config_sha256')!=config_hash or
            rec.get('generator_checkpoint_sha256')!=checkpoint or
            not path.is_file() or sha256(path)!=rec['prediction_file_sha256']):
            raise ValueError('Generated image/provenance changed: '+rec['sample_id'])
