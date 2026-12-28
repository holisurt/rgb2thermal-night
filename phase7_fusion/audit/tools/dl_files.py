"""CP0+ D1: download single Google Drive files one by one (gdown), with free-space checks, one retry after 10 min,
and provenance rows (url, time, size, sha256) appended to W:\\RGB2Thermal\\checkpoints\\dl_provenance.csv.
Never deletes anything."""
import csv, hashlib, shutil, sys, time
from pathlib import Path
import gdown

JOBS = [  # (set, file id, file name, source folder url)
    ("FMB", "1AamLVgMG5JCkhUOZi-xKTymZXCNklnaq", "test.zip", "https://drive.google.com/drive/folders/1T_jVi80tjgyHTQDpn-TjfySyW4CK1LlF"),
    ("FMB", "1nk2R2yZ05SDe2lDpsk2D5RAngMBPUPsB", "train.zip", "https://drive.google.com/drive/folders/1T_jVi80tjgyHTQDpn-TjfySyW4CK1LlF"),
    ("M3FD", "1C8kkYkj1Xls6UtvJ4h6UajiPcvaQ7eeI", "M3FD_Detection.zip", "https://drive.google.com/drive/folders/1H-oO7bgRuVFYDcMGvxstT1nmy0WF_Y_6"),
]
ROOT = Path(r"G:\RGB2Thermal_dl")
PROV = Path(r"W:\RGB2Thermal\checkpoints\dl_provenance.csv")
STATUS = Path(r"W:\RGB2Thermal\audit\dl_status.txt")


def free_gb(p):
    return shutil.disk_usage(p).free / 2**30


def log(msg):
    line = f"{time.strftime('%Y-%m-%dT%H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(STATUS, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def main():
    if not PROV.exists():
        PROV.write_text("set,file,file_url,folder_url,downloaded_at,size_bytes,sha256,status\n", encoding="utf-8")
    for s, fid, name, folder in JOBS:
        out = ROOT / s / name
        url = f"https://drive.google.com/uc?id={fid}"
        if out.exists():
            log(f"{s}/{name} exists, not re-downloading")
            continue
        ok = False
        for attempt in (1, 2):
            g, w = free_gb(ROOT), free_gb("W:\\")
            log(f"{s}/{name} attempt {attempt}: free G={g:.1f} GB W={w:.1f} GB")
            if g < 20 or w < 10:
                log(f"{s}/{name} SKIP: not enough free space"); break
            try:
                r = gdown.download(id=fid, output=str(out), quiet=False)
                ok = bool(r) and out.exists()
            except Exception as e:  # noqa
                log(f"{s}/{name} ERROR {e!r}"[:400]); ok = False
            if ok:
                break
            if attempt == 1:
                log(f"{s}/{name} failed, waiting 10 min before the single retry")
                time.sleep(600)
        with open(PROV, "a", newline="", encoding="utf-8") as f:
            wr = csv.writer(f)
            if ok:
                wr.writerow([s, name, url, folder, time.strftime('%Y-%m-%dT%H:%M:%S'), out.stat().st_size, sha256(out), "ok"])
                log(f"{s}/{name} OK {out.stat().st_size} bytes")
            else:
                part = [p for p in out.parent.glob(name + "*") if p != out]
                wr.writerow([s, name, url, folder, time.strftime('%Y-%m-%dT%H:%M:%S'), "", "", "FAILED (manual: open folder_url in a browser)"])
                log(f"{s}/{name} FAILED; partial files left untouched: {[str(p) for p in part]}")
    log("ALL DONE")


if __name__ == "__main__":
    main()
