#!/usr/bin/env python
"""CP0+ D2 (rule pre-registered as D22): night = Y_med < tau*.
Y_med = median of BT.601 luma (0.299R + 0.587G + 0.114B) of the RGB image resized (PIL BICUBIC) so that its SHORT side = 256.
tau* = argmax accuracy vs MSRS-train D/N suffix over tau = 10..120 (step 1), ties -> smaller tau. RGB only, no model output.
FMB / M3FD RGB read directly from the zip files (no full extraction). Only night pairs (+ labels) are extracted to
W:\\RGB2Thermal\\data\\<set>\\night\\{rgb,thermal,labels}. Nothing is ever deleted or overwritten (existing files are kept).
"""
import csv, io, json, shutil, sys, time, zipfile
from pathlib import Path, PurePosixPath
import numpy as np
from PIL import Image, ImageDraw

DATA = Path(r"W:\RGB2Thermal\data"); CK = Path(r"W:\RGB2Thermal\checkpoints"); FIG = CK / "figures"
MSRS_TRAIN = Path(r"W:\RGB2Thermal\ThermalGen\datasets_raw\MSRS\train\vi")
DL = Path(r"G:\RGB2Thermal_dl")
MIN_FREE_W = 10 * 2**30


def ymed(im):
    im = im.convert("RGB")
    w, h = im.size; s = 256 / min(w, h)
    im = im.resize((max(1, round(w * s)), max(1, round(h * s))), Image.BICUBIC)
    a = np.asarray(im, dtype=np.float64)
    y = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    return float(np.median(y))


def free_ok():
    return shutil.disk_usage("W:\\").free >= MIN_FREE_W


def calibrate():
    rows = []
    for p in sorted(MSRS_TRAIN.glob("*.png")):
        lab = p.stem[-1].upper()
        if lab not in "DN":
            continue
        with Image.open(p) as im:
            rows.append((p.name, lab, ymed(im)))
    y = np.array([r[2] for r in rows]); n = np.array([r[1] == "N" for r in rows])
    sweep = []
    for t in range(10, 121):
        acc = float(((y < t) == n).mean()); sweep.append((t, acc))
    best = max(a for _, a in sweep); tau = min(t for t, a in sweep if a == best)
    with open(CK / "msrs_train_ymed.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["image", "label", "Y_med"]); w.writerows(rows)
    with open(CK / "tau_sweep.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["tau", "accuracy"]); w.writerows(sweep)
    res = {"tau_star": tau, "accuracy": best, "n_train": len(rows), "n_night": int(n.sum()), "n_day": int((~n).sum()),
           "errors_at_tau": [r[0] for r in rows if (r[2] < tau) != (r[1] == "N")],
           "night_Ymed_p50_p95": [float(np.percentile(y[n], 50)), float(np.percentile(y[n], 95))],
           "day_Ymed_p5_p50": [float(np.percentile(y[~n], 5)), float(np.percentile(y[~n], 50))]}
    (CK / "tau_star.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("[d2] tau*", tau, "acc", best, flush=True)
    return tau


def sets():
    """yield (set, split, stem, zip, rgb_member, thermal_member, label_members)"""
    for split in ("train", "test"):
        z = DL / "FMB" / f"{split}.zip"
        for n in sorted(zipfile.ZipFile(z).namelist()):
            p = PurePosixPath(n)
            if str(p.parent) == f"{split}/Visible" and p.suffix.lower() == ".png":
                yield ("FMB", split, p.stem, z, n, f"{split}/Infrared/{p.name}", [f"{split}/Label/{p.name}", f"{split}/color/{p.name}"])
    z = DL / "M3FD" / "M3FD_Detection.zip"
    for n in sorted(zipfile.ZipFile(z).namelist()):
        p = PurePosixPath(n)
        if str(p.parent) == "Vis" and p.suffix.lower() == ".png":
            yield ("M3FD", "all", p.stem, z, n, f"Ir/{p.name}", [f"Annotation/{p.stem}.xml"])


def contact(setname, rows, zips, tau):
    br = sorted(rows, key=lambda r: abs(r["Y_med"] - tau))[:24]
    tw, th = 190, 143; cols = 4
    W = Image.new("RGB", (cols * 2 * tw, 22 + 6 * (th + 14)), "white"); d = ImageDraw.Draw(W)
    d.text((4, 4), f"{setname}: 24 borderline images |Y_med - tau*| smallest (tau*={tau}); left RGB, right thermal; N = night by rule", fill="black")
    for k, r in enumerate(br):
        z = zips[r["zip"]]
        x0 = (k % cols) * 2 * tw; y0 = 22 + (k // cols) * (th + 14)
        for j, m in enumerate((r["rgb_member"], r["thermal_member"])):
            im = Image.open(io.BytesIO(z.read(m))).convert("RGB"); im.thumbnail((tw, th))
            W.paste(im, (x0 + j * tw, y0))
        d.text((x0 + 2, y0 + th), f"{r['split']}/{r['stem']} Y={r['Y_med']:.1f} {'N' if r['night'] else 'D'}", fill="black")
    FIG.mkdir(parents=True, exist_ok=True)
    W.save(FIG / f"borderline_{setname}.png")


def main():
    t0 = time.time()
    tau = calibrate()
    allrows = {"FMB": [], "M3FD": []}; zips = {}
    for s, split, stem, z, rgb_m, th_m, lab_m in sets():
        zz = zips.setdefault(str(z), zipfile.ZipFile(z))
        with Image.open(io.BytesIO(zz.read(rgb_m))) as im:
            y = ymed(im); size = im.size
        allrows[s].append({"set": s, "split": split, "stem": stem, "Y_med": y, "night": y < tau, "borderline": abs(y - tau) <= 8,
                           "w": size[0], "h": size[1], "zip": str(z), "rgb_member": rgb_m, "thermal_member": th_m,
                           "label_members": ";".join(lab_m)})
    summary = {"tau_star": tau}
    for s, rows in allrows.items():
        stems = [r["stem"] for r in rows]
        dup = len(stems) != len(set(stems))
        for r in rows:
            r["out_stem"] = f"{r['split']}_{r['stem']}" if dup else r["stem"]
        out = DATA / s; out.mkdir(parents=True, exist_ok=True)
        keys = ["set", "split", "stem", "out_stem", "Y_med", "night", "borderline", "w", "h", "rgb_member", "thermal_member", "label_members"]
        for dst in (out / "night_list_all.csv", CK / f"night_list_{s}.csv"):
            with open(dst, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
        night = [r for r in rows if r["night"]]
        with open(out / "night_list.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore"); w.writeheader(); w.writerows(night)
        contact(s, rows, zips, tau)
        summary[s] = {"n_total": len(rows), "n_night": len(night), "n_borderline": sum(r["borderline"] for r in rows),
                      "n_night_by_split": {sp: sum(1 for r in night if r["split"] == sp) for sp in sorted({r["split"] for r in rows})},
                      "stem_collision_prefixed": dup, "sizes": sorted({f"{r['w']}x{r['h']}" for r in rows})}
        print(f"[d2] {s}: {summary[s]}", flush=True)
        # extract night pairs + labels
        n_new = 0
        for r in night:
            if n_new % 100 == 0 and not free_ok():
                summary[s]["extract_stopped"] = "W: free < 10 GB"; print("[d2] STOP: W: < 10 GB", flush=True); break
            zz = zips[r["zip"]]
            for sub, m in [("rgb", r["rgb_member"]), ("thermal", r["thermal_member"])] + [("labels", x) for x in r["label_members"].split(";")]:
                if sub == "labels" and "/color/" in m:
                    sub = "labels_color"
                dst = out / "night" / sub / (r["out_stem"] + PurePosixPath(m).suffix.lower())
                if dst.exists():
                    continue
                dst.parent.mkdir(parents=True, exist_ok=True)
                try:
                    data = zz.read(m)
                except KeyError:
                    summary[s].setdefault("missing_members", []).append(m); continue
                dst.write_bytes(data)
            n_new += 1
        summary[s]["n_extracted_pairs"] = n_new
    (CK / "d2_summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print(f"[d2] done {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
