"""CP0+ V14/V03: dataset inventory by DIRECTORY NAME only (depth <= 5) on every local drive, plus a text search in the
workspace .md/.csv/.json files for "Registered test domain", "acquired and evaluated", "R2T2". Read-only.
Out: checkpoints/data_inventory.csv, audit/v14_textsearch.txt"""
import csv, os, re, string, time
from pathlib import Path

KEYS = ["MSRS", "LLVIP", "KAIST", "VTUAV", "SegFly", "M3SVD", "Delft", "OSM", "Isaac", "R2T2", "FLIR", "M3FD", "FMB", "SegMiF",
        "TarDAL", "RGBT-CC", "SemanticRT", "DroneVehicle"]
pat = re.compile("|".join(re.escape(k) for k in KEYS), re.I)
SKIP = {"$recycle.bin", "system volume information", "windows", "program files", "program files (x86)", "programdata", "appdata",
        "site-packages", "node_modules", ".git", "__pycache__"}
rows = []
drives = [f"{d}:\\" for d in string.ascii_uppercase if os.path.exists(f"{d}:\\")]
t0 = time.time()
for drv in drives:
    stack = [(drv, 0)]
    while stack:
        d, depth = stack.pop()
        try:
            it = list(os.scandir(d))
        except OSError:
            continue
        for e in it:
            try:
                if not e.is_dir(follow_symlinks=False):
                    continue
            except OSError:
                continue
            nm = e.name
            if nm.lower() in SKIP or nm.lower().startswith(".venv") or nm.lower() == "venv":
                continue
            m = pat.search(nm)
            if m:
                try:
                    sub = list(os.scandir(e.path)); nf = sum(1 for x in sub if x.is_file()); nd = sum(1 for x in sub if x.is_dir())
                except OSError:
                    nf = nd = -1
                rows.append({"keyword": m.group(0), "path": e.path, "depth": depth + 1, "n_files_direct": nf, "n_subdirs": nd})
            if depth + 1 < 5:
                stack.append((e.path, depth + 1))
rows.sort(key=lambda r: (r["keyword"].lower(), r["path"].lower()))
with open(r"W:\RGB2Thermal\checkpoints\data_inventory.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["keyword", "path", "depth", "n_files_direct", "n_subdirs"]); w.writeheader(); w.writerows(rows)
# text search
needles = ["Registered test domain", "acquired and evaluated", "R2T2"]
hits = []
for dp, dns, fns in os.walk(r"W:\RGB2Thermal"):
    dns[:] = [x for x in dns if x.lower() not in SKIP and not x.lower().startswith(".venv")]
    for fn in fns:
        if fn.lower().endswith((".md", ".csv", ".json")):
            p = os.path.join(dp, fn)
            try:
                if os.path.getsize(p) > 20 * 2**20:
                    continue
                with open(p, encoding="utf-8", errors="replace") as fh:
                    for i, line in enumerate(fh, 1):
                        for nd in needles:
                            if nd.lower() in line.lower():
                                hits.append(f"{p}:{i}: [{nd}] {line.strip()[:300]}")
            except OSError:
                pass
Path(r"W:\RGB2Thermal\audit\v14_textsearch.txt").write_text("\n".join(hits), encoding="utf-8")
print(f"drives {drives}; {len(rows)} dirs; {len(hits)} text hits; {time.time() - t0:.0f}s")
