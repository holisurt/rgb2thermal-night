# CP-A step D (2c, timebox 3 h incl. env fixes): TherA-VLM 4-bit per-image caches on val30 for (i) the original TherA prompt
# and (ii) one night-aware prompt -> TherA (infer_custom --cache-dir, DDIM100 3.5/1.5 seed 42 per-image) -> diag_eval_v2 val30
# against TherA NIGHT palette. val30 only. Pauses (exit 3) on a browser at stage boundaries. Resumable.
param([int]$Limit = 0)
$ErrorActionPreference = "Stop"; $env:PYTHONUTF8 = "1"
$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $THERA = "$ROOT\TherA"; $P5 = "$ROOT\P5"; $V30 = "$P5\C1\val30_night"
$PY_V = "F:\RGB2Thermal_P5\vlm_venv\Scripts\python.exe"; $PY_T = "$THERA\.venv\Scripts\python.exe"; $PH = "$P5\logs\2c_phases.txt"
$PROMPTS = [ordered]@{
  "orig"  = "How would this RGB scene appear in long-wave thermal infrared spectrum"
  "night" = "How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects" }
function Mark($m) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Write-Host $l; Add-Content -Encoding UTF8 $PH $l }
function Gate { if (@(Get-Process chrome, msedge, firefox, brave, opera, vivaldi -ErrorAction SilentlyContinue).Count) { Mark "PAUSE: browser running"; exit 3 } }
# native call with an argument array (cmd /c quoting failed silently with the quoted prompt, 28/10)
function Run-Py($py, [string[]]$a, $log, $cwd) {
  Add-Content -Encoding UTF8 $log "`n===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $py $($a -join ' ')"
  $o = $ErrorActionPreference; $ErrorActionPreference = "Continue"; Push-Location $cwd
  try { & $py @a 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $log; $rc = $LASTEXITCODE } finally { Pop-Location; $ErrorActionPreference = $o }
  if ($rc -ne 0) { throw "exit $rc -> $log" } }
$preds = @("--pred", "TherA_NIGHT=$P5\runs\thera_NIGHT_val30N_s42"); $pairs = @()
foreach ($k in $PROMPTS.Keys) {
  $C = "$P5\vlm_cache\$k"; $OUT = "$P5\runs\thera_vlm4b_${k}_val30N_s42"
  if (!(Test-Path "$C\_extract_config.json")) {
    Gate; Mark "start extract $k"
    Run-Py $PY_V @("$KIT\extract_vlm_cache.py", "--images", "$V30\rgb_all", "--out", $C, "--prompt", $PROMPTS[$k], "--limit", "$Limit") "$P5\logs\2c_extract_$k.log" $KIT
    Mark "end   extract $k"
  }
  if ($Limit -eq 0) {
    Gate; Mark "start thera $k"
    Run-Py $PY_T @("infer_custom.py", "--rgb-dir", "$V30\rgb_all", "--output-dir", $OUT, "--cache-dir", $C, "--checkpoint", "weights", "--seed", "42", "--per-image-seed", "--skip-existing") "$P5\logs\2c_thera_$k.log" $THERA
    Mark "end   thera ${k}: $(@(Get-ChildItem "$OUT\*.png").Count)/30"
    $preds += @("--pred", "TherA_VLM4b_$k=$OUT"); $pairs += @("--pair", "TherA_VLM4b_${k}:TherA_NIGHT")
  }
}
if ($Limit -eq 0) {
  $pairs += @("--pair", "TherA_VLM4b_night:TherA_VLM4b_orig")
  Mark "start eval 2c"
  $ea = @("$KIT\diag_eval_v2.py", "--gt", "$V30\ir_all", "--rgb", "$V30\rgb_all") + $preds + $pairs + @("--device", "cuda", "--out", "$P5\results\val30_2c")
  Run-Py $PY_T $ea "$P5\logs\2c_eval.log" $ROOT
  Mark "end   eval 2c"
}
