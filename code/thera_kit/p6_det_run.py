#!/usr/bin/env python
"""P6 regression helper: run a training script (v1 or v2, files unchanged) with deterministic CUDA kernels.
  python p6_det_run.py train_thera_lora.py --out ... --steps 4000 --stop-at 30
Sets CUBLAS_WORKSPACE_CONFIG, cudnn.deterministic, benchmark off, use_deterministic_algorithms(True, warn_only=True)
(ops without a deterministic CUDA kernel only warn; they are listed in stderr)."""
import os, runpy, sys
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
import torch
torch.backends.cudnn.deterministic = True
torch.backends.cudnn.benchmark = False
torch.use_deterministic_algorithms(True, warn_only=True)
# memory-efficient / flash SDPA backward are non-deterministic (warned in the first attempt) -> math SDPA only
torch.backends.cuda.enable_mem_efficient_sdp(False); torch.backends.cuda.enable_flash_sdp(False)
torch.backends.cuda.enable_math_sdp(True)
script = sys.argv[1]; sys.argv = sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
runpy.run_path(script, run_name="__main__")
