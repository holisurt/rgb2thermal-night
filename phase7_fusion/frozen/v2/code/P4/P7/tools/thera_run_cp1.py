#!/usr/bin/env python
"""CP1 G4 (new file; copy of audit/tools/thera_timed_v2.py, which is NOT modified; thera_infer_lora.py / infer_custom.py
NOT modified). Runs thera_infer_lora.main() unchanged, plus a clean stop before every image that will be generated:
--stop-file exists, W: free < --min-free-gb -> _STOP_G3 note, exit 3 (resume with --skip-existing). The --deadline of
thera_infer_lora (no image started that cannot finish before it) is passed through unchanged.
Progress rows in P4/P7/gpu_progress.csv format: job, domain, seed, image, sec, status.
Safety: refuses an output dir that already existed before CP1 unless it carries the _cp1_owner marker (so frozen *_s42
dirs can never be written); a new dir gets the marker.
Usage: python thera_run_cp1.py --progress-csv P --stop-file S --job J --domain D [--min-free-gb 10] -- <thera_infer_lora args>"""
import sys, time, shutil
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8", errors="replace"); sys.stderr.reconfigure(encoding="utf-8", errors="replace")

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
    if out.exists() and not (out / "_cp1_owner").exists():
        raise SystemExit(f"refusing to write into a pre-existing dir without _cp1_owner: {out}")
    out.mkdir(parents=True, exist_ok=True)
    (out / "_cp1_owner").write_text("created by CP1 thera_run_cp1.py", encoding="utf-8")
    stop = Path(opts["--stop-file"]); min_free = float(opts.get("--min-free-gb", "10"))
    sys.path.insert(0, str(THERA)); sys.path.insert(0, str(KIT))
    import infer_custom as ic
    _load_img = ic.load_and_prepare_image

    def guarded_load(p, *a, **kw):
        free = shutil.disk_usage("W:\\").free / 2**30
        why = "STOP file" if stop.exists() else (f"W: free {free:.1f} GB < {min_free}" if free < min_free else "")
        if why:
            (out / "_STOP_G3").write_text(f"stopped before {Path(p).name} at {time.strftime('%Y-%m-%dT%H:%M:%S')}: {why}", encoding="utf-8")
            raise StopRun(why)
        return _load_img(p, *a, **kw)
    ic.load_and_prepare_image = guarded_load
    import thera_infer_lora as til
    _save = til.save_image
    last = [time.perf_counter()]

    def save_and_log(t, path, *a, **kw):
        _save(t, path, *a, **kw)
        now = time.perf_counter()
        with open(opts["--progress-csv"], "a", encoding="utf-8") as f:
            f.write(f"{opts.get('--job', 'G4')},{opts.get('--domain', '?')},{seed},{Path(path).name},{now - last[0]:.3f},done\n")
        last[0] = now
    til.save_image = save_and_log
    sys.argv = ["thera_infer_lora.py"] + rest
    code = 0
    try:
        til.main()
    except StopRun as e:
        print(f"[stop] clean stop: {e}", flush=True); code = 3
    if (out / "_DEADLINE_STOP").exists():
        code = 4
    sys.exit(code)


if __name__ == "__main__":
    main()
