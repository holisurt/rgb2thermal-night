#!/usr/bin/env bash
# Generate thermal images with TherA + night LoRA (P6 protocol: DDIM 100, --cfg-text 3.5 --cfg-image 1.5, fp32, seed 42
# per image, dark init ON by default).
#   F  : palette NIGHT.pt                                   (main variant)
#   FV : per-image TherA-VLM cache ($DATA_ROOT/vlm_cache/<set>, extract_vlm.sh) (secondary variant)
# Usage: infer.sh [--mode F|FV] [--lora FILE] [--rgb-dir DIR] [--cache-dir DIR] [--out DIR] [--names FILE] [--no-dark-init]
# Defaults: --mode F, --lora $WEIGHTS_ROOT/lora/thera-night-lora-F-s0.safetensors, --rgb-dir $DATA_ROOT/C1/msrs/rgb_night152,
#           --cache-dir $DATA_ROOT/vlm_cache/night152, --out $RUNS_ROOT/infer/<mode>_<lora name>,
#           zbar $ZBAR, else $RUNS_ROOT/zbar/train_night_latent_mean.pt (prepare_data.sh --with-zbar), else the 4 values
#           in the release's $WEIGHTS_ROOT/lora/lora_config.json (bit-equal float32; no MSRS needed).
set -euo pipefail
D="${DATA_ROOT:-/data}"; W="${WEIGHTS_ROOT:-/weights}"; R="${RUNS_ROOT:-/runs}"; K="${KIT:-/workspace/code/thera_kit}"
MODE=F; LORA="$W/lora/thera-night-lora-F-s0.safetensors"; RGB="$D/C1/msrs/rgb_night152"; CACHE="$D/vlm_cache/night152"
OUT=""; NAMES=""; DARK=1; ZBAR="${ZBAR:-$R/zbar/train_night_latent_mean.pt}"
[ -f "$ZBAR" ] || ZBAR="$W/lora/lora_config.json"   # fallback: zbar from the release config (download_checkpoints.py)
while [ $# -gt 0 ]; do case "$1" in
  --mode) MODE="$2"; shift 2 ;; --lora) LORA="$2"; shift 2 ;; --rgb-dir) RGB="$2"; shift 2 ;; --cache-dir) CACHE="$2"; shift 2 ;;
  --out) OUT="$2"; shift 2 ;; --names) NAMES="$2"; shift 2 ;; --no-dark-init) DARK=0; shift ;;
  *) echo "unknown arg $1"; exit 2 ;; esac; done
OUT="${OUT:-$R/infer/${MODE}_$(basename "${LORA%.*}")}"
ARGS=(--rgb-dir "$RGB" --output-dir "$OUT" --lora "$LORA" --num-steps 100 --cfg-text 3.5 --cfg-image 1.5 --seed 42 --skip-existing)
case "$MODE" in
  F)  ARGS+=(--reference-cache "$W/TherA/palettes/NIGHT.pt") ;;
  FV) ARGS+=(--cache-dir "$CACHE") ;;
  *)  echo "--mode must be F or FV"; exit 2 ;;
esac
if [ "$DARK" = "1" ]; then
  [ -f "$ZBAR" ] || { echo "dark init needs $ZBAR (run download_weights.sh / prepare_data.sh --with-zbar, or set ZBAR=...)"; exit 1; }
  ARGS+=(--init-mean "$ZBAR")
fi
[ -n "$NAMES" ] && ARGS+=(--names "$NAMES")
cd "$K" && python thera_infer_lora.py "${ARGS[@]}"
echo "-> $OUT"
