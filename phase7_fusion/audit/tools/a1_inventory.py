"""CP0+ A1: read-only inventory of W:\\RGB2Thermal.
Outputs (checkpoints\\): tree.txt, filetype_stats.csv, large_dups.csv, run_dirs.csv, disk_free.txt (appends top-15 dirs).
"""
import csv, hashlib, os, shutil, sys, time
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(r"W:\RGB2Thermal")
OUT = Path(r"W:\RGB2Thermal\checkpoints")
IMG = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"}
OPAQUE = {".venv", "site-packages", ".git", "__pycache__", "node_modules"}


def walk():
    """Return dict dir -> (own files list[(name, size, ext)]), plus totals."""
    own = {}
    for dp, dns, fns in os.walk(ROOT):
        lst = []
        for fn in fns:
            p = os.path.join(dp, fn)
            try:
                st = os.stat(p)
            except OSError:
                continue
            lst.append((fn, st.st_size, os.path.splitext(fn)[1].lower(), st.st_mtime))
        own[dp] = lst
    return own


def main():
    t0 = time.time()
    own = walk()
    tot_size = defaultdict(int); tot_n = defaultdict(int); tot_ext = defaultdict(Counter)
    for d, lst in own.items():
        s = sum(x[1] for x in lst); n = len(lst); ec = Counter(x[2] for x in lst)
        p = Path(d)
        while True:
            k = str(p)
            tot_size[k] += s; tot_n[k] += n; tot_ext[k].update(ec)
            if p == ROOT or ROOT not in p.parents and p != ROOT:
                break
            p = p.parent
    # ---- tree.txt: directories to depth 4 with size; image dirs -> counts by extension
    lines = [f"# tree of {ROOT} (directories, depth <= 4; size = recursive; files counted by extension). {time.strftime('%Y-%m-%d %H:%M')}"]
    def gb(b): return f"{b/2**30:.2f} GB" if b >= 2**30 else f"{b/2**20:.1f} MB"
    def rec(d, depth):
        p = Path(d)
        rel = "." if p == ROOT else str(p.relative_to(ROOT))
        ec = tot_ext[d]
        top = ", ".join(f"{e or '(none)'}:{c}" for e, c in ec.most_common(4))
        lines.append(f"{'  ' * depth}{p.name if p != ROOT else rel}/  [{gb(tot_size[d])}, {tot_n[d]} files: {top}]")
        if depth >= 4 or p.name in OPAQUE:
            return
        try:
            subs = sorted(x for x in os.listdir(d) if os.path.isdir(os.path.join(d, x)))
        except OSError:
            return
        for s in subs:
            rec(os.path.join(d, s), depth + 1)
    rec(str(ROOT), 0)
    (OUT / "tree.txt").write_text("\n".join(lines), encoding="utf-8")
    # ---- filetype_stats.csv by level-2 dir
    with open(OUT / "filetype_stats.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["level2_dir", "ext", "n_files", "bytes"])
        agg = defaultdict(lambda: [0, 0])
        for d, lst in own.items():
            rel = Path(d).relative_to(ROOT).parts
            key = "\\".join(rel[:2]) if rel else "."
            for fn, sz, ext, _ in lst:
                a = agg[(key, ext or "(none)")]; a[0] += 1; a[1] += sz
        for (k, e), (n, b) in sorted(agg.items(), key=lambda kv: (-kv[1][1])):
            w.writerow([k, e, n, b])
    # ---- large_dups.csv: >20 MB, same size and same sha256 of first 4 MB
    by_size = defaultdict(list)
    for d, lst in own.items():
        for fn, sz, ext, _ in lst:
            if sz > 20 * 2**20:
                by_size[sz].append(os.path.join(d, fn))
    with open(OUT / "large_dups.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["group", "size_bytes", "sha256_first4MB", "path"])
        g = 0
        for sz, paths in sorted(by_size.items(), key=lambda kv: -kv[0]):
            if len(paths) < 2:
                continue
            hh = defaultdict(list)
            for p in paths:
                try:
                    with open(p, "rb") as fh:
                        hh[hashlib.sha256(fh.read(4 * 2**20)).hexdigest()].append(p)
                except OSError:
                    pass
            for h, ps in hh.items():
                if len(ps) > 1:
                    g += 1
                    for p in ps:
                        w.writerow([g, sz, h, p])
    # ---- disk_free.txt (append top-15 dirs at any depth below root, excluding root)
    with open(OUT / "disk_free.txt", "a", encoding="utf-8") as f:
        f.write("\n## 15 largest sub-directories of W:\\RGB2Thermal (any depth, recursive size; nested dirs overlap)\n")
        cand = [(s, d) for d, s in tot_size.items() if d != str(ROOT)]
        for s, d in sorted(cand, reverse=True)[:15]:
            f.write(f"{gb(s):>12}  {d}\n")
        f.write("\n## Top-level sub-directories of W:\\RGB2Thermal\n")
        for x in sorted(ROOT.iterdir()):
            if x.is_dir():
                f.write(f"{gb(tot_size[str(x)]):>12}  {x}\n")
    print(f"A1 inventory done in {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
