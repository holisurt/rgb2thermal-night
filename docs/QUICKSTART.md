# Quickstart: run the night LoRA (F / FV) natively, without Docker

From an empty machine to thermal images with the released LoRA, on **Windows (PowerShell)** or **Linux (bash)**.

- **F** = TherA + night LoRA + fixed `NIGHT.pt` palette + dark init. Needs only the TherA weights.
- **FV** = F + per-image TherA-VLM features (LLaVA-1.5-7B, 4-bit). Needs a second Python env and 15 GB more weights.

> **Tested** on 2026-12-10 from a fresh clone on Windows 11 with an RTX 5060 Ti 8 GB and Python 3.11.9. Both F and FV reproduced the project's outputs **byte-for-byte** on 2 val30 images. The Linux commands are the same steps, but they have **not** been run on Linux yet.

## 0. Requirements

| | F only | F + FV |
|---|---|---|
| GPU | NVIDIA, 8 GB (peak 5.4 GB allocated, fp32) | 8 GB (VLM peak 6.1 GB reserved) |
| Driver | CUDA 12.8 or later (the RTX 50xx / Blackwell GPUs need cu128 wheels) | same |
| Python | 3.11 (3.12 at most: the VLM env needs numpy 1.26.4) | same |
| Download | 10.4 GB weights + about 3 GB wheels | 25.7 GB weights + about 3 GB wheels (pip cache shared by both envs) |
| Disk | about 19 GB (weights + 1 venv of 5.3 GB + pip cache) | about 40 GB (2 venvs of about 5 GB each) |

`git` is also needed. No Hugging Face token is needed, because every repo is public.

## 1. Code

```bash
git clone https://github.com/holisurt/rgb2thermal-night
git clone https://github.com/donkeymouse/TherA rgb2thermal-night/third_party/TherA
cd rgb2thermal-night
git -C third_party/TherA checkout 48b73942d2ac09c777da17aa6104961dc6395fde
cd third_party/TherA && python ../../code/thera_kit/patch_thera.py && cd ../..   # adds --skip-existing etc.; idempotent
```

`third_party/` and `weights/` are in `.gitignore`. Any location works, as long as `THERA_ROOT` / `WEIGHTS_ROOT` (step 4) point to it.

## 2. TherA env (F and FV inference)

The pinned package list is `docker/requirements-docker.txt` (a freeze of the env that produced the results). It works natively as well. torch is installed first from the cu128 index.

Windows (PowerShell):
```powershell
py -3.11 -m venv .venv
.venv\Scripts\python -m pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128
.venv\Scripts\python -m pip install -r docker/requirements-docker.txt
```
Linux:
```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128
.venv/bin/python -m pip install -r docker/requirements-docker.txt
```
Check: `python -c "import torch; print(torch.__version__, torch.cuda.is_available())"` must print `2.11.0+cu128 True`.

The commands below write `python` for the TherA env (`.venv\Scripts\python` or `.venv/bin/python`).

## 3. Weights

```bash
python scripts/download_checkpoints.py --only F-s0   # LoRA + lora_config.json -> weights/lora/ (SHA256-checked; omit --only for all 4)
python scripts/download_weights.py --no-vlm          # F only: TherA @ f06978ac -> weights/TherA (10.4 GB)
python scripts/download_weights.py                   # F + FV: also LLaVA-1.5-7B -> weights/llava-v1.5-7b and CLIP-336 -> HF cache
```

`NIGHT.pt` (the F palette) is in the TherA weights: `weights/TherA/palettes/NIGHT.pt`.

**Dark init** needs z̄, the 4-value latent mean of the training IR images. You do **not** need MSRS for it: `--init-mean weights/lora/lora_config.json` reads `inference.dark_init.zbar`, which is bit-equal (float32) to the project's `train_night_latent_mean.pt`. `--init-mean` also accepts the 4 numbers, written with `=` because the first value starts with a minus sign: `--init-mean=-0.7266433238983154,-1.6502012014389038,0.6329659819602966,0.7675891518592834`. It also accepts a `.pt` file made with `code/thera_kit/latent_mean.py`.

## 4. Environment variables

Without these variables, the scripts fall back to the original workstation's `W:\` / `F:\` paths and stop with a "not found … set THERA_ROOT" message.

Windows:
```powershell
$env:THERA_ROOT   = "$PWD\third_party\TherA"
$env:WEIGHTS_ROOT = "$PWD\weights"
$env:PYTHONUTF8   = "1"     # optional (the scripts force UTF-8 output); other TherA scripts print non-cp1252 characters
```
Linux:
```bash
export THERA_ROOT=$PWD/third_party/TherA WEIGHTS_ROOT=$PWD/weights
```
`HF_HOME` is optional. If you set it, set it to the same value for `download_weights.py` and for the VLM step, because CLIP-336 is looked up in that cache.

## 5. Input images

Any RGB `.png` / `.jpg` in one folder works. Images are resized up to a multiple of 32. The reported results use MSRS night images (640×480) **center-square cropped to 480×480** (protocol C1, `code/thera_kit/prep_c1.py`). To do the same for your own images:

```bash
python -c "import sys,pathlib as P;from PIL import Image;o=P.Path(sys.argv[2]);o.mkdir(exist_ok=True);[(lambda im,s:im.crop(((im.width-s)//2,(im.height-s)//2,(im.width+s)//2,(im.height+s)//2)).save(o/p.name))(Image.open(p).convert('RGB'),min(Image.open(p).size)) for p in P.Path(sys.argv[1]).glob('*.png')]" RAW_DIR RGB_DIR
```

## 6. Run F

```bash
python code/thera_kit/thera_infer_lora.py --rgb-dir RGB_DIR --output-dir out/F \
  --lora weights/lora/thera-night-lora-F-s0.safetensors \
  --reference-cache weights/TherA/palettes/NIGHT.pt \
  --init-mean weights/lora/lora_config.json \
  --num-steps 100 --cfg-text 3.5 --cfg-image 1.5 --seed 42
```
On PowerShell, put the command on one line or use a backtick `` ` `` instead of `\` at the end of each line. The run takes about 20 s to load the model, then about 31 s per 480×480 image on an RTX 5060 Ti. The output is `out/F/<name>.png` (8-bit grayscale-like RGB), plus `_run_config.json` and `_timing.csv`.

## 7. Run FV

**7a. VLM env** (a separate env because LLaVA needs transformers 4.37.2, the frozen list in `docker/requirements-vlm.txt`):

Windows:
```powershell
py -3.11 -m venv .venv-vlm
.venv-vlm\Scripts\python -m pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128
.venv-vlm\Scripts\python -m pip install -r docker/requirements-vlm.txt
```
Linux: the same commands with `python3.11` and `.venv-vlm/bin/python`.

**7b. Per-image VLM features** with the night-aware prompt (the exact text is in `lora_config.json` → `vlm_features.prompt`). This takes about 0.36 s per image plus about 25 s to load the model. The output is `<stem>.pt` = [627, 4096] fp16.

```bash
.venv-vlm/bin/python code/thera_kit/extract_vlm_cache.py --images RGB_DIR --out vlm_cache --skip-existing \
  --prompt "How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects"
```
(Windows: use `.venv-vlm\Scripts\python`.) LLaVA loads CLIP-336 by repo name, so the first run asks the Hub for the current `main` commit of `openai/clip-vit-large-patch14-336`. That commit equals the pinned `ce19dc9` as of 2026-12. After that first online run, the step also works offline (`HF_HUB_OFFLINE=1`).

**7c. Inference.** This is the same command as F, with `--cache-dir` in place of `--reference-cache`:

```bash
python code/thera_kit/thera_infer_lora.py --rgb-dir RGB_DIR --output-dir out/FV \
  --lora weights/lora/thera-night-lora-F-s0.safetensors --cache-dir vlm_cache \
  --init-mean weights/lora/lora_config.json \
  --num-steps 100 --cfg-text 3.5 --cfg-image 1.5 --seed 42
```

## Checking your result

- The output is deterministic per image: the seed is `(42 + crc32(file name)) % 2**31`, so the order and the other images in the folder do not matter. On the tested GPU, repeated runs are usually byte-identical; about 1 run in 6 differed by 1/255, because of GPU kernel nondeterminism. Other GPUs or drivers may show small differences.
- A sanity check on MSRS night images: the mean brightness should be close to the real IR image (val30 examples: 18–22 vs GT 16–17 on a 0–255 scale). People and running cars should be the brightest objects, and the sky and road should be dark. If the output is uniformly bright or grey, dark init was not applied: check `init_mean` in `_run_config.json`.
- The other seeds of F: `thera-night-lora-F-s1.safetensors`, `-F-s2`. The reported F/FV numbers are means over the 3 seeds.

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `TherA code not found: W:\RGB2Thermal\...` | `THERA_ROOT` / `WEIGHTS_ROOT` are not set (step 4) |
| `UnicodeEncodeError: 'charmap' codec can't encode character '\u2713'` (Windows, output redirected) | Set `$env:PYTHONUTF8 = "1"`. `thera_infer_lora.py` and `extract_vlm_cache.py` already force UTF-8 |
| `No cache file found for X.png` (FV) | Run 7b on the same folder. The cache is matched by file stem |
| CUDA out of memory with 8 GB | Close other GPU apps. Inference is fp32 by design (results are reported in fp32) |
| `WinError 4551 … Application Control policy` (Windows Smart App Control) | Windows blocked a DLL of a freshly installed wheel. Check the file against the wheel's `RECORD` hash and reinstall the package; do not disable SAC |

Training, data preparation and evaluation: [`docs/DOCKER.md`](DOCKER.md) (container) and [`checkpoints/MODEL_CARD.md`](../checkpoints/MODEL_CARD.md) (full configuration).
