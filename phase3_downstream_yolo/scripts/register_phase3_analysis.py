"""Register analysis interpretation before TEST metrics exist."""
import argparse
from datetime import datetime,timezone
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from phase3.audit_flir_phase3 import sha256,write_json


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root',type=Path,required=True)
    args=parser.parse_args(); out=args.output_root.resolve()
    if (out/'metrics/comparison_seed42.json').exists() or (out/'manifests/phase3_flir_manifest.json').exists():
        raise ValueError('Analysis registration must precede TEST generation/evaluation')
    write_json(out/'configs/analysis_registration.json',{
        'timestamp_utc':datetime.now(timezone.utc).isoformat(),'status':'REGISTERED_BEFORE_TEST',
        'analysis_code_sha256':sha256(Path(__file__).parent/'analyze_phase3_results.py'),
        'primary_seed':42,'additional_seeds':[123,456],
        'trigger_rules':['abs(delta mAP50-95)<0.02',
                         'AP50 and AP50-95 opposite directions, each absolute delta>=0.02',
                         'A retained class AP50-95 absolute delta>=0.05 opposes aggregate direction with absolute aggregate delta>=0.02'],
        'qualitative_review_rule':'Final panels must be inspected for additional material conflict plausibly sensitive to detector seed; if found, run seeds123/456 and retain the same frozen synthetic set',
        'failure_selection':'Up to10 per group, confidence-first GT matching, exact same-GT confidence/IoU deltas, lost/gained objects, seed42 stable-group shuffle, no replacement across groups',
        'unit':'All AP/P/R values use0-1; gaps signed Synthetic-Real; absolute gap magnitude; retention percent; zero denominator N/A'})
    print('PASS: analysis registered before TEST',flush=True)


if __name__=='__main__': main()
