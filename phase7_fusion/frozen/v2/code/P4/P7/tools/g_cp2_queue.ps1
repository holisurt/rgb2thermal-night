# CP2 GPU queue (new file, 13/12/2026). Order (prompt CP2 §4):
#   TG repro (3 MSRS s42 images, must be bit-identical = PSNR 100 dB) -> G1 TG style 7 FMB s42-51 (D26)
#   -> K1 (only if flags\KAIST_READY: VLM cache + TG s42-51 style 14 on KAIST-N) -> G2a TherA-B s44 FMB
#   -> K1 if it became ready meanwhile -> K2 (only if KAIST ready: TherA-B s42 KAIST-N) -> G2b TherA-B s45 FMB.
# CP1 lessons: no two variables differing only in case; every job: real exit code (launch failure = -1, never "exit 0"),
# image count after the job; STOP file checkpoints\STOP_G3 is checked before every image (inside the runners);
# clean stop at the deadline 18:30; W: >= 10 GB.
param([string]$Deadline = '2026-12-13T18:30')
$ErrorActionPreference = 'Continue'
$ROOTDIR = 'W:\RGB2Thermal'; $P7DIR = "$ROOTDIR\P4\P7"; $TOOLS = "$P7DIR\tools"; $FLAGS = "$P7DIR\flags"
$STOPF = "$ROOTDIR\checkpoints\STOP_G3"; $PROGF = "$P7DIR\gpu_progress_cp2.csv"; $LOGF = "$P7DIR\g_cp2_log.txt"
$THERAPY = "$ROOTDIR\P4\TherA\.venv\Scripts\python.exe"
$TGBASE = 'C:\Users\USER\AppData\Roaming\uv\python\cpython-3.10-windows-x86_64-none\python.exe'
$VLMPY = 'G:\fresh_test\venv_vlm\Scripts\python.exe'
$VLMPROMPT = 'How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects'
$ZBARF = "$ROOTDIR\P4\P5\core_sanity\overfit\train_night_latent_mean.pt"
$FMBDIR = "$ROOTDIR\data\FMB_v2"; $KAISTDIR = "$ROOTDIR\data\KAIST_v2"
$DLINE = [datetime]::ParseExact($Deadline, 'yyyy-MM-ddTHH:mm', $null)
if (-not (Test-Path $PROGF)) { 'job,domain,seed,image,sec,status' | Out-File -Encoding utf8 $PROGF }
function Write-QLog($msg) { "$(Get-Date -Format s) [cp2q] $msg" | Out-File -Append -Encoding utf8 $LOGF }
function Set-QStatus($msg) { "$msg (cp2 queue pid $PID, $(Get-Date -Format s))" | Out-File -Encoding utf8 "$P7DIR\gpu_status_cp2.txt"; Write-QLog $msg }
function Test-Go {
  if (Test-Path $STOPF) { Write-QLog 'STOP_G3 present'; return $false }
  if ((Get-Date) -gt $DLINE.AddMinutes(-1)) { Write-QLog 'deadline reached'; return $false }
  $free = (Get-PSDrive W).Free / 1GB; if ($free -lt 10) { Write-QLog "W: free $([math]::Round($free,1)) GB < 10"; return $false }
  return $true
}
function Invoke-QPy($exe, $argList) {
  if (-not (Test-Path $exe)) { Write-QLog "LAUNCH FAILED: missing $exe"; return -1 }
  $global:LASTEXITCODE = -999
  try { & $exe @argList 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $LOGF }
  catch { Write-QLog "LAUNCH FAILED $exe : $($_.Exception.Message)"; return -1 }
  $code = $LASTEXITCODE
  if ($code -eq -999 -or $null -eq $code) { Write-QLog "LAUNCH FAILED (no exit code) $exe"; return -1 }
  return $code
}
function Get-PngCount($dir) { if (Test-Path -LiteralPath $dir) { return @(Get-ChildItem -LiteralPath $dir -Filter *.png).Count } else { return 0 } }
function Get-NameCount($dataDir) { return @(Get-Content "$dataDir\names.txt" | Where-Object { $_.Trim() }).Count }
function Invoke-TherA($dataDir, $dom, $seedNo, $jobName) {
  $out = "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_${dom}_s$seedNo"
  Set-QStatus "$jobName TherA-B s$seedNo $dom -> $out"
  $code = Invoke-QPy $THERAPY @('-I', "$TOOLS\thera_run_cp1.py", '--progress-csv', $PROGF, '--stop-file', $STOPF, '--job', $jobName, '--domain', $dom, '--',
    '--rgb-dir', "$dataDir\rgb480", '--output-dir', $out, '--cache-dir', "$P7DIR\vlm_cache\$dom",
    '--init-mean', $ZBARF, '--num-steps', '100', '--cfg-text', '3.5', '--cfg-image', '1.5', '--seed', "$seedNo", '--skip-existing', '--deadline', $Deadline)
  $cnt = Get-PngCount $out; $want = Get-NameCount $dataDir
  Write-QLog "$jobName $dom s$seedNo rc $code images $cnt/$want"
  return @{ code = $code; complete = ($cnt -ge $want) }
}
$k1Done = $false
function Invoke-K1 {
  if (-not (Test-Path "$FLAGS\KAIST_READY")) { Write-QLog 'K1 skipped: KAIST not ready'; return $false }
  if (-not (Test-Go)) { return $false }
  Set-QStatus 'K1 VLM cache KAIST-N'
  $code = Invoke-QPy $VLMPY @('G:\fresh_test\repo\code\thera_kit\extract_vlm_cache.py', '--images', "$KAISTDIR\rgb480", '--out', "$P7DIR\vlm_cache\kaistN", '--prompt', $VLMPROMPT, '--skip-existing')
  $nc = @(Get-ChildItem "$P7DIR\vlm_cache\kaistN" -Filter *.pt -ErrorAction SilentlyContinue).Count
  Write-QLog "K1 VLM cache rc $code files $nc/$(Get-NameCount $KAISTDIR)"
  if (-not (Test-Go)) { return $false }
  Set-QStatus 'K1 TG style 14 KAIST-N s42-51'
  $code = Invoke-QPy $TGBASE @('-I', "$TOOLS\tg_shim.py", "$TOOLS\tg_run_cp2.py", '--index-dir', "$KAISTDIR\rgb_tg",
    '--output', "$ROOTDIR\P4\runs\thermalgen_L2e20_kaistN_s{seed}", '--seeds', '42,43,44,45,46,47,48,49,50,51', '--style', '14', '--domain', 'kaistN',
    '--job', 'K1_TG', '--progress-csv', $PROGF, '--skip-existing', '--stop-file', $STOPF, '--deadline', $Deadline)
  $cnt = @(42..51 | ForEach-Object { Get-PngCount "$ROOTDIR\P4\runs\thermalgen_L2e20_kaistN_s$_" }) -join '/'
  Write-QLog "K1 TG rc $code images s42..51 = $cnt"
  return $true
}
Write-QLog "cp2 queue start pid $PID deadline $Deadline"
# ---------------- TG repro (bit-identical required)
$tgOk = $false
if (Test-Go) {
  Set-QStatus 'TG repro: 3 MSRS s42 images (tg_seed_run.py via base interpreter + shim)'
  $reproDir = "$P7DIR\repro\cp2\tg_msrs_seed42_repro3"   # own parent dir: repro_check.py writes <parent>\repro_check.json (CP1's must not be overwritten)
  $code = Invoke-QPy $TGBASE @('-I', "$TOOLS\tg_shim.py", "$ROOTDIR\audit\tools\tg_seed_run.py", '--names', "$P7DIR\repro_names.txt", '--limit', '3', '--seed', '42',
    '--output', $reproDir, '--skip-existing')
  $tgLine = & $THERAPY -I "$TOOLS\repro_check.py" $reproDir "$ROOTDIR\P4\runs\thermalgen_L2e20_msrsN_s42" 99 2>&1 | Select-Object -Last 1
  $tgOk = ("$tgLine" -like 'PASS*') -and ((Get-PngCount $reproDir) -ge 3) -and ($code -eq 0)
  Write-QLog "TG repro rc $code : $tgLine -> ok=$tgOk"
  if (-not $tgOk) { New-Item -ItemType File -Force "$FLAGS\TG_REPRO_FAIL_CP2" | Out-Null; Set-QStatus "TG REPRO FAILED -> no TG jobs: $tgLine" }
}
# ---------------- G1 TG style 7 on FMB (D26)
if ($tgOk -and (Test-Go)) {
  Set-QStatus 'G1 TG style 7 FMB s42-51 (D26)'
  $code = Invoke-QPy $TGBASE @('-I', "$TOOLS\tg_shim.py", "$TOOLS\tg_run_cp2.py", '--index-dir', "$FMBDIR\rgb_tg",
    '--output', "$ROOTDIR\P4\runs\thermalgen_L2e20_fmb_style7_s{seed}", '--seeds', '42,43,44,45,46,47,48,49,50,51', '--style', '7', '--domain', 'fmb',
    '--job', 'G1_TG7', '--progress-csv', $PROGF, '--skip-existing', '--stop-file', $STOPF, '--deadline', $Deadline)
  $cnt = @(42..51 | ForEach-Object { Get-PngCount "$ROOTDIR\P4\runs\thermalgen_L2e20_fmb_style7_s$_" }) -join '/'
  Write-QLog "G1 rc $code images s42..51 = $cnt"
  if ($code -eq 0) { New-Item -ItemType File -Force "$FLAGS\G1_DONE" | Out-Null }
}
# ---------------- K1 if KAIST is ready now
if ($tgOk) { $k1Done = Invoke-K1 }
# ---------------- G2a TherA-B s44 FMB
$g2a = $null
if (Test-Go) { $g2a = Invoke-TherA $FMBDIR 'fmb' 44 'G2a_TherA-B'; if ($g2a.complete) { New-Item -ItemType File -Force "$FLAGS\G2a_DONE" | Out-Null } }
# ---------------- K1 (if it became ready meanwhile), K2
if ($tgOk -and -not $k1Done -and (Test-Go)) { $k1Done = Invoke-K1 }
if ($k1Done -and (Test-Go)) { $k2 = Invoke-TherA $KAISTDIR 'kaistN' 42 'K2_TherA-B'; if ($k2.complete) { New-Item -ItemType File -Force "$FLAGS\K2_DONE" | Out-Null } }
# ---------------- G2b TherA-B s45 FMB
if ((Test-Go) -and $g2a -and $g2a.complete) { $g2b = Invoke-TherA $FMBDIR 'fmb' 45 'G2b_TherA-B'; if ($g2b.complete) { New-Item -ItemType File -Force "$FLAGS\G2b_DONE" | Out-Null } }
Set-QStatus 'cp2 queue finished'
Write-QLog 'cp2 queue end'
