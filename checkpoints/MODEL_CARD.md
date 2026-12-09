# Night LoRA for TherA (F, 3 seeds)

LoRA adapters for the 8-channel UNet of **TherA** (RGB → thermal IR, CVPR 2026) that improve **night-time** translation on MSRS. They are a small research artifact from the project `holisurt/rgb2thermal-night`. They are not a general-purpose thermal model.

**What is released:** only the LoRA tensors trained by this project (rank 16, 3.19 M parameters, fp32, about 12.8 MB each). The TherA base weights, LLaVA, TherA-VLM and MSRS are **not** included; download them from their original sources.

**Try it on your own images:** see [Quick use](#quick-use) below and [`docs/QUICKSTART.md`](https://github.com/holisurt/rgb2thermal-night/blob/main/docs/QUICKSTART.md).

**Changes since v0.6** (`v0.6-night-lora`): weights and `lora_config.json` are unchanged (same SHA256). This release adds one-command inference on any RGB image (`scripts/run_thermal.py`), a native Windows / Linux quickstart and a fixed manual command (dark init from `lora_config.json`). The CLIP vision tower used for FV is now pinned to revision `ce19dc9`, so FV works offline.

| File | Model | Training |
|---|---|---|
| `thera-night-lora-F-s0.safetensors` | **F**, seed 0 | lr 2e-4, 4000 steps |
| `thera-night-lora-F-s1.safetensors` | **F**, seed 1 | lr 2e-4, 4000 steps |
| `thera-night-lora-F-s2.safetensors` | **F**, seed 2 | lr 2e-4, 4000 steps |
| `thera-night-lora-B0-s6000.safetensors` | B0 (earlier baseline, reference only) | lr 1e-4, step 6000 of an 8000-step schedule |
| `lora_config.json` | full training / inference / VLM configuration | |
| `SHA256SUMS.txt` | checksums | |
| `LICENSE-CreativeML-OpenRAIL-M.txt` | full license text (see Licenses) | |

## Model

- **Base:** HF `donkeymouse/TherA` @ `f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8` (`model.pt` = 8-channel UNet + adapter, loaded with TherA's `infer_custom.load_models`; code `donkeymouse/TherA` @ `48b7394`).
- **LoRA:** peft, rank 16, alpha 16, Gaussian init, on `to_q`, `to_k`, `to_v`, `to_out.0` of every self- and cross-attention layer (128 modules).
- **Training data:** 517 MSRS *train* night images, center-square crop (480 px), random 256 px crops plus horizontal flip. Conditioning is TherA's `NIGHT.pt` palette.
- **Training:** AdamW lr 2e-4, warmup 100 then cosine to 0 at 4000 steps, batch 1 × grad-accum 4, fp16 autocast with fp32 LoRA, CFG dropout 0.05 / 0.05 / 0.05. About 80 min on one RTX 5060 Ti 8 GB.
- **Inference (both variants):** DDIM 100 steps, eta 0, `--cfg-text 3.5 --cfg-image 1.5`, fp32 UNet, seed 42 with a per-image seed derived from the file name, plus **dark init**: `x_T = sqrt(ᾱ_t0)·z̄ + sqrt(1−ᾱ_t0)·ε` with z̄ = [−0.727, −1.650, 0.633, 0.768] (mean VAE latent of the 517 training IR images). Dark init fixes the over-bright tone that TherA's non-zero terminal SNR leaks at t ≈ 991.
  - **F** conditions on the fixed `NIGHT.pt` palette.
  - **FV** = F + per-image TherA-VLM features at inference. LLaVA-1.5-7B + TherA_VLM LoRA are loaded in 4-bit NF4 and use the night-aware prompt below. FV uses the same LoRA weights as F.

> Night-aware prompt: "How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects"

### Quick use

Requirements: an NVIDIA GPU with 8 GB or more and a driver for CUDA 12.8 or later (CPU is not supported), plus Python 3.11. Installing the environment takes about 3 minutes; the TherA weights are 10.4 GB. Full guide, Windows and Linux: [`docs/QUICKSTART.md`](https://github.com/holisurt/rgb2thermal-night/blob/main/docs/QUICKSTART.md).

```bash
git clone https://github.com/holisurt/rgb2thermal-night && cd rgb2thermal-night
# install (Windows: .venv\Scripts\python instead of .venv/bin/python)
python3.11 -m venv .venv
.venv/bin/python -m pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128
.venv/bin/python -m pip install -r docker/requirements-docker.txt
# download the TherA weights (10.4 GB; without --no-vlm also LLaVA + CLIP for FV)
.venv/bin/python scripts/download_weights.py --no-vlm
# run: any .png/.jpg -> center-square crop, 480x480 -> thermal image; the LoRA is fetched from this release
.venv/bin/python scripts/run_thermal.py --input MY_IMAGES --output out            # F
.venv/bin/python scripts/run_thermal.py --input MY_IMAGES --output out_fv --model FV   # FV (needs .venv-vlm, see the quickstart)
```

It takes about 32 s per image on an RTX 5060 Ti. Outputs: `out/<name>.png` (grayscale thermal), `out/_side_by_side/` (RGB | thermal) and `out/_run_config.json`.

**Manual command** (the same protocol). It runs verbatim from the repo root after `scripts/download_checkpoints.py` (LoRA into `weights/lora/`) and `scripts/download_weights.py` (TherA into `weights/TherA/`):

```bash
# Linux (bash)
git clone https://github.com/donkeymouse/TherA third_party/TherA
git -C third_party/TherA checkout 48b73942d2ac09c777da17aa6104961dc6395fde
(cd third_party/TherA && ../../.venv/bin/python ../../code/thera_kit/patch_thera.py)
export THERA_ROOT=$PWD/third_party/TherA WEIGHTS_ROOT=$PWD/weights
.venv/bin/python code/thera_kit/thera_infer_lora.py --rgb-dir RGB --output-dir OUT \
  --lora weights/lora/thera-night-lora-F-s0.safetensors --reference-cache weights/TherA/palettes/NIGHT.pt \
  --init-mean weights/lora/lora_config.json --num-steps 100 --cfg-text 3.5 --cfg-image 1.5 --seed 42
```
```powershell
# Windows (PowerShell)
git clone https://github.com/donkeymouse/TherA third_party/TherA
git -C third_party/TherA checkout 48b73942d2ac09c777da17aa6104961dc6395fde
cd third_party/TherA; ..\..\.venv\Scripts\python ..\..\code\thera_kit\patch_thera.py; cd ..\..
$env:THERA_ROOT = "$PWD\third_party\TherA"; $env:WEIGHTS_ROOT = "$PWD\weights"
.venv\Scripts\python code/thera_kit/thera_infer_lora.py --rgb-dir RGB --output-dir OUT --lora weights/lora/thera-night-lora-F-s0.safetensors --reference-cache weights/TherA/palettes/NIGHT.pt --init-mean weights/lora/lora_config.json --num-steps 100 --cfg-text 3.5 --cfg-image 1.5 --seed 42
```
For FV, first run `code/thera_kit/extract_vlm_cache.py` (VLM env, the prompt above), then pass `--cache-dir <caches>` instead of `--reference-cache`.

`RGB` should contain center-square crops; the reported results use 480×480 crops of 640×480 MSRS frames. `--init-mean weights/lora/lora_config.json` reads z̄ from the config; it is bit-equal to the `train_night_latent_mean.pt` used for the results.

### Attaching the LoRA in your own code

```python
from safetensors import safe_open
from safetensors.torch import load_file
from peft import LoraConfig, set_peft_model_state_dict
import json
# vae, unet, adapter, scheduler, _, dev = infer_custom.load_models(args)  # TherA, unmodified
path = "thera-night-lora-F-s0.safetensors"
with safe_open(path, "pt") as f:
    md = f.metadata()
unet.add_adapter(LoraConfig(r=int(md["rank"]), lora_alpha=int(md["alpha"]), target_modules=json.loads(md["targets"])))
set_peft_model_state_dict(unet, load_file(path))
unet.to(dev).eval()
```

Dark init and the CFG loop are in `code/thera_kit/thera_infer_lora.py` (`translate_init`).

## Results: MSRS night152-clean (98 test images, 256 px)

Copied unchanged from the project's results table (`phase6_lora_finetune/final/main_table.csv` and `objects_final.csv`, as normalized in the 27/11 audit). F and FV are means over 3 training seeds. Higher is better for every column except false hot/img and DISTS.

| Configuration | pearson | hot_frac | false hot / img | DISTS | PSNR | person recall | car recall |
|---|---:|---:|---:|---:|---:|---:|---:|
| TherA (original) | 0.068 | 0.379 | n/a* | 0.365 | 10.52 | 0.265 | 0.441 |
| + dark init (dk) | 0.322 | 0.428 | 6.90 | 0.259 | 21.44 | 0.354 | 0.588 |
| B0 (+dk + LoRA 1e-4, step 6000) | 0.485 | 0.558 | 3.96 | 0.236 | 22.39 | 0.619 | 0.382 |
| **F** (3 seeds) | 0.471 | 0.559 | 3.62 | 0.231 | 23.33 | 0.595 | 0.412 |
| **FV** = F + VLM (3 seeds) | 0.498 | 0.607 | 3.61 | 0.226 | 23.42 | 0.667 | 0.539 |
| ThermalGen (reference) | 0.546 | 0.545 | 3.53 | 0.201 | 25.87 | 0.492 | 0.618 |

\*The original TherA output is too bright: only about 3 hot regions per image, so this number is not comparable. A constant image scores PSNR 24.57.

Confidence intervals (per-image bootstrap) and paired tests are in `phase6_lora_finetune/P6_FINAL_REPORT.md`. The intervals do not include training-seed variation; for F, the 3-seed pearson range is about 0.010. Some differences are not significant. For example, F vs ThermalGen on hot_frac has a CI that contains 0.

## Limitations

- **One dataset, one viewpoint.** The model was trained and tested only on MSRS (ground-level street scenes, one sensor). It has not been tested on aerial imagery, other thermal sensors or other cities.
- **Cars are weak.** Car recall of F (0.412) is far below ThermalGen (0.618). The LoRA trades car recall for person recall and fewer false hot spots.
- **Possible test overlap in TherA's own training data.** TherA's R2T2 training set contains about 1,340 MSRS pairs. They may include images from the MSRS test split used here. This has **not** been checked. ThermalGen was trained on MSRS-train (ThermalGen paper, arXiv 2509.24878: Table 1, p. 5, lists MSRS as 1,083 train / 361 test; Sec. 4 "Implementation Details", p. 7: batches are sampled "from all available training sets").
- **Small, noisy evaluation set.** 98 images. 54 near-duplicates of training frames were removed from night152 to form the clean set.
- **Research use only.** The outputs are synthetic and must not be used as real temperature measurements.

## Licenses

- **These LoRA weights** are a derivative of TherA's UNet, which descends from **Stable Diffusion v1.4**. They are therefore distributed under the **CreativeML Open RAIL-M** license and its use-based restrictions: <https://huggingface.co/spaces/CompVis/stable-diffusion-license>. You may **not** use the weights, or derivatives of them:
  1. in violation of any applicable law or regulation;
  2. to exploit or harm minors;
  3. to generate or disseminate verifiably false information intended to harm others;
  4. to generate or disseminate personally identifiable information that can be used to harm an individual;
  5. to defame, disparage or harass others;
  6. for fully automated decision-making that adversely affects an individual's legal rights or creates or modifies a binding, enforceable obligation;
  7. to discriminate against or harm individuals or groups based on social behavior or known or predicted personal or personality characteristics;
  8. to exploit the vulnerabilities of a group (age, social, physical or mental characteristics) to materially distort behavior in a way that causes physical or psychological harm;
  9. to discriminate based on legally protected characteristics or categories;
  10. to provide medical advice or interpret medical results;
  11. to generate or disseminate information for the administration of justice, law enforcement, immigration or asylum processes, such as predicting that an individual will commit fraud or a crime.

  This list is a summary; the license text is authoritative. Anyone who redistributes the weights must pass these restrictions on and include a copy of the license. A full copy of the license is included as LICENSE-CreativeML-OpenRAIL-M.txt.
- **TherA** code and weights: MIT (HF `donkeymouse/TherA` declares `license: mit`). The MIT license does not remove the Open RAIL-M obligations inherited from Stable Diffusion.
- **LLaVA-1.5-7B**, **TherA-VLM** and **CLIP ViT-L/14-336** keep their own licenses. They are not redistributed here.
- **MSRS** keeps its own terms. No images are redistributed.
- **Project code** (`code/thera_kit`): see the repository.

## Citation

BibTeX entries are copied unchanged from each work's official source (named above each entry). This project has no paper of its own.

**TherA** (base model), from the official repository README (`github.com/donkeymouse/TherA`):

```bibtex
@inproceedings{lee2026thera,
  title     = {TherA: Thermal-Aware Visual-Language Prompting for Controllable RGB-to-Thermal Infrared Translation},
  author    = {Lee, Dong-Guw and Rhee, Tai Hyoung and Jang, Hyunsoo and Shin, Young-Sik and Shin, Ukcheol and Kim, Ayoung},
  booktitle = {Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition},
  year      = {2026}
}
```

**MSRS / PIAFusion** (dataset), from the official MSRS repository README (`github.com/Linfeng-Tang/MSRS`):

```bibtex
@article{Tang2022PIAFusion,
  title={PIAFusion: A progressive infrared and visible image fusion network based on illumination aware},
  author={Tang, Linfeng and Yuan, Jiteng and Zhang, Hao and Jiang, Xingyu and Ma, Jiayi},
  journal={Information Fusion},
  year={2022},
  publisher={Elsevier}
}
```

**Stable Diffusion** (origin of TherA's UNet), from the official model card (`huggingface.co/CompVis/stable-diffusion-v1-4`):

```bibtex
    @InProceedings{Rombach_2022_CVPR,
        author    = {Rombach, Robin and Blattmann, Andreas and Lorenz, Dominik and Esser, Patrick and Ommer, Bj\"orn},
        title     = {High-Resolution Image Synthesis With Latent Diffusion Models},
        booktitle = {Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
        month     = {June},
        year      = {2022},
        pages     = {10684-10695}
    }
```

**LLaVA-1.5** (VLM used by FV), from the official repository README (`github.com/haotian-liu/LLaVA`):

```bibtex
@misc{liu2023improvedllava,
      title={Improved Baselines with Visual Instruction Tuning}, 
      author={Liu, Haotian and Li, Chunyuan and Li, Yuheng and Lee, Yong Jae},
      publisher={arXiv:2310.03744},
      year={2023},
}
```

**ThermalGen** (comparison baseline), from the official repository README (`github.com/arplaboratory/ThermalGen`):

```bibtex
@inproceedings{
xiao2025thermalgen,
title={ThermalGen: Style-Disentangled Flow-Based Generative Models for {RGB}-to-Thermal Image Translation},
author={Jiuhong Xiao and Roshan Nayak and Ning Zhang and Daniel Toertei and Giuseppe Loianno},
booktitle={The Thirty-ninth Annual Conference on Neural Information Processing Systems},
year={2025},
url={https://openreview.net/forum?id=o0JSYq1TQ4}
}
```
