#!/usr/bin/env python
"""Download the third-party weights at the revisions used in the project (native Windows / Linux; same repos and
revisions as docker/scripts/download_weights.sh). All repos are public: no HF token needed.

  <dest>/TherA          HF donkeymouse/TherA @ f06978ac (MIT)  model.pt, merged_models/, TherA_VLM/, stable-diffusion/,
                        palettes/ (NIGHT.pt)                                10.4 GB (unet_ema.pt, 3.4 GB, is skipped)
  <dest>/llava-v1.5-7b  HF liuhaotian/llava-v1.5-7b @ 4481d27  (FV only)   13.6 GB
  $HF_HOME/hub          HF openai/clip-vit-large-patch14-336 @ ce19dc9 (FV only; vision tower that LLaVA loads by
                        name from the HF cache)                              1.7 GB (PyTorch weights + configs only)

  python scripts/download_weights.py                       # everything -> weights/  (about 25.7 GB)
  python scripts/download_weights.py --no-vlm              # F only: TherA            (about 10.4 GB)
  python scripts/download_weights.py --dest D:/weights     # then set WEIGHTS_ROOT=D:/weights

  python scripts/download_weights.py --verify             # also re-hash every file against the Hub (SHA256 / git blob id)

Needs huggingface_hub (in the TherA env). Re-running skips files that are already complete (checked by the Hub's file
metadata only; --verify re-hashes the contents).
The project LoRA (GitHub release) is downloaded separately: scripts/download_checkpoints.py.
"""
import argparse, fnmatch, hashlib, sys, time
from pathlib import Path

THERA = ("donkeymouse/TherA", "f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8")
LLAVA = ("liuhaotian/llava-v1.5-7b", "4481d270cc22fd5c4d1bb5df129622006ccd9234")
CLIP = ("openai/clip-vit-large-patch14-336", "ce19dc912ca5cd21c8a653c79e251e808ccabcd1")
THERA_IGNORE = ["unet_ema.pt"]
CLIP_ALLOW = ["*.json", "*.txt", "pytorch_model.bin"]


def verify(repo, rev, folder, allow=None, ignore=None):
    """Re-hash every local file of `repo`@`rev` in `folder` against the Hub's metadata: sha256 for LFS files,
    git blob sha1 for small files. Returns the number of missing / mismatching files."""
    from huggingface_hub import HfApi
    info = HfApi().model_info(repo, revision=rev, files_metadata=True)
    bad = n = 0; t = time.time()
    for s in info.siblings:
        f = s.rfilename
        if (allow and not any(fnmatch.fnmatch(f, p) for p in allow)) or (ignore and any(fnmatch.fnmatch(f, p) for p in ignore)):
            continue
        p = Path(folder) / f
        if not p.is_file():
            print(f"  MISSING   {f}"); bad += 1; continue
        if s.lfs:
            h = hashlib.sha256()
            with open(p, "rb") as fh:
                for c in iter(lambda: fh.read(1 << 24), b""): h.update(c)
            ok = h.hexdigest() == s.lfs.sha256
        else:
            data = p.read_bytes()
            ok = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() == s.blob_id
        n += 1
        if not ok:
            print(f"  MISMATCH  {f}"); bad += 1
    print(f"  verify {repo}@{rev[:7]}: {n} files hashed, {bad} bad ({time.time() - t:.0f} s)", flush=True)
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dest", default=str(Path(__file__).resolve().parents[1] / "weights"))
    ap.add_argument("--no-vlm", action="store_true", help="skip LLaVA + CLIP (only needed for FV / VLM features)")
    ap.add_argument("--verify", action="store_true", help="afterwards re-hash every file against the Hub's SHA256 / "
                    "git blob id (reads every file once: 25 s for all 25.7 GB on an NVMe SSD, several minutes on a hard disk)")
    a = ap.parse_args()
    from huggingface_hub import snapshot_download
    dest = Path(a.dest); dest.mkdir(parents=True, exist_ok=True); t = time.time()
    p = snapshot_download(THERA[0], revision=THERA[1], local_dir=str(dest / "TherA"), ignore_patterns=THERA_IGNORE)
    print(f"TherA        -> {p}  ({time.time() - t:.0f} s)", flush=True)
    bad = verify(*THERA, p, ignore=THERA_IGNORE) if a.verify else 0
    if not a.no_vlm:
        p = snapshot_download(LLAVA[0], revision=LLAVA[1], local_dir=str(dest / "llava-v1.5-7b"))
        print(f"LLaVA-1.5-7b -> {p}  ({time.time() - t:.0f} s)", flush=True)
        bad += verify(*LLAVA, p) if a.verify else 0
        # the HF cache (HF_HOME), not --dest: LLaVA's config names the vision tower "openai/clip-vit-large-patch14-336"
        p = snapshot_download(CLIP[0], revision=CLIP[1], allow_patterns=CLIP_ALLOW)
        print(f"CLIP-336     -> {p}  ({time.time() - t:.0f} s)", flush=True)
        bad += verify(*CLIP, p, allow=CLIP_ALLOW) if a.verify else 0
    print(f"done in {time.time() - t:.0f} s.  Set WEIGHTS_ROOT={dest}" + (f"  (verify: {bad} bad files)" if a.verify else ""))
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
