"""CP5 seed inventory -> P4/P9/seed_inventory.csv: domain x pipeline x source (TG/B) x seed -> images present, images needed,
fusion evaluated (R2 rows for that seed with every image, in any eval root: P7 eval / eval_cp2 / eval_cp3 / P9 eval)."""
import csv, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
from cp5_common import ROOT, P9, now
sys.path.insert(0, str(ROOT / "P4" / "P7" / "tools"))
import json

P4 = ROOT / "P4"
CLEAN = sorted(json.loads((P4 / "P6" / "night152_clean" / "night152_clean.json").read_text(encoding="utf-8"))["keep"])


def names(d):
    return [Path(l).stem for l in (ROOT / "data" / d / "names.txt").read_text(encoding="utf-8").split()]


def tg_msrs(k):
    return P4 / "runs" / ("thermalgen_L2e20_msrsN_s42" if k == 42 else f"thermalgen_L2e20_msrsN_night152_s{k}")


def b_msrs(k):
    return P4 / "P5" / "runs" / ("thera_vlm4b_night_darkinit_night152_s42" if k == 42 else f"thera_vlm4b_night_darkinit_clean98_s{k}")


DOMS = {  # tag: (domain, pipeline, names, tg_dir(k), b_dir(k))
    "msrs": ("MSRS", "TG10 (in-dist)", CLEAN, tg_msrs, b_msrs),
    "fmb": ("FMB", "TG10", names("FMB_v2"), lambda k: P4 / "runs" / f"thermalgen_L2e20_fmb_s{k}", lambda k: P4 / "P5" / "runs" / f"thera_vlm4b_night_darkinit_fmb_s{k}"),
    "fmb7": ("FMB", "TG7 (D26)", names("FMB_v2"), lambda k: P4 / "runs" / f"thermalgen_L2e20_fmb_style7_s{k}", lambda k: P4 / "P5" / "runs" / f"thera_vlm4b_night_darkinit_fmb_s{k}"),
    "m3fdN": ("M3FD-N", "TG7 (CP1)", names("M3FD_v2"), lambda k: P4 / "runs" / f"thermalgen_L2e20_m3fdN_s{k}", lambda k: P4 / "P5" / "runs" / f"thera_vlm4b_night_darkinit_m3fdN_s{k}"),
    "kaistN": ("KAIST-N", "TG14", names("KAIST_v2"), lambda k: P4 / "runs" / f"thermalgen_L2e20_kaistN_s{k}", lambda k: P4 / "P5" / "runs" / f"thera_vlm4b_night_darkinit_kaistN_s{k}"),
}
if (ROOT / "data" / "LLVIP_v2" / "names.txt").exists():
    DOMS["llvipN"] = ("LLVIP-N", "TG LLVIP style", names("LLVIP_v2"), lambda k: P4 / "runs" / f"thermalgen_L2e20_llvipN_s{k}",
                      lambda k: P4 / "P5" / "runs" / f"thera_vlm4b_night_darkinit_llvipN_s{k}")


def r2_evaluated(tag):
    roots = [P4 / "P7" / r / tag for r in ("eval", "eval_cp2", "eval_cp3")] + [P9 / "eval" / tag]
    got = {}
    for rt in roots:
        if not rt.exists():
            continue
        for f in rt.glob("*/per_image.csv"):
            if f.parent.name.startswith(("e8", "ens", "sym")):
                continue
            for r in csv.DictReader(open(f, encoding="utf-8")):
                if r["config"] == "R2":
                    got.setdefault(r["seed"], set()).add(r["name"])
    return got


rows = []
for tag, (dom, pipe, nm, tgd, bd) in DOMS.items():
    ev = r2_evaluated(tag)
    for src, fn in (("TG", tgd), ("B", bd)):
        for k in range(42, 52):
            d = fn(k)
            have = sum((d / f"{s}.png").exists() for s in nm) if d.exists() else 0
            fus = len(ev.get(str(k), set()) & set(nm))
            rows.append({"domain": dom, "tag": tag, "pipeline": pipe, "source": src, "seed": k, "images_have": have, "images_need": len(nm),
                         "complete": have >= len(nm), "fusion_evaluated": "yes" if fus >= len(nm) else (f"partial {fus}" if fus else "no"),
                         "dir": str(d)})
out = P9 / "seed_inventory.csv"
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(now(), "->", out)
for tag in DOMS:
    for src in ("TG", "B"):
        rr = [r for r in rows if r["tag"] == tag and r["source"] == src]
        full = [r["seed"] for r in rr if r["complete"]]
        part = [f"s{r['seed']} {r['images_have']}/{r['images_need']}" for r in rr if 0 < r["images_have"] < r["images_need"]]
        fus = [r["seed"] for r in rr if r["fusion_evaluated"] == "yes"]
        print(f"{tag:7s} {src:2s} complete {full} partial {part} fusion-evaluated {fus if src == 'B' else '-'}")
