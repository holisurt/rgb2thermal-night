# CP5 GPU queue (new file, 15/12/2026). ONE process, jobs strictly sequential (nothing else on the GPU). Order (prompt CP5):
#   Pha V.3 : L-TG  (TG style 5 = LLVIP, seeds 42-51, data\LLVIP_v2)  -> L-TG10 (TG style 10, seeds 42-43)
#             -> VLM cache LLVIP-N (G:\fresh_test venv_vlm, as K1 of CP3) -> L-B (TherA-B v1 s42, s43)
#   Pha 2   : G1 TherA-B FMB s49 (resume 138/175), s50, s51 -> G2 TG M3FD-N s45-51 (style 7, CP1 pipeline, 81 images)
#             -> G3 TherA-B M3FD-N s44-51 -> G4 TherA-B KAIST-N s46-51
# TG exactly as CP3/CP4b: $TGBASE (uv python 3.10.21, SHA256 checked before EVERY TG job; mismatch -> no TG) + tg_shim.py.
# Before every TG job the SAC state is READ ONLY (Get-MpComputerStatus) and logged. If a TG launch is blocked (launch failure,
# rc -1): no other interpreter / shim / path is tried; every remaining TG job is skipped, RUN_STATUS gets "TG bị SAC chặn lúc ...",
# TherA-B jobs continue. Real exit codes; image count after every job; STOP flag P4\P7\flags\STOP_CP5 checked before every image
# (inside the runners, --skip-existing makes every seed resumable); no new job after -Deadline; W: >= 10 GB.
param([string]$Deadline = '2026-12-17T06:00', [string]$From = 'V')
$ErrorActionPreference = 'Continue'
$ROOTDIR = 'W:\RGB2Thermal'; $P7DIR = "$ROOTDIR\P4\P7"; $P9DIR = "$ROOTDIR\P4\P9"; $TOOLS = "$P7DIR\tools"; $FLAGS = "$P7DIR\flags"
$STOPF = "$FLAGS\STOP_CP5"; $PROGF = "$P9DIR\gpu_progress_cp5.csv"; $LOGF = "$P9DIR\g_cp5_log.txt"
$THERAPY = "$ROOTDIR\P4\TherA\.venv\Scripts\python.exe"
$TGBASE = 'C:\Users\USER\AppData\Roaming\uv\python\cpython-3.10-windows-x86_64-none\python.exe'
$TGSHA = 'ac1e17eba07f7f5fef1021f0b3539c8f765ed671cc2b33717ee7215d7967f7db'
$VLMPY = 'G:\fresh_test\venv_vlm\Scripts\python.exe'
$VLMPROMPT = 'How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects'
$ZBARF = "$ROOTDIR\P4\P5\core_sanity\overfit\train_night_latent_mean.pt"
$LDIR = "$ROOTDIR\data\LLVIP_v2"; $FMBDIR = "$ROOTDIR\data\FMB_v2"; $M3DIR = "$ROOTDIR\data\M3FD_v2"; $KDIR = "$ROOTDIR\data\KAIST_v2"
$DLINE = [datetime]::ParseExact($Deadline, 'yyyy-MM-ddTHH:mm', $null)
if (-not (Test-Path $PROGF)) { 'job,domain,seed,image,sec,status' | Out-File -Encoding utf8 $PROGF }
function Write-QLog($msg) { "$(Get-Date -Format s) [cp5q] $msg" | Out-File -Append -Encoding utf8 $LOGF }
function Set-QStatus($msg) { "$msg (cp5 queue pid $PID, $(Get-Date -Format s))" | Out-File -Encoding utf8 "$P9DIR\gpu_status_cp5.txt"; Write-QLog $msg }
function Write-RunStatus($msg) { & $THERAPY -I -c "import sys; sys.path.insert(0, r'$P9DIR\tools'); from cp5_common import status; status(sys.argv[1])" $msg }
function Test-Go {
  if (Test-Path $STOPF) { Write-QLog 'STOP_CP5 present'; return $false }
  if ((Get-Date) -gt $DLINE.AddMinutes(-1)) { Write-QLog 'deadline reached (no new GPU job)'; return $false }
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
$script:tgBlocked = $false
function Invoke-TherA($dataDir, $dom, $seedNo, $jobName, $cacheDir) {
  $out = "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_${dom}_s$seedNo"
  $want = Get-NameCount $dataDir
  if ((Get-PngCount $out) -ge $want) { Write-QLog "$jobName $dom s$seedNo already complete"; return @{ code = 0; complete = $true } }
  Set-QStatus "$jobName TherA-B s$seedNo $dom -> $out"
  $code = Invoke-QPy $THERAPY @('-I', "$TOOLS\thera_run_cp1.py", '--progress-csv', $PROGF, '--stop-file', $STOPF, '--job', $jobName, '--domain', $dom, '--',
    '--rgb-dir', "$dataDir\rgb480", '--output-dir', $out, '--cache-dir', $cacheDir,
    '--init-mean', $ZBARF, '--num-steps', '100', '--cfg-text', '3.5', '--cfg-image', '1.5', '--seed', "$seedNo", '--skip-existing', '--deadline', $Deadline)
  $cnt = Get-PngCount $out
  Write-QLog "[cp5] $jobName $dom s$seedNo rc $code images $cnt/$want"
  if ($cnt -ge $want) { New-Item -ItemType File -Force "$FLAGS\CP5_${jobName}_${dom}_s${seedNo}_DONE" | Out-Null }
  return @{ code = $code; complete = ($cnt -ge $want) }
}
function Invoke-TG($dataDir, $dom, $styleNo, $seedList, $outPattern, $jobName) {
  if ($script:tgBlocked) { Write-QLog "$jobName skipped: TG blocked earlier"; return @{ code = -1; complete = $false } }
  $sac = 'unknown'; try { $sac = (Get-MpComputerStatus -ErrorAction Stop).SmartAppControlState } catch { $sac = "read error: $($_.Exception.Message)" }
  $sha = (Get-FileHash $TGBASE -Algorithm SHA256).Hash.ToLower()
  Write-QLog "$jobName pre-check: SAC (read only) SmartAppControlState=$sac; TGBASE sha256 $sha"
  if ($sha -ne $TGSHA) { Write-QLog "TGBASE SHA256 MISMATCH -> no TG"; $script:tgBlocked = $true; Write-RunStatus "TGBASE sha256 lệch lúc $(Get-Date -Format s) -> bỏ mọi job TG còn lại"; return @{ code = -1; complete = $false } }
  Set-QStatus "$jobName TG style $styleNo $dom seeds $seedList"
  $code = Invoke-QPy $TGBASE @('-I', "$TOOLS\tg_shim.py", "$TOOLS\tg_run_cp2.py", '--index-dir', "$dataDir\rgb_tg",
    '--output', $outPattern, '--seeds', $seedList, '--style', "$styleNo", '--domain', $dom,
    '--job', $jobName, '--progress-csv', $PROGF, '--skip-existing', '--stop-file', $STOPF, '--deadline', $Deadline)
  $want = Get-NameCount $dataDir
  $cnts = @($seedList.Split(',') | ForEach-Object { Get-PngCount ($outPattern.Replace('{seed}', $_)) })
  Write-QLog "[cp5] $jobName rc $code images ($seedList) = $($cnts -join '/') of $want"
  if ($code -eq -1) {
    $script:tgBlocked = $true; New-Item -ItemType File -Force "$FLAGS\CP5_TG_BLOCKED" | Out-Null
    Write-RunStatus "TG bị SAC chặn lúc $(Get-Date -Format s) (job $jobName; SAC đọc được: $sac). Bỏ mọi job TG còn lại, chạy tiếp TherA-B; fusion của seed thiếu TG để chờ TG."
  }
  $ok = (@($cnts | Where-Object { $_ -lt $want }).Count -eq 0)
  if ($ok) { New-Item -ItemType File -Force "$FLAGS\CP5_${jobName}_DONE" | Out-Null }
  return @{ code = $code; complete = $ok }
}
Write-QLog "cp5 queue start pid $PID deadline $Deadline from $From"
if ($From -eq 'V') {
  # ---------------- Pha V.3
  if (Test-Go) { $null = Invoke-TG $LDIR 'llvipN' 5 '42,43,44,45,46,47,48,49,50,51' "$ROOTDIR\P4\runs\thermalgen_L2e20_llvipN_s{seed}" 'L-TG' }
  if (Test-Go) { $null = Invoke-TG $LDIR 'llvipN' 10 '42,43' "$ROOTDIR\P4\runs\thermalgen_L2e20_llvipN_tg10_s{seed}" 'L-TG10' }
  $lcache = "$P9DIR\vlm_cache\llvipN"
  if (Test-Go) {
    Set-QStatus 'L-VLM cache LLVIP-N'
    $env:WEIGHTS_ROOT = 'G:\fresh_test\weights'; $env:THERA_ROOT = 'G:\fresh_test\TherA'; $env:HF_HUB_OFFLINE = '1'
    $code = Invoke-QPy $VLMPY @('G:\fresh_test\repo\code\thera_kit\extract_vlm_cache.py', '--images', "$LDIR\rgb480", '--out', $lcache, '--prompt', $VLMPROMPT, '--skip-existing')
    Remove-Item Env:\WEIGHTS_ROOT, Env:\THERA_ROOT, Env:\HF_HUB_OFFLINE -ErrorAction SilentlyContinue
    $nc = @(Get-ChildItem $lcache -Filter *.pt -ErrorAction SilentlyContinue).Count; $want = Get-NameCount $LDIR
    Write-QLog "[cp5] L-VLM cache rc $code files $nc/$want"
    if ($nc -ge $want) {
      foreach ($sd in 42, 43) { if (Test-Go) { $null = Invoke-TherA $LDIR 'llvipN' $sd 'L-B' $lcache } }
    } else { Set-QStatus "L-VLM cache incomplete ($nc/$want) -> L-B skipped"; Write-RunStatus "Cache VLM LLVIP-N thiếu ($nc/$want) lúc $(Get-Date -Format s): bỏ L-B; Pha V không hoàn tất" }
  }
  if (Test-Go) { New-Item -ItemType File -Force "$FLAGS\CP5_PHASE_V_GPU_DONE" | Out-Null; Write-QLog 'Pha V GPU done -> Pha 2' }
}
# ---------------- Pha 2
foreach ($sd in 49, 50, 51) { if (Test-Go) { $null = Invoke-TherA $FMBDIR 'fmb' $sd 'G1' "$P7DIR\vlm_cache\fmb" } }
if (Test-Go) { $null = Invoke-TG $M3DIR 'm3fdN' 7 '45,46,47,48,49,50,51' "$ROOTDIR\P4\runs\thermalgen_L2e20_m3fdN_s{seed}" 'G2' }
foreach ($sd in 44..51) { if (Test-Go) { $null = Invoke-TherA $M3DIR 'm3fdN' $sd 'G3' "$P7DIR\vlm_cache\m3fdN" } }
foreach ($sd in 46..51) { if (Test-Go) { $null = Invoke-TherA $KDIR 'kaistN' $sd 'G4' "$P7DIR\vlm_cache\kaistN" } }
$okAll = Test-Go
Set-QStatus "cp5 queue end (all jobs attempted = $okAll)"
Write-QLog 'cp5 queue end'
