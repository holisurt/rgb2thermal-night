# P2 2b (pulled forward on 2026-10-28): learned palette. smoke (50 steps, VRAM gate <= 6.5 GB) -> main 2000 steps in
# 500-step segments; after each segment: TherA (infer_custom.py, unchanged) with step_XXXX.pt on val30_night + diag_eval_v2.
# val30 only (never test). Resumable; pauses (exit 3) at a stage boundary if a browser is running (never kills it).
#   powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\run_2b.ps1 [-Stage all|smoke|main] [-Force]
param([ValidateSet("all","smoke","main")][string]$Stage = "all", [switch]$Force)
$ErrorActionPreference = "Stop"
$env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $THERA = "$ROOT\TherA"; $P5 = "$ROOT\P5"
$V30 = "$P5\C1\val30_night"; $PR = "$P5\runs"; $RES = "$P5\results"; $LOG = "$P5\logs"
$PY_T = "$THERA\.venv\Scripts\python.exe"
$SMOKE = "$P5\palette_learn_smoke"; $MAIN = "$P5\palette_learn"; $SEGS = @(500, 1000, 1500, 2000); $LIMIT_MIB = 6656
$PH = "$LOG\p2b_phases.txt"
New-Item -ItemType Directory -Force $PR, $RES, $LOG | Out-Null

function Mark($msg) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $msg"; Write-Host $l; Add-Content -Encoding UTF8 $PH $l }
function Browsers { $b = @(Get-Process chrome, msedge, firefox, brave, opera, vivaldi -ErrorAction SilentlyContinue)
  if ($b.Count) { ($b | Group-Object Name | ForEach-Object { "$($_.Name)x$($_.Count)" }) -join "," } else { "none" } }
function Gate-Browser($where) { $br = Browsers; if ($br -ne "none") { Mark "PAUSE before $where : browser running ($br). Re-run to resume."; $global:Paused = $true; throw "PAUSE" } }
function Run-Cmd($cmd, $log, $cwd) {
  Add-Content -Encoding UTF8 $log "`n===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $cmd"
  Push-Location $cwd
  try { cmd /c "`"$cmd >> `"$log`" 2>&1`""; $rc = $LASTEXITCODE } finally { Pop-Location }
  Add-Content -Encoding UTF8 $log "===== exit=$rc $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
  if ($rc -ne 0) { throw "exit $rc -> $log" }
}
function Count-Png($d) { if (Test-Path $d) { @(Get-ChildItem "$d\*.png" -File).Count } else { 0 } }
function MaxDedicated($csv, $since) {
  $r = @(Import-Csv $csv | Where-Object { $_.t -ge $since } | ForEach-Object { [int]$_.py_dedicated_MiB })
  if ($r.Count) { ($r | Measure-Object -Maximum).Maximum } else { -1 }
}
function Thera-Val($ckpt, $out) {
  Run-Cmd "`"$PY_T`" infer_custom.py --rgb-dir `"$V30\rgb_all`" --output-dir `"$out`" --reference-cache `"$ckpt`" --checkpoint weights --seed 42 --per-image-seed --skip-existing" "$LOG\thera_2b.log" $THERA
}
function Eval-2b {
  $preds = "--pred `"TherA_NIGHT=$PR\thera_NIGHT_val30N_s42`""; $pairs = ""
  foreach ($s in $SEGS) { $d = "$PR\thera_pal2b_s$("{0:D4}" -f $s)_val30N_s42"
    if ((Count-Png $d) -ge 30) { $n = "TherA_2b_s$("{0:D4}" -f $s)"; $preds += " --pred `"$n=$d`""; $pairs += " --pair ${n}:TherA_NIGHT" } }
  Run-Cmd "`"$PY_T`" `"$KIT\diag_eval_v2.py`" --gt `"$V30\ir_all`" --rgb `"$V30\rgb_all`" $preds$pairs --device cuda --out `"$RES\val30_2b`"" "$LOG\eval_2b.log" $ROOT
}

$stamp = Get-Date -Format "yyyyMMdd_HHmmss"; $GPUCSV = "$LOG\gpu_2b_$stamp.csv"
$mon = Start-Job -ArgumentList $GPUCSV -ScriptBlock {
  param($csv)
  "t,mem_used_MiB,util_pct,power_W,py_dedicated_MiB,py_shared_MiB" | Set-Content -Encoding UTF8 $csv
  while ($true) {
    $q = (& nvidia-smi --query-gpu=memory.used,utilization.gpu,power.draw --format=csv,noheader,nounits) -replace " ", ""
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
Mark "2b begin stage=$Stage | gpu log $GPUCSV | browsers: $(Browsers)"
try {
  if ($Stage -in "all", "smoke") {
    Gate-Browser "smoke"
    if (!(Test-Path "$SMOKE\run_summary.json")) {
      $t0 = Get-Date -Format HH:mm:ss; Mark "start smoke (50 steps)"
      Run-Cmd "`"$PY_T`" `"$KIT\learn_palette.py`" --out `"$SMOKE`" --steps 50 --save-every 50 --val-every 50" "$LOG\learn_palette_smoke.log" $KIT
      $ded = MaxDedicated $GPUCSV $t0
      $S = Get-Content "$SMOKE\run_summary.json" -Raw | ConvertFrom-Json
      $peak = [math]::Max([double]$ded, [double]$S.reserved_peak_MiB)
      $g = [ordered]@{ py_dedicated_max_MiB = $ded; torch_reserved_peak_MiB = $S.reserved_peak_MiB; torch_alloc_peak_MiB = $S.alloc_peak_MiB
                       gate_value_MiB = $peak; limit_MiB = $LIMIT_MIB; pass = ($peak -le $LIMIT_MIB); s_per_step = $S.s_per_step_mean_excl_first
                       loss_first10 = $S.loss_mse_first10; loss_last10 = $S.loss_mse_last10; val = $S.val_eps_mse }
      $g | ConvertTo-Json -Depth 4 | Set-Content -Encoding UTF8 "$SMOKE\smoke_gate.json"
      Mark ("end   smoke: dedicated max {0} MiB, torch reserved {1:N0} / alloc {2:N0} MiB, {3:N2} s/step, loss {4:N4}->{5:N4}, gate {6}" -f
            $ded, $S.reserved_peak_MiB, $S.alloc_peak_MiB, $S.s_per_step_mean_excl_first, $S.loss_mse_first10, $S.loss_mse_last10, $(if ($g.pass) { "PASS" } else { "FAIL" }))
    }
  }
  if ($Stage -in "all", "main") {
    $gate = Get-Content "$SMOKE\smoke_gate.json" -Raw | ConvertFrom-Json
    if (-not $gate.pass -and -not $Force) { Mark "STOP: smoke VRAM gate failed ($($gate.gate_value_MiB) > $LIMIT_MIB MiB); main not started"; throw "GATE" }
    foreach ($s in $SEGS) {
      $tag = "{0:D4}" -f $s; $out = "$PR\thera_pal2b_s${tag}_val30N_s42"
      if (!(Test-Path "$MAIN\step_$tag.pt")) {
        Gate-Browser "train ->$s"; Mark "start train ->$s"
        Run-Cmd "`"$PY_T`" `"$KIT\learn_palette.py`" --out `"$MAIN`" --steps 2000 --stop-at $s" "$LOG\learn_palette.log" $KIT
        Mark "end   train ->$s"
      }
      if ((Count-Png $out) -lt 30) {
        Gate-Browser "thera s$tag"; Mark "start thera val30 with step_$tag.pt"
        Thera-Val "$MAIN\step_$tag.pt" $out; Mark "end   thera s${tag}: $(Count-Png $out)/30"
      }
      Mark "start eval val30_2b (after s$tag)"; Eval-2b; Mark "end   eval"
    }
  }
} catch { if ("$_" -notin "PAUSE", "GATE") { Mark "ERROR: $_" } }
finally { Stop-Job $mon; Remove-Job $mon; Mark "2b end" }
if ($global:Paused) { exit 3 }
