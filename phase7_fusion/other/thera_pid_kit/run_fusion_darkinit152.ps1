# CP-A round 2 step 1d (CPU): fusion F0, F2, F4 on the REPORT split night152 with guide = TherA NIGHT + dark init
# (P5\runs\thera_NIGHT_darkinit_night152_s42), P5\fusion\selected_params.json unchanged (no re-tuning).
# 480 px (tol 4) + 256 px (tol 2); pairs F4-F0, F2-F0 (+ F4 vs the CP-A F4 with the original TherA NIGHT guide, reference only).
# Also used by run_weekend.ps1 S5 (-Guide <best LoRA night152 output> -Tag night152_lora_best) and its dry-run (-OutRoot, -NamesDir).
# Resumable.
param([string]$Guide = "W:\RGB2Thermal\P4\P5\runs\thera_NIGHT_darkinit_night152_s42", [string]$Tag = "night152_darkinit",
      [string]$OldF4 = "W:\RGB2Thermal\P4\P5\fusion\night152\F4", [string]$OutRoot = "W:\RGB2Thermal\P4\P5",
      [string]$NamesDir = "W:\RGB2Thermal\P4\C1\msrs\rgb_night152", [string]$OldF4Name = "F4_guideNIGHT")
$ErrorActionPreference = "Stop"; $env:PYTHONUTF8 = "1"
$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $MS = "$ROOT\C1\msrs"; $P5 = "$ROOT\P5"
$PY = "$ROOT\TherA\.venv\Scripts\python.exe"; $OUT = "$OutRoot\fusion\$Tag"; $LOG = "$OutRoot\logs\fusion_$Tag.log"
$TG = "$ROOT\runs\thermalgen_L2e20_msrsN_s42"
New-Item -ItemType Directory -Force $OUT, "$OutRoot\logs", "$OutRoot\results" | Out-Null
function L($m) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Write-Host $l; Add-Content -Encoding UTF8 $LOG $l }
function X([string[]]$a) { L ">> $($a -join ' ')"; $o = $ErrorActionPreference; $ErrorActionPreference = "Continue"
  try { & $PY @a 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $LOG; $rc = $LASTEXITCODE } finally { $ErrorActionPreference = $o }
  if ($rc) { throw "exit $rc" } }
$need = @(Get-ChildItem "$NamesDir\*.png").Count
$have = @(Get-ChildItem "$NamesDir\*.png" | Where-Object { Test-Path "$Guide\$($_.Name)" }).Count
if ($have -lt $need) { throw "guide incomplete: $have/$need in $Guide" }
$sel = (Get-Content "$P5\fusion\selected_params.json" -Raw | ConvertFrom-Json).selected
$preds = @()
foreach ($m in "F0", "F2", "F4") {
  $s = $sel.$m
  $a = @("$KIT\fuse.py", "--tg", $TG, "--method", $m, "--names-dir", $NamesDir, "--out", "$OUT\$m", "--skip-existing")
  if ($m -ne "F0") { $a += @("--guide", $Guide) }
  if ($s.params) { foreach ($p in $s.params.PSObject.Properties) { $a += @("--$($p.Name.Replace('_','-'))", "$($p.Value)") } }
  X $a; $preds += @("--pred", "$m=$OUT\$m")
}
$pairs = @("--pair", "F4:F0", "--pair", "F2:F0")
if ($OldF4 -and (Test-Path $OldF4)) { $preds += @("--pred", "$OldF4Name=$OldF4"); $pairs += @("--pair", "F4:$OldF4Name") }
$common = @("--gt", "$MS\ir_all", "--rgb", "$MS\rgb_all", "--manifest", "$MS\manifest_night152.json", "--names-dir", $NamesDir, "--device", "cpu")
X (@("$KIT\diag_eval_v2.py") + $common + $preds + $pairs + @("--size", "480", "--tol", "4", "--out", "$OutRoot\results\fusion_${Tag}_480"))
X (@("$KIT\diag_eval_v2.py") + $common + $preds + $pairs + @("--size", "256", "--tol", "2", "--out", "$OutRoot\results\fusion_${Tag}_256"))
L "DONE fusion $Tag"
