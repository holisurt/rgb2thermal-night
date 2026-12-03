#!/usr/bin/env python
"""Phase 5 data split from MSRS *train* (names files only; images are made by prep_c1.py, unchanged).

  val30_night : 30 night stems, uniform-index over sorted train-N stems (same formula as prep_c1's night30), FIXED
  train_night : all other train-N stems
  train_day   : all train-D stems
Asserts no stem overlaps the frozen test set (C1/msrs) and that train/val are disjoint.

  python make_splits_p5.py --train-vi <MSRS>/train/vi --test-c1 C1/msrs --out P5/C1/splits
"""
import argparse, json, re
from pathlib import Path

EXTS = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--train-vi", required=True); ap.add_argument("--test-c1", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--k", type=int, default=30)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    stems = sorted({p.stem for p in Path(a.train_vi).iterdir() if p.suffix.lower() in EXTS})
    night = [s for s in stems if re.search(r"N$", s)]
    day = [s for s in stems if re.search(r"D$", s)]
    other = [s for s in stems if not re.search(r"[DN]$", s)]
    k = a.k; idx = [round(i * (len(night) - 1) / max(k - 1, 1)) for i in range(k)]
    val = [night[i] for i in idx]
    assert len(set(val)) == k, "uniform index produced duplicates"
    train_n = [s for s in night if s not in set(val)]
    test = {p.stem for p in (Path(a.test_c1) / "rgb_all").iterdir() if p.suffix.lower() in EXTS}
    splits = {"train_night": train_n, "val30_night": val, "train_day": day}
    for n, v in splits.items():
        ov = sorted(set(v) & test)
        assert not ov, f"{n} overlaps test: {ov[:5]}"
        (out / f"{n}.txt").write_text("\n".join(v) + "\n", encoding="utf-8")
    assert not (set(train_n) & set(val))
    info = {"source": a.train_vi, "n_train_total": len(stems), "n_train_N": len(night), "n_train_D": len(day),
            "n_other": len(other), "counts": {n: len(v) for n, v in splits.items()},
            "val30_rule": "round(i*(nN-1)/(k-1)), i=0..k-1 over sorted train-N stems (same as prep_c1 night30)",
            "test_overlap": 0, "n_test_stems_checked": len(test), "val30_night": val}
    (out / "splits.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
    print(json.dumps({k2: v for k2, v in info.items() if k2 != "val30_night"}, indent=1))

if __name__ == "__main__":
    main()
