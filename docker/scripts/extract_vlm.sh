#!/usr/bin/env bash
# Per-image TherA-VLM features (LLaVA-1.5-7B + TherA_VLM LoRA, 4-bit NF4, night-aware prompt) -> $DATA_ROOT/vlm_cache/<set>/<stem>.pt
# Needed for FV (night152) and for the default val cache of the trainer (val30_night, only used with --cond-cache-dir).
# Runs in the separate VLM env (/opt/venv-vlm: transformers 4.37.2, bitsandbytes 0.50.2). ~0.36 s/img + ~25 s load; ~6 GB VRAM.
# Usage: extract_vlm.sh [SET ...]   SET in: night152 (default) | val30_night | train_night | <any dir with *.png>
set -euo pipefail
D="${DATA_ROOT:-/data}"; K="${KIT:-/workspace/code/thera_kit}"; PYV="${PY_VLM:-/opt/venv-vlm/bin/python}"
PROMPT="How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects"
SETS=("$@"); [ ${#SETS[@]} -eq 0 ] && SETS=(night152)
for s in "${SETS[@]}"; do
  case "$s" in
    night152)    IMG="$D/C1/msrs/rgb_night152" ;;
    val30_night) IMG="$D/C1/val30_night/rgb_all" ;;
    train_night) IMG="$D/C1/train_night/rgb_all" ;;
    *)           IMG="$s"; s="$(basename "$s")" ;;
  esac
  echo "== VLM extract $s: $IMG -> $D/vlm_cache/$s"
  "$PYV" "$K/extract_vlm_cache.py" --images "$IMG" --out "$D/vlm_cache/$s" --prompt "$PROMPT" --skip-existing
done
