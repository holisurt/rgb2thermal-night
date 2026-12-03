# Phase 5 / P1 step 5 overnight GPU batch (val30_night only; NEVER touches the frozen test set except the evaluator
# re-check on old night30 outputs in stage "evalcheck"). Resumable: inference uses --skip-existing, stages re-run safely.
#   powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\run_p1_overnight.ps1 [-Stage all|evalcheck|tg|thera|eval]
# Refuses to start while a browser is running (no auto-kill).
param([ValidateSet("all","evalcheck","tg","thera","eval")][string]$Stage = "all")
$ErrorActionPreference = "Stop"
$env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"

$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $THERA = "$ROOT\TherA"; $P5 = "$ROOT\P5"
$V30 = "$P5\C1\val30_night"; $PR = "$P5\runs"; $RES = "$P5\results"; $LOG = "$P5\logs"
$PY_T = "$THERA\.venv\Scripts\python.exe"; $PY_G = "W:\RGB2Thermal\ThermalGen\.venv\Scripts\python.exe"
$TG_OUT = "$PR\thermalgen_L2e20_val30N_s42"
$PALS = @(Get-ChildItem "$THERA\weights\palettes\*.pt" | Sort-Object { $_.BaseName -ne "NIGHT" }, BaseName | ForEach-Object BaseName)  # NIGHT first
New-Item -ItemType Directory -Force $PR, $RES, $LOG | Out-Null
$PH = "$LOG\p1_phases.txt"

function Mark($msg) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $msg"; Write-Host $l; Add-Content -Encoding UTF8 $PH $l }
function Browsers { $b = @(Get-Process chrome, msedge, firefox, brave, opera, vivaldi -ErrorAction SilentlyContinue)
  if ($b.Count) { ($b | Group-Object Name | ForEach-Object { "$($_.Name)x$($_.Count)" }) -join "," } else { "none" } }
function Run-Cmd($cmd, $log, $cwd) {
  Add-Content -Encoding UTF8 $log "`n===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $cmd"
  Push-Location $cwd
  try { cmd /c "`"$cmd >> `"$log`" 2>&1`""; $rc = $LASTEXITCODE } finally { Pop-Location }
  Add-Content -Encoding UTF8 $log "===== exit=$rc $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
  if ($rc -ne 0) { throw "exit $rc -> $log" }
}
function Count-Png($d) { if (Test-Path $d) { @(Get-ChildItem "$d\*.png" -File).Count } else { 0 } }
function Done($tag, $out) {
  $t = "$out\_timing.csv"; $s = ""
  if (Test-Path $t) { $r = @(Import-Csv $t -Header name, sec, mib)
    $s = "mean {0:N2} s/img, peak {1:N0} MiB" -f ($r | ForEach-Object { [double]$_.sec } | Measure-Object -Average).Average,
         ($r | ForEach-Object { [double]$_.mib } | Measure-Object -Maximum).Maximum }
  Mark ("end   {0}: {1}/30 png | {2} | browsers: {3}" -f $tag, (Count-Png $out), $s, (Browsers))
}
function Do-EvalCheck {
  $CK = "$RES\eval_v2_check"; $MS = "$ROOT\C1\msrs"; $RUNS = "$ROOT\runs"
  Mark "start evalcheck (diag_eval_v2 on OLD night30 outputs, cuda; evaluator verification only)"
  Run-Cmd ("`"$PY_T`" `"$KIT\diag_eval_v2.py`" --gt `"$MS\ir_all`" --rgb `"$MS\rgb_all`" --manifest `"$MS\manifest_c1.json`" --cond night --names-dir `"$MS\rgb_night30`" " +
           "--pred `"TherA_enh=$RUNS\thera_NIGHT_night30enh_s42`" --pred `"PID_enh=$RUNS\pid_flirCM_night30enh_local_s42`" --pred `"TherA=$RUNS\thera_matched_msrs_s42`" " +
           "--pred `"PID=$RUNS\pid_flirCM_msrsN_local_s42`" --pred `"ThermalGen=$RUNS\thermalgen_L2e20_msrsN_s42`" --baseline-rgb `"BL_RGBenh_gray=$MS\rgb_night30_enh`" " +
           "--pair TherA_enh:TherA --pair PID_enh:PID --skip-incomplete --device cuda --out `"$CK\v2_night30_cuda`"") "$LOG\evalcheck.log" $ROOT
  Run-Cmd "`"$PY_T`" `"$KIT\check_eval_v2.py`" --v2 `"$CK\v2_night30_cuda`" --cp3 `"$ROOT\results\diag_night30_enh`" --hotfrac `"$CK\hotfrac_night30`"" "$LOG\evalcheck.log" $ROOT
  Mark "end   evalcheck"
}
function Do-TG {
  Mark "start tg_val30 (ThermalGen L/2 euler20 cfg2 MSRS seed 42) | browsers: $(Browsers)"
  Run-Cmd "`"$PY_G`" `"$KIT\tg_infer_dir.py`" --input `"$V30\rgb_all`" --output `"$TG_OUT`" --model xjh19972/ThermalGen-L-2 --solver euler --nfe 20 --cfg 2 --style MSRS --seed 42 --skip-existing" "$LOG\thermalgen_p1.log" $ROOT
  Done "tg_val30" $TG_OUT
}
function Do-Thera {
  foreach ($p in $PALS) {   # NIGHT first: thera_NIGHT_val30N_s42 is both "TherA (NIGHT)" and the NIGHT palette of the probe
    $out = "$PR\thera_${p}_val30N_s42"
    if ((Count-Png $out) -ge 30) { Mark "skip  thera_$p (complete)"; continue }
    $br = Browsers
    if ($br -ne "none") { throw "PAUSE before thera_$p : browser running ($br)" }
    Mark "start thera_$p (TherA DDIM100 cfg-text 3.5 cfg-image 1.5 seed 42 per-image-seed) | browsers: $(Browsers)"
    try {
      Run-Cmd "`"$PY_T`" infer_custom.py --rgb-dir `"$V30\rgb_all`" --output-dir `"$out`" --reference-cache weights\palettes\$p.pt --checkpoint weights --seed 42 --per-image-seed --skip-existing" "$LOG\thera_p1.log" $THERA
    } catch { Mark "ERROR thera_$p (continuing with next palette): $_" }
    Done "thera_$p" $out
  }
}
function Do-Eval {   # decision 2026-10-28: val30 is in ThermalGen's train set -> no ThermalGen row / pair on val30
  $preds = @()
  foreach ($p in $PALS) { $preds += @("--pred", "TherA_$p=$PR\thera_${p}_val30N_s42") }
  $pa = ($preds | ForEach-Object { if ($_ -eq "--pred") { $_ } else { "`"$_`"" } }) -join " "
  Mark "start eval val30 (diag_eval_v2 256 px)"
  Run-Cmd "`"$PY_T`" `"$KIT\diag_eval_v2.py`" --gt `"$V30\ir_all`" --rgb `"$V30\rgb_all`" $pa --skip-incomplete --device cuda --out `"$RES\val30_p1`"" "$LOG\eval_p1.log" $ROOT
  Run-Cmd "`"$PY_T`" `"$KIT\palette_table_p5.py`" --summary `"$RES\val30_p1\summary.json`" --out `"$RES\val30_p1\palette_table.md`"" "$LOG\eval_p1.log" $ROOT
  Mark "end   eval val30"
}

$br = Browsers
if ($br -ne "none") { Mark "ABORT: browser running ($br). Close it and re-run (script never kills browsers)."; exit 2 }
$stamp = Get-Date -Format "yyyyMMdd_HHmmss"; $GPUCSV = "$LOG\gpu_p1_$stamp.csv"
$mon = Start-Job -ArgumentList $GPUCSV -ScriptBlock {
  param($csv)
  "t,temp_C,power_W,clk_gr_MHz,mem_used_MiB,util_pct,py_dedicated_MiB,py_shared_MiB" | Set-Content -Encoding UTF8 $csv
  while ($true) {
    $q = (& nvidia-smi --query-gpu=temperature.gpu,power.draw,clocks.gr,memory.used,utilization.gpu --format=csv,noheader,nounits) -replace " ", ""
    $pids = @(Get-Process python -ErrorAction SilentlyContinue | ForEach-Object { "pid_$($_.Id)_" })
    $ded = 0; $sh = 0
    if ($pids.Count) {
      $cs = (Get-Counter '\GPU Process Memory(*)\Dedicated Usage', '\GPU Process Memory(*)\Shared Usage' -ErrorAction SilentlyContinue).CounterSamples
      foreach ($c in $cs) { foreach ($p in $pids) { if ($c.InstanceName.StartsWith($p)) {
        if ($c.Path -match "dedicated") { $ded += $c.CookedValue } else { $sh += $c.CookedValue } } } }
    }
    "$(Get-Date -Format HH:mm:ss),$q,$([int]($ded/1MB)),$([int]($sh/1MB))" | Add-Content -Encoding UTF8 $csv
    Start-Sleep 2
  }
}
Mark "P1 batch begin stage=$Stage | palettes: $($PALS -join ',') | gpu log $GPUCSV | browsers: $br | $((& nvidia-smi --query-gpu=memory.used --format=csv,noheader))"
try {
  # "tg" (ThermalGen on val30) dropped from "all" by the 2026-10-28 decision; still runnable with -Stage tg
  $steps = switch ($Stage) { "all" { "evalcheck", "thera", "eval" } default { @($Stage) } }
  foreach ($s in $steps) {
    $br = Browsers
    if ($br -ne "none") { Mark "PAUSE before stage $s : browser running ($br). Re-run the same command to resume."; $global:P1Paused = $true; break }
    try { switch ($s) { "evalcheck" { Do-EvalCheck } "tg" { Do-TG } "thera" { Do-Thera } "eval" { Do-Eval } } }
    catch { Mark "ERROR stage $s : $_" }
  }
} finally { Stop-Job $mon; Remove-Job $mon; Mark "P1 batch end" }
if ($global:P1Paused) { exit 3 }
