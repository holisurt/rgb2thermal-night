# CP2 incremental evaluator for a TherA-B seed that is still being generated (new file).
# Every round: cp2_eval.py full fmb SEED (TG10) and full fmb SEED --tg7 in parallel (IDLE, 1 thread); resumable, so each
# round only adds the images that appeared since. Ends after one final round once the B dir is complete or the GPU
# queue has finished, or at the deadline / STOP_EVAL.  usage: cp2_watch.ps1 -SeedNo 45 [-Deadline 2026-12-13T18:28]
param([int]$SeedNo, [string]$Deadline = '2026-12-13T18:28')
$ROOTDIR = 'W:\RGB2Thermal'; $PYEXE = "$ROOTDIR\P4\TherA\.venv\Scripts\python.exe"; $AUD = "$ROOTDIR\audit\cp2"
$LOGF = "$AUD\watch_s$SeedNo.txt"; $BDIR = "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_fmb_s$SeedNo"
$DLINE = [datetime]::ParseExact($Deadline, 'yyyy-MM-ddTHH:mm', $null)
$env:OMP_NUM_THREADS = '1'; $env:MKL_NUM_THREADS = '1'; $env:CUDA_VISIBLE_DEVICES = ''
"$(Get-Date -Format s) watch start pid $PID seed $SeedNo" | Out-File -Append -Encoding utf8 $LOGF
$final = $false
while ($true) {
  if (Test-Path "$ROOTDIR\P4\P7\flags\STOP_EVAL") { "$(Get-Date -Format s) STOP_EVAL" | Out-File -Append -Encoding utf8 $LOGF; break }
  if ((Get-Date) -gt $DLINE) { "$(Get-Date -Format s) deadline" | Out-File -Append -Encoding utf8 $LOGF; break }
  $nb = @(Get-ChildItem -LiteralPath $BDIR -Filter *.png -ErrorAction SilentlyContinue).Count
  $qdone = (Get-Content "$ROOTDIR\P4\P7\gpu_status_cp2.txt" -ErrorAction SilentlyContinue) -match 'finished'
  if ($nb -ge 175 -or $qdone) { $final = $true }
  $procs = @()
  foreach ($extra in @(@(), @('--tg7'))) {
    $tagName = if ($extra.Count) { 'tg7' } else { 'tg10' }
    $argv = @('-I', "$ROOTDIR\P4\P7\tools\cp2_eval.py", 'full', 'fmb', "$SeedNo") + $extra
    $pr = Start-Process -FilePath $PYEXE -ArgumentList $argv -NoNewWindow -PassThru -RedirectStandardOutput "$AUD\watch_s${SeedNo}_${tagName}_out.txt" -RedirectStandardError "$AUD\watch_s${SeedNo}_${tagName}_err.txt"
    $null = $pr.Handle; try { $pr.PriorityClass = 'Idle' } catch {}
    $procs += $pr
  }
  foreach ($pr in $procs) { $pr.WaitForExit() }
  "$(Get-Date -Format s) round: B images $nb; exit $($procs[0].ExitCode)/$($procs[1].ExitCode) final=$final" | Out-File -Append -Encoding utf8 $LOGF
  if ($final) { break }
  Start-Sleep 60
}
"$(Get-Date -Format s) watch end" | Out-File -Append -Encoding utf8 $LOGF
