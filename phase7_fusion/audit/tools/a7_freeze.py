"""CP0+ A7: COPY (never move) the number sources, decision logs, scripts and set lists into FROZEN\\v1\\raw\\<path relative to
W:\\RGB2Thermal>, then write FROZEN\\v1\\MANIFEST.sha256 (raw files + the ledger). Images are never copied. Existing files in raw\\
are never overwritten (a differing file is reported instead)."""
import filecmp, hashlib, shutil
from pathlib import Path

W = Path(r"W:\RGB2Thermal"); F = W / "FROZEN" / "v1"; RAW = F / "raw"
FILES = [
    # A2 sources
    r"P4\P5\fusion_region\analysis.json", r"P4\P5\fusion_region\tables.md", r"P4\P5\fusion_region\render_tables.py",
    r"P4\P5\fusion_region\eval\summary.json", r"P4\P5\fusion_region\eval\summary.md", r"P4\P5\fusion_region\eval\per_image.csv",
    r"P4\P5\fusion_region\step0_check\summary.json", r"P4\P5\fusion_region\step0_check\per_image.csv", r"P4\P5\fusion_region\step0_compare.md",
    r"P4\P5\fusion_region\objects_v2\per_object_v2.csv", r"P4\P5\fusion_region\objects_v2\summary_v2.csv", r"P4\P5\fusion_region\objects_v2\summary.md",
    r"P4\P5\fusion_region\objects_paired\paired.csv", r"P4\P5\fusion_region\objects_paired\summary.md", r"P4\P5\fusion_region\mask_stats.csv",
    r"P4\P5\results\fusion_night152_256\summary.json", r"P4\P5\results\fusion_night152_256\per_image.csv",
    r"P4\P5\results\fusion_night152_darkinit_256\summary.json", r"P4\P5\results\fusion_night152_darkinit_256\per_image.csv",
    r"P4\P5\results\night152_hotprec\summary.json", r"P4\P5\results\night152_hotprec\per_image.csv",
    r"P4\P6\final\eval_extra_clean_256\summary.json",
    r"P4\P6\n152\FV_s0\eval_clean_256\summary.json", r"P4\P6\n152\FV_s1\eval_clean_256\summary.json", r"P4\P6\n152\FV_s2\eval_clean_256\summary.json",
    r"P4\P6\cpu\objects_v2_final\summary_v2.csv", r"P4\P6\cpu\neardup\neardup.csv",
    r"P4\P5\core_sanity\overfit\train_night_latent_mean.pt",
    # decision logs (state after the CP0+ appends D21, D22, #29)
    r"P4\P6\DECISIONS.md", r"P4\P6\TEST_LOG.md", r"P4\P5\TEST_LOG.md",
    # scripts
    r"P4\thera_pid_kit\fusion_region.py", r"P4\thera_pid_kit\diag_eval_v2.py", r"P4\thera_pid_kit\struct_eval.py",
    r"P4\thera_pid_kit\p6_objects_v2.py", r"P4\thera_pid_kit\p6_objects_paired.py", r"P4\thera_pid_kit\fuse.py",
    r"P4\thera_pid_kit\thera_infer_lora.py", r"P4\thera_pid_kit\tg_infer_dir.py", r"P4\thera_pid_kit\extract_vlm_cache.py",
    r"P4\thera_pid_kit\latent_mean.py", r"P4\thera_pid_kit\core_overfit.py",
    # set lists
    r"P4\C1\msrs\manifest_night152.json", r"P4\C1\msrs\manifest_c1.json", r"P4\C1\msrs\manifest_day30.json",
    r"P4\P6\night152_clean\night152_clean.json",
    # Phase 5 selection + 27/11 standard tables
    r"P4\P5\fusion\selection_table.md", r"P4\P5\fusion\selected_params.json", r"P4\P5\fusion\selection_paired_dev.md",
    r"repo\rgb2thermal-night\docs\audit\AUDIT_2026-11-27.md", r"P4\P6\P6_FINAL_REPORT.md",
    # run configs of the frozen sources
    r"P4\runs\thermalgen_L2e20_msrsN_s42\_run_config.json", r"P4\runs\thermalgen_L2e20_msrsN_s42\_seeds.csv",
    r"P4\P5\runs\thera_vlm4b_night_darkinit_night152_s42\_run_config.json", r"P4\P5\runs\thera_NIGHT_darkinit_night152_s42\_run_config.json",
    r"P4\P5\vlm_cache\night_night152\_extract_config.json",
]
log = []
for rel in FILES:
    src = W / rel; dst = RAW / rel
    if not src.exists():
        log.append(f"MISSING {rel}"); continue
    if dst.exists():
        log.append(("SAME " if filecmp.cmp(src, dst, shallow=False) else "DIFFERS(kept old) ") + rel); continue
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst); log.append(f"COPIED {rel}")
# dev night30 list (C1 has only a directory): new list file, not a copy
names = sorted(p.name for p in (W / "P4" / "C1" / "msrs" / "rgb_night30").glob("*.png"))
lst = F / "dev_night30_names.txt"
if not lst.exists():
    lst.write_text("# P4\\C1\\msrs\\rgb_night30 (= Phase 5 dev set, MSRS-test night images not in night152)\n" + "\n".join(names) + "\n", encoding="utf-8")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


man = F / "MANIFEST.sha256"
files = sorted([p for p in RAW.rglob("*") if p.is_file()] + [p for p in F.glob("*.md")] + [lst])
lines = [f"{sha(p)}  {p.relative_to(F).as_posix()}" for p in files]
if not man.exists():
    man.write_text("\n".join(lines) + "\n", encoding="utf-8")
else:
    (F / "MANIFEST_cp0plus.sha256").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(log)); print(len(lines), "files hashed")
