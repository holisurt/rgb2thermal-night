"""CP4a 2.2 (approved by the user 14/12 20:15): in-distribution check frames from HF mirror richidubey kaist_train.
Rule (logged in CHANGELOG before selection, D30): set05 only (set03/set04 have no images in the mirror; set05 is the only night
set with lwir), candidates = frame ids with BOTH lwir and visible at the pinned commit; random.Random(0) shuffle of the sorted
candidate list; greedy accept if |id - accepted| >= 200 for every accepted frame; stop at 30 or when exhausted. Cap 15 MB on
listed sizes. Files -> G:/RGB2Thermal_dl/KAIST/train_night_check/ (hf_hub_download of the selected files only).
  list    : API listing of kaist_train/set05 at the pinned commit + commit history -> audit/cp4a/richidubey_set05_listing.json
  select  : -> audit/cp4a/train_night_selection.csv
  fetch   : download + audit/cp4a/downloads.csv (source, commit, path, bytes, sha256)
  build   : P4/P8/data/train_night/{rgb_tg (crop [64,0,576,512] native), rgb_full (full frame), gt256 (L, crop, 256 bicubic)}"""
import csv, json, random, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P8\tools")
from cp4a_common import ROOT, P8, AUD, sha256, now, changelog

REPO = "richidubey/KAIST-Multispectral-Pedestrian-Detection-Dataset"; PIN = "32b66ff"
DL = Path(r"G:\RGB2Thermal_dl\KAIST\train_night_check")
BOX = (64, 0, 576, 512); CAP_N, GAP, CAP_B = 30, 200, 15 * 2**20
OUTD = P8 / "data" / "train_night"


def files(i):
    return (f"kaist_train/set05/visible/I{i:05d}.jpg", f"kaist_train/set05/lwir/I{i:05d}.jpg")


def listing():
    from huggingface_hub import HfApi
    api = HfApi()
    commits = [{"id": c.commit_id, "title": c.title, "date": str(c.created_at)} for c in api.list_repo_commits(REPO, repo_type="dataset")]
    full = next(c["id"] for c in commits if c["id"].startswith(PIN))
    ent = {}
    for kind in ("visible", "lwir"):
        for e in api.list_repo_tree(REPO, path_in_repo=f"kaist_train/set05/{kind}", repo_type="dataset", revision=full):
            if getattr(e, "size", None) is not None:
                ent[e.path] = e.size
    AUD.mkdir(parents=True, exist_ok=True)
    (AUD / "richidubey_set05_listing.json").write_text(json.dumps({"repo": REPO, "revision": full, "commits": commits, "n_files": len(ent),
                                                                    "files": ent, "time": now()}, indent=0), encoding="utf-8")
    print("revision", full, "commits", len(commits), [c["id"][:7] + " " + c["date"][:10] for c in commits], "files", len(ent))


def select():
    L = json.loads((AUD / "richidubey_set05_listing.json").read_text(encoding="utf-8"))
    ids = sorted({int(Path(p).stem[1:]) for p in L["files"]})
    cand = [i for i in ids if all(f in L["files"] for f in files(i))]
    rng = random.Random(0); order = list(cand); rng.shuffle(order); sel = []
    for i in order:
        if all(abs(i - j) >= GAP for j in sel):
            sel.append(i)
        if len(sel) >= CAP_N:
            break
    sel.sort()
    tot = sum(L["files"][f] for i in sel for f in files(i))
    assert tot <= CAP_B, f"over cap {tot}"
    with open(AUD / "train_night_selection.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["stem", "frame", "bytes_listed"])
        for i in sel:
            w.writerow([f"set05_V000_I{i:05d}", i, sum(L["files"][x] for x in files(i))])
    print("candidates", len(cand), "selected", len(sel), "listed bytes", tot, sel)


def fetch():
    from huggingface_hub import hf_hub_download
    L = json.loads((AUD / "richidubey_set05_listing.json").read_text(encoding="utf-8"))
    rev = L["revision"]
    sel = [int(r["frame"]) for r in csv.DictReader(open(AUD / "train_night_selection.csv", encoding="utf-8"))]
    DL.mkdir(parents=True, exist_ok=True); rows = []
    for i in sel:
        for f in files(i):
            p = DL / f
            if not p.exists():
                hf_hub_download(REPO, f, repo_type="dataset", revision=rev, local_dir=str(DL))
            rows.append({"time": now(), "source": f"hf:{REPO}", "commit": rev, "path": f, "local": str(p), "bytes": p.stat().st_size,
                         "bytes_listed": L["files"][f], "sha256": sha256(p)})
    tot = sum(r["bytes"] for r in rows)
    assert tot <= CAP_B
    with open(AUD / "downloads.csv", "w", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print("files", len(rows), "bytes", tot, "size match", all(r["bytes"] == r["bytes_listed"] for r in rows))


def build():
    from PIL import Image
    import numpy as np
    sel = [int(r["frame"]) for r in csv.DictReader(open(AUD / "train_night_selection.csv", encoding="utf-8"))]
    for sub in ("rgb_tg", "rgb_full", "gt256"):
        (OUTD / sub).mkdir(parents=True, exist_ok=True)
    rows = []
    for i in sel:
        fv, fl = (DL / f for f in files(i)); s = f"set05_V000_I{i:05d}"
        with Image.open(fv) as im:
            rgb = im.convert("RGB")
        assert rgb.size == (640, 512), rgb.size
        rgb.crop(BOX).save(OUTD / "rgb_tg" / f"{s}.png"); rgb.save(OUTD / "rgb_full" / f"{s}.png")
        with Image.open(fl) as im:
            g = np.asarray(im.convert("L").crop(BOX).resize((256, 256), Image.BICUBIC), dtype=np.uint8)
        Image.fromarray(g).save(OUTD / "gt256" / f"{s}.png")
        rows.append({"file": f"{s}.png", "id": s, "cluster": s, "sha256_rgb": sha256(fv), "sha256_ir": sha256(fl),
                     "Ymean_rgb": float(np.asarray(rgb.convert("L"), np.float64).mean())})
    with open(OUTD / "eval_set.csv", "w", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (OUTD / "names.txt").write_text("\n".join(r["file"] for r in rows) + "\n", encoding="utf-8")
    print("built", len(rows), "median Y", float(np.median([r["Ymean_rgb"] for r in rows])))


if __name__ == "__main__":
    {"list": listing, "select": select, "fetch": fetch, "build": build}[sys.argv[1]]()
