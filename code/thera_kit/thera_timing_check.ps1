# TherA timing check: N ảnh đầu của C1\msrs\rgb_night30 vào thư mục tạm, có giám sát GPU mỗi 2 s
# (clock, công suất, nhiệt, VRAM, Dedicated/Shared usage của tiến trình python). Xóa thư mục tạm sau khi đo.
#   powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\thera_timing_check.ps1 [-N 10]
param([int]$N = 10)
$ErrorActionPreference = "Stop"
$ROOT = "W:\RGB2Thermal\P4"; $THERA = "$ROOT\TherA"; $C1 = "$ROOT\C1\msrs"
$stamp = Get-Date -Format "yyyyMMdd_HHmmss"
$TMPIN = "$ROOT\_tmp_thera_timing_in"; $TMPOUT = "$ROOT\_tmp_thera_timing_out"
$RESD = "$ROOT\results\timing"; $LOGF = "$ROOT\logs\thera_timing_check_$stamp.log"
$GPUCSV = "$RESD\thera_check${N}_${stamp}_gpu.csv"
New-Item -ItemType Directory -Force $RESD | Out-Null
if ((Test-Path $TMPIN) -or (Test-Path $TMPOUT)) { throw "temp dir exists: $TMPIN / $TMPOUT" }

$br = @(Get-Process chrome, msedge, firefox, brave, opera -ErrorAction SilentlyContinue)
$brText = if ($br.Count) { ($br | Group-Object Name | ForEach-Object { "$($_.Name)x$($_.Count)" }) -join "," } else { "none" }
Write-Host "browsers: $brText"
if ($br.Count) { Write-Host "  [warn] có trình duyệt đang mở -> kết quả KHÔNG phải điều kiện 'desktop rảnh'" -ForegroundColor Yellow }

New-Item -ItemType Directory -Force $TMPIN | Out-Null
Get-ChildItem "$C1\rgb_night30\*.png" | Sort-Object Name | Select-Object -First $N | Copy-Item -Destination $TMPIN

$mon = Start-Job -ArgumentList $GPUCSV -ScriptBlock {
  param($csv)
  "t,temp_C,power_W,clk_gr_MHz,clk_mem_MHz,mem_used_MiB,util_pct,event_reasons,py_dedicated_MiB,py_shared_MiB" | Set-Content -Encoding UTF8 $csv
  while ($true) {
    $q = (& nvidia-smi --query-gpu=temperature.gpu,power.draw,clocks.gr,clocks.mem,memory.used,utilization.gpu,clocks_event_reasons.active --format=csv,noheader,nounits) -replace " ", ""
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

$env:PYTHONUTF8 = "1"
$t0 = Get-Date
Push-Location $THERA
try {
  $cmd = "`"$THERA\.venv\Scripts\python.exe`" infer_custom.py --rgb-dir `"$TMPIN`" --output-dir `"$TMPOUT`" --reference-cache weights\palettes\NIGHT.pt --checkpoint weights --seed 42 --per-image-seed --skip-existing"
  "browsers: $brText`n$cmd" | Set-Content -Encoding UTF8 $LOGF
  cmd /c "`"$cmd >> `"$LOGF`" 2>&1`""
} finally { Pop-Location; Stop-Job $mon; Remove-Job $mon }
$wall = ((Get-Date) - $t0).TotalSeconds

$tcsv = "$RESD\thera_check${N}_${stamp}_timing.csv"
Copy-Item "$TMPOUT\_timing.csv" $tcsv
$r = @(Import-Csv $tcsv -Header name, sec, mib)
$sec = $r | ForEach-Object { [double]$_.sec }
$mean = ($sec | Measure-Object -Average).Average
$rest = if ($sec.Count -gt 2) { ($sec[2..($sec.Count - 1)] | Measure-Object -Average).Average } else { $mean }
$g = @(Import-Csv $GPUCSV | Where-Object { [double]$_.util_pct -ge 90 })
Write-Host ("n={0}  per-image: {1}" -f $r.Count, (($sec | ForEach-Object { "{0:N1}" -f $_ }) -join " "))
Write-Host ("mean {0:N2} s | mean ảnh 3..N {1:N2} s | smoke 30.34 | full 39.70 | wall {2:N0} s | peak {3} MiB" -f $mean, $rest, $wall, ($r | ForEach-Object { [int]$_.mib } | Measure-Object -Maximum).Maximum)
if ($g.Count) {
  $avg = { param($k) ($g | ForEach-Object { [double]$_.$k } | Measure-Object -Average -Maximum) }
  foreach ($k in "clk_gr_MHz", "power_W", "temp_C", "mem_used_MiB", "py_dedicated_MiB", "py_shared_MiB") {
    $m = & $avg $k; Write-Host ("  {0,-17} avg {1,8:N0}  max {2,8:N0}  (samples util>=90%: {3})" -f $k, $m.Average, $m.Maximum, $g.Count)
  }
}
Write-Host "timing: $tcsv`ngpu log: $GPUCSV`nlog: $LOGF"
Remove-Item -Recurse -Force $TMPIN, $TMPOUT -Confirm:$false
Write-Host "temp dirs removed: $(-not (Test-Path $TMPIN) -and -not (Test-Path $TMPOUT))"
