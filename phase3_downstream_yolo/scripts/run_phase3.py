"""Sequential registered execution after Stage-0 freeze; stops at any failed step."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from phase3.audit_flir_phase3 import sha256
from phase3.protocol import require_stage0_pass


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root',type=Path,required=True)
    parser.add_argument('--model-directory',type=Path,required=True)
    args=parser.parse_args()
    out=args.output_root.resolve(); root=Path(__file__).resolve().parents[1]
    require_stage0_pass(out)
    def run(script,extra,log):
        command=[sys.executable,str(root/'phase3'/script),'--output-root',str(out),*extra]
        print('START '+subprocess.list2cmdline(command),flush=True)
        path=out/'logs'/log
        with path.open('x',encoding='utf-8') as stream:
            stream.write(subprocess.list2cmdline(command)+'\n'); stream.flush()
            subprocess.run(command,cwd=root,stdout=stream,stderr=subprocess.STDOUT,check=True)
        print('PASS '+script+' '+str(extra),flush=True)
    def train(seed):
        provenance=out/f'detector_checkpoints/seed{seed}_provenance.json'
        checkpoint=out/f'detector_checkpoints/yolo11s_flir_seed{seed}.pt'
        if provenance.exists():
            saved=json.loads(provenance.read_text(encoding='utf-8'))
            if saved['status']!='PASS' or saved['best_sha256']!=sha256(checkpoint):
                raise ValueError('Completed training artifact changed')
        else:
            run('train_detector_phase3.py',['--mode','full','--seed',str(seed)],f'train_full_seed{seed}.log')
        return checkpoint
    def evaluate(seed,checkpoint):
        run('evaluate_phase3_detector.py',['--mode','threshold','--checkpoint',str(checkpoint),'--seed',str(seed)],f'threshold_seed{seed}.log')
        run('evaluate_phase3_detector.py',['--mode','test','--checkpoint',str(checkpoint),'--seed',str(seed)],f'evaluate_seed{seed}.log')
    checkpoint=train(42)
    run('generate_phase3_synthetic.py',['--mode','full','--model-directory',str(args.model_directory.resolve())],'generate_full_test.log')
    evaluate(42,checkpoint)
    run('analyze_phase3_results.py',['--mode','primary'],'analyze_primary.log')
    decision=json.loads((out/'metrics/multi_seed_decision.json').read_text(encoding='utf-8'))
    print('SEED DECISION '+json.dumps(decision),flush=True)
    for seed in decision['additional_seeds']:
        evaluate(seed,train(seed))
    run('analyze_phase3_results.py',['--mode','final'],'analyze_final.log')
    print('NUMERIC EXECUTION PASS; final visual interpretation/report/roadmap/checklist still pending',flush=True)


if __name__=='__main__': main()
