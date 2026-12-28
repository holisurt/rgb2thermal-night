"""CP0-finish step 1: snapshot (pre-resume) or check (post-resume) the TherA-B s44 dir. New file; read-only on images.
usage: s44_snapshot.py snap OUT.csv | check SNAP.csv RECOVERY_VERIFY.csv OUT.csv"""
import csv, hashlib, os, sys, datetime as dt
from pathlib import Path
from PIL import Image
D = Path(r"W:\RGB2Thermal\P4\P5\runs\thera_vlm4b_night_darkinit_clean98_s44")
NAMES = [l.strip() for l in open(r"W:\RGB2Thermal\audit\gpu_tmp\clean98_names.txt", encoding="utf-8-sig") if l.strip()]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def mt(p):
    return dt.datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S")


def verify(p):
    try:
        with Image.open(p) as im: im.verify()
        with Image.open(p) as im: im.load()
        return "ok"
    except Exception as e:
        return f"corrupt:{type(e).__name__}"


if sys.argv[1] == "snap":
    with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["image", "bytes", "mtime", "sha256"])
        for p in sorted(D.glob("*.png")):
            w.writerow([p.name, p.stat().st_size, mt(p), sha(p)])
    print("snap", len(list(D.glob("*.png"))))
else:
    snap = {r["image"]: r for r in csv.DictReader(open(sys.argv[2], encoding="utf-8-sig"))}
    rec = {r["image"]: r for r in csv.DictReader(open(sys.argv[3], encoding="utf-8-sig")) if r["model"] == "TherA-B" and r["seed"] == "44"}
    rows = []; n_ok = n_old_same = 0
    for n in NAMES:
        p = D / n
        if not p.exists():
            rows.append([n, "missing", "", "", "", "", "", ""]); continue
        v = verify(p); n_ok += v == "ok"
        old = n in snap
        same = ""
        if old:
            same = (sha(p) == snap[n]["sha256"] and mt(p) == snap[n]["mtime"] and mt(p) == rec.get(n, {}).get("mtime") and str(p.stat().st_size) == rec.get(n, {}).get("bytes"))
            n_old_same += bool(same)
        rows.append([n, "old" if old else "new", p.stat().st_size, mt(p), sha(p), v, same, rec.get(n, {}).get("mtime", "")])
    with open(sys.argv[4], "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["image", "origin", "bytes", "mtime", "sha256", "verify", "old_unchanged(sha+mtime+size vs pre-snapshot & recovery)", "recovery_mtime"]); w.writerows(rows)
    print(f"found={sum(1 for r in rows if r[1] != 'missing')}/98 verify_ok={n_ok} old={len(snap)} old_unchanged={n_old_same}")
