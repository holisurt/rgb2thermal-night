#!/usr/bin/env python
"""CP0+ D4: adapter unit tests, GT label statistics, label overlays, M3FD scene clusters, FMB<->M3FD near-duplicates, power/MDE.
GT and labels only (no model output) except test 4 (TG s42 on MSRS night152, an existing frozen output) and the power
estimate (existing D20 per-object output on clean98). Nothing is selected from any of this."""
import csv, json, sys, xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eval_adapter as EA  # noqa: E402

CK = Path(r"W:\RGB2Thermal\checkpoints"); DATA = Path(r"W:\RGB2Thermal\data"); A = Path(r"W:\RGB2Thermal\audit")
MSR = Path(r"W:\RGB2Thermal\ThermalGen\datasets_raw\MSRS\test"); C1 = Path(r"W:\RGB2Thermal\P4\C1\msrs")
TG = Path(r"W:\RGB2Thermal\P4\runs\thermalgen_L2e20_msrsN_s42")
MAN = json.loads((C1 / "manifest_night152.json").read_text(encoding="utf-8"))
STEMS = sorted(Path(it["name"]).stem for it in MAN["items"])
CLEAN = set(json.loads(Path(r"W:\RGB2Thermal\P4\P6\night152_clean\night152_clean.json").read_text(encoding="utf-8"))["keep"])
T = []   # test log lines


def m3fd_boxes(xml_path):
    r = ET.parse(xml_path).getroot()
    sz = r.find("size"); wh = (int(sz.find("width").text), int(sz.find("height").text))
    bx = []
    for o in r.findall("object"):
        b = o.find("bndbox")
        bx.append((o.find("name").text, *[float(b.find(k).text) for k in ("xmin", "ymin", "xmax", "ymax")]))
    return bx, wh


def set_items(s):
    """yield (stem, gt_thermal_256, objects, lamp_cores, native_wh)"""
    if s.startswith("MSRS"):
        keep = CLEAN if s == "MSRS_clean98" else None
        for st in STEMS:
            if keep is not None and st not in keep:
                continue
            it = next(i for i in MAN["items"] if Path(i["name"]).stem == st)
            g = EA.load_eval(C1 / "ir_all" / f"{st}.png")            # C1 crop already applied (480x480)
            lab = Image.open(MSR / "Segmentation_labels" / f"{st}.png")
            objs = EA.mask_objects(lab, EA.CLASSES["MSRS"], box=tuple(it["crop_box"]))
            yield st, g, objs, [], tuple(it["orig_size"])
    elif s == "FMB":
        for p in sorted((DATA / "FMB" / "night" / "rgb").glob("*.png")):
            th = Image.open(DATA / "FMB" / "night" / "thermal" / p.name)
            g = EA.load_eval(th)
            objs = EA.mask_objects(Image.open(DATA / "FMB" / "night" / "labels" / p.name), EA.CLASSES["FMB"])
            yield p.stem, g, [o for o in objs if o["cls"] != "lamp"], [o["core"] for o in objs if o["cls"] == "lamp"], th.size
    elif s == "M3FD":
        for p in sorted((DATA / "M3FD" / "night" / "rgb").glob("*.png")):
            th = Image.open(DATA / "M3FD" / "night" / "thermal" / p.name)
            bx, wh = m3fd_boxes(DATA / "M3FD" / "night" / "labels" / f"{p.stem}.xml")
            if wh != th.size:
                T.append(f"note: {p.stem} xml size {wh} != thermal size {th.size}; xml size used for boxes")
            g = EA.load_eval(th)
            objs = EA.bbox_objects(bx, EA.CLASSES["M3FD"], th.size)
            yield p.stem, g, [o for o in objs if o["cls"] != "lamp"], [o["core"] for o in objs if o["cls"] == "lamp"], th.size


def label_stats():
    out = []
    for s in ("MSRS_night152", "MSRS_clean98", "FMB", "M3FD"):
        rows, n_img, means, lamps = [], 0, [], 0
        for st, g, objs, lamp, wh in set_items(s):
            n_img += 1; means.append(g.mean()); lamps += len(lamp)
            rows += EA.object_rows(g, {"GT": g}, objs, st)
        rec = {"set": s, "n_night_images": n_img, "n_lamp": lamps, "mean_thermal_brightness_256": float(np.mean(means)) if means else float("nan")}
        for cls in ("person", "vehicle", "two_wheeler"):
            sub = [r for r in rows if r["cls"] == cls]
            hot = [r for r in sub if r["gt_hot"]]
            ar = np.array([r["area"] for r in sub]) if sub else np.array([np.nan])
            rec.update({f"n_{cls}": len(sub), f"n_{cls}_hot_in_GT": len(hot),
                        f"{cls}_area256_median": float(np.median(ar)), f"{cls}_area256_p10": float(np.percentile(ar, 10))})
        out.append(rec); print("[stats]", rec, flush=True)
    with open(CK / "label_stats.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    return {r["set"]: r for r in out}


def tests():
    L = ["# adapter_tests (CP0+ D4)", "", "Module: `audit\\tools\\eval_adapter.py`. Hot rule z > 0.25, objects >= 15 px at 256 px.", ""]
    # ---- test 1 / 2 on every set: GT as prediction -> recall 1; constant image -> recall 0
    for s in ("MSRS_night152", "FMB", "M3FD"):
        rows = []
        for st, g, objs, lamp, wh in set_items(s):
            rows += EA.object_rows(g, {"GT": g, "const": np.full_like(g, 128.0)}, objs, st)
        for cls in ("person", "vehicle", "two_wheeler"):
            r1, n1 = EA.recall(rows, cls, "GT"); r0, n0 = EA.recall(rows, cls, "const")
            ok1 = (n1 == 0) or abs(r1 - 1) < 1e-12; ok0 = (n0 == 0) or r0 == 0
            L.append(f"- T1/T2 {s} {cls}: GT-as-pred recall = {r1:.3f} (n GT-hot = {n1}) -> {'PASS' if ok1 else 'FAIL'}; "
                     f"constant recall = {r0:.3f} -> {'PASS' if ok0 else 'FAIL'}")
    # ---- test 3: synthetic false hot blob inside a lamp box
    rng = np.random.default_rng(0)
    g = rng.normal(100, 3, (256, 256)); lamp = EA.rect((256, 256), 100, 100, 130, 130)
    p = g.copy(); p[108:122, 108:122] += 80          # 14x14 = 196 px blob, absent in GT
    r = EA.false_hot_on_lamp(p, g, [lamp]); r_out = EA.false_hot_on_lamp(p, g, [EA.rect((256, 256), 10, 10, 40, 40)])
    ok3 = r["n_false_on_lamp"] >= 1 and r_out["n_false_on_lamp"] == 0
    L.append(f"- T3 synthetic (noise GT, +80 blob 14x14 inside lamp box): {r} ; same blob, lamp box elsewhere: {r_out} -> {'PASS' if ok3 else 'FAIL'}")
    # T3b: real M3FD/FMB night images with a lamp: add the same blob in the lamp core of the GT
    for s in ("M3FD", "FMB"):
        done = 0
        for st, g, objs, lamps, wh in set_items(s):
            for lc in lamps:
                ys, xs = np.nonzero(lc)
                if len(ys) < 15:
                    continue
                p = g.copy(); cy, cx = int(np.median(ys)), int(np.median(xs))
                blob = np.zeros_like(lc); blob[max(0, cy - 3):cy + 4, max(0, cx - 3):cx + 4] = True; blob &= lc
                if blob.sum() < 15:
                    blob = lc
                p[blob] = 255.0
                base = EA.false_hot_on_lamp(g, g, [lc]); new = EA.false_hot_on_lamp(p, g, [lc])
                z_gt_lamp = EA.objz(g, lc)
                L.append(f"- T3b {s} {st}: lamp area {int(lc.sum())} px, z_GT(lamp) = {z_gt_lamp:.2f}; GT-as-pred {base} -> GT+blob {new}"
                         f" -> caught = {new['n_false_on_lamp'] > base['n_false_on_lamp']} (if z_GT(lamp) > 0.25 the lamp is hot in GT, so "
                         f"the blob is a TRUE hot blob by EVAL-v1 and is correctly not counted)")
                done += 1
                break
            if done >= 2:
                break
        if not done:
            L.append(f"- T3b {s}: no night image with a lamp >= 15 px at 256 px")
    # ---- test 4: MSRS night152, TG s42, mask recall vs bbox-from-mask recall (+ equality with p6_objects_v2)
    rows_m, rows_b = [], []
    for st, g, objs, lamp, wh in set_items("MSRS_night152"):
        pred = EA.load_eval(TG / f"{st}.png")
        rows_m += EA.object_rows(g, {"TG": pred}, objs, st)
        rows_b += EA.object_rows(g, {"TG": pred}, EA.mask_to_bbox_objects(objs), st)
    for cls, p6name in (("person", "person"), ("vehicle", "car")):
        for keep, nm in ((None, "night152"), (CLEAN, "clean98")):
            rm = [r for r in rows_m if keep is None or r["stem"] in keep]; rb = [r for r in rows_b if keep is None or r["stem"] in keep]
            a, na = EA.recall(rm, cls, "TG"); b, nb = EA.recall(rb, cls, "TG")
            L.append(f"- T4 MSRS {nm} {cls}: recall mask = {a:.3f} (n {na}); bbox-from-mask = {b:.3f} (n {nb}); bias (bbox - mask) = {b - a:+.3f}")
    # equality with the frozen p6_objects_v2 output (TG, night152)
    p6 = [r for r in csv.DictReader(open(r"W:\RGB2Thermal\P4\P5\fusion_region\objects_v2\per_object_v2.csv", encoding="utf-8")) if r["model"] == "ThermalGen"]
    for cls, p6c in (("person", "person"), ("vehicle", "car")):
        pos = [r for r in p6 if r["cls"] == p6c and r["gt_hot"] == "True"]
        ref = sum(r["pred_hot"] == "True" for r in pos) / len(pos)
        a, na = EA.recall(rows_m, cls, "TG")
        L.append(f"- T4-ref {cls}: adapter mask recall {a:.6f} (n {na}) vs p6_objects_v2 {ref:.6f} (n {len(pos)}) -> "
                 f"{'IDENTICAL' if abs(a - ref) < 1e-12 and na == len(pos) else 'DIFFERENT'}")
    L += [""] + T
    (CK / "adapter_tests.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L), flush=True)


def overlays():
    tw = 380; th = 285
    W = Image.new("RGB", (3 * tw, 2 * (th + 18) + 20), "white"); d = ImageDraw.Draw(W)
    d.text((4, 4), "GT label overlay on thermal (night, full frame). FMB: mask contours; M3FD: boxes. red person, yellow vehicle, cyan two-wheeler, magenta lamp", fill="black")
    col = {"person": (255, 0, 0), "vehicle": (255, 220, 0), "two_wheeler": (0, 255, 255), "lamp": (255, 0, 255)}
    desc = []
    for row, s in enumerate(("FMB", "M3FD")):
        files = sorted((DATA / s / "night" / "rgb").glob("*.png"))
        pick = [files[i] for i in np.linspace(0, len(files) - 1, 3).astype(int)]
        for j, p in enumerate(pick):
            im = np.asarray(Image.open(DATA / s / "night" / "thermal" / p.name).convert("RGB")).copy()
            n = {}
            if s == "FMB":
                lab = np.asarray(Image.open(DATA / s / "night" / "labels" / p.name))
                for cls, ids in EA.CLASSES["FMB"].items():
                    m = np.isin(lab, ids).astype(np.uint8)
                    cn, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                    cv2.drawContours(im, cn, -1, col[cls], 2); n[cls] = len(cn)
            else:
                bx, _ = m3fd_boxes(DATA / s / "night" / "labels" / f"{p.stem}.xml")
                inv = {nm: c for c, ns in EA.CLASSES["M3FD"].items() for nm in ns}
                for nm, x0, y0, x1, y1 in bx:
                    c = inv.get(nm)
                    if c:
                        cv2.rectangle(im, (int(x0), int(y0)), (int(x1), int(y1)), col[c], 2); n[c] = n.get(c, 0) + 1
            t = Image.fromarray(im); t.thumbnail((tw, th)); W.paste(t, (j * tw, 20 + row * (th + 18)))
            d.text((j * tw + 2, 20 + row * (th + 18) + th), f"{s} {p.stem} {n}", fill="black")
            desc.append(f"{s} {p.stem}: {n}")
    W.save(CK / "figures" / "label_overlay.png")
    return desc


def thumbs(paths):
    out = []
    for p in paths:
        a = np.asarray(Image.open(p).convert("L").resize((64, 64), Image.BILINEAR), dtype=np.float64).ravel()
        a = a - a.mean(); out.append(a / (np.linalg.norm(a) + 1e-9))
    return np.array(out)


def clusters():
    files = sorted((DATA / "M3FD" / "night" / "rgb").glob("*.png"), key=lambda p: int(p.stem))
    th = thumbs(files)
    cid, rows = 0, []
    for i, p in enumerate(files):
        if i == 0 or not (int(p.stem) == int(files[i - 1].stem) + 1 and float(th[i] @ th[i - 1]) >= 0.90):
            cid += 1
        rows.append({"stem": p.stem, "cluster": cid, "ncc_prev": float(th[i] @ th[i - 1]) if i else "",
                     "in_ThermalGen_M3FD_test": "UNKNOWN (ThermalGen preprocess/format_datasets_TARDAL.py: random.shuffle without seed, 80/20)"})
    with open(CK / "scene_clusters.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    sizes = np.bincount([r["cluster"] for r in rows])[1:]
    # FMB night <-> M3FD night near-duplicates
    fmb = sorted((DATA / "FMB" / "night" / "rgb").glob("*.png")); tf = thumbs(fmb)
    sim = tf @ th.T
    dup = [(fmb[i].stem, files[int(j)].stem, float(sim[i, j])) for i, j in enumerate(sim.argmax(1)) if sim[i, j] >= 0.90]
    return {"n_images": len(files), "n_clusters": int(cid), "cluster_size_median": float(np.median(sizes)), "cluster_size_max": int(sizes.max()),
            "n_singletons": int((sizes == 1).sum()), "fmb_night_with_m3fd_night_ncc_ge_0.90": len(dup), "fmb_m3fd_pairs": dup[:40],
            "fmb_night_max_ncc_to_m3fd_night_median": float(np.median(sim.max(1)))}


def power(stats):
    from statistics import NormalDist
    rows = [r for r in csv.DictReader(open(r"W:\RGB2Thermal\P4\P5\fusion_region\objects_v2\per_object_v2.csv", encoding="utf-8"))
            if r["cls"] == "person" and r["gt_hot"] == "True" and r["clean"] == "True"]
    by = {}
    for r in rows:
        by.setdefault((r["stem"], r["obj"]), {})[r["model"]] = r["pred_hot"] == "True"
    d, img = [], []
    for (st, ob), m in by.items():
        if "R2-B" in m and "ThermalGen" in m:
            d.append(int(m["R2-B"]) - int(m["ThermalGen"])); img.append(st)
    d = np.array(d, float); n = len(d); s2 = d.var(ddof=1)
    imgs = sorted(set(img)); k = len(imgs); mbar = n / k
    D = np.array([sum(d[i] for i in range(n) if img[i] == c) for c in imgs]); nc = np.array([img.count(c) for c in imgs])
    var_clu = k / (k - 1) * ((D - d.mean() * nc) ** 2).sum() / n ** 2
    deff = var_clu / (s2 / n); rho = (deff - 1) / (mbar - 1) if mbar > 1 else 0.0
    z = NormalDist().inv_cdf(0.975) + NormalDist().inv_cdf(0.80)
    out = [{"set": "MSRS_clean98 (reference)", "n_hot_person": n, "n_images": k, "persons_per_image": mbar, "var_d": s2, "mean_d": d.mean(),
            "deff": deff, "icc_rho": rho, "MDE_deff_msrs": z * np.sqrt(s2 * deff / n), "MDE_deff_scaled": z * np.sqrt(s2 * deff / n)}]
    for s in ("MSRS_night152", "FMB", "M3FD"):
        st = stats.get(s)
        if not st:
            continue
        nn = st["n_person_hot_in_GT"]; ki = st["n_night_images"]; m2 = nn / ki if ki else float("nan")
        deff2 = 1 + (m2 - 1) * rho if m2 == m2 else float("nan")
        out.append({"set": s, "n_hot_person": nn, "n_images": ki, "persons_per_image": m2, "var_d": s2, "mean_d": "",
                    "deff": deff, "icc_rho": rho, "MDE_deff_msrs": z * np.sqrt(s2 * deff / nn) if nn else float("nan"),
                    "MDE_deff_scaled": z * np.sqrt(s2 * max(deff2, 1.0) / nn) if nn else float("nan")})
    with open(CK / "power_MDE.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    return out


if __name__ == "__main__":
    stats = label_stats()
    tests()
    desc = overlays()
    cl = clusters()
    pw = power(stats)
    res = {"overlays": desc, "clusters": cl, "power": pw}
    (A / "d4_summary.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({"clusters": {k: v for k, v in cl.items() if k != "fmb_m3fd_pairs"}, "power": pw}, indent=1, default=str))
