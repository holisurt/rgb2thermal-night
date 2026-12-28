#!/usr/bin/env python
"""CP0+ A3b: re-run the D20 pipeline (fusion_region.py, unchanged) with every output redirected to
W:\\RGB2Thermal\\audit\\repro_d20 (fusion_region.OUT/IMG patched at runtime; no existing file is touched).
Steps (same as D20 run of 2026-12-11):
  gen -> diag_eval_v2 (256, tol 2, CPU, --no-kid --no-baselines) on R1-A/R2-A/R1-B/R2-B -> p6_objects_v2 (default 4 models
  + 4 configs) -> p6_objects_paired (same 10 pairs, B=2000) -> analyze (step0 per_image = A3a output, copied) -> tables.md
Then compares analysis.json (new) with P4\\P5\\fusion_region\\analysis.json (old) number by number -> compare_d20.md.
Usage: python a3b_d20.py <step0_per_image.csv from A3a>
"""
import json, os, shutil, subprocess, sys, time
from pathlib import Path

KIT = Path(r"W:\RGB2Thermal\P4\thera_pid_kit")
PY = sys.executable
OUT = Path(r"W:\RGB2Thermal\audit\repro_d20")
OLD = Path(r"W:\RGB2Thermal\P4\P5\fusion_region")
MS = Path(r"W:\RGB2Thermal\P4\C1\msrs")
THREADS = os.environ.get("OMP_NUM_THREADS", "1")


def run(cmd, log):
    t0 = time.time()
    with open(OUT / log, "w", encoding="utf-8") as f:
        r = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT, cwd=str(KIT))
    print(f"[a3b] {log}: exit {r.returncode} in {time.time() - t0:.0f}s", flush=True)
    if r.returncode:
        raise SystemExit(f"{log} failed")


def main():
    step0 = Path(sys.argv[1])
    OUT.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(KIT))
    import fusion_region as fr
    fr.OUT = OUT; fr.IMG = OUT / "img"
    t0 = time.time(); fr.gen(None); print(f"[a3b] gen {time.time() - t0:.0f}s", flush=True)
    img = OUT / "img"
    cmd = [PY, str(KIT / "diag_eval_v2.py"), "--gt", str(MS / "ir_all"), "--rgb", str(MS / "rgb_all"),
           "--manifest", str(MS / "manifest_night152.json"), "--no-kid", "--no-baselines", "--device", "cpu",
           "--size", "256", "--tol", "2", "--out", str(OUT / "eval")]
    for c in ("R1-B", "R2-B", "R1-A", "R2-A"):
        cmd += ["--pred", f"{c}={img / c}"]
    run(cmd, "eval.log")
    (OUT / "step0_check").mkdir(exist_ok=True)
    shutil.copy2(step0, OUT / "step0_check" / "per_image.csv")
    rel = r"..\..\..\audit\repro_d20"   # p6_* write to P4\P6\cpu\<out-name>; this resolves to W:\RGB2Thermal\audit\repro_d20
    cmd = [PY, str(KIT / "p6_objects_v2.py"), "--threads", THREADS, "--out-name", rel + r"\objects_v2"]
    for c in ("R1-A", "R2-A", "R1-B", "R2-B"):
        cmd += ["--model", f"{c}={img / c}"]
    run(cmd, "objects_v2.log")
    pairs = ("R1-B:ThermalGen,R2-B:ThermalGen,R1-A:ThermalGen,R2-A:ThermalGen,R1-B:TherA_VLM4b_night_darkinit,"
             "R2-B:TherA_VLM4b_night_darkinit,R1-A:TherA_NIGHT_darkinit,R2-A:TherA_NIGHT_darkinit,R1-B:R2-B,R1-A:R2-A")
    run([PY, str(KIT / "p6_objects_paired.py"), "--threads", THREADS, "--B", "2000", "--src-name", rel + r"\objects_v2",
         "--pairs", pairs, "--out-name", rel + r"\objects_paired"], "objects_paired.log")
    fr.analyze(None)
    # render tables with the original renderer, re-pointed (source text exec'd with the path replaced)
    src = (OLD / "render_tables.py").read_text(encoding="utf-8").replace(str(OLD).replace("\\", "\\\\"), str(OUT).replace("\\", "\\\\"))
    src = src.replace(r'Path(r"W:\RGB2Thermal\P4\P5\fusion_region")', f'Path(r"{OUT}")')
    exec(compile(src, "render_tables(repointed)", "exec"), {"__name__": "__main__"})
    compare()


def flat(x, pre=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flat(v, f"{pre}/{k}")
    elif isinstance(x, (list, tuple)):
        for i, v in enumerate(x):
            yield from flat(v, f"{pre}[{i}]")
    else:
        yield pre, x


def compare():
    old = dict(flat(json.loads((OLD / "analysis.json").read_text(encoding="utf-8"))))
    new = dict(flat(json.loads((OUT / "analysis.json").read_text(encoding="utf-8"))))
    worst, n, mism, missing = 0.0, 0, [], [k for k in old if k not in new]
    for k, v in old.items():
        if k not in new:
            continue
        w = new[k]
        if isinstance(v, bool) or isinstance(w, bool) or not isinstance(v, (int, float)):
            if v != w:
                mism.append((k, v, w))
            continue
        if v != v and w != w:
            continue
        d = abs(float(v) - float(w)); n += 1; worst = max(worst, d)
        if d > 1e-6:
            mism.append((k, v, w))
    t_old = (OLD / "tables.md").read_text(encoding="utf-8"); t_new = (OUT / "tables.md").read_text(encoding="utf-8")
    L = ["# A3b: D20 re-run vs P4\\P5\\fusion_region (analysis.json, every number incl. CI, bootstrap seed 0)", "",
         f"- numeric fields compared: {n}; max |diff| = {worst:.3e}; fields with |diff| > 1e-6 or changed: {len(mism)};"
         f" fields missing in new: {len(missing)}",
         f"- tables.md byte-identical: {t_old == t_new}", ""]
    for k, v, w in mism[:60]:
        L.append(f"  - {k}: old {v} new {w}")
    (OUT / "compare_d20.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[:6]), flush=True)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--compare-only":
        compare()
    else:
        main()
