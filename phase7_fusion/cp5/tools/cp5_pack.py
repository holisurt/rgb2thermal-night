"""CP5 packaging. No data images (only figures in P4/P9/figs); CSV/JSON/MD/code/logs. Email / secret scan, testzip, size cap.
  v2       -> checkpoints/CP5_V2_<yyyymmdd-HHMM>.zip (<= 15 MB)
  status   -> checkpoints/CP5_status_<...>.zip (<= 5 MB): RUN_STATUS, seed_inventory.csv, gpu_progress_cp5.csv, stats so far
  final    -> checkpoints/CP5_<...>.zip (<= 40 MB)   [--partial -> CP5_partial_<...>.zip]"""
import re, sys, time, zipfile
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
from cp5_common import ROOT, P9, AUD, CHANGELOG, RUN_STATUS, changelog, sha256, status

CK = ROOT / "checkpoints"
COMMON = [CHANGELOG, RUN_STATUS, P9 / "registry_appended_cp5.md", P9 / "seed_inventory.csv", P9 / "g_cp5_log.txt", P9 / "gpu_progress_cp5.csv",
          P9 / "gpu_status_cp5.txt", AUD / "auto_log.txt"] + sorted(P9.glob("env_cp5*.txt"))


def collect(kind):
    f = list(COMMON)
    if kind in ("v2", "final", "partial"):
        f += [P9 / "V2_REPORT.md", AUD / "downloads.csv", AUD / "llvip_files.csv", AUD / "llvip_selection.csv", AUD / "llvip_selection.json",
              AUD / "llvip_zip_listing.json", CK / "DATA_PROVENANCE.md"]
        f += [ROOT / "data" / "LLVIP_v2" / n for n in ("eval_set.csv", "eval_set_summary.json", "label_stats.csv", "label_stats_per_image.csv", "power_MDE.csv", "names.txt")]
        f += sorted((P9 / "v2").glob("*")) + sorted((P9 / "repro").rglob("repro_check.json"))
        for t in ("llvipN", "llvipN10"):
            f += sorted((P9 / "stats" / t).glob("*.csv")) + sorted((P9 / "eval" / t).rglob("*.csv"))
        f += sorted((P9 / "stats" / "mech" / "llvipN").glob("*.csv")) + sorted((P9 / "v3" / "feat").glob("llvipN_*.csv"))
        f += [P9 / "figs" / n for n in ("llvip_contact.png", "F_qual_llvip.png", "F_qual_llvip.pdf", "F_qual_llvip_pick.json")]
        f += sorted((P9 / "tools").glob("*.py")) + sorted((P9 / "tools").glob("*.ps1"))
    if kind == "status":
        f += sorted((P9 / "stats").rglob("*.csv"))
        f = [x for x in f if "units_s" not in x.name]
    if kind in ("final", "partial"):
        f += [P9 / "CP5_REPORT.md", P9 / "CP5_MATERIAL_INDEX.md", P9 / "TG_STYLE_MAP.md"] + sorted((P9 / "final").glob("*")) + sorted((P9 / "stats").rglob("*.csv")) + sorted((P9 / "v3").rglob("*"))
        f += sorted((P9 / "figs").glob("*.png")) + sorted((P9 / "figs").glob("*.pdf")) + sorted((P9 / "figs").glob("*.json"))
        v3d = ROOT / "FROZEN" / "v3_draft"
        f += [v3d / n for n in ("FROZEN_LEDGER_v3_draft.md", "MANIFEST.sha256", "README_v3_draft.md")]
    seen, out = set(), []
    for x in f:
        if x.exists() and x.is_file() and x not in seen:
            seen.add(x); out.append(x)
    return out


def pack(kind):
    cap = {"v2": 15, "status": 5, "final": 40, "partial": 40}[kind]
    name = {"v2": "CP5_V2", "status": "CP5_status", "final": "CP5", "partial": "CP5_partial"}[kind]
    files = collect(kind)
    bad = [x for x in files if x.suffix.lower() in (".png", ".jpg", ".jpeg", ".tif", ".npy", ".pt") and x.parent != P9 / "figs"]
    assert not bad, bad
    zp = CK / f"{name}_{time.strftime('%Y%m%d-%H%M')}.zip"
    assert not zp.exists()
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for x in files:
            z.write(x, x.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(zp) as z:
        assert z.testzip() is None
        blob = b"".join(z.read(n) for n in z.namelist() if not n.endswith((".png", ".pdf")))
    hits = sorted(set(re.findall(rb"[A-Za-z0-9._%+-]+@(?!users\.noreply)[A-Za-z0-9.-]+\.[a-z]{2,}", blob)))
    sec = re.findall(rb"(?i)(hf_[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|api[_-]?key\s*[:=])", blob)
    sz = zp.stat().st_size
    print(f"zip {zp} {len(files)} files {sz / 2**20:.2f} MB; email-like {hits[:5]}; secret {len(sec)}; sha256 {sha256(zp)}")
    assert sz <= cap * 2**20, f"over {cap} MB"
    changelog(f"checkpoints/{zp.name}", f"zip {name}: {len(files)} file, {sz / 2**20:.2f} MB; không ảnh dữ liệu (chỉ hình); kiểm email/secret {len(hits)}/{len(sec)} hit; testzip OK",
              f"CP5 đóng gói {kind}", "CP5", zp)
    status(f"Đóng gói {zp.name} ({sz / 2**20:.2f} MB, {len(files)} file).")
    return zp


if __name__ == "__main__":
    pack(sys.argv[1])
