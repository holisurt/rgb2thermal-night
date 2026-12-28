# CP4b GPU queue (new file, 14/12/2026). TG exactly as CP3: $TGBASE (uv cpython 3.10 junction -> 3.10.21 python.exe, sha256 checked)
# + P4\P7\tools\tg_shim.py + P4\P7\tools\tg_run_cp2.py (L/2 euler 20, CFG 2, 256 px, per-image seed = seed + index).
# Never pythonw / tg_shimw_cp4a.py. Lessons: real exit code (launch failure = -1), image count after every job, STOP flag
# P4\P7\flags\STOP_CP4b (checked before every image by tg_run_cp2 --stop-file), no job start after the deadline.
# Usage: g_cp4b_queue.ps1 -Phase 3     (V1 jobs, seed 42)
#        g_cp4b_queue.ps1 -Phase B|C -Style N -Seeds "42,43,44,45"   (branch: KAIST-N P1 style 14 / KAIST-N style N)
#        g_cp4b_queue.ps1 -Phase 5     (TG M3FD-N s45-51, CP1 pipeline)
param([string]$Phase = '3', [int]$Style = 14, [string]$Seeds = '42', [string]$Deadline = '2026-12-15T02:30')
$ErrorActionPreference = 'Continue'
$ROOTDIR = 'W:\RGB2Thermal'; $P7DIR = "$ROOTDIR\P4\P7"; $P8DIR = "$ROOTDIR\P4\P8"; $TOOLS = "$P7DIR\tools"
$STOPF = "$P7DIR\flags\STOP_CP4b"; $PROGF = "$P8DIR\gpu_progress_cp4b.csv"; $LOGF = "$P8DIR\g_cp4b_log.txt"
$TGBASE = 'C:\Users\USER\AppData\Roaming\uv\python\cpython-3.10-windows-x86_64-none\python.exe'
$TGSHA = 'ac1e17eba07f7f5fef1021f0b3539c8f765ed671cc2b33717ee7215d7967f7db'
$DLINE = [datetime]::ParseExact($Deadline, 'yyyy-MM-ddTHH:mm', $null)
if (-not (Test-Path $PROGF)) { 'job,domain,seed,image,sec,status' | Out-File -Encoding utf8 $PROGF }
function Write-QLog($msg) { "$(Get-Date -Format s) [cp4b] $msg" | Out-File -Append -Encoding utf8 $LOGF }
function Set-QStatus($msg) { "$msg (cp4b queue pid $PID, $(Get-Date -Format s))" | Out-File -Encoding utf8 "$P8DIR\gpu_status_cp4b.txt"; Write-QLog $msg }
function Test-Go {
  if (Test-Path $STOPF) { Write-QLog 'STOP_CP4b present'; return $false }
  if ((Get-Date) -gt $DLINE) { Write-QLog 'deadline 02:30 reached: no new job'; return $false }
  $free = (Get-PSDrive W).Free / 1GB; if ($free -lt 10) { Write-QLog "W: free $([math]::Round($free,1)) GB < 10"; return $false }
  return $true
}
function Get-PngCount($dir) { if (Test-Path -LiteralPath $dir) { return @(Get-ChildItem -LiteralPath $dir -Filter *.png).Count } else { return 0 } }
function Invoke-TG($indexDir, $dom, $styleNo, $seedList, $outPattern, $jobName) {
  if (-not (Test-Go)) { return @{ code = 9; complete = $false } }
  $h = (Get-FileHash $TGBASE -Algorithm SHA256).Hash.ToLower()
  if ($h -ne $TGSHA) { Write-QLog "TGBASE sha256 mismatch $h -> STOP"; return @{ code = -2; complete = $false } }
  Set-QStatus "$jobName TG style $styleNo $dom seeds $seedList <- $indexDir"
  $global:LASTEXITCODE = -999
  try { & $TGBASE -I "$TOOLS\tg_shim.py" "$TOOLS\tg_run_cp2.py" --index-dir $indexDir --output $outPattern --seeds $seedList --style "$styleNo" --domain $dom --job $jobName --progress-csv $PROGF --skip-existing --stop-file $STOPF --deadline $Deadline 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $LOGF }
  catch { Write-QLog "LAUNCH FAILED: $($_.Exception.Message)"; return @{ code = -1; complete = $false } }
  $code = $LASTEXITCODE; if ($code -eq -999 -or $null -eq $code) { Write-QLog 'LAUNCH FAILED (no exit code)'; $code = -1 }
  $want = @(Get-ChildItem $indexDir -Filter *.png).Count
  $cnts = @($seedList.Split(',') | ForEach-Object { Get-PngCount ($outPattern.Replace('{seed}', $_)) })
  Write-QLog "$jobName rc $code images ($seedList) = $($cnts -join '/') of $want"
  return @{ code = $code; complete = (@($cnts | Where-Object { $_ -lt $want }).Count -eq 0) }
}
Write-QLog "cp4b queue start pid $PID phase $Phase style $Style seeds $Seeds"
$KN = "$ROOTDIR\data\KAIST_v2\rgb_tg"; $KNF = 'G:\RGB2Thermal_dl\KAIST\kaistN_full_cp4b'
$TD = "$P8DIR\data\train_day"; $TN = "$P8DIR\data\train_night"; $V1 = "$P8DIR\v1"
$ok = $true
if ($Phase -eq '3') {
  $jobs = @(
    @("$TD\rgb_tg", 'train_day', 14, "$V1\train_T0d_s{seed}", 'V1-T0d'),
    @("$TN\rgb_tg", 'train_night', 14, "$V1\train_T0_s{seed}", 'V1-T0'),
    @("$TN\rgb_full", 'train_night', 14, "$V1\train_T1_s{seed}_raw", 'V1-T1'),
    @($KNF, 'kaistN', 14, "$V1\kaistN_P1_s{seed}_raw", 'V1-P1'),
    @($KN, 'kaistN', 10, "$V1\kaistN_S10_s{seed}", 'V1-S10'),
    @($KN, 'kaistN', 7, "$V1\kaistN_S7_s{seed}", 'V1-S7'))
  foreach ($j in $jobs) {
    $r = Invoke-TG $j[0] $j[1] $j[2] '42' $j[3] $j[4]
    if ($r.code -ne 0 -or -not $r.complete) { $ok = $false; Write-QLog "$($j[4]) FAILED or incomplete -> queue stops"; break }
  }
} elseif ($Phase -eq 'B') {
  $r = Invoke-TG $KNF 'kaistN' 14 $Seeds "$V1\kaistN_P1_s{seed}_raw" 'BR-B'; $ok = ($r.code -eq 0 -and $r.complete)
} elseif ($Phase -eq 'C') {
  $r = Invoke-TG $KN 'kaistN' $Style $Seeds "$ROOTDIR\P4\runs\thermalgen_L2e20_kaistN_tg${Style}_s{seed}" "BR-C$Style"; $ok = ($r.code -eq 0 -and $r.complete)
} elseif ($Phase -eq '5') {
  $r = Invoke-TG "$ROOTDIR\data\M3FD_v2\rgb_tg" 'm3fdN' 7 $Seeds "$ROOTDIR\P4\runs\thermalgen_L2e20_m3fdN_s{seed}" 'P5-M3FD'; $ok = ($r.code -eq 0 -and $r.complete)
}
Set-QStatus "cp4b queue phase $Phase end ok=$ok"
if ($ok) { exit 0 } else { exit 1 }
