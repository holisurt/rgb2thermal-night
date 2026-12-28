# CP1 Phase C worker (new file): runs cp1_eval.py jobs sequentially at IDLE priority, 1 thread.
# usage: cp1_worker.ps1 -Name W1 -Jobs "run msrs 42 all","run msrs 46 base"
param([string]$Name, [string[]]$Jobs)
$R = 'W:\RGB2Thermal'; $PY = "$R\P4\TherA\.venv\Scripts\python.exe"; $LOG = "$R\audit\cp1\worker_$Name.txt"
$env:OMP_NUM_THREADS = '1'; $env:MKL_NUM_THREADS = '1'; $env:CUDA_VISIBLE_DEVICES = ''
"$(Get-Date -Format s) worker $Name pid $PID jobs: $($Jobs -join ' | ')" | Out-File -Append -Encoding utf8 $LOG
foreach ($j in $Jobs) {
  if (Test-Path "$R\P4\P7\flags\STOP_EVAL") { "$(Get-Date -Format s) STOP_EVAL" | Out-File -Append -Encoding utf8 $LOG; break }
  $p = $j.Split(' ')
  $a = @('-I', "$R\P4\P7\tools\cp1_eval.py", $p[0], $p[1])
  if ($p[0] -eq 'run') { $a += $p[2]; $a += @('--heavy', $p[3]); if ($p.Count -gt 4) { $a += @('--part', $p[4]) } } else { $a += @('--heavy', $p[2]) }
  "$(Get-Date -Format s) start $j" | Out-File -Append -Encoding utf8 $LOG
  $proc = Start-Process -FilePath $PY -ArgumentList $a -NoNewWindow -PassThru -RedirectStandardOutput "$R\audit\cp1\w_${Name}_out.txt" -RedirectStandardError "$R\audit\cp1\w_${Name}_err.txt"
  try { $proc.PriorityClass = 'Idle' } catch {}
  $proc.WaitForExit()
  "$(Get-Date -Format s) end $j exit $($proc.ExitCode) :: $(Get-Content "$R\audit\cp1\w_${Name}_out.txt" -Tail 1)" | Out-File -Append -Encoding utf8 $LOG
  if ($proc.ExitCode -ne 0) { Get-Content "$R\audit\cp1\w_${Name}_err.txt" -Tail 5 | Out-File -Append -Encoding utf8 $LOG }
}
"$(Get-Date -Format s) worker $Name done" | Out-File -Append -Encoding utf8 $LOG
