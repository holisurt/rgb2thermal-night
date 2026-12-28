"""CP4b phase 6: zip checkpoints/CP4b_<yyyymmdd-HHMM>.zip (<= 30 MB): report, new per_image/per_object, stats, figures (PNG), appended
registry text, CHANGELOG, RUN_STATUS, GPU log, downloads.csv, code. No data images (only P4/P8/figs/*.png). Final RUN_STATUS line."""
import re, sys, time, zipfile
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P8\tools")
from cp4a_common import ROOT, P8, AUD, CHANGELOG, RUN_STATUS, changelog, sha256, status

files = [P8 / "CP4b_REPORT.md", P8 / "v1_tg_preproc.md", P8 / "registry_appended_cp4b.md", P8 / "env_cp4a.txt", P8 / "g_cp4b_log.txt",
         P8 / "gpu_progress_cp4b.csv", P8 / "gpu_status_cp4b.txt", P8 / "repro" / "repro_check.json", CHANGELOG, RUN_STATUS,
         ROOT / "checkpoints" / "DATA_PROVENANCE.md", P8 / "v1" / "p0.json", P8 / "data" / "train_day" / "eval_set.csv",
         P8 / "data" / "train_night" / "eval_set.csv", AUD / "downloads.csv", AUD / "train_day_selection.csv", AUD / "sac_diag.md"]
files += sorted((P8 / "v1_eval").rglob("*.csv")) + sorted((P8 / "v1_eval").glob("*.json")) + sorted((P8 / "figs").glob("*.png"))
files += sorted((P8 / "tools").glob("*.py")) + sorted((P8 / "tools").glob("*.ps1"))
files += sorted(p for p in (P8 / "v1").rglob("_run_config.json")) + sorted(p for p in (P8 / "v1").rglob("_timing.csv"))
files = [f for f in dict.fromkeys(files) if f.exists()]
imgs = [f for f in files if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".tif", ".npy") and f.parent != P8 / "figs"]
assert not imgs, imgs
zp = ROOT / "checkpoints" / f"CP4b_{time.strftime('%Y%m%d-%H%M')}.zip"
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
changelog(f"checkpoints/{zp.name}", f"zip CP4b: {len(files)} file, {sz / 2**20:.2f} MB; không ảnh dữ liệu; kiểm email/secret {len(set(hits))}/{len(sec)} hit; testzip OK",
          "CP4b Pha 6", "CP4b_REPORT.md", zp)
status(f"CP4b đóng gói: {zp.name} ({sz / 2**20:.2f} MB). V1 = Nhánh A (pipeline đúng; TG14 yếu trên KAIST-N là giới hạn style/tổng quát hóa). Pha 4, 5 không chạy theo yêu cầu người dùng.")
with open(RUN_STATUS, "a", encoding="utf-8") as f:
    f.write(f"\n- **CP4b {time.strftime('%Y-%m-%dT%H:%M:%S')}**: Đã xong mọi job TG của CP4b. Người dùng có thể bật lại SAC.\n")
