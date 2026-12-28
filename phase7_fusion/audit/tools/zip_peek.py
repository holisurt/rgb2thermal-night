"""CP0+ D2: summarize zip structure (dirs, ext counts, sample names, small text files) without extracting."""
import sys, zipfile
from collections import Counter
from pathlib import PurePosixPath

for zp in sys.argv[1:]:
    z = zipfile.ZipFile(zp)
    names = z.namelist()
    print(f"=== {zp}: {len(names)} entries, {sum(i.file_size for i in z.infolist())/2**30:.2f} GB uncompressed")
    dirs = Counter()
    for n in names:
        p = PurePosixPath(n)
        if n.endswith("/"):
            continue
        d = str(p.parent)
        dirs[(d, p.suffix.lower())] += 1
    for (d, e), c in sorted(dirs.items()):
        ex = next(n for n in names if str(PurePosixPath(n).parent) == d and PurePosixPath(n).suffix.lower() == e)
        print(f"  {d} [{e}] {c}  e.g. {PurePosixPath(ex).name}")
    for n in names:
        if PurePosixPath(n).suffix.lower() in (".txt", ".md", ".json", ".csv", ".yaml", ".yml", ".names") and z.getinfo(n).file_size < 20000:
            print(f"  --- text file {n} ({z.getinfo(n).file_size} B):")
            print("     " + z.read(n).decode("utf-8", "replace")[:1500].replace("\n", "\n     "))
