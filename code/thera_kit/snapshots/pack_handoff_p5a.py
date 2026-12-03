#!/usr/bin/env python
"""Pack P4/handoff_P5_A.zip (<= 30 MB): reports, summaries/paired md+json, per-image csv, palette table, fusion selection
+ night152, gate A, 2b/2c logs and strips, kit code. Prints the manifest and size; fails if > 30 MB."""
import zipfile
from pathlib import Path

P4 = Path(r"W:\RGB2Thermal\P4"); P5 = P4 / "P5"; OUT = P4 / "handoff_P5_A.zip"
PATTERNS = [
    "P5/*.md",
    "P5/results/val30_p1/*", "P5/results/val30_2b/*", "P5/results/val30_2c/*", "P5/results/night152_rainy/*",
    "P5/results/val30_darkinit/*", "P5/core_sanity/strip_*.png", "P5/vlm_cache/strip_*.png",
    "P5/results/fusion_night152_480/*", "P5/results/fusion_night152_256/*",
    "P5/results/eval_v2_check/check.txt", "P5/results/eval_v2_check/v2_night30_cuda/check.json",
    "P5/fusion/selected_params.json", "P5/fusion/selection_table.md", "P5/fusion/selection_paired_dev.md",
    "P5/fusion/sel_night30/eval480/summary.md", "P5/fusion/sel_night30/eval480/summary.json",
    "P5/fusion/night152/strip_*.png", "P5/fusion/_test5/strip_*.png",
    "P5/core_sanity/*.json", "P5/core_sanity/overfit/*.json", "P5/core_sanity/overfit/loss.csv",
    "P5/core_sanity/overfit/strip_*.png",
    "P5/palette_learn/*.csv", "P5/palette_learn/*.json", "P5/palette_learn_smoke/*.json", "P5/palette_learn_smoke/*.csv",
    "P5/palette_learn/_diag/*.png", "P5/palette_learn/_diag/*.txt",
    "P5/vlm_cache/*/_extract_config.json", "P5/vlm_cache/_probe/*.json",
    "P5/C1/splits/*", "P5/logs/*phases.txt",
    "thera_pid_kit/*.py", "thera_pid_kit/*.ps1",
]

def main():
    files = sorted({p for pat in PATTERNS for p in P4.glob(pat) if p.is_file()})
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, p.relative_to(P4).as_posix())
    mb = OUT.stat().st_size / 2**20
    for p in files:
        print(f"{p.stat().st_size / 1024:9.1f} KB  {p.relative_to(P4).as_posix()}")
    print(f"[pack] {len(files)} files -> {OUT} ({mb:.2f} MB)")
    if mb > 30:
        raise SystemExit("handoff > 30 MB")

if __name__ == "__main__":
    main()
