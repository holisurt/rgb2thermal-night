# CP0+ phase E runner (D21, TEST_LOG #29). Gate (prompt §6): starts only when >= 2 NEW TherA-B seeds are COMPLETE (g3_log
# "verify: COMPLETE") and >= 30 min remain before 07:58. Then: TG seeds eval, B/R2-B eval for s42 and each completed seed,
# summary after each step. A new seed eval is started only before 07:40. All CPU, 1 thread, IDLE priority. Stop: audit\E_STOP.
$A = 'W:\RGB2Thermal\audit'; $PY = 'W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe'; $E = "$A\tools\e_seed_eval.py"
$log = "$A\e_log.txt"; $ZIP = [datetime]'2026-12-12 07:58'
[System.Diagnostics.Process]::GetCurrentProcess().PriorityClass = 'Idle'
$env:CUDA_VISIBLE_DEVICES = ''; $env:OMP_NUM_THREADS = '1'; $env:MKL_NUM_THREADS = '1'; $env:PYTHONIOENCODING = 'utf-8'
function Get-Done { @(Select-String -Path "$A\g3_log.txt" -Pattern 'TherA-B s(\d+) exit \S+ verify: COMPLETE' -ErrorAction SilentlyContinue | ForEach-Object { [int]$_.Matches[0].Groups[1].Value }) }
function Invoke-E($argv) { "$(Get-Date -Format s) start $argv" | Add-Content -Encoding utf8 $log; & $PY -I $E @argv 2>&1 | ForEach-Object { "$_" } | Add-Content -Encoding utf8 $log; "$(Get-Date -Format s) end $argv exit $LASTEXITCODE" | Add-Content -Encoding utf8 $log }
"E runner start $(Get-Date -Format s)" | Out-File -Encoding utf8 $log
while ($true) {
  if (Test-Path "$A\E_STOP") { 'E_STOP' | Add-Content $log; exit }
  $d = Get-Done
  if ($d.Count -ge 2) { break }
  if ((Get-Date).AddMinutes(30) -gt $ZIP) { "$(Get-Date -Format s) GATE NOT MET: $($d.Count) new TherA-B seeds complete and < 30 min before 07:58 -> phase E skipped" | Add-Content -Encoding utf8 $log; exit }
  Start-Sleep -Seconds 120
}
"$(Get-Date -Format s) GATE MET: complete new seeds $($d -join ',')" | Add-Content -Encoding utf8 $log
Invoke-E @('b', '42'); Invoke-E @('summary')
$evaluated = @()
foreach ($k in $d) { Invoke-E @('b', "$k"); $evaluated += $k; Invoke-E @('summary') }
Invoke-E @('tg'); Invoke-E @('summary')
while ((Get-Date) -lt [datetime]'2026-12-12 07:40') {
  if (Test-Path "$A\E_STOP") { break }
  $new = @(Get-Done | Where-Object { $evaluated -notcontains $_ })
  foreach ($k in $new) { if ((Get-Date) -lt [datetime]'2026-12-12 07:40') { Invoke-E @('b', "$k"); $evaluated += $k; Invoke-E @('summary') } }
  if (Select-String -Path "$A\g3_log.txt" -Pattern '^G3 end' -Quiet) { if (-not @(Get-Done | Where-Object { $evaluated -notcontains $_ }).Count) { break } }
  Start-Sleep -Seconds 120
}
"E runner end $(Get-Date -Format s) evaluated TherA-B seeds: 42,$($evaluated -join ',')" | Add-Content -Encoding utf8 $log
