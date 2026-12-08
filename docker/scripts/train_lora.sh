#!/usr/bin/env bash
# Train the night LoRA. Defaults = configuration F (D14): rank 16, alpha 16, lr 2e-4, warmup 100 + cosine, 4000 steps,
# batch 1 x accum 4, palette NIGHT, data seed = LoRA init seed = --seed. Output: $RUNS_ROOT/<run>/{config.json,
# train_log.csv, val_loss.csv, ckpt/step_XXXX.pt (+ .json), run_summary.json}. ~1.3 s/step on an RTX 5060 Ti (~80 min).
# Note: the released F_s0 was trained with --seed 0 and NO --init-seed (LoRA init from the torch default seed), so it cannot
# be reproduced bit-exactly; F_s1 / F_s2 used --seed k --init-seed k (= this script with --seed 1 / 2).
# Usage: train_lora.sh [--seed N] [--steps N] [--lr X] [--rank N] [--run NAME] [--stop-at N] [-- extra trainer args]
set -euo pipefail
SEED=1; STEPS=4000; LR=2e-4; RANK=16; RUN=""; STOP=""; EXTRA=()
while [ $# -gt 0 ]; do case "$1" in
  --seed) SEED="$2"; shift 2 ;; --steps) STEPS="$2"; shift 2 ;; --lr) LR="$2"; shift 2 ;; --rank) RANK="$2"; shift 2 ;;
  --run) RUN="$2"; shift 2 ;; --stop-at) STOP="$2"; shift 2 ;; --) shift; EXTRA=("$@"); break ;;
  *) echo "unknown arg $1"; exit 2 ;; esac; done
R="${RUNS_ROOT:-/runs}"; K="${KIT:-/workspace/code/thera_kit}"; RUN="${RUN:-F_s$SEED}"
ARGS=(--out "$R/$RUN" --ckpt-subdir ckpt --steps "$STEPS" --lr "$LR" --lora-rank "$RANK" --lora-alpha "$RANK"
      --seed "$SEED" --init-seed "$SEED" --run-id "$RUN" --idea "docker train_lora.sh (F config)")
[ -n "$STOP" ] && ARGS+=(--stop-at "$STOP")
nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv,noheader || true
cd "$K" && python train_thera_lora_v2.py "${ARGS[@]}" "${EXTRA[@]}"
