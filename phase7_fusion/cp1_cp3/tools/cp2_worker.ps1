# CP2 CPU worker (new file): runs jobs sequentially at IDLE priority, 1 thread, no GPU.
# job = "<script-args>" for cp2_eval.py, e.g. "sym msrs 42", "full fmb 42 --tg7 --part 0/4", "ens fmb --tg7";
# a job starting with "py " runs another tools script: "py cp2_mech.py run 42".
# usage: cp2_worker.ps1 -Name W1 -Jobs "sym msrs 42","sym msrs 43"
param([string]$Name, [string[]]$Jobs)
$ROOTDIR = 'W:\RGB2Thermal'; $PYEXE = "$ROOTDIR\P4\TherA\.venv\Scripts\python.exe"; $AUD = "$ROOTDIR\audit\cp2"
$LOGF = "$AUD\worker_$Name.txt"
$env:OMP_NUM_THREADS = '1'; $env:MKL_NUM_THREADS = '1'; $env:CUDA_VISIBLE_DEVICES = ''; Remove-Item Env:CP2_EVAL_ROOT -ErrorAction SilentlyContinue
"$(Get-Date -Format s) worker $Name pid $PID jobs: $($Jobs -join ' | ')" | Out-File -Append -Encoding utf8 $LOGF
foreach ($job in $Jobs) {
  if (Test-Path "$ROOTDIR\P4\P7\flags\STOP_EVAL") { "$(Get-Date -Format s) STOP_EVAL" | Out-File -Append -Encoding utf8 $LOGF; break }
  $tok = @($job.Split(' ') | Where-Object { $_ })
  if ($tok[0] -eq 'py') { $argv = @('-I', "$ROOTDIR\P4\P7\tools\$($tok[1])") + $tok[2..($tok.Count - 1)] }
  else { $argv = @('-I', "$ROOTDIR\P4\P7\tools\cp2_eval.py") + $tok }
  "$(Get-Date -Format s) start $job" | Out-File -Append -Encoding utf8 $LOGF
  $proc = Start-Process -FilePath $PYEXE -ArgumentList $argv -NoNewWindow -PassThru -RedirectStandardOutput "$AUD\w_${Name}_out.txt" -RedirectStandardError "$AUD\w_${Name}_err.txt"
  $null = $proc.Handle   # cache the handle so ExitCode is readable after exit
  try { $proc.PriorityClass = 'Idle' } catch {}
  $proc.WaitForExit()
  "$(Get-Date -Format s) end $job exit $($proc.ExitCode) :: $(Get-Content "$AUD\w_${Name}_out.txt" -Tail 1)" | Out-File -Append -Encoding utf8 $LOGF
  if ($proc.ExitCode -ne 0) { Get-Content "$AUD\w_${Name}_err.txt" -Tail 5 | Out-File -Append -Encoding utf8 $LOGF }
}
"$(Get-Date -Format s) worker $Name done" | Out-File -Append -Encoding utf8 $LOGF
