# CP0-finish step 6 (new file): background GPU filler queue. TherA-B v1 on clean98, seeds $From..$To (default 45..51), one new dir per
# seed, --skip-existing, same arguments as the TherA line of g3_queue.ps1 (no --deadline). Stops cleanly when
# W:\RGB2Thermal\checkpoints\STOP_G3 exists (checked before every seed AND before every image via thera_timed_v2.py) or W: < 10 GB.
# Seeds finished here are evaluated at CP1 (not in this session). Never writes into *_s42 dirs.
param([int]$From = 45, [int]$To = 51)
$ErrorActionPreference = 'Continue'
$A = 'W:\RGB2Thermal\audit'; $T = "$A\tools"; $G = "$A\gpu_tmp"
$PROG = 'W:\RGB2Thermal\checkpoints\seed_progress.csv'; $STOP = 'W:\RGB2Thermal\checkpoints\STOP_G3'
$PY = 'W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe'
$log = "$A\g3_filler_log.txt"
function Set-Gpu($m) { "$m (updated $(Get-Date -Format HH:mm))" | Out-File -Encoding utf8 "$A\gpu_progress_finish.txt" }
"G3 filler start $(Get-Date -Format s) pid $PID seeds $From..$To" | Out-File -Append -Encoding utf8 $log
$done = @()
foreach ($k in $From..$To) {
  if (Test-Path $STOP) { "$(Get-Date -Format s) STOP_G3 -> stop before seed $k" | Out-File -Append -Encoding utf8 $log; break }
  $f = (Get-PSDrive W).Free / 1GB
  if ($f -lt 10) { "$(Get-Date -Format s) W: free $([math]::Round($f,1)) GB < 10 -> stop before seed $k" | Out-File -Append -Encoding utf8 $log; break }
  Set-Gpu "G3 filler (pid $PID): TherA-B seed $k on clean98 running; filler seeds complete: $($done -join ',')"
  $out = "W:\RGB2Thermal\P4\P5\runs\thera_vlm4b_night_darkinit_clean98_s$k"
  "$(Get-Date -Format s) seed $k start" | Out-File -Append -Encoding utf8 $log
  & $PY "$T\thera_timed_v2.py" --timing-json "$G\timing_B_s$k.json" --progress-csv $PROG --stop-file $STOP --min-free-gb 10 -- --rgb-dir W:\RGB2Thermal\P4\C1\msrs\rgb_night152 --output-dir $out --cache-dir W:\RGB2Thermal\P4\P5\vlm_cache\night_night152 --init-mean W:\RGB2Thermal\P4\P5\core_sanity\overfit\train_night_latent_mean.pt --num-steps 100 --cfg-text 3.5 --cfg-image 1.5 --seed $k --names "$G\clean98_names.txt" --skip-existing 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $log
  $ec = $LASTEXITCODE
  $v = & $PY -I "$T\verify_dir.py" $out 98 2>&1 | Select-Object -Last 1
  "TherA-B s$k exit $ec verify: $v $(Get-Date -Format s)" | Out-File -Append -Encoding utf8 $log
  if ($v -like 'COMPLETE*') { $done += $k } else { break }
}
Set-Gpu "G3 filler finished (pid $PID); filler seeds complete: $($done -join ',')"
"G3 filler end $(Get-Date -Format s) complete: $($done -join ',')" | Out-File -Append -Encoding utf8 $log
