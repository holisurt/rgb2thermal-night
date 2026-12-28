"""CP0+ A1: run_dirs.csv for every directory directly under P4\\runs, P4\\P5\\runs, P4\\P6\\runs (and nested run dirs that hold
images one level deeper, e.g. P6\\runs\\E7\\select_4000). Read-only; PIL.verify on every image."""
import csv, datetime as dt, os, sys
from pathlib import Path
from PIL import Image

IMG = {".png", ".jpg", ".jpeg"}
RUNS = [Path(r"W:\RGB2Thermal\P4\runs"), Path(r"W:\RGB2Thermal\P4\P5\runs"), Path(r"W:\RGB2Thermal\P4\P6\runs")]
OUT = Path(r"W:\RGB2Thermal\checkpoints\run_dirs.csv")


def scan(d):
    files = [p for p in d.iterdir() if p.is_file()]
    imgs = sorted(p for p in files if p.suffix.lower() in IMG)
    bad = 0
    for p in imgs:
        try:
            with Image.open(p) as im:
                im.verify()
        except Exception:
            bad += 1
    res = set()
    for p in imgs[:: max(1, len(imgs) // 5)][:5]:
        try:
            with Image.open(p) as im:
                res.add(f"{im.size[0]}x{im.size[1]}")
        except Exception:
            res.add("ERR")
    logs = [p.name for p in files if p.suffix.lower() in {".json", ".log", ".txt", ".csv", ".yaml", ".yml"}]
    ctime = dt.datetime.fromtimestamp(os.stat(d).st_ctime).strftime("%Y-%m-%d %H:%M")
    mtime = dt.datetime.fromtimestamp(max([os.stat(p).st_mtime for p in files] or [os.stat(d).st_mtime])).strftime("%Y-%m-%d %H:%M")
    return len(imgs), "|".join(sorted(res)), bad, ";".join(logs[:8]), ctime, mtime


def main():
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["run_dir", "n_images", "resolutions_sample5", "n_corrupt_PIL_verify", "log_config_files", "created", "last_file_mtime"])
        for r in RUNS:
            if not r.exists():
                w.writerow([str(r), "", "", "", "RUNS DIR NOT FOUND", "", ""]); continue
            stack = sorted(x for x in r.iterdir() if x.is_dir())
            while stack:
                d = stack.pop(0)
                row = scan(d)
                w.writerow([str(d), *row])
                if row[0] == 0:   # descend one or more levels for nested layouts (pred/, select_xxxx/)
                    stack[0:0] = sorted(x for x in d.iterdir() if x.is_dir())
                f.flush()
    print("run_dirs done", flush=True)


if __name__ == "__main__":
    main()
