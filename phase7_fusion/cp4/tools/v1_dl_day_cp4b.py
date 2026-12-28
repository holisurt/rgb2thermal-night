"""CP4b Pha 2.2 (approved within the 15 MB KAIST-train budget of 14/12 20:15): 10 day pairs from kaist_train/set00, HF mirror
richidubey at the pinned commit 32b66ff. Rule (CHANGELOG before selection): candidates = (video, frame) with BOTH visible and lwir
in set00/VXXX at the pinned commit; random.Random(0) shuffle of the sorted candidate list; greedy accept if no accepted frame of the
SAME video is closer than 200 frame ids; stop at 10. Cap 11 MB on listed sizes.
  list | select | fetch | build   (outputs as v1_dl_cp4a.py; build -> P4/P8/data/train_day/{rgb_tg, rgb_full, gt256})"""
import csv, json, random, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P8\tools")
from cp4a_common import P8, AUD, sha256, now

REPO = "richidubey/KAIST-Multispectral-Pedestrian-Detection-Dataset"; PIN = "32b66fff6c174a93a9d220fc67709003c89721dd"
DL = Path(r"G:\RGB2Thermal_dl\KAIST\train_day_check")
BOX = (64, 0, 576, 512); CAP_N, GAP, CAP_B = 10, 200, 11 * 2**20
OUTD = P8 / "data" / "train_day"; LST = AUD / "richidubey_set00_listing.json"; SEL = AUD / "train_day_selection.csv"


def files(v, i):
    return (f"kaist_train/set00/{v}/visible/I{i:05d}.jpg", f"kaist_train/set00/{v}/lwir/I{i:05d}.jpg")


def listing():
    from huggingface_hub import HfApi
    ent = {}
    for e in HfApi().list_repo_tree(REPO, path_in_repo="kaist_train/set00", repo_type="dataset", revision=PIN, recursive=True):
        if getattr(e, "size", None) is not None:
            ent[e.path] = e.size
    LST.write_text(json.dumps({"repo": REPO, "revision": PIN, "n_files": len(ent), "files": ent, "time": now()}, indent=0), encoding="utf-8")
    print("files", len(ent), "videos", sorted({p.split("/")[2] for p in ent if p.count("/") >= 4}))


def select():
    L = json.loads(LST.read_text(encoding="utf-8"))["files"]
    cand = sorted({(p.split("/")[2], int(Path(p).stem[1:])) for p in L if p.endswith(".jpg") and "/visible/" in p})
    cand = [(v, i) for v, i in cand if all(f in L for f in files(v, i))]
    order = list(cand); random.Random(0).shuffle(order); sel = []
    for v, i in order:
        if all(not (v == w and abs(i - j) < GAP) for w, j in sel):
            sel.append((v, i))
        if len(sel) >= CAP_N:
            break
    sel.sort(); tot = sum(L[f] for v, i in sel for f in files(v, i))
    assert tot <= CAP_B, tot
    with open(SEL, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["stem", "video", "frame", "bytes_listed"])
        for v, i in sel:
            w.writerow([f"set00_{v}_I{i:05d}", v, i, sum(L[x] for x in files(v, i))])
    print("candidates", len(cand), "selected", sel, "bytes", tot)


def fetch():
    from huggingface_hub import hf_hub_download
    L = json.loads(LST.read_text(encoding="utf-8"))["files"]
    sel = [(r["video"], int(r["frame"])) for r in csv.DictReader(open(SEL, encoding="utf-8"))]
    DL.mkdir(parents=True, exist_ok=True); rows = []
    for v, i in sel:
        for f in files(v, i):
            p = DL / f
            if not p.exists():
                hf_hub_download(REPO, f, repo_type="dataset", revision=PIN, local_dir=str(DL))
            rows.append({"time": now(), "source": f"hf:{REPO}", "commit": PIN, "path": f, "local": str(p), "bytes": p.stat().st_size,
                         "bytes_listed": L[f], "sha256": sha256(p)})
    tot = sum(r["bytes"] for r in rows); assert tot <= CAP_B
    with open(AUD / "downloads.csv", "a", newline="", encoding="utf-8") as fo:   # append to the CP4a file
        csv.DictWriter(fo, fieldnames=list(rows[0])).writerows(rows)
    print("files", len(rows), "bytes", tot, "size match", all(r["bytes"] == r["bytes_listed"] for r in rows))


def build():
    from PIL import Image
    import numpy as np
    sel = [(r["video"], int(r["frame"])) for r in csv.DictReader(open(SEL, encoding="utf-8"))]
    for sub in ("rgb_tg", "rgb_full", "gt256"):
        (OUTD / sub).mkdir(parents=True, exist_ok=True)
    rows = []
    for v, i in sel:
        fv, fl = (DL / f for f in files(v, i)); s = f"set00_{v}_I{i:05d}"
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
