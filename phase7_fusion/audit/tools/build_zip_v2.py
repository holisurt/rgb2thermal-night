"""CP0-finish (new file; build_zip.py is NOT modified): build W:\\RGB2Thermal\\checkpoints\\CP0_<YYYYMMDD-HHMM>.zip (<= 25 MB).
= build_zip.py file list (CP0+ prompt) + CP0-finish additions. Figure cap raised from 8 to 11 (5 CP0+ figures + <= 6 FMB sheets).
No dataset image and no generated image: only checkpoints/figures/*.png (contact sheets / plots, long side <= 1600 px)."""
import time, zipfile
from pathlib import Path
from PIL import Image

CK = Path(r"W:\RGB2Thermal\checkpoints"); A = Path(r"W:\RGB2Thermal\audit"); F = Path(r"W:\RGB2Thermal\FROZEN\v1")
NAMES = ["CP0_REPORT.md", "RUN_STATUS.md", "VERIFY_ANSWERS.md", "audit_extended.md", "repro_cpu.md", "ledger_check.csv",
         "ledger_ci_fill.csv", "data_inventory.csv", "run_dirs.csv", "filetype_stats.csv", "large_dups.csv", "tree.txt", "env.txt",
         "disk_free.txt", "timing.csv", "repro_check.csv", "seed_progress.csv", "seed_variance.csv", "seed_summary.md",
         "DATA_PROVENANCE.md", "dl_provenance.csv", "alignment_report.csv", "alignment_summary.json", "label_stats.csv",
         "scene_clusters.csv", "power_MDE.csv", "adapter_tests.md", "DECISIONS_appended.md", "TEST_LOG_appended.md",
         "tau_star.json", "tau_sweep.csv", "d2_summary.json", "msrs_train_ymed.csv",
         # CP0-finish additions
         "s44_resume_check.csv", "V19_kaist.md", "fmb_candidates.csv", "power_MDE_v2.csv", "V03_r2t2_msrs.md", "kaist_listing.md"]
EXTRA = {CK / "recovery" / "RECOVERY_REPORT.md": "RECOVERY_REPORT.md", F / "MANIFEST_v1.1.sha256": "FROZEN_v1.1_MANIFEST.sha256",
         A / "run_notes_finish.md": "run_notes_finish.md", A / "e_log_v2.txt": "logs/e_log_v2.txt", A / "g3_resume_log.txt": "logs/g3_resume_log.txt"}
OPTIONAL = {"V03_r2t2_msrs.md", "kaist_listing.md"}   # only with HF_LISTING = CÓ
stamp = time.strftime("%Y%m%d-%H%M")
out = CK / f"CP0_{stamp}.zip"
missing, added = [], []
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for n in NAMES:
        p = CK / n
        if p.exists():
            z.write(p, n); added.append(n)
        elif n not in OPTIONAL:
            missing.append(n)
    for src, arc in EXTRA.items():
        if src.exists():
            z.write(src, arc); added.append(arc)
        else:
            missing.append(arc)
    for p in sorted(CK.glob("dl_listing_*.csv")) + sorted(CK.glob("night_list_*.csv")):
        z.write(p, p.name); added.append(p.name)
    figs = sorted((CK / "figures").glob("*.png"))
    sheets = [p for p in figs if p.name.startswith("fmb_sheet_")]
    if len(figs) > 11 or len(sheets) > 6:
        raise SystemExit(f"too many figures: {len(figs)} (sheets {len(sheets)})")
    for p in figs:
        with Image.open(p) as im:
            if max(im.size) > 1600:
                raise SystemExit(f"figure too large: {p} {im.size}")
        z.write(p, f"figures/{p.name}"); added.append(f"figures/{p.name}")
    for p in sorted((A / "tools").glob("*.py")) + sorted((A / "tools").glob("*.ps1")):
        z.write(p, f"tools/{p.name}")
    man = F / "MANIFEST.sha256"
    if man.exists():
        z.write(man, "FROZEN_v1_MANIFEST.sha256")
    for p in sorted((F / "raw").rglob("*")):
        if p.is_file() and p.suffix.lower() in (".json", ".csv", ".md", ".py") and p.stat().st_size <= 2 * 2**20:
            z.write(p, "raw_sources/" + p.relative_to(F / "raw").as_posix())
with zipfile.ZipFile(out) as z:
    bad = z.testzip(); n = len(z.namelist())
size = out.stat().st_size
print(f"{out}  {size / 2**20:.2f} MB  ({n} members, {len(added)} top files; testzip={bad}; missing: {missing})")
if size > 25 * 2**20:
    print("WARNING: zip > 25 MB")
