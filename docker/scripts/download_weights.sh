#!/usr/bin/env bash
# Download every third-party weight at the revision used in the project, plus the project LoRA (GitHub release).
#   /weights/TherA          HF donkeymouse/TherA @ f06978ac (MIT)        ~ model.pt, merged_models/, TherA_VLM/, stable-diffusion/, palettes/
#   /weights/llava-v1.5-7b  HF liuhaotian/llava-v1.5-7b @ 4481d27         (only for FV / VLM feature extraction)
#   $HF_HOME                HF openai/clip-vit-large-patch14-336 @ ce19dc9 (vision tower loaded by LLaVA)
#   /weights/lora           project release v0.6-night-lora (SHA256-checked)
# All repos are public: no HF token needed. unet_ema.pt (3.3 GB, not used by inference/training) is skipped.
# Usage: download_weights.sh [--no-vlm] [--no-lora]
set -euo pipefail
VLM=1; LORA=1
for a in "$@"; do case "$a" in --no-vlm) VLM=0 ;; --no-lora) LORA=0 ;; *) echo "unknown arg $a"; exit 2 ;; esac; done
W="${WEIGHTS_ROOT:-/weights}"
export VLM LORA W
python - <<'EOF'
import os
from huggingface_hub import snapshot_download
W = os.environ["W"]
p = snapshot_download("donkeymouse/TherA", revision="f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8",
                      local_dir=f"{W}/TherA", ignore_patterns=["unet_ema.pt"])
print("TherA ->", p)
if os.environ["VLM"] == "1":
    p = snapshot_download("liuhaotian/llava-v1.5-7b", revision="4481d270cc22fd5c4d1bb5df129622006ccd9234",
                          local_dir=f"{W}/llava-v1.5-7b")
    print("LLaVA-1.5-7b ->", p)
    p = snapshot_download("openai/clip-vit-large-patch14-336", revision="ce19dc912ca5cd21c8a653c79e251e808ccabcd1")
    print("CLIP ViT-L/14-336 (HF cache) ->", p)
EOF
if [ "$LORA" = "1" ]; then
  python /workspace/scripts/download_checkpoints.py --dest "$W/lora"
fi
echo "done: $(du -sh "$W" 2>/dev/null | cut -f1) in $W"
