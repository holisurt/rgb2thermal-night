# CP0-finish phase E runner (new file; e_run.ps1 is NOT modified). Same structure as e_run.ps1, but the time marks are
# parameters and it calls e_seed_eval_v2.py (seed 42 = frozen D20 values, not recomputed). Gate: TherA-B s43 and s44 COMPLETE
# (g3_log.txt / g3_resume_log.txt). Order: b 43, summary, b 44, summary, then E-TG10 (tg10) only if started before $LastStart,
# summary. All CPU, 1 thread, IDLE priority. Stop: audit\E_STOP (checked between steps).
param([datetime]$LastStart, [datetime]$GateUntil)
$A = 'W:\RGB2Thermal\audit'; $PY = 'W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe'; $E = "$A\tools\e_seed_eval_v2.py"
$log = "$A\e_log_v2.txt"
[System.Diagnostics.Process]::GetCurrentProcess().PriorityClass = 'Idle'
$env:CUDA_VISIBLE_DEVICES = ''; $env:OMP_NUM_THREADS = '1'; $env:MKL_NUM_THREADS = '1'
function Get-Done { @(Select-String -Path "$A\g3_log.txt", "$A\g3_resume_log.txt" -Pattern 'TherA-B s(\d+) (?:resume )?exit \S+ verify: COMPLETE' -ErrorAction SilentlyContinue | ForEach-Object { [int]$_.Matches[0].Groups[1].Value }) }
function Invoke-E($argv) { "$(Get-Date -Format s) start $argv" | Add-Content -Encoding utf8 $log; & $PY -I $E @argv 2>&1 | ForEach-Object { "$_" } | Add-Content -Encoding utf8 $log; "$(Get-Date -Format s) end $argv exit $LASTEXITCODE" | Add-Content -Encoding utf8 $log }
"E v2 runner start $(Get-Date -Format s) pid $PID LastStart $LastStart GateUntil $GateUntil" | Add-Content -Encoding utf8 $log
while ($true) {
  if (Test-Path "$A\E_STOP") { 'E_STOP' | Add-Content $log; exit }
  $d = Get-Done
  if (($d -contains 43) -and ($d -contains 44)) { break }
  if ((Get-Date) -gt $GateUntil) { "$(Get-Date -Format s) GATE NOT MET by $GateUntil (complete: $($d -join ',')) -> phase E skipped" | Add-Content -Encoding utf8 $log; exit }
  Start-Sleep -Seconds 60
}
"$(Get-Date -Format s) GATE MET: complete seeds $($d -join ',')" | Add-Content -Encoding utf8 $log
foreach ($k in 43, 44) { if (Test-Path "$A\E_STOP") { break }; Invoke-E @('b', "$k"); Invoke-E @('summary') }
if (-not (Test-Path "$A\E_STOP") -and (Get-Date) -lt $LastStart) { Invoke-E @('tg10'); Invoke-E @('summary') }
else { "$(Get-Date -Format s) E-TG10 not started (after $LastStart or E_STOP)" | Add-Content -Encoding utf8 $log }
"E v2 runner end $(Get-Date -Format s)" | Add-Content -Encoding utf8 $log
