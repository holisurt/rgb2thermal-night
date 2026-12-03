"""Fail closed when Stage-0 gates or frozen inputs change."""
import json
from pathlib import Path
from phase3.audit_flir_phase3 import sha256
from phase3.integrity import verify_environment


def require_stage0_pass(output_root):
    out=Path(output_root)
    gate=json.loads((out/'stage0/gates.json').read_text(encoding='utf-8'))
    if gate['status']!='PASS':
        raise ValueError('Stage-0 gates have not passed')
    for relative,expected in gate['hashes'].items():
        path=out/relative
        if not path.is_file() or sha256(path)!=expected:
            raise ValueError(f'Frozen protocol changed: {relative}')
    verify_environment(gate.get('runtime_versions',{}))
    ledger=out/'manifests/prepared_data_hashes.json'
    if ledger.exists():
        for relative,expected in json.loads(ledger.read_text(encoding='utf-8')).items():
            if sha256(out/relative)!=expected: raise ValueError('Canonical detector data changed: '+relative)
    return gate
