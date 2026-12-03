#!/usr/bin/env python
"""Report split night152 = night182 - night30 (C1/msrs). Copies RGB into rgb_night152 and writes manifest_night152.json
(same item schema as manifest_c1.json; manifest_c1.json is not modified).

  python make_night152.py --c1 C1/msrs
"""
import argparse, json, shutil
from pathlib import Path

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--c1", required=True); a = ap.parse_args()
    c1 = Path(a.c1)
    man = json.loads((c1 / "manifest_c1.json").read_text(encoding="utf-8"))
    night = sorted(it["name"] for it in man["items"] if it["cond"] == "night")
    n30 = {p.name for p in (c1 / "rgb_night30").glob("*.png")}
    assert len(night) == 182 and len(n30) == 30 and n30 <= set(night)
    keep = [n for n in night if n not in n30]
    out = c1 / "rgb_night152"; out.mkdir(exist_ok=True)
    for n in keep:
        shutil.copy2(c1 / "rgb_all" / n, out / n)
    items = [it for it in man["items"] if it["name"] in set(keep)]
    sub = {"protocol": man["protocol"], "dataset": man["dataset"], "derived_from": "manifest_c1.json",
           "rule": "cond==night minus rgb_night30 (night30 = dev set)", "n": len(items), "items": items}
    (c1 / "manifest_night152.json").write_text(json.dumps(sub, indent=1), encoding="utf-8")
    print(f"night182={len(night)} night30={len(n30)} night152={len(keep)} -> {out}")

if __name__ == "__main__":
    main()
