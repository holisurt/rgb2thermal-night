"""CP5 Pha V.2: LLVIP-N evaluation set (D33) -> data/LLVIP_v2 (new folder; nothing pre-existing overwritten).
  select  : ONLY the LLVIP test split (3463 pairs). Scene = first 2 digits of the 6-digit file name, frame index = last 4 digits
            (LLVIP names = SSFFFF). No timestamps in LLVIP -> cluster = (scene, frame index // 50) (rule logged in CHANGELOG before
            filtering). Random seed 0, <= 3 per cluster (same `pick` as KAIST-N: clusters sorted, each shuffled, first 3), then a
            random sample of 120 with the same generator. No filtering on brightness or on people.
  build   : crop [128,0,1152,1024] (centre 1024x1024 of 1280x1024, 5:4 like KAIST); rgb_tg = crop at native res; rgb480 = crop -> 480
            BICUBIC; gt256 = infrared -> L -> crop -> 256 BICUBIC uint8; labels/<stem>.xml = the VOC annotation copied as is.
            Objects for evaluation: <object><name>person</name> boxes (LLVIP has only 'person'); 'hot person' = z_GT > 0.25 (EVAL-v1,
            eval_adapter.object_rows). eval_set.csv (+ sha256), label_stats.csv, power_MDE.csv (same formulas as KAIST-N),
            brightness (Y of the RGB crop), eval_set_summary.json, names.txt
  contact : 24 images (selection[::5][:24]): RGB | IR | IR + person boxes | RGB/IR 50 % blend (registration check)
            -> P4/P9/figs/llvip_contact.png"""
import csv, hashlib, json, random, sys
import xml.etree.ElementTree as ET
from pathlib import Path
from statistics import NormalDist
import numpy as np
from PIL import Image, ImageDraw
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
from cp5_common import ROOT, P9, AUD, sha256, now

L = ROOT / "data" / "LLVIP_v2"
DL = Path(r"G:\RGB2Thermal_dl\LLVIP\LLVIP")
BOX = (128, 0, 1152, 1024); CAP, PERC, CL = 120, 3, 50
CMAP = {"person": ["person"], "vehicle": [], "two_wheeler": [], "lamp": []}


def cluster(s):
    return f"{s[:2]}_{int(s[2:]) // CL:03d}"


def boxes(xml_bytes):
    r = ET.fromstring(xml_bytes); out = []
    for o in r.iter("object"):
        b = o.find("bndbox")
        out.append((o.findtext("name").strip(), *(float(b.findtext(k)) for k in ("xmin", "ymin", "xmax", "ymax"))))
    return out


def objects(xml_bytes):
    import eval_adapter as EA
    return EA.bbox_objects(boxes(xml_bytes), CMAP, (1280, 1024), box=BOX)


def select():
    test = sorted(p.stem for p in (DL / "visible" / "test").glob("*.jpg"))
    assert len(test) == 3463 and all(len(s) == 6 and s.isdigit() for s in test)
    byc = {}
    for s in test:
        byc.setdefault(cluster(s), []).append(s)
    rng = random.Random(0); sel = []
    for c in sorted(byc):
        v = sorted(byc[c]); rng.shuffle(v); sel += v[:PERC]
    n_before = len(sel)
    if len(sel) > CAP:
        sel = rng.sample(sel, CAP)
    sel = sorted(sel)
    info = {"time": now(), "n_test": len(test), "n_scenes": len({s[:2] for s in test}), "n_clusters_test": len(byc), "n_after_3_per_cluster": n_before,
            "n_selected": len(sel), "n_selected_clusters": len({cluster(s) for s in sel}), "rule": "cluster = (scene, frame // 50); seed 0; <= 3 per cluster; 120"}
    AUD.mkdir(parents=True, exist_ok=True)
    (AUD / "llvip_selection.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
    (AUD / "llvip_selection.csv").write_text("stem,cluster\n" + "".join(f"{s},{cluster(s)}\n" for s in sel), encoding="utf-8")
    print(json.dumps(info, indent=1))


def build():
    import eval_adapter as EA
    from diag_eval_v2 import hot_blobs
    sel = [l.split(",") for l in (AUD / "llvip_selection.csv").read_text(encoding="utf-8").splitlines()[1:] if l]
    for sub in ("rgb480", "rgb_tg", "gt256", "labels"):
        (L / sub).mkdir(parents=True, exist_ok=True)
    rows, stats = [], []
    for s, c in sel:
        fv, fi, fx = DL / "visible" / "test" / f"{s}.jpg", DL / "infrared" / "test" / f"{s}.jpg", DL / "Annotations" / f"{s}.xml"
        for p in (L / "rgb_tg" / f"{s}.png", L / "rgb480" / f"{s}.png", L / "gt256" / f"{s}.png", L / "labels" / f"{s}.xml"):
            assert not p.exists(), f"refusing to overwrite {p}"
        with Image.open(fv) as im:
            assert im.size == (1280, 1024), (s, im.size)
            rgb = im.convert("RGB").crop(BOX)
        rgb.save(L / "rgb_tg" / f"{s}.png"); rgb.resize((480, 480), Image.BICUBIC).save(L / "rgb480" / f"{s}.png")
        with Image.open(fi) as im:
            assert im.size == (1280, 1024), (s, im.size)
            g = np.asarray(im.convert("L").crop(BOX).resize((256, 256), Image.BICUBIC), dtype=np.uint8)
        Image.fromarray(g).save(L / "gt256" / f"{s}.png")
        xb = fx.read_bytes(); (L / "labels" / f"{s}.xml").write_bytes(xb)
        rows.append({"file": f"{s}.png", "id": s, "cluster": c, "scene": s[:2], "sha256_rgb": sha256(fv), "sha256_ir": sha256(fi), "sha256_label": sha256(fx)})
        gf = g.astype(np.float64); objs = objects(xb)
        orow = EA.object_rows(gf, {"GT": gf}, objs, s)
        nb = len(hot_blobs(gf)); thr = gf.mean() + 3 * gf.std()
        Y = float(np.asarray(rgb.convert("L"), np.float64).mean())
        stats.append({"file": f"{s}.png", "cluster": c, "Ymean_rgb": round(Y, 3), "n_blobs_gt": nb, "thr_ge_255": thr >= 255,
                      "n_person_xml": sum(1 for b in boxes(xb) if b[0] == "person"),
                      "n_person": sum(1 for o in objs if o["cls"] == "person"),
                      "n_hot_person": sum(1 for r in orow if r["cls"] == "person" and r["gt_hot"]),
                      "area_person_med": float(np.median([o["area"] for o in objs if o["cls"] == "person"])) if any(o["cls"] == "person" for o in objs) else ""})
    for name, data in (("eval_set.csv", rows), ("label_stats_per_image.csv", stats)):
        with open(L / name, "w", newline="", encoding="utf-8") as fo:
            w = csv.DictWriter(fo, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    (L / "names.txt").write_text("\n".join(r["file"] for r in rows) + "\n", encoding="utf-8")
    CK = ROOT / "checkpoints"
    ref = next(r for r in csv.DictReader(open(CK / "power_MDE.csv", encoding="utf-8-sig")) if r["set"].startswith("MSRS_clean98"))
    s2 = float(ref["var_d"]); zq = NormalDist().inv_cdf(0.975) + NormalDist().inv_cdf(0.80)
    S = lambda k: sum(int(r[k]) for r in stats)
    ar = [float(r["area_person_med"]) for r in stats if r["area_person_med"] != ""]
    Ys = np.array([r["Ymean_rgb"] for r in stats])
    ls = {"domain": "LLVIP-N", "n_images": len(stats), "n_person_xml": S("n_person_xml"), "n_person": S("n_person"), "n_hot_person": S("n_hot_person"),
          "n_gt_blobs": S("n_blobs_gt"), "n_images_with_person": sum(1 for r in stats if r["n_person"] > 0),
          "n_images_blob_metric_valid": sum(1 for r in stats if r["n_blobs_gt"] > 0), "n_images_thr_ge_255": sum(1 for r in stats if r["thr_ge_255"]),
          "person_area_px256_median_of_image_medians": float(np.median(ar)) if ar else "",
          "Y_min": float(Ys.min()), "Y_p10": float(np.percentile(Ys, 10)), "Y_median": float(np.median(Ys)), "Y_p90": float(np.percentile(Ys, 90)),
          "Y_max": float(Ys.max()), "n_Y_lt_40": int((Ys < 40).sum()), "n_Y_lt_20": int((Ys < 20).sum())}
    mc = {}
    for r in stats:
        mc[r["cluster"]] = mc.get(r["cluster"], 0) + int(r["n_hot_person"])
    m = np.array([v for v in mc.values() if v > 0], float); n = m.sum(); m_eff = float((m ** 2).sum() / n) if n else float("nan")
    md = []
    for rho in (0.082, 0.2):
        deff = max(1.0, 1 + (m_eff - 1) * rho) if n else float("nan")
        md.append({"domain": "LLVIP-N", "n_hot_person": int(n), "n_images": len(stats), "n_clusters": len(mc), "n_clusters_with_hot_person": len(m),
                   "m_eff": m_eff, "rho": rho, "deff": deff, "var_d_ref_MSRS_clean98": s2,
                   "MDE_delta_recall_person": zq * np.sqrt(s2 * deff / n) if n else float("nan"), "alpha_power": "0.05 two-sided, 80%"})
    for name, data in (("label_stats.csv", [ls]), ("power_MDE.csv", md)):
        with open(L / name, "w", newline="", encoding="utf-8") as fo:
            w = csv.DictWriter(fo, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    summ = {"domain": "LLVIP-N", "time": now(), "n": len(rows), "n_clusters": len({r["cluster"] for r in rows}), "n_scenes": len({r["scene"] for r in rows}),
            "eval_set_sha256": sha256(L / "eval_set.csv"), "crop": BOX, **ls, "MDE_rho0.082": md[0]["MDE_delta_recall_person"],
            "MDE_rho0.2": md[1]["MDE_delta_recall_person"]}
    (L / "eval_set_summary.json").write_text(json.dumps(summ, indent=1), encoding="utf-8")
    print(json.dumps(summ, indent=1))


def contact():
    sel = [l.split(",")[0] for l in (AUD / "llvip_selection.csv").read_text(encoding="utf-8").splitlines()[1:] if l][::5][:24]
    P = 160; cols = 3; W_ = 4 * P + 10
    sheet = Image.new("RGB", (cols * W_, ((len(sel) + cols - 1) // cols) * (P + 14)), "white"); dr = ImageDraw.Draw(sheet)
    for k, s in enumerate(sel):
        x0, y0 = (k % cols) * W_, (k // cols) * (P + 14)
        rgb = Image.open(L / "rgb_tg" / f"{s}.png").convert("RGB").resize((P, P))
        ir = Image.open(L / "gt256" / f"{s}.png").convert("RGB").resize((P, P))
        bx = ir.copy(); d = ImageDraw.Draw(bx); sc = P / 1024
        for (c, x1, y1, x2, y2) in boxes((L / "labels" / f"{s}.xml").read_bytes()):
            d.rectangle([(x1 - BOX[0]) * sc, y1 * sc, (x2 - BOX[0]) * sc, y2 * sc], outline=(0, 220, 0) if c == "person" else (220, 0, 0))
        bl = Image.blend(rgb, ir, 0.5)
        for j, im in enumerate((rgb, ir, bx, bl)):
            sheet.paste(im, (x0 + j * P, y0 + 14))
        dr.text((x0 + 2, y0 + 1), f"{s} (cluster {cluster(s)})   RGB / IR / IR+boxes / blend", fill="black")
    out = P9 / "figs"; out.mkdir(parents=True, exist_ok=True)
    sheet.save(out / "llvip_contact.png"); print("contact", len(sel), "->", out / "llvip_contact.png")


if __name__ == "__main__":
    {"select": select, "build": build, "contact": contact}[sys.argv[1]]()
