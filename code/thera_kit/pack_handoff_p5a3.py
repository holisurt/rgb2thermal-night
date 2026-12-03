#!/usr/bin/env python
"""handoff_P5_A3.zip (<= 30 MB): P2c_REPORT + hot_precision table/strip/checks + new diag_eval_v2.py + S8 scripts.
  python pack_handoff_p5a3.py
"""
import zipfile
from pathlib import Path

P4 = Path(r"W:\RGB2Thermal\P4"); P5 = P4 / "P5"; KIT = P4 / "thera_pid_kit"
files = [P5 / f for f in ["P2c_REPORT.md", "P2b_REPORT.md", "P3_REPORT.md", "TEST_LOG.md"]]
files += [p for p in (P5 / "hotprec").glob("*") if p.is_file() and p.suffix in (".md", ".png", ".csv", ".json", ".log")]
for d in ["night152_hotprec", "night152_hotprec_sanityGT"]:
    files += [p for p in (P5 / "results" / d).glob("*") if p.is_file()]
files += [P5 / "logs" / f for f in ["s8_dryrun_phases.txt", "s8_dryrun_S8_RESULTS.md", "s8_phases.txt"]]
files += [KIT / f for f in ["diag_eval_v2.py", "hotprec_check.py", "struct_eval.py", "run_s8.ps1", "pack_s8.py", "pack_handoff_p5a3.py"]]
zp = P4 / "handoff_P5_A3.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(set(files)):
        if not p.exists(): raise SystemExit(f"missing {p}")
        z.write(p, p.relative_to(P4).as_posix())
mb = zp.stat().st_size / 2**20
print(f"[pack] {len(set(files))} files -> {zp} ({mb:.2f} MB)")
if mb > 30: raise SystemExit("handoff > 30 MB")
