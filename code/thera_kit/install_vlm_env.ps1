# P2 2c prep (decision 2026-10-28): separate venv for TherA-VLM (LLaVA-1.5-7B + TherA_VLM LoRA) with bitsandbytes,
# plus base weights. ONLY installs/downloads; nothing is run on the GPU. Resumable (pip/hf skip what is present).
# Lives on F: because W: has < 30 GB free.
#   powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\install_vlm_env.ps1
$ErrorActionPreference = "Stop"
$BASE = "F:\RGB2Thermal_P5"; $VENV = "$BASE\vlm_venv"; $WT = "$BASE\weights"; $LOG = "W:\RGB2Thermal\P4\P5\logs\vlm_env.log"
$PYSYS = "C:\Users\hhadu\AppData\Local\Programs\Python\Python311\python.exe"
New-Item -ItemType Directory -Force $BASE, $WT | Out-Null
function L($m) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Write-Host $l; Add-Content -Encoding UTF8 $LOG $l }
# PS 5.1 turns native stderr into NativeCommandError under "Stop" -> run natives with "Continue", judge by exit code only
function X($exe, [string[]]$a) {
  L ">> $exe $($a -join ' ')"
  $old = $ErrorActionPreference; $ErrorActionPreference = "Continue"
  try { & $exe @a 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $LOG; $rc = $LASTEXITCODE } finally { $ErrorActionPreference = $old }
  if ($rc) { throw "exit $rc : $exe $($a -join ' ')" }
}

if (!(Test-Path "$VENV\Scripts\python.exe")) { X $PYSYS @("-m", "venv", $VENV) }
$PY = "$VENV\Scripts\python.exe"
X $PY @("-m", "pip", "install", "--upgrade", "pip")
# same torch build as TherA\.venv (RTX 50xx needs cu128)
X $PY @("-m", "pip", "install", "torch==2.11.0", "torchvision==0.26.0", "--index-url", "https://download.pytorch.org/whl/cu128")
# transformers pinned to the version recorded in TherA_VLM/config.json (LLaVA code in the TherA repo targets 4.3x)
X $PY @("-m", "pip", "install", "transformers==4.37.2", "tokenizers<0.16", "peft==0.11.1", "accelerate==0.27.2",
        "bitsandbytes", "huggingface_hub<0.25", "safetensors", "sentencepiece", "protobuf", "einops", "timm",
        "pillow", "numpy<2", "shortuuid")
X $PY @("-c", "import torch, transformers, peft, accelerate, bitsandbytes as b; print('torch', torch.__version__, 'cuda', torch.version.cuda, '| transformers', transformers.__version__, '| peft', peft.__version__, '| accelerate', accelerate.__version__, '| bitsandbytes', b.__version__)")
X $PY @("-m", "pip", "freeze")

# Base LLaVA in ORIGINAL LLaVA format (LlavaLlamaForCausalLM; TherA_VLM LoRA keys = base_model.model.model.layers.*),
# NOT llava-hf/llava-1.5-7b-hf (LlavaForConditionalGeneration) that the README mentions.
$CLI = "$VENV\Scripts\huggingface-cli.exe"
X $CLI @("download", "liuhaotian/llava-v1.5-7b", "--local-dir", "$WT\llava-v1.5-7b", "--local-dir-use-symlinks", "False")
# vision tower referenced by name in the LLaVA config (mm_vision_tower) -> HF cache, PyTorch weights only
X $CLI @("download", "openai/clip-vit-large-patch14-336", "--include", "*.json", "*.txt", "pytorch_model.bin")
X $PY @("-c", "from huggingface_hub import HfApi; a=HfApi(); [print(r, a.model_info(r).sha) for r in ('liuhaotian/llava-v1.5-7b','openai/clip-vit-large-patch14-336')]")
L "DONE vlm env + weights"
