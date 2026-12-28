# CP2 GPU tail job (new file, 15:00): waits for the CP2 queue process to exit, then generates TG style 10 (D23 protocol)
# seed 45 on FMB (175 images, ~3.5 min) so that TherA-B s45 (G2b) has a paired TG10 seed for C4. Runs only if
# B s45 exists (G2b started). Same checks: STOP_G3 per image, deadline 18:30, W: >= 10 GB, real exit code, image count.
param([int]$QueuePid, [string]$Deadline = '2026-12-13T18:30')
$ROOTDIR = 'W:\RGB2Thermal'; $P7DIR = "$ROOTDIR\P4\P7"; $LOGF = "$P7DIR\g_cp2_log.txt"; $STOPF = "$ROOTDIR\checkpoints\STOP_G3"
$TGBASE = 'C:\Users\USER\AppData\Roaming\uv\python\cpython-3.10-windows-x86_64-none\python.exe'
function Write-TLog($msg) { "$(Get-Date -Format s) [tail] $msg" | Out-File -Append -Encoding utf8 $LOGF }
Write-TLog "tail start pid $PID, waiting for queue pid $QueuePid"
while (Get-Process -Id $QueuePid -ErrorAction SilentlyContinue) { Start-Sleep 20 }
$bdir = "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_fmb_s45"
$nb = @(Get-ChildItem -LiteralPath $bdir -Filter *.png -ErrorAction SilentlyContinue).Count
if ($nb -eq 0) { Write-TLog 'no B s45 images -> TG10 s45 not needed'; exit 0 }
if ((Test-Path $STOPF) -or ((Get-Date) -gt [datetime]::ParseExact($Deadline, 'yyyy-MM-ddTHH:mm', $null).AddMinutes(-5))) { Write-TLog 'STOP/deadline -> skip'; exit 0 }
"TG10 s45 FMB (tail job) (pid $PID, $(Get-Date -Format s))" | Out-File -Encoding utf8 "$P7DIR\gpu_status_cp2_tail.txt"
$global:LASTEXITCODE = -999
try { & $TGBASE -I "$P7DIR\tools\tg_shim.py" "$P7DIR\tools\tg_run_cp2.py" --index-dir "$ROOTDIR\data\FMB_v2\rgb_tg" --output "$ROOTDIR\P4\runs\thermalgen_L2e20_fmb_s{seed}" `
    --seeds 45 --style 10 --domain fmb --job TAIL_TG10 --progress-csv "$P7DIR\gpu_progress_cp2.csv" --skip-existing --stop-file $STOPF --deadline $Deadline 2>&1 |
    ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $LOGF; $code = $LASTEXITCODE }
catch { Write-TLog "LAUNCH FAILED: $($_.Exception.Message)"; $code = -1 }
if ($code -eq -999) { $code = -1 }
$cnt = @(Get-ChildItem -LiteralPath "$ROOTDIR\P4\runs\thermalgen_L2e20_fmb_s45" -Filter *.png -ErrorAction SilentlyContinue).Count
Write-TLog "TG10 s45 rc $code images $cnt/175"
"TG10 s45 tail finished rc $code images $cnt (pid $PID, $(Get-Date -Format s))" | Out-File -Encoding utf8 "$P7DIR\gpu_status_cp2_tail.txt"
