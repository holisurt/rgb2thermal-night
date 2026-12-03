# P3 preparation chain: wait until the CP-A round-2 GPU job (run_cpa2.ps1, PID -WaitPid) has exited, then
# run_p3_smoke.ps1 (3 configs x 50 steps) and, only if every smoke passed the VRAM gate, run_weekend.ps1 -DryRun.
# Dry-run outputs (P5\_dryrun_weekend) are NOT deleted here: they are checked first, then removed by hand.
param([int]$WaitPid = 0)
$ErrorActionPreference = "Stop"
$KIT = "W:\RGB2Thermal\P4\thera_pid_kit"; $P5 = "W:\RGB2Thermal\P4\P5"; $PH = "$P5\logs\p3_prep_phases.txt"
function Mark($m) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Write-Host $l; Add-Content -Encoding UTF8 $PH $l }
if ($WaitPid) { Mark "waiting for PID $WaitPid"; while (Get-Process -Id $WaitPid -ErrorAction SilentlyContinue) { Start-Sleep 30 } }
Mark "start smoke"; & powershell -ExecutionPolicy Bypass -File "$KIT\run_p3_smoke.ps1" *>> "$P5\logs\p3_smoke_console.log"; $rc = $LASTEXITCODE
Mark "end   smoke rc=$rc"
$all = Get-Content "$P5\lora_smoke\smoke_all.json" -Raw -ErrorAction SilentlyContinue | ConvertFrom-Json
if ($rc -or -not $all -or @($all.PSObject.Properties | Where-Object { -not $_.Value.pass }).Count) { Mark "STOP: smoke failed or VRAM gate not passed -> no dry-run"; exit 1 }
Mark "start dry-run"; & powershell -ExecutionPolicy Bypass -File "$KIT\run_weekend.ps1" -DryRun *>> "$P5\logs\weekend_dryrun_console.log"; $rc = $LASTEXITCODE
Mark "end   dry-run rc=$rc"
exit $rc
