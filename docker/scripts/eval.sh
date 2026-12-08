#!/usr/bin/env bash
# Evaluate one prediction dir on MSRS night152 with the P6 evaluators:
#   diag_eval_v2.py  PSNR / SSIM / LPIPS / DISTS / KID, pearson, hot_frac, hot_precision, false_hot_per_img, edge 3-way
#                    (c_kept / c_leak / c_hall / c_lost, mEF1), paired bootstrap with --pair; 256 px (tol 2) and 480 px (tol 4)
#                    on night152 (152) and night152-clean (98, D5). Hot-object metrics are reported at 256 px only (D8).
#   p6_objects_v2.py per-object hot state (person / car / bike) on CPU -> recall / FP rate (+ p6_objects_paired.py with --ref)
# Usage: eval.sh --pred DIR [--name NAME] [--ref NAME=DIR ...] [--sets "full clean"] [--sizes "256 480"] [--no-objects] [--no-kid]
# --ref adds another prediction dir and a paired comparison NAME_pred - NAME_ref (per-image bootstrap).
set -euo pipefail
D="${DATA_ROOT:-/data}"; R="${RUNS_ROOT:-/runs}"; K="${KIT:-/workspace/code/thera_kit}"
PRED=""; NAME=""; REFS=(); SETS="full clean"; SIZES="256 480"; OBJ=1; KID=()
while [ $# -gt 0 ]; do case "$1" in
  --pred) PRED="$2"; shift 2 ;; --name) NAME="$2"; shift 2 ;; --ref) REFS+=("$2"); shift 2 ;;
  --sets) SETS="$2"; shift 2 ;; --sizes) SIZES="$2"; shift 2 ;; --no-objects) OBJ=0; shift ;; --no-kid) KID=(--no-kid); shift ;;
  *) echo "unknown arg $1"; exit 2 ;; esac; done
[ -n "$PRED" ] || { echo "--pred DIR required"; exit 2; }
NAME="${NAME:-$(basename "$PRED")}"; MS="$D/C1/msrs"; OUTB="$R/eval/$NAME"
DEV=cpu; python -c "import torch,sys; sys.exit(0 if torch.cuda.is_available() else 1)" && DEV=cuda
for set in $SETS; do for sz in $SIZES; do
  tol=2; [ "$sz" = "480" ] && tol=4
  A=(--gt "$MS/ir_all" --rgb "$MS/rgb_all" --manifest "$MS/manifest_night152.json" --size "$sz" --tol "$tol" --device "$DEV"
     --out "$OUTB/eval_${set}_${sz}" --pred "$NAME=$PRED" "${KID[@]}")
  for r in "${REFS[@]}"; do A+=(--pred "$r" --pair "$NAME:${r%%=*}"); done
  [ "$set" = "clean" ] && A+=(--names-dir "$D/night152_clean/names")
  echo "== diag_eval_v2 $set ${sz}px -> $OUTB/eval_${set}_${sz}"
  (cd "$K/.." && python "$K/diag_eval_v2.py" "${A[@]}")
done; done
if [ "$OBJ" = "1" ]; then
  M=(--threads 1 --no-default-models --model "$NAME=$PRED" --out-name "objects_v2_$NAME")
  PAIRS=""
  for r in "${REFS[@]}"; do M+=(--model "$r"); PAIRS="${PAIRS:+$PAIRS,}$NAME:${r%%=*}"; done
  echo "== p6_objects_v2 (CPU) -> $R/cpu/objects_v2_$NAME"
  python "$K/p6_objects_v2.py" "${M[@]}"
  if [ -n "$PAIRS" ]; then
    python "$K/p6_objects_paired.py" --threads 1 --src-name "objects_v2_$NAME" --pairs "$PAIRS" --out-name "objects_paired_$NAME"
  fi
fi
echo "-> $OUTB, $R/cpu/objects_v2_$NAME"
