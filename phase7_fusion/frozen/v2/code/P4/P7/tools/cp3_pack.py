"""CP3 packaging (new file): assemble checkpoints/CP3_REPORT.md from P4/P7/report_parts_cp3/*.md and build
checkpoints/CP3_<YYYYMMDD-HHMM>.zip (<= 30 MB; no dataset / generated images; only new CP3 results). usage: cp3_pack.py report | zip"""
import re, sys, time, zipfile
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT, sha256
P7 = ROOT / "P4" / "P7"; CK = ROOT / "checkpoints"
CP3_TOOLS = ["cp3_common.py", "cp3_phase0.py", "g_cp3_queue.ps1", "k_mlpd_cp3.py", "k_kaist_cp3.py", "e8_cp3.py", "cp3_eval.py", "cp3_worker.ps1",
             "cp3_auto.ps1", "cp3_kappa.py", "cp3_mech.py", "cp3_nearthr.py", "cp3_stats.py", "cp3_hyp.py", "cp3_final.py", "cp3_frozen.py",
             "cp3_register.py", "cp3_parts.py", "cp3_finalize.ps1", "cp3_pack.py"]


def report():
    parts = sorted((P7 / "report_parts_cp3").glob("*.md"))
    txt = "\n\n".join(p.read_text(encoding="utf-8").strip() for p in parts)
    left = re.findall(r"<<[A-Z0-9_]+>>", txt)
    (CK / "CP3_REPORT.md").write_text(txt + "\n", encoding="utf-8")
    print("report", len(txt), "chars;", len(parts), "parts; placeholders left:", left)


def zip_(with_pdf=True):
    stamp = time.strftime("%Y%m%d-%H%M")
    out = CK / f"CP3_{stamp}.zip"
    files = []
    add = lambda p, arc: files.append((Path(p), arc))
    for f in ("CP3_REPORT.md", "RUN_STATUS.md", "CP3_STATE.json", "env_cp3.txt"):
        add(CK / f, f)
    for f in ("CHANGELOG.md", "gpu_progress_cp3.csv", "DECISIONS_appended_cp3.md", "TEST_LOG_appended_cp3.md", "gpu_status_cp3.txt", "g_cp3_log.txt",
              "tests_e8_cp3.json", "repro\\cp3_tg\\repro_check.json", "repro\\cp3_thera\\repro_check.json"):
        if (P7 / f).exists():
            add(P7 / f, f.replace("\\", "/"))
    for p in sorted((P7 / "final").glob("*")):
        if p.is_file():
            add(p, f"final/{p.name}")
    for p in sorted((P7 / "final" / "figs").glob("*")):
        if p.suffix == ".png" or p.suffix == ".json" or (with_pdf and p.suffix == ".pdf"):
            add(p, f"final/figs/{p.name}")
    for p in sorted((P7 / "figures" / "cp3").glob("*")):
        if p.suffix in (".png",) or (with_pdf and p.suffix == ".pdf"):
            add(p, f"figures/cp3/{p.name}")
    for n in CP3_TOOLS:
        add(P7 / "tools" / n, f"tools/{n}")
    for p in sorted((P7 / "eval_cp3").rglob("*.csv")):
        add(p, "eval_cp3/" + p.relative_to(P7 / "eval_cp3").as_posix())
    for p in sorted((P7 / "stats_cp3").rglob("*")):
        if p.is_file() and p.suffix in (".csv", ".json"):
            add(p, "stats_cp3/" + p.relative_to(P7 / "stats_cp3").as_posix())
    for f in ("eval_set.csv", "eval_set_summary.json", "label_stats.csv", "label_stats_per_image.csv", "power_MDE.csv", "names.txt"):
        add(ROOT / "data" / "KAIST_v2" / f, f"data_KAIST_v2/{f}")
    for p in sorted((ROOT / "audit" / "cp3").glob("*")):
        if p.is_file() and (p.name.startswith(("gh_", "kaist_", "downloads", "worker_", "auto_log"))):
            add(p, f"audit_cp3/{p.name}")
    add(ROOT / "FROZEN" / "v2_draft" / "MANIFEST.sha256", "FROZEN_v2_draft/MANIFEST.sha256")
    add(ROOT / "FROZEN" / "v2_draft" / "FROZEN_LEDGER_v2_draft.md", "FROZEN_v2_draft/FROZEN_LEDGER_v2_draft.md")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p, arc in files:
            if p.exists():
                z.write(p, arc)
            else:
                print("missing", p)
    mb = out.stat().st_size / 2**20
    print(out, f"{mb:.2f} MB", len(files), "files", "sha256", sha256(out))
    if mb > 30:
        print("WARNING > 30 MB")


if __name__ == "__main__":
    if sys.argv[1] == "report":
        report()
    else:
        zip_(with_pdf=(len(sys.argv) < 3 or sys.argv[2] != "nopdf"))
