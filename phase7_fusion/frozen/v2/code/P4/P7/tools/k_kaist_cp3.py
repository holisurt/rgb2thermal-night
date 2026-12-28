"""CP3 §3 KAIST-N evaluation set (new file; D28). Steps (each resumable, nothing pre-existing is overwritten):
  select  : night = test-all-20 entries in set09-11 (MLPD improved test annotation, Liu et al. BMVC 2016); EVERY night frame is
            eligible (rule fixed before filtering, D28); cluster = 10 s window in the same video = (set, V, frame // 200) at
            20 fps; <= 3 per cluster (random, seed 0, same `pick` as d_evalset), <= 240 overall (random drop, seed 0).
            Matching against the pinned mirror listing (audit/cp1/hf_kaist_koif_tree.txt) -> audit/cp3/kaist_match.json
  fetch   : hf_hub_download of the selected frames ONLY (visible + lwir) from koifisharriet/KAIST-Multispectral-Pedestrian-
            Benchmark at the pinned commit e0b3fec... into G:/RGB2Thermal_dl/KAIST/koif (cap 1 GB, checked on listed sizes)
  build   : crop [64,0,576,512] (centre square of 640x512); rgb_tg = crop at native res; rgb480 = crop -> 480 BICUBIC;
            gt256 = lwir -> L -> crop -> 256 BICUBIC uint8; labels/<stem>.json = annotation rows of the frame (all boxes, with
            ignore/occlusion). Objects for evaluation: person = boxes with ignore == 0 (ignore == 1 = people / person? / other
            ignore regions of the improved annotation -> excluded); cyclist -> two_wheeler (none in this file); no vehicle/lamp
            labels exist in KAIST. eval_set.csv (+ sha256), label_stats.csv, power_MDE.csv, eval_set_summary.json, names.txt
  contact : 24-frame contact sheet (RGB | IR | IR + boxes), frames = selection[::10][:24] -> P4/P7/figures/cp3/kaist_contact.png"""
import csv, hashlib, json, random, sys
from pathlib import Path
from statistics import NormalDist
import numpy as np
from PIL import Image, ImageDraw
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools"); sys.path.insert(0, r"W:\RGB2Thermal\audit\tools")
from cp3_common import ROOT, sha256, state_update, now

K = ROOT / "data" / "KAIST_v2"; SRC = K / "annot_src"
ANN = SRC / "MLPD-Multi-Label-Pedestrian-Detection__evaluation_script__KAIST_annotation.json"
LST = SRC / "MLPD-Multi-Label-Pedestrian-Detection__src__imageSets__test-all-20.txt"
LISTING = ROOT / "audit" / "cp1" / "hf_kaist_koif_tree.txt"
DL = Path(r"G:\RGB2Thermal_dl\KAIST\koif")
REPO = "koifisharriet/KAIST-Multispectral-Pedestrian-Benchmark"; PIN = "e0b3fec"
BOX = (64, 0, 576, 512); CAP, PERC = 240, 3
AUD = ROOT / "audit" / "cp3"


def stem(im_name):
    return im_name.replace("/", "_")


def frame_files(st):
    return (f"kaist_test/kaist_test_visible/{st}_visible.png", f"kaist_test/kaist_test_lwir/{st}_lwir.png")


def load_ann():
    d = json.load(open(ANN, encoding="utf-8"))
    by = {}
    for a in d["annotations"]:
        by.setdefault(a["image_id"], []).append(a)
    return {stem(i["im_name"]): by.get(i["id"], []) for i in d["images"]}, {c["id"]: c["name"] for c in d["categories"]}


def select():
    ann, _ = load_ann()
    lst = [stem(l.strip()) for l in open(LST, encoding="utf-8") if l.strip()]
    night = [s for s in lst if s.split("_")[0] in ("set09", "set10", "set11")]
    sizes = {}
    for l in open(LISTING, encoding="utf-8"):
        p = l.rstrip("\n").split("\t")
        if len(p) == 2 and p[1]:
            sizes[p[0]] = int(p[1])
    matched = [s for s in night if all(f in sizes for f in frame_files(s))]
    byc = {}
    for s in night:
        st, v, i = s.split("_"); byc.setdefault(f"{st}_{v}_{int(i[1:]) // 200:03d}", []).append(s)
    rng = random.Random(0); sel = []
    for c in sorted(byc):
        v = sorted(byc[c]); rng.shuffle(v); sel += v[:PERC]
    n_before_cap = len(sel)
    if len(sel) > CAP:
        sel = rng.sample(sel, CAP)
    sel = sorted(sel)
    clus = {s: c for c, v in byc.items() for s in v}
    info = {"n_test_list": len(lst), "n_test_annotated_images": len(ann), "n_night": len(night), "n_night_matched_mirror": len(matched),
            "n_clusters_night": len(byc), "n_after_3_per_cluster": n_before_cap, "n_selected": len(sel),
            "n_selected_clusters": len({clus[s] for s in sel}), "n_night_with_person": sum(1 for s in night if any(a["ignore"] == 0 for a in ann[s])),
            "selected_bytes_listed": sum(sizes[f] for s in sel for f in frame_files(s)),
            "selected_unmatched": [s for s in sel if s not in set(matched)]}
    AUD.mkdir(parents=True, exist_ok=True)
    (AUD / "kaist_match.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
    (AUD / "kaist_selection.csv").write_text("stem,cluster\n" + "".join(f"{s},{clus[s]}\n" for s in sel), encoding="utf-8")
    print(json.dumps(info, indent=1))
    return sel, clus


def full_sha():
    from huggingface_hub import HfApi
    for c in HfApi().list_repo_commits(REPO, repo_type="dataset"):
        if c.commit_id.startswith(PIN):
            return c.commit_id
    raise SystemExit("pinned commit not found")


def fetch():
    from huggingface_hub import hf_hub_download
    sel = [l.split(",")[0] for l in (AUD / "kaist_selection.csv").read_text(encoding="utf-8").splitlines()[1:] if l]
    info = json.loads((AUD / "kaist_match.json").read_text(encoding="utf-8"))
    assert info["selected_bytes_listed"] <= 2**30, "over 1 GB"
    rev = full_sha(); print("revision", rev, flush=True)
    DL.mkdir(parents=True, exist_ok=True); n = 0
    for s in sel:
        for f in frame_files(s):
            if not (DL / f).exists():
                hf_hub_download(REPO, f, repo_type="dataset", revision=rev, local_dir=str(DL)); n += 1
    tot = sum((DL / f).stat().st_size for s in sel for f in frame_files(s))
    (AUD / "kaist_fetch.json").write_text(json.dumps({"repo": REPO, "revision": rev, "files": 2 * len(sel), "downloaded_now": n, "bytes": tot,
                                                       "time": now()}, indent=1), encoding="utf-8")
    print("fetched", n, "total bytes", tot)


def objects(rows):
    import eval_adapter as EA
    bx = [("person" if a["ignore"] == 0 else "__ignore__", a["bbox"][0], a["bbox"][1], a["bbox"][0] + a["bbox"][2], a["bbox"][1] + a["bbox"][3]) for a in rows]
    return EA.bbox_objects(bx, {"person": ["person"], "vehicle": [], "two_wheeler": ["cyclist"], "lamp": []}, (640, 512), box=BOX)


def build():
    import eval_adapter as EA
    from diag_eval_v2 import hot_blobs
    ann, cats = load_ann()
    sel = [l.split(",") for l in (AUD / "kaist_selection.csv").read_text(encoding="utf-8").splitlines()[1:] if l]
    for sub in ("rgb480", "rgb_tg", "gt256", "labels"):
        (K / sub).mkdir(parents=True, exist_ok=True)
    rows, stats = [], []
    for s, c in sel:
        fv, fl = (DL / f for f in frame_files(s))
        for p in (K / "rgb_tg" / f"{s}.png", K / "rgb480" / f"{s}.png", K / "gt256" / f"{s}.png", K / "labels" / f"{s}.json"):
            assert not p.exists(), f"refusing to overwrite {p}"
        with Image.open(fv) as im:
            rgb = im.convert("RGB").crop(BOX)
        rgb.save(K / "rgb_tg" / f"{s}.png"); rgb.resize((480, 480), Image.BICUBIC).save(K / "rgb480" / f"{s}.png")
        with Image.open(fl) as im:
            g = np.asarray(im.convert("L").crop(BOX).resize((256, 256), Image.BICUBIC), dtype=np.uint8)
        Image.fromarray(g).save(K / "gt256" / f"{s}.png")
        lab = [{**a, "category": cats.get(a["category_id"])} for a in ann[s]]
        (K / "labels" / f"{s}.json").write_text(json.dumps(lab), encoding="utf-8")
        rows.append({"file": f"{s}.png", "id": s, "cluster": c, "set": s.split("_")[0], "sha256_rgb": sha256(fv), "sha256_ir": sha256(fl),
                     "sha256_label": hashlib.sha256(json.dumps(lab).encode()).hexdigest()})
        gf = g.astype(np.float64); objs = objects(ann[s])
        orow = EA.object_rows(gf, {"GT": gf}, objs, s)
        nb = len(hot_blobs(gf)); thr = gf.mean() + 3 * gf.std()
        stats.append({"file": f"{s}.png", "cluster": c, "n_blobs_gt": nb, "thr_ge_255": thr >= 255,
                      "n_person": sum(1 for o in objs if o["cls"] == "person"), "n_vehicle": 0, "n_two_wheeler": sum(1 for o in objs if o["cls"] == "two_wheeler"),
                      "n_lamp": 0, "n_ignore_boxes": sum(1 for a in ann[s] if a["ignore"] == 1),
                      "n_hot_person": sum(1 for r in orow if r["cls"] == "person" and r["gt_hot"]), "n_hot_vehicle": 0,
                      "n_hot_two_wheeler": sum(1 for r in orow if r["cls"] == "two_wheeler" and r["gt_hot"]),
                      "area_person_med": float(np.median([o["area"] for o in objs if o["cls"] == "person"])) if any(o["cls"] == "person" for o in objs) else ""})
    for name, data in (("eval_set.csv", rows), ("label_stats_per_image.csv", stats)):
        with open(K / name, "w", newline="", encoding="utf-8") as fo:
            w = csv.DictWriter(fo, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    (K / "names.txt").write_text("\n".join(r["file"] for r in rows) + "\n", encoding="utf-8")
    # label stats + MDE (same formulas as d_evalset.label_stats_and_mde; written here, the checkpoints/ files are not touched)
    CK = ROOT / "checkpoints"
    ref = next(r for r in csv.DictReader(open(CK / "power_MDE.csv", encoding="utf-8-sig")) if r["set"].startswith("MSRS_clean98"))
    s2 = float(ref["var_d"]); zq = NormalDist().inv_cdf(0.975) + NormalDist().inv_cdf(0.80)
    S = lambda k: sum(int(r[k]) for r in stats)
    ar = [float(r["area_person_med"]) for r in stats if r["area_person_med"] != ""]
    ls = {"domain": "KAIST-N", "n_images": len(stats), "n_person": S("n_person"), "n_ignore_boxes": S("n_ignore_boxes"), "n_two_wheeler": S("n_two_wheeler"),
          "n_hot_person": S("n_hot_person"), "n_gt_blobs": S("n_blobs_gt"), "n_images_with_person": sum(1 for r in stats if r["n_person"] > 0),
          "n_images_blob_metric_valid": sum(1 for r in stats if r["n_blobs_gt"] > 0), "n_images_thr_ge_255": sum(1 for r in stats if r["thr_ge_255"]),
          "person_area_px256_median_of_image_medians": float(np.median(ar)) if ar else ""}
    mc = {}
    for r in stats:
        mc[r["cluster"]] = mc.get(r["cluster"], 0) + int(r["n_hot_person"])
    m = np.array([v for v in mc.values() if v > 0], float); n = m.sum(); m_eff = float((m ** 2).sum() / n) if n else float("nan")
    md = []
    for rho in (0.082, 0.2):
        deff = max(1.0, 1 + (m_eff - 1) * rho) if n else float("nan")
        md.append({"domain": "KAIST-N", "n_hot_person": int(n), "n_images": len(stats), "n_clusters": len(mc), "n_clusters_with_hot_person": len(m),
                   "m_eff": m_eff, "rho": rho, "deff": deff, "var_d_ref_MSRS_clean98": s2,
                   "MDE_delta_recall_person": zq * np.sqrt(s2 * deff / n) if n else float("nan"), "alpha_power": "0.05 two-sided, 80%"})
    for name, data in (("label_stats.csv", [ls]), ("power_MDE.csv", md)):
        with open(K / name, "w", newline="", encoding="utf-8") as fo:
            w = csv.DictWriter(fo, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    summ = {"domain": "KAIST-N", "n": len(rows), "n_clusters": len({r["cluster"] for r in rows}), "eval_set_sha256": sha256(K / "eval_set.csv"),
            "crop": BOX, **ls, "MDE_rho0.082": md[0]["MDE_delta_recall_person"], "MDE_rho0.2": md[1]["MDE_delta_recall_person"]}
    (K / "eval_set_summary.json").write_text(json.dumps(summ, indent=1), encoding="utf-8")
    print(json.dumps(summ, indent=1))
    state_update(phase="K", step="KAIST build", done="K-build", outputs={"evalset_kaistN": "data/KAIST_v2/eval_set.csv"})


def contact():
    sel = [l.split(",")[0] for l in (AUD / "kaist_selection.csv").read_text(encoding="utf-8").splitlines()[1:] if l][::10][:24]
    ann, _ = load_ann(); P = 150; cols = 4; W_ = 3 * P + 8
    sheet = Image.new("RGB", (cols * W_, ((len(sel) + cols - 1) // cols) * (P + 14)), "white"); dr = ImageDraw.Draw(sheet)
    for k, s in enumerate(sel):
        x0, y0 = (k % cols) * W_, (k // cols) * (P + 14)
        rgb = Image.open(K / "rgb_tg" / f"{s}.png").convert("RGB").resize((P, P))
        ir = Image.open(K / "gt256" / f"{s}.png").convert("RGB").resize((P, P))
        bx = ir.copy(); d = ImageDraw.Draw(bx); sc = P / 512
        for a in ann[s]:
            x, y, w, h = a["bbox"]
            d.rectangle([(x - BOX[0]) * sc, y * sc, (x - BOX[0] + w) * sc, (y + h) * sc], outline=(0, 200, 0) if a["ignore"] == 0 else (160, 160, 160))
        for j, im in enumerate((rgb, ir, bx)):
            sheet.paste(im, (x0 + j * P, y0 + 14))
        dr.text((x0 + 2, y0 + 1), s, fill="black")
    out = ROOT / "P4" / "P7" / "figures" / "cp3"; out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / "kaist_contact.png"); print("contact", len(sel))


if __name__ == "__main__":
    {"select": select, "fetch": fetch, "build": build, "contact": contact}[sys.argv[1]]()
