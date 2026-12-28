#!/usr/bin/env python
"""CP0+ wrapper (new file; thera_infer_lora.py / infer_custom.py are NOT modified).
Runs thera_infer_lora.main() unchanged with the given CLI args, and additionally
  * times infer_custom.load_models (model load) and the whole process,
  * refuses to write into an existing *_s42 run directory,
  * appends per-image rows to --progress-csv (seed,image,time,sec,status) by tailing the run's _timing.csv afterwards.
Usage: python thera_timed.py --timing-json T.json [--progress-csv P.csv] -- <thera_infer_lora args>
Run with W:\\RGB2Thermal\\P4\\TherA\\.venv\\Scripts\\python.exe
"""
import sys, time, json
from pathlib import Path

T_START = time.perf_counter()
KIT = Path(r"W:\RGB2Thermal\P4\thera_pid_kit")
THERA = Path(r"W:\RGB2Thermal\P4\TherA")


def main():
    argv = sys.argv[1:]
    if "--" not in argv:
        raise SystemExit("usage: thera_timed.py --timing-json T [--progress-csv P] -- <thera_infer_lora args>")
    k = argv.index("--")
    own, rest = argv[:k], argv[k + 1:]
    opts = dict(zip(own[::2], own[1::2]))
    out = Path(rest[rest.index("--output-dir") + 1])
    seed = rest[rest.index("--seed") + 1] if "--seed" in rest else "42"
    if out.name.endswith("_s42") and "gpu_tmp" not in str(out):
        raise SystemExit("refusing to write into an s42 directory")
    n_before = 0
    tf = out / "_timing.csv"
    if tf.exists():
        n_before = len(tf.read_text(encoding="utf-8").splitlines())
    sys.path.insert(0, str(THERA)); sys.path.insert(0, str(KIT))
    import infer_custom as ic
    rec = {}
    _orig = ic.load_models

    def timed_load(*a, **kw):
        import torch
        t0 = time.perf_counter(); r = _orig(*a, **kw)
        torch.cuda.synchronize(); rec["model_load_s"] = time.perf_counter() - t0
        return r
    ic.load_models = timed_load
    import thera_infer_lora as til
    rec["import_s"] = time.perf_counter() - T_START
    _save = til.save_image
    last = [time.perf_counter()]

    def save_and_log(t, path, *a, **kw):   # same call as before, plus one progress row per saved image
        _save(t, path, *a, **kw)
        now = time.perf_counter()
        if "--progress-csv" in opts:
            with open(opts["--progress-csv"], "a", encoding="utf-8") as f:
                f.write(f"TherA-B,{seed},{Path(path).name},{time.strftime('%Y-%m-%dT%H:%M:%S')},{now - last[0]:.3f},done\n")
        last[0] = now
    til.save_image = save_and_log
    sys.argv = ["thera_infer_lora.py"] + rest
    til.main()
    rec["wall_s"] = time.perf_counter() - T_START
    rows = tf.read_text(encoding="utf-8").splitlines()[n_before:] if tf.exists() else []
    rec["per_image"] = [r.split(",") for r in rows]
    if "--timing-json" in opts:
        Path(opts["--timing-json"]).write_text(json.dumps(rec, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
