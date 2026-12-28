"""CP1 packaging (new file): assemble checkpoints/CP1_REPORT.md from P4/P7/report_parts/*.md and build
checkpoints/CP1_<YYYYMMDD-HHMM>.zip (<= 25 MB; no dataset / bulk generated images). usage: cp1_pack.py report | zip"""
import sys, zipfile, time
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT, sha256
P7 = ROOT / "P4" / "P7"; CK = ROOT / "checkpoints"


def report():
    parts = sorted((P7 / "report_parts").glob("*.md"))
    txt = "\n\n".join(p.read_text(encoding="utf-8").strip() for p in parts)
    vis = "## 6. Trực quan\n\nXem `VISUAL_SUMMARY_CP1.md` (trong zip, bản gốc ở `P4\\P7\\`): 14 hình ở `P4\\P7\\figures\\cp1\\`, mỗi hình kèm 2–3 dòng đọc hình."
    txt = txt.replace("<<VISUAL>>", vis)
    (CK / "CP1_REPORT.md").write_text(txt + "\n", encoding="utf-8")
    print("report", len(txt), "chars")


def zip_():
    stamp = time.strftime("%Y%m%d-%H%M")
    out = CK / f"CP1_{stamp}.zip"
    files = []
    add = lambda p, arc: files.append((Path(p), arc))
    for f in ("CP1_REPORT.md", "RUN_STATUS.md", "CP1_STATE.json", "env_cp1.txt", "label_stats_v2.csv", "power_MDE_v3.csv", "seed_variance_cp1.csv"):
        add(CK / f, f)
    for f in ("VISUAL_SUMMARY_CP1.md", "CHANGELOG.md", "tests_rules.md", "tests_e6.json", "gpu_progress.csv", "DECISIONS_appended.md", "TEST_LOG_appended.md",
              "gpu_status.txt", "g_cp1_log.txt", "repro\\repro_check.json"):
        if (P7 / f).exists():
            add(P7 / f, f.replace("\\", "/"))
    for p in sorted((P7 / "figures" / "cp1").glob("*.png")):
        add(p, f"figures/cp1/{p.name}")
    for p in sorted((P7 / "tools").glob("*")):
        if p.suffix in (".py", ".ps1", ".txt"):
            add(p, f"tools/{p.name}")
    for p in sorted((P7 / "eval").rglob("*.csv")):
        add(p, "eval/" + p.relative_to(P7 / "eval").as_posix())
    for p in sorted((P7 / "stats").rglob("*")):
        if p.is_file():
            add(p, "stats/" + p.relative_to(P7 / "stats").as_posix())
    for ds in ("FMB_v2", "M3FD_v2"):
        d = ROOT / "data" / ds
        for pat in ("night_labels_*.csv", "fmb_m3fd_overlap*.csv", "overlap_summary*.json", "eval_set.csv", "eval_set_summary.json", "night_model.json",
                    "night_v2.csv", "scene_clusters_*_v2.csv", "label_sample.csv", "label_stats_per_image.csv", "names.txt"):
            for p in sorted(d.glob(pat)):
                add(p, f"data/{ds}/{p.name}")
    for f in ("eval_speed.csv", "speed_result.json", "hf_kaist_richidubey_tree.txt", "hf_kaist_koif_tree.txt", "hf_r2t2_tree.txt", "newdom_watch.txt"):
        if (ROOT / "audit" / "cp1" / f).exists():
            add(ROOT / "audit" / "cp1" / f, f"audit_cp1/{f}")
    for f in ("labels_visual_FMB.txt", "labels_visual_M3FD.txt"):
        if (P7 / "tools" / f).exists():
            pass  # already under tools/
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p, arc in files:
            if p.exists():
                z.write(p, arc)
    mb = out.stat().st_size / 2**20
    print(out, f"{mb:.2f} MB", len(files), "files", "sha256", sha256(out))
    if mb > 25:
        print("WARNING > 25 MB")


if __name__ == "__main__":
    {"report": report, "zip": zip_}[sys.argv[1]]()
