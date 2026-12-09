# Docker: train / infer / eval the night LoRA for TherA

> **Status: the image has NOT been built or run yet.** It was written on a Windows machine without Docker or WSL (2026-12-09). The native code path *was* checked on that machine: path-configurable scripts, smoke training and the released `.safetensors` (see the PR). Report any build problem as an issue.

The image packages the P6 pipeline: data preparation → VLM features → LoRA training → inference (F / FV, dark init) → evaluation. It contains **no weights and no data**; mount them as volumes.

## Requirements

- NVIDIA GPU with **≥ 8 GB** VRAM. The project ran on an RTX 5060 Ti 8 GB (Blackwell, sm_120); measured torch peaks were 3.1 GB reserved (training), 6.1 GB reserved (VLM extraction, 4-bit) and 5.4 GB allocated (inference, fp32).
- NVIDIA driver that supports **CUDA 12.8** or later (Blackwell needs cu128 builds).
- **Linux:** Docker Engine + **NVIDIA Container Toolkit**. **Windows:** Docker Desktop with the WSL 2 backend and GPU support.
- Disk: about 23 GB of weights (TherA 9.7 GB, LLaVA-1.5-7B 12.6 GB, CLIP about 1.7 GB; LLaVA/CLIP are only needed for FV / VLM features), about 2 GB of MSRS, plus outputs.
- Image size: **not measured yet**. The base `pytorch/pytorch:2.11.0-cuda12.8-cudnn9-runtime` plus two Python environments.

## Image

| Item | Value |
|---|---|
| Base | `pytorch/pytorch:2.11.0-cuda12.8-cudnn9-runtime` (torch 2.11.0, CUDA 12.8 = the P6 Windows venv) |
| Main env (train / infer / eval) | base Python + `docker/requirements-docker.txt` (freeze of the TherA venv: diffusers 0.42.0, peft 0.21.2, transformers 5.20.2, accelerate 1.15.0) |
| VLM env (`$PY_VLM` = `/opt/venv-vlm/bin/python`) | `docker/requirements-vlm.txt` (freeze of the VLM venv: transformers 4.37.2, bitsandbytes 0.50.2, peft 0.11.1, accelerate 0.27.2, numpy 1.26.4) |
| TherA code | `github.com/donkeymouse/TherA` @ `48b7394` in `/opt/TherA` + `code/thera_kit/patch_thera.py` |
| Project code | `/workspace/code/thera_kit`, scripts in `/workspace/docker/scripts` (on `PATH`) |
| User | non-root `app` (uid / gid 1000; change with `--build-arg UID=… GID=…` so files on the volumes are yours) |

Differences from the Windows venvs: `opencv-python` is replaced by `opencv-python-headless` (same version); bitsandbytes is the Linux wheel of the same version. The Dockerfile asserts torch 2.11.0 / CUDA 12.8 and Python ≤ 3.12 (needed by numpy 1.26.4).

**Alternative:** TherA's authors publish an image, `donkeymouse/thera:latest` (Docker Hub, pushed 2026-05-21). It is **not** used here as a base, because its CUDA build (and therefore sm_120 / RTX 50xx support) is unknown and its library versions differ from the ones the results were produced with. It may be enough to try plain TherA inference.

## Volumes and paths

| Container path | Content | Env var read by the code |
|---|---|---|
| `/data` | raw MSRS + everything `prepare_data.sh` builds | `DATA_ROOT` |
| `/weights` | `TherA/`, `llava-v1.5-7b/`, `lora/` | `WEIGHTS_ROOT` (also `THERA_WEIGHTS`, `LLAVA_BASE`) |
| `/runs` | training runs, generated images, eval tables, `val_noise_fixed.pt`, `zbar/` | `RUNS_ROOT` |
| `/cache/hf` | Hugging Face cache (CLIP-336), torch hub (LPIPS / DISTS backbones) | `HF_HOME`, `TORCH_HOME` |

`THERA_ROOT=/opt/TherA` (code) is set in the image. With **no** env var set, `code/thera_kit/kit_paths.py` returns the original Windows paths, so nothing changes on the original workstation.

Expected `/data` tree (you provide `MSRS/`; the rest is created):

```
/data
├── MSRS/                      # raw MSRS (not redistributed): https://github.com/Linfeng-Tang/MSRS
│   ├── train/{vi,ir}/*.png    # 1083 pairs
│   └── test/{vi,ir,Segmentation_labels}/*.png   # 361 pairs (+ labels for the per-object eval)
├── C1/msrs/                   # test, center-square crop: rgb_all, ir_all, rgb_night (182), rgb_night152, manifest_*.json
├── C1/{train_night,val30_night,train_day}/{rgb_all,ir_all}
├── splits/{train_night,val30_night,train_day}.txt   # checked against phase5_thera_diagnosis/C1/splits
├── night152_clean/            # keep/drop lists (D5) + names/ (98 RGB images, used with --names-dir)
├── val12/rgb_all              # monitor subset of val30
└── vlm_cache/{night152,val30_night}/<stem>.pt       # per-image TherA-VLM features (FV)
```

## Reproduce F from scratch

```bash
# build (from the repo root)
docker compose -f docker/docker-compose.yml build
# host folders (defaults: ../_docker/{data,weights,runs,cache_hf} relative to docker/)
export DATA_DIR=/srv/msrs_data WEIGHTS_DIR=/srv/weights RUNS_DIR=/srv/runs HF_CACHE_DIR=/srv/hf
RUN="docker compose -f docker/docker-compose.yml run --rm shell"

$RUN download_weights.sh                 # TherA @ f06978ac, LLaVA-1.5-7b @ 4481d27, CLIP-336, LoRA release (sha256-checked)
                                         # --no-vlm: skip LLaVA/CLIP (F only)   --no-lora: skip the release
$RUN prepare_data.sh --with-zbar         # C1 crops, splits, night152(-clean), val12; zbar = dark-init latent mean (GPU)
$RUN extract_vlm.sh night152             # FV only (~0.36 s/img; add val30_night for the trainer's default val cache)
docker compose -f docker/docker-compose.yml run --rm train --seed 1            # F_s1 -> /runs/F_s1 (4000 steps)
docker compose -f docker/docker-compose.yml run --rm infer --lora /runs/F_s1/ckpt/step_4000.pt --mode F
docker compose -f docker/docker-compose.yml run --rm infer --lora /runs/F_s1/ckpt/step_4000.pt --mode FV
docker compose -f docker/docker-compose.yml run --rm eval --pred /runs/infer/F_step_4000 --name F_s1
```

Use the released weights instead of training: `--lora /weights/lora/thera-night-lora-F-s0.safetensors` (or `-F-s1`, `-F-s2`). Without `prepare_data.sh --with-zbar`, `infer.sh` takes the dark-init z̄ from the release's `/weights/lora/lora_config.json` (bit-equal values). Running natively without Docker is covered in [`QUICKSTART.md`](QUICKSTART.md).

Script options (full usage is in each script's header comment, `docker/scripts/*.sh`):

| Script | Default | Options |
|---|---|---|
| `train_lora.sh` | F config: rank 16, lr 2e-4, 4000 steps, seed 1 (`--seed k` sets data seed and LoRA init seed) | `--seed --steps --lr --rank --run --stop-at -- <extra trainer args>` |
| `infer.sh` | `--mode F`, LoRA F_s0, night152, DDIM 100, `--cfg-text 3.5 --cfg-image 1.5`, seed 42, **dark init on** | `--mode F/FV --lora --rgb-dir --cache-dir --out --names --no-dark-init` |
| `eval.sh` | `diag_eval_v2` 256 / 480 px × night152 / night152-clean, then `p6_objects_v2` on CPU | `--pred --name --ref NAME=DIR (paired) --sets --sizes --no-objects --no-kid` |

`p6_objects_v2` needs predictions for all 152 night152 images. For a quick check on a few images, use `eval.sh --no-objects`.

## Time (RTX 5060 Ti 8 GB, Windows native)

| Step | Time |
|---|---|
| LoRA training, 4000 steps (F) | about 80 min (1.3 s/step) + about 1 min model load |
| Inference, DDIM 100, fp32, 480 px | about 31 s per image (night152: about 80 min) |
| VLM features (4-bit) | about 0.36 s per image + about 25 s load |
| `diag_eval_v2`, night152, one size | a few minutes on GPU |

Linux / Docker timings may differ. Results are not bit-identical across runs: GPU kernels are nondeterministic. Two identical native smoke runs differed by up to 1.4e-5 in the per-step loss after 50 steps.

## Notes

- The released **F_s0** was trained without `--init-seed` (LoRA init from the torch default seed), so it cannot be retrained bit-exactly. F_s1 / F_s2 used `--seed k --init-seed k`, which is what `train_lora.sh --seed k` does.
- The night152-clean list is shipped from the repo (decision D5). It was computed once with `p6_cpu.py` (near-duplicate search against train).
- `val_noise_fixed.pt` (shared fixed validation noise) is created on first training in `/runs` from val30 with seed 20261112.
