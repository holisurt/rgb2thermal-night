"""CP0+ final: build W:\\RGB2Thermal\\checkpoints\\CP0_<YYYYMMDD-HHMM>.zip (<= 25 MB) with the files listed in the prompt.
No dataset image and no generated image: only checkpoints/figures/*.png (contact sheets, long side <= 1600 px, max 8),
checked here. tools/ = audit/tools/*.py; raw_sources/ = small .json/.csv/.md/.py from FROZEN/v1/raw (<= 2 MB each)."""
import time, zipfile
from pathlib import Path
from PIL import Image

CK = Path(r"W:\RGB2Thermal\checkpoints"); A = Path(r"W:\RGB2Thermal\audit"); F = Path(r"W:\RGB2Thermal\FROZEN\v1")
NAMES = ["CP0_REPORT.md", "RUN_STATUS.md", "VERIFY_ANSWERS.md", "audit_extended.md", "repro_cpu.md", "ledger_check.csv",
         "ledger_ci_fill.csv", "data_inventory.csv", "run_dirs.csv", "filetype_stats.csv", "large_dups.csv", "tree.txt", "env.txt",
         "disk_free.txt", "timing.csv", "repro_check.csv", "seed_progress.csv", "seed_variance.csv", "seed_summary.md",
         "DATA_PROVENANCE.md", "dl_provenance.csv", "alignment_report.csv", "alignment_summary.json", "label_stats.csv",
         "scene_clusters.csv", "power_MDE.csv", "adapter_tests.md", "DECISIONS_appended.md", "TEST_LOG_appended.md",
         "tau_star.json", "tau_sweep.csv", "d2_summary.json", "msrs_train_ymed.csv"]
stamp = time.strftime("%Y%m%d-%H%M")
out = CK / f"CP0_{stamp}.zip"
missing, added = [], []
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for n in NAMES:
        p = CK / n
        if p.exists():
            z.write(p, n); added.append(n)
        else:
            missing.append(n)
    for p in sorted(CK.glob("dl_listing_*.csv")) + sorted(CK.glob("night_list_*.csv")):
        z.write(p, p.name); added.append(p.name)
    figs = sorted((CK / "figures").glob("*.png"))
    if len(figs) > 8:
        raise SystemExit(f"too many figures: {len(figs)}")
    for p in figs:
        with Image.open(p) as im:
            if max(im.size) > 1600:
                raise SystemExit(f"figure too large: {p} {im.size}")
        z.write(p, f"figures/{p.name}"); added.append(f"figures/{p.name}")
    for p in sorted((A / "tools").glob("*.py")):
        z.write(p, f"tools/{p.name}")
    man = F / "MANIFEST.sha256"
    if man.exists():
        z.write(man, "FROZEN_v1_MANIFEST.sha256")
    for p in sorted((F / "raw").rglob("*")):
        if p.is_file() and p.suffix.lower() in (".json", ".csv", ".md", ".py") and p.stat().st_size <= 2 * 2**20:
            z.write(p, "raw_sources/" + p.relative_to(F / "raw").as_posix())
size = out.stat().st_size
print(f"{out}  {size / 2**20:.2f} MB  ({len(added)} top files; missing: {missing})")
if size > 25 * 2**20:
    print("WARNING: zip > 25 MB")
