#!/usr/bin/env python
"""CP0-finish (new file; thera_timed.py, thera_infer_lora.py and infer_custom.py are NOT modified).
Same as thera_timed.py plus a clean stop between images: before every image that will actually be generated
(i.e. not skipped by --skip-existing) it checks --stop-file and the free space of W: (--min-free-gb). If either trips,
nothing more is started, the run's _STOP_G3 note is written and the process exits with code 3 (images already saved
are complete; resume later with --skip-existing). Per-image seeds are unchanged (thera_infer_lora.py:155).
Usage: python thera_timed_v2.py --timing-json T.json --progress-csv P.csv --stop-file S [--min-free-gb 10] -- <thera_infer_lora args>"""
import sys, time, json, shutil
from pathlib import Path

T_START = time.perf_counter()
KIT = Path(r"W:\RGB2Thermal\P4\thera_pid_kit")
THERA = Path(r"W:\RGB2Thermal\P4\TherA")


class StopRun(Exception):
    pass


def main():
    argv = sys.argv[1:]
    k = argv.index("--")
    own, rest = argv[:k], argv[k + 1:]
    opts = dict(zip(own[::2], own[1::2]))
    out = Path(rest[rest.index("--output-dir") + 1])
    seed = rest[rest.index("--seed") + 1] if "--seed" in rest else "42"
    if out.name.endswith("_s42") and "gpu_tmp" not in str(out):
        raise SystemExit("refusing to write into an s42 directory")
    stop = Path(opts["--stop-file"]); min_free = float(opts.get("--min-free-gb", "10"))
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
    _load_img = ic.load_and_prepare_image

    def guarded_load(p, *a, **kw):   # called once per image that is about to be generated
        free = shutil.disk_usage("W:\\").free / 2**30
        why = "STOP file" if stop.exists() else (f"W: free {free:.1f} GB < {min_free}" if free < min_free else "")
        if why:
            (out / "_STOP_G3").write_text(f"stopped before {Path(p).name} at {time.strftime('%Y-%m-%dT%H:%M:%S')}: {why}", encoding="utf-8")
            raise StopRun(why)
        return _load_img(p, *a, **kw)
    ic.load_and_prepare_image = guarded_load
    import thera_infer_lora as til
    rec["import_s"] = time.perf_counter() - T_START
    _save = til.save_image
    last = [time.perf_counter()]

    def save_and_log(t, path, *a, **kw):
        _save(t, path, *a, **kw)
        now = time.perf_counter()
        with open(opts["--progress-csv"], "a", encoding="utf-8") as f:
            f.write(f"TherA-B,{seed},{Path(path).name},{time.strftime('%Y-%m-%dT%H:%M:%S')},{now - last[0]:.3f},done\n")
        last[0] = now
    til.save_image = save_and_log
    sys.argv = ["thera_infer_lora.py"] + rest
    code = 0
    try:
        til.main()
    except StopRun as e:
        print(f"[stop] clean stop: {e}", flush=True); code = 3
    rec["wall_s"] = time.perf_counter() - T_START
    rows = tf.read_text(encoding="utf-8").splitlines()[n_before:] if tf.exists() else []
    rec["per_image"] = [r.split(",") for r in rows]
    if "--timing-json" in opts:
        Path(opts["--timing-json"]).write_text(json.dumps(rec, indent=1), encoding="utf-8")
    sys.exit(code)


if __name__ == "__main__":
    main()
