# CP3 CPU worker (new file; copy of cp2_worker.ps1 with cp3_eval.py and audit\cp3): runs jobs sequentially at IDLE priority,
# 1 thread, no GPU. job = "<args>" for cp3_eval.py ("e8grid msrs 42", "full kaistN 42 --part 0/4"), or "py <script> <args>".
# Each job has its own stdout/stderr files (w_<Name>_<k>_out.txt) so nothing is overwritten. Stop flag: P4\P7\flags\STOP_EVAL.
param([string]$Name, [string[]]$Jobs)
$ROOTDIR = 'W:\RGB2Thermal'; $PYEXE = "$ROOTDIR\P4\TherA\.venv\Scripts\python.exe"; $AUD = "$ROOTDIR\audit\cp3"
$LOGF = "$AUD\worker_$Name.txt"
$env:OMP_NUM_THREADS = '1'; $env:MKL_NUM_THREADS = '1'; $env:CUDA_VISIBLE_DEVICES = ''
Remove-Item Env:CP2_EVAL_ROOT, Env:CP3_EVAL_ROOT -ErrorAction SilentlyContinue
"$(Get-Date -Format s) worker $Name pid $PID jobs: $($Jobs -join ' | ')" | Out-File -Append -Encoding utf8 $LOGF
$jobNo = 0
foreach ($job in $Jobs) {
  $jobNo++
  if (Test-Path "$ROOTDIR\P4\P7\flags\STOP_EVAL") { "$(Get-Date -Format s) STOP_EVAL" | Out-File -Append -Encoding utf8 $LOGF; break }
  $tok = @($job.Split(' ') | Where-Object { $_ })
  if ($tok[0] -eq 'py') { $argv = @('-I', "$ROOTDIR\P4\P7\tools\$($tok[1])") + $tok[2..($tok.Count - 1)] }
  else { $argv = @('-I', "$ROOTDIR\P4\P7\tools\cp3_eval.py") + $tok }
  $outF = "$AUD\w_${Name}_${jobNo}_out.txt"; $errF = "$AUD\w_${Name}_${jobNo}_err.txt"
  "$(Get-Date -Format s) start $job" | Out-File -Append -Encoding utf8 $LOGF
  $proc = Start-Process -FilePath $PYEXE -ArgumentList $argv -NoNewWindow -PassThru -RedirectStandardOutput $outF -RedirectStandardError $errF
  $null = $proc.Handle
  try { $proc.PriorityClass = 'Idle' } catch {}
  $proc.WaitForExit()
  "$(Get-Date -Format s) end $job exit $($proc.ExitCode) :: $(Get-Content $outF -Tail 1)" | Out-File -Append -Encoding utf8 $LOGF
  if ($proc.ExitCode -ne 0) { Get-Content $errF -Tail 5 | Out-File -Append -Encoding utf8 $LOGF }
}
"$(Get-Date -Format s) worker $Name done" | Out-File -Append -Encoding utf8 $LOGF
