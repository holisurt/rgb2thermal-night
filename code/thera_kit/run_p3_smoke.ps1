# P3 smoke: the 3 weekend configs (S1 night o0, S2 night o0.1, S3 day o0) for 50 steps each = exactly the first 50 steps of
# the real runs (--steps 4000 --stop-at 50: same warmup/lr, same sample stream). VRAM gate: max(process dedicated from the
# GPU log, torch reserved peak) <= 6656 MiB. Output P5\lora_smoke\<tag>\ (+ smoke_gate.json). Browser = warning only.
$ErrorActionPreference = "Stop"; $env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $P5 = "$ROOT\P5"; $PY_T = "$ROOT\TherA\.venv\Scripts\python.exe"
$SM = "$P5\lora_smoke"; $LOG = "$P5\logs"; $PH = "$LOG\p3_smoke_phases.txt"; $LIMIT_MIB = 6656
$CFG = [ordered]@{ "S1_night_r16_o0" = @("$P5\C1\train_night", "0"); "S2_night_r16_o0.1" = @("$P5\C1\train_night", "0.1"); "S3_day_r16_o0" = @("$P5\C1\train_day", "0") }
New-Item -ItemType Directory -Force $SM | Out-Null
function Mark($m) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Write-Host $l; Add-Content -Encoding UTF8 $PH $l }
function Browsers { $b = @(Get-Process chrome, msedge, firefox, brave, opera, vivaldi -ErrorAction SilentlyContinue)
  if ($b.Count) { ($b | Group-Object Name | ForEach-Object { "$($_.Name)x$($_.Count)" }) -join "," } else { "none" } }
$GPUCSV = "$LOG\gpu_p3smoke_$(Get-Date -Format yyyyMMdd_HHmmss).csv"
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
Mark "p3 smoke begin | gpu log $GPUCSV | browsers: $(Browsers)"
$all = [ordered]@{}
try {
  foreach ($tag in $CFG.Keys) {
    $D = "$SM\$tag"
    if (!(Test-Path "$D\smoke_gate.json")) {
      $br = Browsers; if ($br -ne "none") { Mark "WARN browser running before smoke $tag ($br) - continuing" }
      $t0 = Get-Date -Format HH:mm:ss; Mark "start smoke $tag"
      $a = @("$KIT\train_thera_lora.py", "--train", $CFG[$tag][0], "--out", $D, "--steps", "4000", "--stop-at", "50", "--save-every", "50",
             "--val-every", "50", "--noise-offset", $CFG[$tag][1])
      $o = $ErrorActionPreference; $ErrorActionPreference = "Continue"
      try { & $PY_T @a 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 "$LOG\p3_smoke_$tag.log"; $rc = $LASTEXITCODE } finally { $ErrorActionPreference = $o }
      if ($rc) { throw "smoke $tag exit $rc" }
      $ded = @(Import-Csv $GPUCSV | Where-Object { $_.t -ge $t0 } | ForEach-Object { [int]$_.py_dedicated_MiB } | Measure-Object -Maximum).Maximum
      $S = Get-Content "$D\run_summary.json" -Raw | ConvertFrom-Json
      $peak = [math]::Max([double]$ded, [double]$S.reserved_peak_MiB)
      $g = [ordered]@{ tag = $tag; py_dedicated_max_MiB = $ded; torch_reserved_peak_MiB = $S.reserved_peak_MiB; torch_alloc_peak_MiB = $S.alloc_peak_MiB
                       gate_value_MiB = $peak; limit_MiB = $LIMIT_MIB; pass = ($peak -le $LIMIT_MIB); s_per_step = $S.s_per_step_mean_excl_first
                       loss_first50 = $S.loss_mse_first50; val_eps_mse = $S.val_eps_mse; noise_offset = $CFG[$tag][1] }
      $g | ConvertTo-Json -Depth 4 | Set-Content -Encoding UTF8 "$D\smoke_gate.json"
      Mark ("end   smoke ${tag}: {0:N2} s/step, dedicated max {1} MiB, torch reserved {2:N0} MiB, val eps {3} -> gate {4}" -f
            $S.s_per_step_mean_excl_first, $ded, $S.reserved_peak_MiB, (($S.val_eps_mse | % { "{0:N5}" -f $_[1] }) -join '->'), $(if ($g.pass) { "PASS" } else { "FAIL" }))
    }
    $all[$tag] = Get-Content "$D\smoke_gate.json" -Raw | ConvertFrom-Json
  }
  $all | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 "$SM\smoke_all.json"
  Mark "p3 smoke DONE: pass = $(($all.Values | % { $_.pass }) -join ',')"
} catch { Mark "ERROR: $_"; $global:Err = $true }
finally { Stop-Job $mon; Remove-Job $mon }
if ($global:Err) { exit 1 }
