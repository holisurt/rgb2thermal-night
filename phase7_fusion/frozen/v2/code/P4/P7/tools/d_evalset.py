"""CP1 D-d (new file): evaluation sets + model inputs for the new domains (FMB, M3FD; KAIST in d_kaist.py).
Selection (seed 0): <= 3 images per scene cluster (random), <= 240 per domain (if more, random drop, seed 0).
  M3FD-N: from M3FD night (D-a).  FMB: all FMB-ZS (<= 3/cluster); if < 240, topped up with flagged (overlap) FMB-night
  images (<= 3/cluster) to 240; column zs.
Geometry (D23): centre-square crop at native resolution: FMB [100,0,700,600], M3FD [128,0,896,768].
  rgb480/: crop -> 480 BICUBIC (TherA input); rgb_tg/: crop at native res (TG resizes to 256 itself, as for MSRS C1);
  gt256/: thermal crop -> convert L -> 256 BICUBIC uint8 (= struct_eval.load_gray rule); labels/: original label file
  (FMB Label png, M3FD xml); the crop box is applied at evaluation (eval_adapter.mask_objects / bbox_objects).
Also label_stats_v2 rows and power_MDE_v3 rows (cluster design effect, rho 0.082 and 0.2)."""
import csv, io, json, random, sys, zipfile, hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from statistics import NormalDist
import numpy as np
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools"); sys.path.insert(0, r"W:\RGB2Thermal\audit\tools")
from cp1_common import ROOT, state_update, sha256
import eval_adapter as EA
from diag_eval_v2 import hot_blobs

DL = Path(r"G:\RGB2Thermal_dl")
BOX = {"FMB": (100, 0, 700, 600), "M3FD": (128, 0, 896, 768)}
CAP, PERC = 240, 3


def pick(ids_by_cluster, rng, cap=PERC):
    out = []
    for c in sorted(ids_by_cluster):
        v = sorted(ids_by_cluster[c]); rng.shuffle(v); out += v[:cap]
    return out


def m3fd_boxes(xml_bytes):
    root = ET.fromstring(xml_bytes); out = []
    for o in root.iter("object"):
        bb = o.find("bndbox")
        out.append((o.find("name").text.strip(), *(float(bb.find(k).text) for k in ("xmin", "ymin", "xmax", "ymax"))))
    return out


def select(ds):
    D = ROOT / "data" / f"{ds}_v2"
    night = [r for r in csv.DictReader(open(D / "night_v2.csv", encoding="utf-8")) if r["night"] == "True"]
    rng = random.Random(0)
    if ds == "M3FD":
        byc = {}
        for r in night:
            byc.setdefault(int(r["cluster"]), []).append(r["id"])
        sel = pick(byc, rng)
        if len(sel) > CAP:
            sel = sorted(rng.sample(sel, CAP))
        return [(i, next(int(r["cluster"]) for r in night if r["id"] == i), "") for i in sorted(sel)], {}
    ov = {r["fmb"]: r["class"] for r in csv.DictReader(open(D / "fmb_m3fd_overlap_inl25.csv", encoding="utf-8"))}
    clus = {r["id"]: int(r["cluster"]) for r in night}
    bad_cl = {clus[i] for i, c in ov.items() if i in clus and c in ("DUP", "SCENE")}
    zs = {c: [] for c in {clus[i] for i in clus} - bad_cl}; fl = {}
    for i, c in clus.items():
        (zs if c not in bad_cl else fl).setdefault(c, []).append(i)
    sel_zs = pick(zs, rng)
    if len(sel_zs) > CAP:
        sel_zs = rng.sample(sel_zs, CAP)
    sel_fl = []
    if len(sel_zs) < CAP:
        cand = pick(fl, rng)
        sel_fl = rng.sample(cand, min(CAP - len(sel_zs), len(cand)))
    info = {"n_fmb_zs_all": sum(len(v) for v in zs.values()), "n_zs_clusters": len(zs), "n_flagged_clusters": len(bad_cl),
            "n_fmb_night": len(night), "n_selected_zs": len(sel_zs), "n_selected_flagged": len(sel_fl)}
    return [(i, clus[i], True) for i in sorted(sel_zs)] + [(i, clus[i], False) for i in sorted(sel_fl)], info


def build(ds):
    D = ROOT / "data" / f"{ds}_v2"
    sel, info = select(ds)
    feats = {r["id"]: r for r in csv.DictReader(open(D / "features.csv", encoding="utf-8"))}
    zips = ({s: zipfile.ZipFile(DL / "FMB" / f"{s}.zip") for s in ("train", "test")} if ds == "FMB" else {"all": zipfile.ZipFile(DL / "M3FD" / "M3FD_Detection.zip")})
    for sub in ("rgb480", "rgb_tg", "gt256", "labels"):
        (D / sub).mkdir(parents=True, exist_ok=True)
    rows, stats = [], []
    for rid, c, zs in sel:
        f = feats[rid]; z = zips[f["split"]]; st = f["stem"]
        with Image.open(io.BytesIO(z.read(f["rgb_member"]))) as im:
            rgb = im.convert("RGB").crop(BOX[ds])
        rgb.save(D / "rgb_tg" / f"{st}.png")
        rgb.resize((480, 480), Image.BICUBIC).save(D / "rgb480" / f"{st}.png")
        with Image.open(io.BytesIO(z.read(f["thermal_member"]))) as im:
            g = np.asarray(im.convert("L").crop(BOX[ds]).resize((256, 256), Image.BICUBIC), dtype=np.uint8)
        Image.fromarray(g).save(D / "gt256" / f"{st}.png")
        lb = z.read(f["label_member"]); ext = Path(f["label_member"]).suffix
        (D / "labels" / f"{st}{ext}").write_bytes(lb)
        rows.append({"file": f"{st}.png", "id": rid, "cluster": c, "zs": zs, "sha256_rgb": hashlib.sha256(z.read(f["rgb_member"])).hexdigest(),
                     "sha256_ir": hashlib.sha256(z.read(f["thermal_member"])).hexdigest(), "sha256_label": hashlib.sha256(lb).hexdigest()})
        gf = g.astype(np.float64)
        if ds == "FMB":
            objs = EA.mask_objects(Image.open(io.BytesIO(lb)), EA.CLASSES["FMB"], box=BOX[ds])
        else:
            objs = EA.bbox_objects(m3fd_boxes(lb), EA.CLASSES["M3FD"], (int(f["w"]), int(f["h"])), box=BOX[ds])
        orow = EA.object_rows(gf, {"GT": gf}, objs, st)
        nb = len(hot_blobs(gf)); thr = gf.mean() + 3 * gf.std()
        stats.append({"file": f"{st}.png", "cluster": c, "n_blobs_gt": nb, "thr_ge_255": thr >= 255,
                      **{f"n_{k}": sum(1 for o in objs if o["cls"] == k) for k in ("person", "vehicle", "two_wheeler", "lamp")},
                      **{f"n_hot_{k}": sum(1 for r in orow if r["cls"] == k and r["gt_hot"]) for k in ("person", "vehicle", "two_wheeler")},
                      "area_person_med": float(np.median([o["area"] for o in objs if o["cls"] == "person"])) if any(o["cls"] == "person" for o in objs) else ""})
    with open(D / "eval_set.csv", "w", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(D / "label_stats_per_image.csv", "w", newline="", encoding="utf-8") as fo:
        w = csv.DictWriter(fo, fieldnames=list(stats[0])); w.writeheader(); w.writerows(stats)
    (D / "names.txt").write_text("\n".join(r["file"] for r in rows) + "\n", encoding="utf-8")
    sh = sha256(D / "eval_set.csv")
    summ = {"domain": ds, "n": len(rows), "n_zs": sum(1 for r in rows if r["zs"] is True), "n_clusters": len({r["cluster"] for r in rows}),
            "eval_set_sha256": sh, **info}
    (D / "eval_set_summary.json").write_text(json.dumps(summ, indent=1), encoding="utf-8")
    print(json.dumps(summ, indent=1))
    state_update(phase="D", step=f"D-d evalset {ds}", done=f"D-d-evalset-{ds}", outputs={f"evalset_{ds}": f"data/{ds}_v2/eval_set.csv"})
    return summ


def label_stats_and_mde(domains):
    """label_stats_v2.csv + power_MDE_v3.csv over the domains that have label_stats_per_image.csv"""
    CK = ROOT / "checkpoints"
    ref = next(r for r in csv.DictReader(open(CK / "power_MDE.csv", encoding="utf-8-sig")) if r["set"].startswith("MSRS_clean98"))
    s2 = float(ref["var_d"]); z = NormalDist().inv_cdf(0.975) + NormalDist().inv_cdf(0.80)
    ls, md = [], []
    for ds in domains:
        p = ROOT / "data" / f"{ds}_v2" / "label_stats_per_image.csv"
        if not p.exists():
            continue
        st = list(csv.DictReader(open(p, encoding="utf-8")))
        S = lambda k: sum(int(r[k]) for r in st)
        ar = [float(r["area_person_med"]) for r in st if r["area_person_med"] not in ("", None)]
        ls.append({"domain": ds, "n_images": len(st), "n_person": S("n_person"), "n_vehicle": S("n_vehicle"), "n_two_wheeler": S("n_two_wheeler"),
                   "n_lamp": S("n_lamp"), "n_hot_person": S("n_hot_person"), "n_hot_vehicle": S("n_hot_vehicle"), "n_hot_two_wheeler": S("n_hot_two_wheeler"),
                   "n_gt_blobs": S("n_blobs_gt"), "n_images_blob_metric_valid": sum(1 for r in st if int(r["n_blobs_gt"]) > 0),
                   "n_images_thr_ge_255": sum(1 for r in st if r["thr_ge_255"] == "True"),
                   "person_area_px256_median_of_image_medians": float(np.median(ar)) if ar else ""})
        mc = {}
        for r in st:
            mc[r["cluster"]] = mc.get(r["cluster"], 0) + int(r["n_hot_person"])
        m = np.array([v for v in mc.values() if v > 0], float); n = m.sum()
        m_eff = float((m ** 2).sum() / m.sum()) if n else float("nan")
        for rho in (0.082, 0.2):
            deff = max(1.0, 1 + (m_eff - 1) * rho) if n else float("nan")
            md.append({"domain": ds, "n_hot_person": int(n), "n_images": len(st), "n_clusters": len(mc), "n_clusters_with_hot_person": len(m),
                       "m_eff": m_eff, "rho": rho, "deff": deff, "var_d_ref_MSRS_clean98": s2,
                       "MDE_delta_recall_person": z * np.sqrt(s2 * deff / n) if n else float("nan"), "alpha_power": "0.05 two-sided, 80%"})
    for name, data in (("label_stats_v2.csv", ls), ("power_MDE_v3.csv", md)):
        if data:
            with open(CK / name, "w", newline="", encoding="utf-8") as fo:
                w = csv.DictWriter(fo, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    print(ls, md)


if __name__ == "__main__":
    if sys.argv[1] == "stats":
        label_stats_and_mde(sys.argv[2:])
    else:
        for ds in sys.argv[1:]:
            build(ds)
