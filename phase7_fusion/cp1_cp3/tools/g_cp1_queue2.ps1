# CP1 phase G, queue #2 (new file; g_cp1_queue.ps1 is kept unchanged as run). Fixes found at 04:13:
#  (1) G3 TG never ran: Smart App Control blocks ThermalGen\.venv\Scripts\python.exe; PowerShell left $LASTEXITCODE at 0, so the
#      queue logged "exit 0". Now: TG runs with the venv's BASE interpreter (uv cpython 3.10.21, pyvenv.cfg 'home') through
#      tools\tg_shim.py (adds the venv site-packages); launch failures are caught and logged as rc -1; image counts are verified.
#  (2) "$r = repro_check" overwrote $R (PowerShell variables are case-insensitive) -> G4 wrote to a relative dir. No single-letter
#      or case-colliding variable names here.
# (3) 04:17: repro output dir renamed tg_msrs_seed42_repro3 (tg_seed_run.py refuses any output name containing '_s42').
# Order: TG repro (3 MSRS s42 images, original tg_seed_run.py via the shim, PSNR >= 60 dB vs thermalgen_L2e20_msrsN_s42; FAIL ->
# no TG on new domains) -> G3 TG s42,43,44 m3fdN, fmb -> G4 TherA-B s42 m3fdN, fmb (--skip-existing; the TherA repro already
# passed at 04:07, 68.73 dB) -> G5 TherA-B s43 if G4 complete. STOP file / deadline 11:20 / W: >= 10 GB as before.
param([string]$Deadline = '2026-12-13T11:20')
$ErrorActionPreference = 'Continue'
$ROOTDIR = 'W:\RGB2Thermal'; $P7DIR = "$ROOTDIR\P4\P7"; $TOOLS = "$P7DIR\tools"; $FLAGS = "$P7DIR\flags"
$STOPF = "$ROOTDIR\checkpoints\STOP_G3"; $PROGF = "$P7DIR\gpu_progress.csv"; $LOGF = "$P7DIR\g_cp1_log.txt"
$THERAPY = "$ROOTDIR\P4\TherA\.venv\Scripts\python.exe"
$TGBASE = 'C:\Users\USER\AppData\Roaming\uv\python\cpython-3.10-windows-x86_64-none\python.exe'
$ZBARF = "$ROOTDIR\P4\P5\core_sanity\overfit\train_night_latent_mean.pt"
$DLINE = [datetime]::ParseExact($Deadline, 'yyyy-MM-ddTHH:mm', $null)
function Write-QLog($msg) { "$(Get-Date -Format s) [q2] $msg" | Out-File -Append -Encoding utf8 $LOGF }
function Set-QStatus($msg) { "$msg (q2 pid $PID, $(Get-Date -Format s))" | Out-File -Encoding utf8 "$P7DIR\gpu_status.txt"; Write-QLog $msg }
function Test-Go {
  if (Test-Path $STOPF) { Write-QLog 'STOP_G3 present'; return $false }
  if ((Get-Date) -gt $DLINE.AddMinutes(-1)) { Write-QLog 'deadline reached'; return $false }
  $free = (Get-PSDrive W).Free / 1GB; if ($free -lt 10) { Write-QLog "W: free $([math]::Round($free,1)) GB < 10"; return $false }
  return $true
}
function Invoke-QPy($exe, $argList) {
  $global:LASTEXITCODE = -999
  try { & $exe @argList 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $LOGF }
  catch { Write-QLog "LAUNCH FAILED $exe : $($_.Exception.Message)"; return -1 }
  return $LASTEXITCODE
}
function Get-PngCount($dir) { if (Test-Path -LiteralPath $dir) { return @(Get-ChildItem -LiteralPath $dir -Filter *.png).Count } else { return 0 } }
Write-QLog "queue2 start pid $PID deadline $Deadline"
$doms = @(Get-Content "$FLAGS\domains.txt" | Where-Object { $_.Trim() })
$styleOf = @{ 'm3fdN' = 7; 'fmb' = 10 }
$dataOf = @{ 'm3fdN' = "$ROOTDIR\data\M3FD_v2"; 'fmb' = "$ROOTDIR\data\FMB_v2" }
# ---------------- TG repro through the shim
$tgOk = $false
if (Test-Go) {
  Set-QStatus 'TG repro: 3 MSRS s42 images via base interpreter + shim'
  $rn = "$P7DIR\repro_names.txt"
  $rc = Invoke-QPy $TGBASE @('-I', "$TOOLS\tg_shim.py", "$ROOTDIR\audit\tools\tg_seed_run.py", '--names', $rn, '--limit', '3', '--seed', '42',
    '--output', "$P7DIR\repro\tg_msrs_seed42_repro3", '--skip-existing')
  $tgLine = & $THERAPY -I "$TOOLS\repro_check.py" "$P7DIR\repro\tg_msrs_seed42_repro3" "$ROOTDIR\P4\runs\thermalgen_L2e20_msrsN_s42" 60 2>&1 | Select-Object -Last 1
  Write-QLog "TG repro rc $rc : $tgLine"; $tgOk = ("$tgLine" -like 'PASS*') -and ((Get-PngCount "$P7DIR\repro\tg_msrs_seed42_repro3") -ge 3)
  if (-not $tgOk) { New-Item -ItemType File -Force "$FLAGS\TG_REPRO_FAIL" | Out-Null; Set-QStatus "TG REPRO FAILED -> no TG on new domains: $tgLine" }
}
# ---------------- G3 TG
if ($tgOk) {
  foreach ($d in $doms) {
    if (-not (Test-Go)) { break }
    Set-QStatus "G3 TG $d seeds 42,43,44 style $($styleOf[$d])"
    $rc = Invoke-QPy $TGBASE @('-I', "$TOOLS\tg_shim.py", "$TOOLS\tg_run_cp1.py", '--index-dir', "$($dataOf[$d])\rgb_tg",
      '--output', "$ROOTDIR\P4\runs\thermalgen_L2e20_${d}_s{seed}", '--seeds', '42,43,44', '--style', "$($styleOf[$d])", '--domain', $d,
      '--progress-csv', $PROGF, '--skip-existing', '--stop-file', $STOPF, '--deadline', $Deadline)
    $cnt = @(42, 43, 44 | ForEach-Object { Get-PngCount "$ROOTDIR\P4\runs\thermalgen_L2e20_${d}_s$_" }) -join '/'
    Write-QLog "G3 $d rc $rc images s42/43/44 = $cnt"
    if ($rc -eq 3) { break }
  }
  New-Item -ItemType File -Force "$FLAGS\G3_DONE" | Out-Null
}
# ---------------- G4 TherA-B s42 (TherA repro passed at 04:07:54, min PSNR 68.73 dB)
foreach ($d in @('m3fdN', 'fmb')) {
  if ($doms -notcontains $d) { continue }
  if (-not (Test-Go)) { break }
  $out = "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_${d}_s42"
  Set-QStatus "G4 TherA-B s42 $d -> $out"
  $rc = Invoke-QPy $THERAPY @('-I', "$TOOLS\thera_run_cp1.py", '--progress-csv', $PROGF, '--stop-file', $STOPF, '--job', 'G4_TherA-B', '--domain', $d, '--',
    '--rgb-dir', "$($dataOf[$d])\rgb480", '--output-dir', $out, '--cache-dir', "$P7DIR\vlm_cache\$d",
    '--init-mean', $ZBARF, '--num-steps', '100', '--cfg-text', '3.5', '--cfg-image', '1.5', '--seed', '42', '--skip-existing', '--deadline', $Deadline)
  Write-QLog "G4 $d rc $rc images $(Get-PngCount $out)"
  if ($rc -eq 3 -or $rc -eq 4) { break }
}
# ---------------- G5 TherA-B s43 (extra, CHANGELOG) only if G4 is complete for every domain
$allDone = $true
foreach ($d in $doms) { $m = @(Get-Content "$($dataOf[$d])\names.txt" | Where-Object { $_.Trim() }).Count
  if ((Get-PngCount "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_${d}_s42") -lt $m) { $allDone = $false } }
if ($allDone) {
  foreach ($d in @('m3fdN', 'fmb')) {
    if ($doms -notcontains $d) { continue }
    if (-not (Test-Go)) { break }
    $out = "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_${d}_s43"
    Set-QStatus "G5 TherA-B s43 $d (extra) -> $out"
    $rc = Invoke-QPy $THERAPY @('-I', "$TOOLS\thera_run_cp1.py", '--progress-csv', $PROGF, '--stop-file', $STOPF, '--job', 'G5_TherA-B', '--domain', $d, '--',
      '--rgb-dir', "$($dataOf[$d])\rgb480", '--output-dir', $out, '--cache-dir', "$P7DIR\vlm_cache\$d",
      '--init-mean', $ZBARF, '--num-steps', '100', '--cfg-text', '3.5', '--cfg-image', '1.5', '--seed', '43', '--skip-existing', '--deadline', $Deadline)
    Write-QLog "G5 $d rc $rc images $(Get-PngCount $out)"
    if ($rc -eq 3 -or $rc -eq 4) { break }
  }
} else { Write-QLog 'G4 not complete -> G5 not started' }
Set-QStatus 'queue2 finished'
Write-QLog 'queue2 end'
