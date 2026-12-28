"""CP2 packaging (new file): assemble checkpoints/CP2_REPORT.md from P4/P7/report_parts_cp2/*.md and build
checkpoints/CP2_<YYYYMMDD-HHMM>.zip (<= 25 MB; no dataset / generated images; only new CP2 results). usage: cp2_pack.py report | zip"""
import sys, zipfile, time
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT, sha256
P7 = ROOT / "P4" / "P7"; CK = ROOT / "checkpoints"
CP2_TOOLS = ["cp2_common.py", "cp2_phase0.py", "cp2_eval.py", "cp2_worker.ps1", "cp2_mech.py", "cp2_stats.py", "cp2_tables.py", "cp2_figs.py",
             "cp2_pack.py", "cp2_parts.py", "cp2_watch.ps1", "g_cp2_tail.ps1", "g_cp2_queue.ps1", "tg_run_cp2.py", "k_annot_search.py"]


def report():
    parts = sorted((P7 / "report_parts_cp2").glob("*.md"))
    txt = "\n\n".join(p.read_text(encoding="utf-8").strip() for p in parts)
    import re
    left = re.findall(r"<<[A-Z_]+>>|<điền[^>]*>", txt)
    (CK / "CP2_REPORT.md").write_text(txt + "\n", encoding="utf-8")
    print("report", len(txt), "chars; placeholders left:", left)


def zip_():
    stamp = time.strftime("%Y%m%d-%H%M")
    out = CK / f"CP2_{stamp}.zip"
    files = []
    add = lambda p, arc: files.append((Path(p), arc))
    for f in ("CP2_REPORT.md", "RUN_STATUS.md", "CP2_STATE.json", "env_cp2.txt"):
        add(CK / f, f)
    for f in ("VISUAL_SUMMARY_CP2.md", "CHANGELOG.md", "gpu_progress_cp2.csv", "DECISIONS_appended_cp2.md", "TEST_LOG_appended_cp2.md",
              "gpu_status_cp2.txt", "gpu_status_cp2_tail.txt", "g_cp2_log.txt", "kaist_annot_search.md", "repro\\cp2\\repro_check.json"):
        if (P7 / f).exists():
            add(P7 / f, f.replace("\\", "/"))
    add(P7 / "stats_cp2" / "report_tables_cp2.md", "report_tables_cp2.md")
    for p in sorted((P7 / "figures" / "cp2").glob("*.png")):
        add(p, f"figures/cp2/{p.name}")
    for n in CP2_TOOLS:
        add(P7 / "tools" / n, f"tools/{n}")
    for p in sorted((P7 / "eval_cp2").rglob("*.csv")):
        add(p, "eval_cp2/" + p.relative_to(P7 / "eval_cp2").as_posix())
    for p in sorted((P7 / "stats_cp2").rglob("*.csv")):
        add(p, "stats_cp2/" + p.relative_to(P7 / "stats_cp2").as_posix())
    for p in sorted((P7 / "stats" / "msrs").glob("mech_*.csv")) + sorted((P7 / "stats" / "msrs" / "mech_parts").glob("*.csv")):
        add(p, "stats/msrs/" + p.relative_to(P7 / "stats" / "msrs").as_posix())
    for p in sorted((ROOT / "audit" / "cp2").glob("*")):
        if p.is_file() and (p.name.startswith(("gh_", "hf_", "worker_"))):
            add(p, f"audit_cp2/{p.name}")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p, arc in files:
            if p.exists():
                z.write(p, arc)
            else:
                print("missing", p)
    mb = out.stat().st_size / 2**20
    print(out, f"{mb:.2f} MB", len(files), "files", "sha256", sha256(out))
    if mb > 25:
        print("WARNING > 25 MB")


if __name__ == "__main__":
    {"report": report, "zip": zip_}[sys.argv[1]]()
