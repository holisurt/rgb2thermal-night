#!/usr/bin/env bash
# Build every data set used by P6 from raw MSRS (protocol C1 = center-square crop, native resolution).
# Expects raw MSRS at $DATA_ROOT/MSRS/{train,test}/{vi,ir} and $DATA_ROOT/MSRS/test/Segmentation_labels (objects eval).
# Produces (same scripts / rules as the Windows run, see docs/DOCKER.md):
#   C1/msrs                       test set: rgb_all, ir_all, rgb_night (182), rgb_night30, rgb_night152, manifest_*.json
#   splits/*.txt                  train_night (517), val30_night (30), train_day (536) from MSRS train (make_splits_p5.py)
#   C1/{train_night,val30_night,train_day}   C1 crops of those splits
#   night152_clean/               keep/drop lists (from the repo, decision D5) + names/ = the 98 RGB images (--names-dir)
#   val12/rgb_all                 12 uniform-index images of val30 (monitor set, rule of p6_post.py setup)
# Then checks the split lists against the ones committed in the repo (must be identical).
# Usage: prepare_data.sh [--with-zbar]   (--with-zbar: also compute the dark-init latent mean on the GPU -> $RUNS_ROOT/zbar)
set -euo pipefail
D="${DATA_ROOT:-/data}"; R="${RUNS_ROOT:-/runs}"; K="${KIT:-/workspace/code/thera_kit}"; META=/workspace/meta
M="$D/MSRS"
for d in "$M/train/vi" "$M/train/ir" "$M/test/vi" "$M/test/ir"; do [ -d "$d" ] || { echo "missing $d"; exit 1; }; done

python "$K/prep_c1.py" --dataset msrs --rgb-dir "$M/test/vi" --ir-dir "$M/test/ir" --out "$D/C1/msrs"
python "$K/make_night152.py" --c1 "$D/C1/msrs"
python "$K/make_splits_p5.py" --train-vi "$M/train/vi" --test-c1 "$D/C1/msrs" --out "$D/splits"
for s in train_night val30_night train_day; do
  python "$K/prep_c1.py" --dataset msrs --rgb-dir "$M/train/vi" --ir-dir "$M/train/ir" --names-file "$D/splits/$s.txt" --out "$D/C1/$s"
done

# split lists must equal the ones used in the project
for s in train_night val30_night train_day; do
  if diff -q <(tr -d '\r' < "$META/splits/$s.txt" | sed '/^$/d') <(sed '/^$/d' "$D/splits/$s.txt") >/dev/null; then echo "split $s: identical to repo"
  else echo "WARNING split $s differs from the repo list ($META/splits/$s.txt)"; fi
done

# night152-clean (98 images): lists are shipped (computed once by p6_cpu.py neardup, decision D5)
mkdir -p "$D/night152_clean/names"
cp "$META/night152_clean/"night152_clean* "$D/night152_clean/"
python - "$D" <<'EOF'
import json, shutil, sys
from pathlib import Path
D = Path(sys.argv[1]); keep = json.loads((D / "night152_clean/night152_clean.json").read_text(encoding="utf-8"))["keep"]
src = D / "C1/msrs/rgb_night152"; dst = D / "night152_clean/names"
for s in keep:
    n = s if s.endswith(".png") else f"{s}.png"; shutil.copy2(src / n, dst / n)
print(f"night152_clean: {len(keep)} images -> {dst}")
EOF

# val12 (monitor set) = val30 sorted stems at round(linspace(0, 29, 12)) (p6_post.py setup)
python - "$D" <<'EOF'
import shutil, sys
from pathlib import Path
import numpy as np
D = Path(sys.argv[1]); v30 = sorted(p.stem for p in (D / "C1/val30_night/rgb_all").glob("*.png")); assert len(v30) == 30
idx = [int(round(x)) for x in np.linspace(0, 29, 12)]; out = D / "val12/rgb_all"; out.mkdir(parents=True, exist_ok=True)
for i in idx: shutil.copy2(D / "C1/val30_night/rgb_all" / f"{v30[i]}.png", out / f"{v30[i]}.png")
(D / "val12/names.txt").write_text("\n".join(f"{v30[i]}.png" for i in idx), encoding="utf-8"); print("val12:", [v30[i] for i in idx])
EOF
if diff -q <(tr -d '\r' < "$META/val12/names.txt") <(cat "$D/val12/names.txt") >/dev/null; then echo "val12: identical to repo"; else echo "WARNING val12 differs from repo"; fi

if [ "${1:-}" = "--with-zbar" ]; then
  # dark-init latent mean of the 517 train_night IR images (480 px, VAE mode * sf); project value:
  # [-0.7266433238983154, -1.6502012014389038, 0.6329659819602966, 0.7675891518592834]
  cd "$K" && python latent_mean.py --ir-dir "$D/C1/train_night/ir_all" --out "$R/zbar/train_night_latent_mean.pt"
fi
echo "prepare_data done -> $D"
