# Checkpoints

The weights are **not** stored in git. They are assets of the GitHub release **[`v0.6-night-lora`](https://github.com/holisurt/rgb2thermal-night/releases/tag/v0.6-night-lora)**. Only the project's own LoRA adapters are released. TherA, LLaVA, TherA-VLM and MSRS must be downloaded from their original sources (see [`THIRD_PARTY.md`](../THIRD_PARTY.md) and [`docs/DOCKER.md`](../docs/DOCKER.md)).

| File | Model | MB | SHA256 |
|---|---|---:|---|
| `thera-night-lora-F-s0.safetensors` | **F**, seed 0 (run E3b, step 4000) | 12.2 | `8b5531b6936f2e43952e174a201939ee49090c07873209119d7ba215c0b924e1` |
| `thera-night-lora-F-s1.safetensors` | **F**, seed 1 (run F_S1, step 4000) | 12.2 | `082382a91e3c5d4ed773546ac1ea76e9c06918ace11d02dbfa079d2aa45fe3ea` |
| `thera-night-lora-F-s2.safetensors` | **F**, seed 2 (run F_S2, step 4000) | 12.2 | `c20397bef79d468140ab8902c927d2683667db5a21f73a85974251ccffa4bae7` |
| `thera-night-lora-B0-s6000.safetensors` | B0, baseline (run B0, step 6000) | 12.2 | `824ce0c295478bf92864421a19b16b8024887d253bd524997a221a9aa61eb2b6` |
| `lora_config.json` | training / inference / VLM configuration (copy in this folder) | | see `SHA256SUMS.txt` |
| `MODEL_CARD.md` | model card: results, limitations, licenses, citation (copy in this folder) | | see `SHA256SUMS.txt` |
| `LICENSE-CreativeML-OpenRAIL-M.txt` | full CreativeML Open RAIL-M text (copy in this folder) | | see `SHA256SUMS.txt` |

Each `.safetensors` holds 256 fp32 tensors (3,188,736 parameters): LoRA rank 16 / alpha 16 on `to_q`, `to_k`, `to_v`, `to_out.0` of TherA's UNet. The rank, alpha and target modules are also stored in the file header metadata. The files were converted bit-identically from the P6 `step_XXXX.pt` checkpoints with [`scripts/convert_lora_to_safetensors.py`](../scripts/convert_lora_to_safetensors.py).

**License:** CreativeML Open RAIL-M use restrictions (derivative of Stable Diffusion v1.4 through TherA). See [`MODEL_CARD.md`](MODEL_CARD.md) and the full text in [`LICENSE-CreativeML-OpenRAIL-M.txt`](LICENSE-CreativeML-OpenRAIL-M.txt).

## Download

```bash
python scripts/download_checkpoints.py              # -> weights/lora/, SHA256-checked
python scripts/download_checkpoints.py --only F-s0  # a single checkpoint
```

The script uses `gh release download` when the GitHub CLI is logged in (required while the release is a draft or the repo is private). Otherwise it uses plain HTTPS.

## Use

```bash
python code/thera_kit/thera_infer_lora.py --rgb-dir RGB --output-dir OUT \
  --lora weights/lora/thera-night-lora-F-s0.safetensors \
  --reference-cache <TherA weights>/palettes/NIGHT.pt --init-mean <train_night_latent_mean.pt> \
  --num-steps 100 --cfg-text 3.5 --cfg-image 1.5 --seed 42
```

FV: replace `--reference-cache …` with `--cache-dir <per-image TherA-VLM caches>`. `--init-mean` (dark init) expects a file with `channel_mean` = [−0.7266, −1.6502, 0.6330, 0.7676]. Create it with `code/thera_kit/latent_mean.py`, or with `docker/scripts/prepare_data.sh --with-zbar`.
