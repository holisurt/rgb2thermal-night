"""CP1 D-a step 3 (new file): visual labels (labels_visual_<set>.txt: 'idx label') + label_sample.csv -> data/<set>_v2/night_labels_<set>.csv
(idx, file, split, label, id). The labels were assigned by looking at the RGB-only sheets, before any model was fitted."""
import csv, sys
from pathlib import Path
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT, state_update

for ds in sys.argv[1:]:
    lab = {}
    for line in (ROOT / "P4" / "P7" / "tools" / f"labels_visual_{ds}.txt").read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            i, l = line.split(); assert l in "NDT"; lab[int(i)] = l
    smp = list(csv.DictReader(open(ROOT / "data" / f"{ds}_v2" / "label_sample.csv", encoding="utf-8")))
    assert len(lab) == len(smp) == 384, (len(lab), len(smp))
    with open(ROOT / "data" / f"{ds}_v2" / f"night_labels_{ds}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["idx", "file", "split", "label", "id"])
        for r in smp:
            w.writerow([r["idx"], r["file"], r["split"], lab[int(r["idx"])], r["id"]])
    print(ds, {k: sum(v == k for v in lab.values()) for k in "NDT"})
    state_update(phase="D", step=f"D-a3 labels {ds}", done=f"D-a3-labels-{ds}")
