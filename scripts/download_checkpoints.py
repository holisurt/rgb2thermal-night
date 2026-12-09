#!/usr/bin/env python
"""Download the night LoRA checkpoints from the GitHub release and verify their SHA256.

  python scripts/download_checkpoints.py                 # all files -> weights/lora/
  python scripts/download_checkpoints.py --only F-s0     # one checkpoint (+ config files)
  python scripts/download_checkpoints.py --dest /weights/lora
  python scripts/download_checkpoints.py --tag v0.6-night-lora   # an older release (same .safetensors)

Default release: v0.6.1 (latest). v0.6.1 has the same 4 .safetensors and lora_config.json as v0.6-night-lora; only
MODEL_CARD.md (and therefore SHA256SUMS.txt) changed.
Method: `gh release download` when the GitHub CLI is installed and logged in (needed while the repo / release is private),
otherwise plain HTTPS from github.com/<repo>/releases/download/<tag>/<file> (public releases only).
The .safetensors hashes are pinned below; the other files are checked against the release's SHA256SUMS.txt.
Existing files with the right hash are not downloaded again. Exit code 1 on any mismatch.
"""
import argparse, hashlib, shutil, subprocess, sys, tempfile, urllib.request
from pathlib import Path

REPO = "holisurt/rgb2thermal-night"
TAG = "v0.6.1"   # latest release; --tag selects another one
PINNED = {   # sha256 of the released .safetensors (= checkpoints/SHA256SUMS.txt)
    "thera-night-lora-F-s0.safetensors": "8b5531b6936f2e43952e174a201939ee49090c07873209119d7ba215c0b924e1",
    "thera-night-lora-F-s1.safetensors": "082382a91e3c5d4ed773546ac1ea76e9c06918ace11d02dbfa079d2aa45fe3ea",
    "thera-night-lora-F-s2.safetensors": "c20397bef79d468140ab8902c927d2683667db5a21f73a85974251ccffa4bae7",
    "thera-night-lora-B0-s6000.safetensors": "824ce0c295478bf92864421a19b16b8024887d253bd524997a221a9aa61eb2b6",
}
EXTRA = ["lora_config.json", "MODEL_CARD.md", "LICENSE-CreativeML-OpenRAIL-M.txt"]


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 22), b""): h.update(c)
    return h.hexdigest()


def fetch(name, dest, use_gh, tag=TAG):
    tmp = Path(tempfile.mkdtemp(prefix="ckpt_"))
    try:
        if use_gh:
            subprocess.run(["gh", "release", "download", tag, "--repo", REPO, "--pattern", name, "--dir", str(tmp), "--clobber"],
                           check=True)
        else:
            url = f"https://github.com/{REPO}/releases/download/{tag}/{name}"
            with urllib.request.urlopen(url) as r, open(tmp / name, "wb") as f:
                shutil.copyfileobj(r, f)
        shutil.move(str(tmp / name), str(dest / name))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dest", default=str(Path(__file__).resolve().parents[1] / "weights" / "lora"))
    ap.add_argument("--only", action="append", default=[], help="substring of a checkpoint name, e.g. F-s0 (repeatable)")
    ap.add_argument("--https", action="store_true", help="do not use the gh CLI even if available")
    ap.add_argument("--tag", default=TAG, help=f"release tag (default {TAG}; older: v0.6-night-lora)")
    a = ap.parse_args()
    dest = Path(a.dest); dest.mkdir(parents=True, exist_ok=True)
    use_gh = not a.https and shutil.which("gh") is not None \
        and subprocess.run(["gh", "auth", "status"], capture_output=True).returncode == 0
    print(f"release {REPO}@{a.tag} via {'gh' if use_gh else 'https'} -> {dest}")
    fetch("SHA256SUMS.txt", dest, use_gh, a.tag)
    sums = {}
    for line in (dest / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if line.strip():
            h, n = line.split(maxsplit=1); sums[n.lstrip("*").strip()] = h.lower()
    for n, h in PINNED.items():
        if sums.get(n) != h:
            print(f"ERROR SHA256SUMS.txt disagrees with the pinned hash for {n}"); sys.exit(1)
    ck = [n for n in PINNED if not a.only or any(s in n for s in a.only)]
    if not ck: print(f"no checkpoint matches {a.only}"); sys.exit(1)
    bad = []
    for n in ck + EXTRA:
        want = PINNED.get(n) or sums.get(n)
        p = dest / n
        if p.exists() and want and sha256(p) == want:
            print(f"ok (cached)  {n}"); continue
        fetch(n, dest, use_gh, a.tag)
        got = sha256(p)
        if want and got != want:
            bad.append(n); print(f"MISMATCH     {n}: {got} != {want}")
        else:
            print(f"ok           {n}  {got}")
    if bad: sys.exit(1)


if __name__ == "__main__":
    main()
