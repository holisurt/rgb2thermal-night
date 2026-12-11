#!/usr/bin/env python
"""Write the stem lists in handover/prompt_tuning/splits/ from files that are already committed in the repo
(no image, no workstation path). Run from anywhere: python handover/prompt_tuning/scripts/export_splits.py [--check]

  night182.txt        MSRS test, night (C1 manifest, cond == night)              phase4_model_comparison/protocol_C1/msrs/manifest_c1.json
  night152.txt        report set (= night182 - night30)                          .../manifest_night152.json
  night30_dev.txt     dev set from MSRS TEST (= night182 - night152)              (derived, assert n = 30)
  night152_clean.txt  98 stems of night152 kept by decision D5                   phase6_lora_finetune/night152_clean/night152_clean.json
  val30_night.txt     30 MSRS TRAIN night frames (TherA palette / prompt / ckpt   phase5_thera_diagnosis/C1/splits/splits.json
                      selection)
  train_night.txt     517 MSRS TRAIN night frames (LoRA training, z-bar)          phase5_thera_diagnosis/C1/splits/train_night.txt
--check: only compare with the files already in splits/ (exit 1 on any difference).
"""
import argparse, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1] / "splits"

def stems_of(items):
    return sorted(Path(it["name"]).stem for it in items)

def build():
    c1 = json.loads((REPO / "phase4_model_comparison/protocol_C1/msrs/manifest_c1.json").read_text(encoding="utf-8"))
    n152 = json.loads((REPO / "phase4_model_comparison/protocol_C1/msrs/manifest_night152.json").read_text(encoding="utf-8"))
    clean = json.loads((REPO / "phase6_lora_finetune/night152_clean/night152_clean.json").read_text(encoding="utf-8"))
    sp = json.loads((REPO / "phase5_thera_diagnosis/C1/splits/splits.json").read_text(encoding="utf-8"))
    train = [l.strip() for l in (REPO / "phase5_thera_diagnosis/C1/splits/train_night.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    night182 = stems_of([it for it in c1["items"] if it["cond"] == "night"])
    night152 = stems_of(n152["items"])
    night30 = sorted(set(night182) - set(night152))
    keep = sorted(Path(s).stem for s in clean["keep"])
    val30 = sorted(sp["val30_night"])
    assert len(night182) == 182 and len(night152) == 152 and len(night30) == 30, (len(night182), len(night152), len(night30))
    assert set(night152) <= set(night182) and len(keep) == 98 and set(keep) <= set(night152)
    assert len(val30) == 30 and len(train) == 517 and not (set(val30) & set(train))
    assert not (set(train) | set(val30)) & set(night182), "train/val must be disjoint from MSRS test"
    return {"night182.txt": night182, "night152.txt": night152, "night30_dev.txt": night30,
            "night152_clean.txt": keep, "val30_night.txt": val30, "train_night.txt": sorted(train)}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--check", action="store_true"); a = ap.parse_args()
    lists, bad = build(), 0
    OUT.mkdir(parents=True, exist_ok=True)
    for name, stems in lists.items():
        txt = "\n".join(stems) + "\n"; p = OUT / name
        if a.check:
            same = p.exists() and p.read_text(encoding="utf-8") == txt
            bad += not same; print(f"{name:20s} n={len(stems):3d} {'identical' if same else 'DIFFERS'}")
        else:
            p.write_text(txt, encoding="utf-8", newline="\n"); print(f"{name:20s} n={len(stems):3d} -> {p.relative_to(REPO)}")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
