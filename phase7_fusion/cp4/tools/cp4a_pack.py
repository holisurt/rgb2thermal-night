"""CP4a phase 4: zip checkpoints/CP4a_<yyyymmdd-HHMM>.zip (<= 30 MB): report, v1 doc, stats CSV/JSON, figures (PNG), appended
registry text, CHANGELOG, RUN_STATUS, downloads.csv, GPU log, code. No data images (only P4/P8/figs/*.png)."""
import re, sys, time, zipfile
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P8\tools")
from cp4a_common import ROOT, P8, P7, AUD, CHANGELOG, RUN_STATUS, changelog, sha256, status

files = [P8 / "CP4a_REPORT.md", P8 / "v1_tg_preproc.md", P8 / "registry_appended.md", P8 / "env_cp4a.txt", P8 / "CP4a_STATE.json",
         P8 / "g_cp4a_log.txt", CHANGELOG, RUN_STATUS, ROOT / "checkpoints" / "DATA_PROVENANCE.md", P8 / "data" / "train_night" / "eval_set.csv"]
files += sorted((P8 / "v3").glob("*.csv")) + sorted((P8 / "v3").glob("*.json")) + sorted((P8 / "v3" / "feat").glob("*.csv"))
files += sorted((P8 / "v1").glob("*.json")) + sorted((P8 / "v1").rglob("per_*.csv")) + sorted((P8 / "figs").glob("*.png"))
files += sorted((P8 / "tools").glob("*.py")) + sorted((P8 / "tools").glob("*.ps1"))
files += [AUD / n for n in ("downloads.csv", "richidubey_set05_listing.json", "train_night_selection.csv")]
files = [f for f in files if f.exists()]
imgs = [f for f in files if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".tif", ".npy") and f.parent != P8 / "figs"]
assert not imgs, imgs
zp = ROOT / "checkpoints" / f"CP4a_{time.strftime('%Y%m%d-%H%M')}.zip"
assert not zp.exists()
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        z.write(f, f.relative_to(ROOT).as_posix())
with zipfile.ZipFile(zp) as z:
    assert z.testzip() is None
    blob = b"".join(z.read(n) for n in z.namelist() if not n.endswith(".png"))
hits = re.findall(rb"[A-Za-z0-9._%+-]+@(?!users\.noreply)[A-Za-z0-9.-]+\.[a-z]{2,}", blob)
sec = re.findall(rb"(?i)(hf_[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|api[_-]?key\s*[:=])", blob)
sz = zp.stat().st_size
assert sz <= 30 * 2**20
print(f"zip {zp} {len(files)} files {sz / 2**20:.2f} MB; email-like hits {sorted(set(hits))[:5]}; secret hits {len(sec)}")
print("sha256", sha256(zp))
changelog(f"checkpoints/{zp.name}", f"zip CP4a: {len(files)} file, {sz / 2**20:.2f} MB; không ảnh dữ liệu; kiểm email/secret: {len(set(hits))}/{len(sec)} hit; testzip OK",
          "CP4a Pha 4", "CP4a_REPORT.md", zp)
status(f"CP4a đóng gói: {zp.name} ({sz / 2**20:.2f} MB). V1 chưa chạy (SAC chặn TG); V3: H7 ĐẠT, H8 KHÔNG ĐẠT; τ* = 0,222.")
