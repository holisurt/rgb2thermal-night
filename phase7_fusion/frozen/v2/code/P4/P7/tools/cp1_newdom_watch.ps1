# CP1 Phase C on the new domains (new file; TEST_LOG #31 written 02:50). Evaluates seed 42 incrementally as TherA-B images
# appear: each pass runs 4 parts (cp1_eval.py run DOM 42 all --part i/4, IDLE, 1 thread) in parallel; cp1_eval skips done
# (config, image) pairs, images without B get the TG row only (completed in a later pass). Stops when every image of every domain
# has its B evaluated, or at 11:15, or when P4\P7\flags\STOP_EVAL exists. Then the s43 TherA seed (G5), if any, the same way.
$ROOTDIR = 'W:\RGB2Thermal'; $LOGF = "$ROOTDIR\audit\cp1\newdom_watch.txt"; $END = Get-Date '2026-12-13T11:15'
function Write-WLog($m) { "$(Get-Date -Format s) $m" | Out-File -Append -Encoding utf8 $LOGF }
function Get-Done($dom, $seed) {   # number of distinct images with a B row
  $n = @{}; Get-ChildItem "$ROOTDIR\P4\P7\eval\$dom" -Directory -Filter "s${seed}_p*" -ErrorAction SilentlyContinue | ForEach-Object {
    $f = Join-Path $_.FullName 'per_image.csv'; if (Test-Path $f) { Import-Csv $f | Where-Object { $_.config -eq 'B' } | ForEach-Object { $n[$_.name] = 1 } } }
  return $n.Count }
$dataOf = @{ 'm3fdN' = "$ROOTDIR\data\M3FD_v2"; 'fmb' = "$ROOTDIR\data\FMB_v2" }
Write-WLog "watch start pid $PID"
foreach ($seed in 42, 43) {
  foreach ($dom in 'm3fdN', 'fmb') {
    $total = @(Get-Content "$($dataOf[$dom])\names.txt" | Where-Object { $_.Trim() }).Count
    $bdir = "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_${dom}_s$seed"
    while ((Get-Date) -lt $END -and -not (Test-Path "$ROOTDIR\P4\P7\flags\STOP_EVAL")) {
      $avail = @(Get-ChildItem $bdir -Filter *.png -ErrorAction SilentlyContinue).Count
      $done = Get-Done $dom $seed
      if ($done -ge $total) { Write-WLog "$dom s$seed complete ($done/$total)"; break }
      if ($avail -gt $done -and ($avail -ge $total -or ($avail - $done) -ge 20)) {
        Write-WLog "$dom s$seed pass: B available $avail, evaluated $done"
        $procs = @(0..3 | ForEach-Object { Start-Process -FilePath powershell.exe -ArgumentList '-NoProfile', '-ExecutionPolicy', 'Bypass', '-Command',
            "& '$ROOTDIR\P4\P7\tools\cp1_worker.ps1' -Name ${dom}_s${seed}_p$_ -Jobs 'run $dom $seed all $_/4'" -WindowStyle Hidden -PassThru })
        $procs | ForEach-Object { $_.WaitForExit() }
        Write-WLog "$dom s$seed pass done: evaluated $(Get-Done $dom $seed)"
      } else {
        if ($seed -eq 43 -and $avail -eq 0 -and -not (Get-Process -Name python -ErrorAction SilentlyContinue)) { break }
        Start-Sleep -Seconds 120
      }
    }
  }
}
Write-WLog 'watch end'
