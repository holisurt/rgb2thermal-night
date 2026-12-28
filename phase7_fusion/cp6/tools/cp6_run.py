"""CP6 / CP6b supervisor (detached, CPU only). 4 workers, IDLE priority, 1 thread each, one log per worker in P4/P10/logs.
  part i:  cp6_eval avg i/4 -> cp6_eval sweep i/4        (a failed command is run again, at most 3 tries)
  all 4 avg done            -> cp6_stats.py once (early baseline table)         -> logs/AVG_DONE
  all 4 sweeps done         -> cp6_stats.py (before any seed 44+ row exists)    -> logs/SWEEP_DONE
  then                      -> 4 x cp6_sweepx i/4 -> cp6_stats10.py             -> logs/SWEEPX_DONE
A worker that stops at its deadline prints no DONE line; the later steps are then not started and logs/STOPPED is written."""
import os, subprocess, sys, threading, time
from pathlib import Path
T = Path(r"W:\RGB2Thermal\P4\P10\tools"); L = T.parent / "logs"
PY = r"W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe"
ENV = {k: v for k, v in os.environ.items() if k not in ("CP2_EVAL_ROOT", "CP3_EVAL_ROOT", "CP5_EVAL_ROOT")}
ENV.update(OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", CUDA_VISIBLE_DEVICES="")
FLAGS = subprocess.IDLE_PRIORITY_CLASS | subprocess.CREATE_NO_WINDOW
lock = threading.Lock()


def log(*a):
    with lock, open(L / "supervisor.log", "a", encoding="utf-8") as f:
        print(time.strftime("%Y-%m-%dT%H:%M:%S"), *a, file=f, flush=True)


def call(name, args, tries=3):
    """run until exit code 0; returns the output of the last try"""
    for k in range(tries):
        p = L / f"{name}.log"; pos = p.stat().st_size if p.exists() else 0
        with open(p, "ab") as f:
            log("start", name, "try", k + 1)
            rc = subprocess.run([PY, "-I", str(T / args[0]), *args[1:]], stdout=f, stderr=subprocess.STDOUT, env=ENV, creationflags=FLAGS).returncode
        log("end", name, "exit", rc)
        if rc == 0:
            return p.read_bytes()[pos:].decode("utf-8", "replace")
    return ""


def parallel(fn):
    th = [threading.Thread(target=fn, args=(i,)) for i in range(4)]
    [t.start() for t in th]; [t.join() for t in th]


def flag(name):
    (L / name).write_text(time.strftime("%Y-%m-%dT%H:%M:%S")); log("flag", name)


ok = {"avg": [False] * 4, "sweep": [False] * 4, "sweepx": [False] * 4}
left = [4]


def cp6(i):
    ok["avg"][i] = "DONE avg" in call(f"avg_p{i}", ["cp6_eval.py", "avg", "--part", f"{i}/4", "--until", "2026-12-23T18:00:00"])
    with lock:
        left[0] -= 1; last = left[0] == 0
    if last and all(ok["avg"]):
        def early():
            if "wrote deltas_avg.csv" in call("stats_after_avg", ["cp6_stats.py"], 1):
                flag("AVG_DONE")
        early_t.append(threading.Thread(target=early)); early_t[0].start()
    if ok["avg"][i]:
        ok["sweep"][i] = "DONE sweep" in call(f"sweep_p{i}", ["cp6_eval.py", "sweep", "--part", f"{i}/4", "--until", "2026-12-23T18:00:00"])


def cp6b(i):
    ok["sweepx"][i] = "DONE sweepx" in call(f"sweepx_p{i}", ["cp6_sweepx.py", "--part", f"{i}/4", "--until", "2026-12-24T06:00:00"])


early_t = []
log("supervisor pid", os.getpid())
parallel(cp6)
[t.join() for t in early_t]
if not all(ok["sweep"]):
    flag("STOPPED"); log(ok); sys.exit(1)
call("stats_final", ["cp6_stats.py"], 1); flag("SWEEP_DONE")
parallel(cp6b)
if not all(ok["sweepx"]):
    flag("STOPPED"); log(ok); sys.exit(1)
call("stats10", ["cp6_stats10.py"], 1); flag("SWEEPX_DONE")
