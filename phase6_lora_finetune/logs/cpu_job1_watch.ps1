while (-not (Select-String -Path W:\RGB2Thermal\P4\P6\logs\p6_phases.txt -Pattern "=== stage B0" -Quiet)) { Start-Sleep 30 }
Start-Sleep 330
Add-Content -Encoding UTF8 W:\RGB2Thermal\P4\P6\logs\p6_phases.txt "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') CPU job 1 (night152 re-eval 256/480) started: 1 thread, IDLE priority"
$env:PYTHONUTF8 = "1"
cmd.exe /c start "p6cpu" /low /b /wait W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe W:\RGB2Thermal\P4\thera_pid_kit\p6_cpu.py --threads 1 --only 1 > W:\RGB2Thermal\P4\P6\logs\cpu_p6_job1.log 2>&1
Add-Content -Encoding UTF8 W:\RGB2Thermal\P4\P6\logs\p6_phases.txt "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') CPU job 1 finished (exit $LASTEXITCODE)"

