# CP-A gate A step 4: overfit 1 train_night image (LoRA r16, lr 1e-4, 300 steps) then generate it before/after with
# infer wrapper (fp32 = infer_custom path): CFG (3.5,1.5) and (0,0); diagnostic dark-init variants. Plus a wrapper
# fidelity check (no LoRA, default init) against the existing P1 output of one val30 image. Pauses on browsers.
param([string]$Stem = "")
$ErrorActionPreference = "Stop"; $env:PYTHONUTF8 = "1"
$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $P5 = "$ROOT\P5"; $PY = "$ROOT\TherA\.venv\Scripts\python.exe"
$O = "$P5\core_sanity\overfit"; $LOG = "$P5\logs\gate4.log"; $NIGHT = "$ROOT\TherA\weights\palettes\NIGHT.pt"
New-Item -ItemType Directory -Force "$O\in", "$O\fid_in" | Out-Null
function L($m) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Write-Host $l; Add-Content -Encoding UTF8 $LOG $l }
function X([string[]]$a) { L ">> $($a -join ' ')"; $o = $ErrorActionPreference; $ErrorActionPreference = "Continue"
  Push-Location $KIT; try { & $PY @a 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $LOG; $rc = $LASTEXITCODE } finally { Pop-Location; $ErrorActionPreference = $o }
  if ($rc) { throw "exit $rc" } }
if (@(Get-Process chrome, msedge, firefox, brave, opera, vivaldi -ErrorAction SilentlyContinue).Count) { L "PAUSE: browser running"; exit 3 }
if (!$Stem) { $Stem = (Get-ChildItem "$P5\C1\train_night\rgb_all\*.png" | Sort-Object Name)[258].BaseName }
Copy-Item "$P5\C1\train_night\rgb_all\$Stem.png" "$O\in\" -Force
$v = (Get-ChildItem "$P5\C1\val30_night\rgb_all\*.png" | Sort-Object Name)[0]; Copy-Item $v.FullName "$O\fid_in\" -Force
L "gate4 stem=$Stem fidelity image=$($v.Name)"
X @("thera_infer_lora.py", "--rgb-dir", "$O\fid_in", "--output-dir", "$O\fidelity_wrapper", "--reference-cache", $NIGHT, "--skip-existing")
if (!(Test-Path "$O\lora.pt")) { X @("core_overfit.py", "--stem", $Stem, "--out", $O, "--latent-mean") }
$ZB = "$O\train_night_latent_mean.pt"
$gens = @(
  @("before_c3.5_1.5", @()), @("before_c0_0", @("--cfg-text", "0", "--cfg-image", "0")),
  @("after_c3.5_1.5", @("--lora", "$O\lora.pt")), @("after_c0_0", @("--lora", "$O\lora.pt", "--cfg-text", "0", "--cfg-image", "0")),
  @("before_darkinit_c3.5_1.5", @("--init-mean", $ZB)), @("after_darkinit_c3.5_1.5", @("--lora", "$O\lora.pt", "--init-mean", $ZB)))
foreach ($g in $gens) { X (@("thera_infer_lora.py", "--rgb-dir", "$O\in", "--output-dir", "$O\gen_$($g[0])", "--reference-cache", $NIGHT, "--skip-existing") + $g[1]) }
L "gate4 DONE"
