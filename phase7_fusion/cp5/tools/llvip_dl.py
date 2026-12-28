"""CP5 Pha V.1: LLVIP test split from a pinned Hugging Face mirror WITHOUT downloading the whole 4.0 GB zip.
The official links (README bupt-ai-cz/LLVIP -> download_dataset.md) are Google Drive / Baidu only, so (prompt V.1) a HF mirror is
used, pinned to a commit: jsonhash/LLVIP @ ac1fd33a71b5b6290638800a724c323f99307152, file LLVIP.zip (LFS sha256 b3b55475...8b45,
identical to McCheng/LLVIP@e50976ad). The zip is read with HTTP Range requests (zipfile on a seekable range-reader): first only
the central directory (listing), then only the test members (visible/test, infrared/test, Annotations of test stems).
Every member's CRC32 is verified by zipfile on read; a SHA256 of every written file goes to audit/cp5/downloads.csv.
  list            -> audit/cp5/llvip_zip_listing.json (name, size, compress_size, header_offset, crc)
  fetch [--max-gb 5]  -> G:/RGB2Thermal_dl/LLVIP/<zip path>  (only test members; resumable; refuses names with '..' or absolute)
"""
import argparse, csv, hashlib, io, json, sys, time, urllib.request, zipfile
from pathlib import Path, PurePosixPath
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
from cp5_common import ROOT, AUD, now

REPO, COMMIT, FILE = "jsonhash/LLVIP", "ac1fd33a71b5b6290638800a724c323f99307152", "LLVIP.zip"
URL = f"https://huggingface.co/datasets/{REPO}/resolve/{COMMIT}/{FILE}"
SIZE = 4003858172
LFS = "b3b55475c093ac54663c467859eb31a82b840b53a7196ad1887cb547e4518b45"
DL = Path(r"G:\RGB2Thermal_dl\LLVIP")
LIST = AUD / "llvip_zip_listing.json"
UA = {"User-Agent": "python-urllib/3 (research data client)"}
STATS = {"requests": 0, "bytes": 0}


class RangeFile(io.RawIOBase):
    def __init__(self, url, size):
        self.url, self.size, self.pos = url, size, 0

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else (self.pos + off if whence == 1 else self.size + off)
        return self.pos

    def readinto(self, b):
        if self.pos >= self.size:
            return 0
        end = min(self.pos + len(b), self.size) - 1
        for attempt in range(6):
            try:
                req = urllib.request.Request(self.url, headers={**UA, "Range": f"bytes={self.pos}-{end}"})
                with urllib.request.urlopen(req, timeout=120) as r:
                    if r.status != 206:
                        raise IOError(f"HTTP {r.status} (no range support)")
                    data = r.read()
                break
            except Exception as e:  # noqa: BLE001
                if attempt == 5:
                    raise
                print("retry", attempt, e, flush=True); time.sleep(5 * (attempt + 1))
        n = len(data); b[:n] = data; self.pos += n
        STATS["requests"] += 1; STATS["bytes"] += n
        return n


def open_zip(buf=1 << 20):
    return zipfile.ZipFile(io.BufferedReader(RangeFile(URL, SIZE), buffer_size=buf))


def is_test_member(n, test_stems):
    p = PurePosixPath(n)
    parts = [x.lower() for x in p.parts]
    if p.suffix.lower() not in (".jpg", ".png", ".xml"):
        return False
    if "test" in parts[:-1] and ("visible" in parts or "infrared" in parts):
        return True
    return "annotations" in parts and p.stem in test_stems


def safe(n):
    p = PurePosixPath(n)
    return not p.is_absolute() and ".." not in p.parts and ":" not in n


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--max-gb", type=float, default=5.0)
    a = ap.parse_args()
    if a.cmd == "list":
        z = open_zip(1 << 16)
        info = [{"name": i.filename, "size": i.file_size, "csize": i.compress_size, "off": i.header_offset, "crc": i.CRC} for i in z.infolist()]
        AUD.mkdir(parents=True, exist_ok=True)
        LIST.write_text(json.dumps({"repo": REPO, "commit": COMMIT, "file": FILE, "lfs_sha256": LFS, "size": SIZE, "time": now(),
                                    "members": info}), encoding="utf-8")
        tops = {}
        for i in info:
            k = "/".join(i["name"].split("/")[:3]); tops.setdefault(k, [0, 0]); tops[k][0] += 1; tops[k][1] += i["csize"]
        for k, (c, s) in sorted(tops.items()):
            print(f"{k:45s} {c:6d} {s / 2**20:9.1f} MB")
        print("listing", len(info), "members; requests", STATS)
    elif a.cmd == "fetch":
        L = json.loads(LIST.read_text(encoding="utf-8"))
        mem = L["members"]
        test_stems = {PurePosixPath(m["name"]).stem for m in mem
                      if "test" in [x.lower() for x in PurePosixPath(m["name"]).parts[:-1]] and "visible" in m["name"].lower()}
        sel = sorted([m for m in mem if is_test_member(m["name"], test_stems)], key=lambda m: m["off"])
        assert all(safe(m["name"]) for m in sel)
        tot = sum(m["csize"] for m in sel)
        print("test stems", len(test_stems), "members", len(sel), f"{tot / 2**30:.3f} GB compressed")
        assert tot <= a.max_gb * 2**30, "over the 5 GB cap"
        z = open_zip(4 << 20)
        rows = []; t0 = time.time()
        for k, m in enumerate(sel):
            out = DL / Path(*PurePosixPath(m["name"]).parts)
            if out.exists() and out.stat().st_size == m["size"]:
                data = out.read_bytes()
            else:
                data = z.read(m["name"])   # CRC32 checked by zipfile
                out.parent.mkdir(parents=True, exist_ok=True); out.write_bytes(data)
            rows.append({"time": now(), "source": f"hf:{REPO}@{COMMIT}:{FILE}::{m['name']}", "path": str(out), "bytes": len(data),
                         "sha256": hashlib.sha256(data).hexdigest(), "crc32": f"{m['crc']:08x}"})
            if k % 500 == 0:
                print(now(), k, "/", len(sel), STATS, f"{time.time() - t0:.0f}s", flush=True)
        f = AUD / "llvip_files.csv"
        with open(f, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
        print("fetched", len(rows), "files", sum(r["bytes"] for r in rows) / 2**20, "MB on disk; HTTP", STATS, "->", f)
