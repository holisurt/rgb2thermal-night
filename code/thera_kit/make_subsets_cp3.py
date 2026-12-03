#!/usr/bin/env python
"""CP3 diagnostic subsets (uniform-index, same rule as prep_c1.py night30: idx = round(i*(n-1)/(k-1))).

day30  : 30 of C1/msrs/rgb_day (sorted stems) -> C1/msrs/rgb_day30 + side manifest C1/msrs/manifest_day30.json
         (items copied from manifest_c1.json; manifest_c1.json itself is NOT modified).
flir20 : 20 of ThermalGen's FLIR 361-list (Phase 1.x sample_manifests/flir_361.txt, list order)
         -> C1/flir20_names.txt + staging dir with RGB/IR copies renamed to one shared stem FLIR_xxxxx
         (FLIR aligned uses *_RGB.jpg / *_PreviewData.jpeg, prep_c1.py matches RGB/IR by identical stem).

  python make_subsets_cp3.py day30
  python make_subsets_cp3.py flir20 --stage <tmp dir>
"""
import argparse, json, shutil
from pathlib import Path

P4 = Path(r"W:\RGB2Thermal\P4")
TG = Path(r"W:\RGB2Thermal\ThermalGen")
FLIR_LIST = TG / "results_sampling_steps/sample_manifests/flir_361.txt"

def uniform_idx(n, k):
    k = min(k, n)
    return [round(i * (n - 1) / max(k - 1, 1)) for i in range(k)]

def day30():
    c1 = P4 / "C1/msrs"
    day = sorted(p.name for p in (c1 / "rgb_day").glob("*.png"))
    pick = [day[i] for i in uniform_idx(len(day), 30)]
    out = c1 / "rgb_day30"
    if out.exists() and sorted(p.name for p in out.glob("*.png")) != pick:
        raise SystemExit(f"{out} exists with different content")
    out.mkdir(exist_ok=True)
    for n in pick:
        shutil.copy2(c1 / "rgb_day" / n, out / n)
    man = json.loads((c1 / "manifest_c1.json").read_text(encoding="utf-8"))
    items = {it["name"]: it for it in man["items"]}
    assert all(items[n]["cond"] == "day" for n in pick)
    side = {"protocol": man["protocol"], "dataset": "msrs", "parent_manifest": "manifest_c1.json",
            "subset": "day30", "rule": "uniform-index 30 of sorted rgb_day: idx=round(i*(n-1)/29)",
            "n_source": len(day), "n": len(pick), "items": [items[n] for n in pick]}
    (c1 / "manifest_day30.json").write_text(json.dumps(side, indent=1), encoding="utf-8")
    print(f"day30: {len(pick)} of {len(day)} -> {out}  ({pick[0]} .. {pick[-1]})")

def flir20(stage):
    rows = [l.split("\t") for l in FLIR_LIST.read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")]
    hdr, rows = rows[0], rows[1:]
    assert hdr[:5] == ["selection_position", "source_index", "sample_id", "rgb_path", "thermal_path"], hdr
    assert len(rows) == 361, len(rows)
    pick = [rows[i] for i in uniform_idx(len(rows), 20)]
    stage = Path(stage)
    if stage.exists():
        raise SystemExit(f"staging dir exists: {stage}")
    (stage / "rgb").mkdir(parents=True); (stage / "ir").mkdir()
    names = []
    for r in pick:
        rgb, ir = TG / r[3], TG / r[4]
        stem = r[2].replace("_PreviewData", "")
        assert rgb.is_file() and ir.is_file(), (rgb, ir)
        shutil.copy2(rgb, stage / "rgb" / f"{stem}{rgb.suffix}")
        shutil.copy2(ir, stage / "ir" / f"{stem}{ir.suffix}")
        names.append((stem, r[0], r[1], r[3], r[4]))
    (P4 / "C1/flir20_names.txt").write_text("\n".join(n[0] for n in names) + "\n", encoding="utf-8")
    (P4 / "C1/flir20_source.tsv").write_text(
        "# 20 uniform-index of ThermalGen flir_361.txt (FLIR ADAS aligned, validation split)\n"
        "stem\tselection_position\tsource_index\trgb_path\tthermal_path\n"
        + "".join("\t".join(n) + "\n" for n in names), encoding="utf-8")
    print(f"flir20: {len(names)} staged in {stage}  ({names[0][0]} .. {names[-1][0]})")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["day30", "flir20"]); ap.add_argument("--stage", default=None)
    a = ap.parse_args()
    day30() if a.what == "day30" else flir20(a.stage)
