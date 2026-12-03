# C1: local weights vs HuggingFace published hashes

Checked 46 local files present in the 4 repos (21 LFS by sha256, 25 small files by git blob sha1). **Mismatches: 0**. Nothing was re-downloaded.

| target | repo | local revision | hub revision checked |
|---|---|---|---|
| TherA weights | donkeymouse/TherA | f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8 | f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8 |
| ThermalGen L/2 | xjh19972/ThermalGen-L-2 | a57367b490e6dd0eacbd415cd8594b601ca259fe | a57367b490e6dd0eacbd415cd8594b601ca259fe |
| LLaVA-1.5-7B base (vlm_venv) | liuhaotian/llava-v1.5-7b | 4481d270cc22fd5c4d1bb5df129622006ccd9234 | 4481d270cc22fd5c4d1bb5df129622006ccd9234 |
| CLIP ViT-L/14-336 (vlm_venv) | openai/clip-vit-large-patch14-336 | ce19dc912ca5cd21c8a653c79e251e808ccabcd1 | ce19dc912ca5cd21c8a653c79e251e808ccabcd1 |

| target | file | kind | size | match | sha256 (hub, first 16) |
|---|---|---|---|---|---|
| TherA weights | TherA_VLM/adapter_model.safetensors | lfs | 639692768 | OK | 21f96c50decc0f76 |
| TherA weights | TherA_VLM/non_lora_trainables.bin | lfs | 41961648 | OK | 979863c78fadcd4e |
| TherA weights | merged_models/adapter/diffusion_pytorch_model.safetensors | lfs | 915681856 | OK | 1f40a5f5b7af3ceb |
| TherA weights | merged_models/unet/diffusion_pytorch_model.safetensors | lfs | 3438167536 | OK | ef1ec228433e129b |
| TherA weights | model.pt | lfs | 4354051686 | OK | d2a7eb5ff9e68b06 |
| TherA weights | palettes/CLOUDY.pt | lfs | 4875435 | OK | e7232c7abce01f7a |
| TherA weights | palettes/NIGHT.pt | lfs | 4883543 | OK | 1f026fc28d34da83 |
| TherA weights | palettes/RAINY.pt | lfs | 4875435 | OK | 9720d68f05b95376 |
| TherA weights | palettes/SUNNY.pt | lfs | 4883543 | OK | 12ec1ad8495a790a |
| TherA weights | scheduler.pt | lfs | 1064 | OK | 7f4ebf0271e96020 |
| TherA weights | stable-diffusion/vae/diffusion_pytorch_model.bin | lfs | 334707217 | OK | 1b134cded8eb78b1 |
| TherA weights | stable-diffusion/vae/diffusion_pytorch_model.fp16.bin | lfs | 167405651 | OK | b7643b3e40b9f128 |
| TherA weights | stable-diffusion/vae/diffusion_pytorch_model.fp16.safetensors | lfs | 167335342 | OK | 4fbcf0ebe55a0984 |
| TherA weights | stable-diffusion/vae/diffusion_pytorch_model.safetensors | lfs | 334643276 | OK | a2b5134f4dbc140d |
| TherA weights | unet_ema.pt | lfs | 3438412104 | OK | aee6d9d8a23be2a7 |
| ThermalGen L/2 | model.safetensors | lfs | 3206042112 | OK | fe205a8c2e62f941 |
| LLaVA-1.5-7B base (vlm_venv) | mm_projector.bin | lfs | 41961085 | OK | be33a3b477e09183 |
| LLaVA-1.5-7B base (vlm_venv) | pytorch_model-00001-of-00002.bin | lfs | 9976634558 | OK | 492fdfa63cf31409 |
| LLaVA-1.5-7B base (vlm_venv) | pytorch_model-00002-of-00002.bin | lfs | 3542276251 | OK | c0eb94eb3fa578a4 |
| LLaVA-1.5-7B base (vlm_venv) | tokenizer.model | lfs | 499723 | OK | 9e556afd44213b6b |
| CLIP ViT-L/14-336 (vlm_venv) | pytorch_model.bin | lfs | 1711974081 | OK | c6032c2e0caae3dc |

LFS files of the repo not present locally (not used): openai/clip-vit-large-patch14-336:tf_model.h5