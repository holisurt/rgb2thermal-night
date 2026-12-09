# Quickstart: thermal images from your own RGB images (night LoRA for TherA)

Three steps on **Windows (PowerShell)** or **Linux (bash)**: **install → download → run**. No Docker and no dataset are needed. Inputs can be any RGB images: photos, frames, simulator renders.

- **F** (default) = TherA + the project's night LoRA + the fixed `NIGHT` palette + dark init. This is the main model.
- **FV** = F + per-image TherA-VLM features (LLaVA-1.5-7B, 4-bit). It is slightly better on MSRS, but needs a second Python env and 15 GB more weights.

> **Tested** on 2026-12-10 from a fresh clone (Windows 11, RTX 5060 Ti 8 GB, Python 3.11.9). F and FV reproduced the project's outputs **byte-for-byte** on MSRS val30 frames. The Linux commands follow the same steps but have **not** been run on Linux yet.

## Requirements

| | F | F + FV |
|---|---|---|
| GPU | **NVIDIA, ≥ 8 GB VRAM** (peak 5.4 GB) | same (VLM step peak 6.1 GB) |
| Driver | supports **CUDA 12.8** or later (RTX 50xx / Blackwell needs it) | same |
| CPU-only | **not supported** | not supported |
| Python | 3.11 (3.12 at most), `git` | same |
| Download | 10.4 GB weights + about 3 GB Python packages | 25.7 GB weights + about 3 GB packages |
| Disk | **about 19 GB** | **about 39 GB** (two Python envs of about 5 GB each; `pip cache purge` frees 3 GB afterwards) |
| Time | install about 3 min, download about 2 min at 100 MB/s, then **about 32 s per image** (+ 35 s start-up) | + 35 s VLM start-up + 0.4 s per image |

## Three commands

**Windows (PowerShell)**
```powershell
git -c core.longpaths=true clone https://github.com/holisurt/rgb2thermal-night; cd rgb2thermal-night   # some repo paths are long

# 1. install (once)
py -3.11 -m venv .venv; .venv\Scripts\python -m pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128; .venv\Scripts\python -m pip install -r docker/requirements-docker.txt

# 2. download TherA weights (once, 10.4 GB)
.venv\Scripts\python scripts/download_weights.py --no-vlm

# 3. run on your images
.venv\Scripts\python scripts/run_thermal.py --input C:\path\to\my_images --output out
```

**Linux (bash)**
```bash
git clone https://github.com/holisurt/rgb2thermal-night && cd rgb2thermal-night

# 1. install (once)
python3.11 -m venv .venv && .venv/bin/python -m pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128 && .venv/bin/python -m pip install -r docker/requirements-docker.txt

# 2. download TherA weights (once, 10.4 GB)
.venv/bin/python scripts/download_weights.py --no-vlm

# 3. run on your images
.venv/bin/python scripts/run_thermal.py --input /path/to/my_images --output out
```

`download_weights.py` is resumable. Add `--verify` to re-hash every file against the Hugging Face SHA256 / git blob ids.

On its first run, `run_thermal.py` also fetches the TherA code (`github.com/donkeymouse/TherA` @ `48b7394`, into `third_party/TherA`) and the released LoRA (13 MB, SHA256-checked, into `weights/lora`). It prints the expected time before it starts.

### What you get (`--output out`)

| Path | Content |
|---|---|
| `out/<name>.png` | **thermal image**, 480×480 grayscale (bright = hot) |
| `out/_side_by_side/<name>.png` | the RGB input (as the model saw it) next to the thermal image |
| `out/_input_preprocessed/` | your images after center-square crop + resize to 480×480 |
| `out/_run_config.json` | all settings: model, LoRA file and SHA256, steps, seed, dark init, timings, crop box per image |
| `out/_raw/` | the pipeline's own 3-channel output (used for byte-exact comparisons) |

### Options

```
--model F|FV        F (default) or FV (needs the VLM env and weights, see below)
--seed-lora 0|1|2   which of the 3 released F LoRAs (default 0); the reported numbers are means over the 3
--steps 100         DDIM steps (100 = the reported protocol; fewer = faster, untested)
--weights-root DIR  folder with TherA/ (and llava-v1.5-7b/), default ./weights or $WEIGHTS_ROOT
--lora-dir DIR      released LoRA folder, default <weights-root>/lora
--overwrite         reuse a non-empty --output folder
```

### FV (optional)

```powershell
# Windows: VLM env + LLaVA/CLIP weights (once), then run with --model FV
py -3.11 -m venv .venv-vlm; .venv-vlm\Scripts\python -m pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128; .venv-vlm\Scripts\python -m pip install -r docker/requirements-vlm.txt
.venv\Scripts\python scripts/download_weights.py
.venv\Scripts\python scripts/run_thermal.py --input C:\path\to\my_images --output out_fv --model FV
```
```bash
# Linux
python3.11 -m venv .venv-vlm && .venv-vlm/bin/python -m pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128 && .venv-vlm/bin/python -m pip install -r docker/requirements-vlm.txt
.venv/bin/python scripts/download_weights.py
.venv/bin/python scripts/run_thermal.py --input /path/to/my_images --output out_fv --model FV
```
After the download, FV also works offline (`HF_HUB_OFFLINE=1`): the CLIP vision tower is pinned to revision `ce19dc9` and loaded from the local cache. If you set `HF_HOME`, use the same value for `download_weights.py` and `run_thermal.py`.

## Using images from a simulator (or any non-MSRS source)

- **What the model knows.** It was fine-tuned on 517 **night** images from MSRS: a ground-level street camera, a single RGB/thermal sensor pair, and one city. Results are only reported on MSRS night frames.
- **Not tested so far:** rendered or simulator images, aerial / UAV viewpoints, daytime scenes and other thermal sensors. Expect tone shifts. For example, a sunny road may come out dark, because at night roads are cold. Objects that are hot only in daytime may be missed.
- **Synthetic output, not temperature.** The output is a plausible thermal-looking image, **not** a temperature measurement. Do not use the pixel values as temperatures.
- **Framing.** Each image is center-cropped to a square, so the left and right sides of a 16:9 frame are cut off. Crop or pad your images first if the subject is near the edges. The square is then resized to 480×480. Very small objects (a few pixels at 480 px) are unlikely to show up.
- **Night prompt.** FV describes every scene to the VLM as a night scene (the prompt is in `lora_config.json`).

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `no CUDA GPU visible to torch` | An NVIDIA GPU and a driver with CUDA ≥ 12.8 are required; check `nvidia-smi`. CPU inference is not supported |
| `TherA weights not found … Download them with …` | Run the printed `download_weights.py` command, or point `--weights-root` / `WEIGHTS_ROOT` to the folder that contains `TherA/` |
| `TherA code not found … set THERA_ROOT` (manual commands) | Set `THERA_ROOT` / `WEIGHTS_ROOT` (see "Manual steps"); `run_thermal.py` sets them itself |
| `UnicodeEncodeError: 'charmap' codec …` (Windows, output redirected to a file) | Set `$env:PYTHONUTF8 = "1"`. `run_thermal.py`, `thera_infer_lora.py` and `extract_vlm_cache.py` already handle it |
| `CUDA out of memory` | Close other GPU programs (browsers, games, other models): 8 GB are needed and inference runs in fp32 |
| `FV needs the VLM env` | Create `.venv-vlm` (see FV), or use `--model F` |
| `WinError 4551 … Application Control policy` (Windows Smart App Control) | Windows blocked a DLL of a fresh package. Reinstall that package; check its hash against the wheel's `RECORD`. Do not disable SAC |

## Manual steps (what `run_thermal.py` runs)

Use these to change the protocol or to plug the model into your own code. They are the same scripts, called directly.

**Paths.** The scripts read `THERA_ROOT` (TherA code) and `WEIGHTS_ROOT` (the folder with `TherA/` and `llava-v1.5-7b/`). Without these variables they fall back to the original workstation's paths and stop with "not found … set THERA_ROOT".

```powershell
# Windows                                         # Linux:
$env:THERA_ROOT   = "$PWD\third_party\TherA"      #   export THERA_ROOT=$PWD/third_party/TherA WEIGHTS_ROOT=$PWD/weights
$env:WEIGHTS_ROOT = "$PWD\weights"
```

**TherA code** (if `run_thermal.py` has not fetched it already):
```bash
git clone https://github.com/donkeymouse/TherA third_party/TherA
git -C third_party/TherA checkout 48b73942d2ac09c777da17aa6104961dc6395fde
cd third_party/TherA && python ../../code/thera_kit/patch_thera.py && cd ../..   # adds --skip-existing etc.; idempotent
```

**LoRA:** `python scripts/download_checkpoints.py --only F-s0` puts the LoRA and `lora_config.json` in `weights/lora/`. Omit `--only` to get all 4; `--tag v0.6-night-lora` selects the older release, which has the same weights.

**Preprocessing:** MSRS frames (640×480) are center-square cropped to 480×480 (protocol C1, `code/thera_kit/prep_c1.py`). `run_thermal.py` uses the same crop and only adds a resize when the crop is not 480 px.

**F:**
```bash
python code/thera_kit/thera_infer_lora.py --rgb-dir RGB_DIR --output-dir out/F \
  --lora weights/lora/thera-night-lora-F-s0.safetensors \
  --reference-cache weights/TherA/palettes/NIGHT.pt \
  --init-mean weights/lora/lora_config.json \
  --num-steps 100 --cfg-text 3.5 --cfg-image 1.5 --seed 42
```
On PowerShell, put the command on one line, or end each line with a backtick `` ` `` instead of `\`.

**Dark init** needs z̄, the 4-value latent mean of the training IR images; MSRS is **not** needed for it. `--init-mean weights/lora/lora_config.json` reads `inference.dark_init.zbar`, which is bit-equal (float32) to the project's `train_night_latent_mean.pt`. `--init-mean` also accepts the 4 numbers, written with `=` because of the leading minus: `--init-mean=-0.7266433238983154,-1.6502012014389038,0.6329659819602966,0.7675891518592834`. A `.pt` file from `code/thera_kit/latent_mean.py` works too.

**FV.** First the per-image VLM features (VLM env). Output: `<stem>.pt` = [627, 4096] fp16. The prompt is `vlm_features.prompt` in `lora_config.json`:
```bash
.venv-vlm/bin/python code/thera_kit/extract_vlm_cache.py --images RGB_DIR --out vlm_cache --skip-existing \
  --prompt "How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects"
```
Then the F command with `--cache-dir vlm_cache` in place of `--reference-cache …`. On Windows, the VLM env's python is `.venv-vlm\Scripts\python`.

## Checking your result

- **Deterministic per image.** The seed is `(42 + crc32(file name)) % 2**31`, so the order of images and the other images in the folder do not matter. On the tested GPU, repeated runs are usually byte-identical; about 1 run in 6 differed by 1/255 (GPU kernel nondeterminism). Other GPUs and drivers may differ slightly.
- **MSRS night frames.** The mean brightness is close to the real IR image (val30 examples: 18–22 vs GT 16–17 on 0–255). People and running cars are the brightest objects; the sky and road are dark. If everything comes out bright or grey, dark init was not applied: check `dark_init` in `_run_config.json`.

Training, data preparation and evaluation: [`docs/DOCKER.md`](DOCKER.md) (container; not built yet) and [`checkpoints/MODEL_CARD.md`](../checkpoints/MODEL_CARD.md) (full configuration).
