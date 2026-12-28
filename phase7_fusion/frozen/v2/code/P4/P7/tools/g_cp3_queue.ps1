# CP3 GPU queue (new file, 13-14/12/2026). Order (prompt CP3 §3-§4):
#   TG repro (3 MSRS s42, bit-identical, >= 99 dB) + TherA repro (3 clean98 s42, >= 60 dB = GPU noise floor rule of CP1)
#   -> F1 TherA-B s46 FMB -> F1b TG10 FMB s46-51 (extra: TG pairing for the new B seeds; logged as deviation)
#   -> loop: K1 (flags\KAIST_READY, set only after D28 is written: VLM cache + TG style 14 s42-51 on KAIST-N)
#            -> K2 TherA-B s42,43,44,45 on KAIST-N (one seed complete before the next)
#            -> F2 TherA-B s47, s48, ... on FMB (one seed per loop turn, so K1/K2 can cut in between seeds).
# CP1/CP2 lessons: no two variables differing only in case; real exit code (launch failure = -1); image count after
# every job; STOP file checkpoints\STOP_G3 checked before every image (inside the runners); clean stop at 13:45; W: >= 10 GB.
param([string]$Deadline = '2026-12-14T13:45')
$ErrorActionPreference = 'Continue'
$ROOTDIR = 'W:\RGB2Thermal'; $P7DIR = "$ROOTDIR\P4\P7"; $TOOLS = "$P7DIR\tools"; $FLAGS = "$P7DIR\flags"
$STOPF = "$ROOTDIR\checkpoints\STOP_G3"; $PROGF = "$P7DIR\gpu_progress_cp3.csv"; $LOGF = "$P7DIR\g_cp3_log.txt"
$THERAPY = "$ROOTDIR\P4\TherA\.venv\Scripts\python.exe"
$TGBASE = 'C:\Users\USER\AppData\Roaming\uv\python\cpython-3.10-windows-x86_64-none\python.exe'
$VLMPY = 'G:\fresh_test\venv_vlm\Scripts\python.exe'
$VLMPROMPT = 'How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects'
$ZBARF = "$ROOTDIR\P4\P5\core_sanity\overfit\train_night_latent_mean.pt"
$FMBDIR = "$ROOTDIR\data\FMB_v2"; $KAISTDIR = "$ROOTDIR\data\KAIST_v2"
$DLINE = [datetime]::ParseExact($Deadline, 'yyyy-MM-ddTHH:mm', $null)
if (-not (Test-Path $PROGF)) { 'job,domain,seed,image,sec,status' | Out-File -Encoding utf8 $PROGF }
function Write-QLog($msg) { "$(Get-Date -Format s) [cp3q] $msg" | Out-File -Append -Encoding utf8 $LOGF }
function Set-QStatus($msg) { "$msg (cp3 queue pid $PID, $(Get-Date -Format s))" | Out-File -Encoding utf8 "$P7DIR\gpu_status_cp3.txt"; Write-QLog $msg }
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
  $want = Get-NameCount $dataDir
  if ((Get-PngCount $out) -ge $want) { Write-QLog "$jobName $dom s$seedNo already complete"; return @{ code = 0; complete = $true } }
  Set-QStatus "$jobName TherA-B s$seedNo $dom -> $out"
  $code = Invoke-QPy $THERAPY @('-I', "$TOOLS\thera_run_cp1.py", '--progress-csv', $PROGF, '--stop-file', $STOPF, '--job', $jobName, '--domain', $dom, '--',
    '--rgb-dir', "$dataDir\rgb480", '--output-dir', $out, '--cache-dir', "$P7DIR\vlm_cache\$dom",
    '--init-mean', $ZBARF, '--num-steps', '100', '--cfg-text', '3.5', '--cfg-image', '1.5', '--seed', "$seedNo", '--skip-existing', '--deadline', $Deadline)
  $cnt = Get-PngCount $out
  Write-QLog "$jobName $dom s$seedNo rc $code images $cnt/$want"
  return @{ code = $code; complete = ($cnt -ge $want) }
}
function Invoke-TG($dataDir, $dom, $styleNo, $seedList, $outPattern, $jobName) {
  Set-QStatus "$jobName TG style $styleNo $dom seeds $seedList"
  $code = Invoke-QPy $TGBASE @('-I', "$TOOLS\tg_shim.py", "$TOOLS\tg_run_cp2.py", '--index-dir', "$dataDir\rgb_tg",
    '--output', $outPattern, '--seeds', $seedList, '--style', "$styleNo", '--domain', $dom,
    '--job', $jobName, '--progress-csv', $PROGF, '--skip-existing', '--stop-file', $STOPF, '--deadline', $Deadline)
  $want = Get-NameCount $dataDir
  $cnts = @($seedList.Split(',') | ForEach-Object { Get-PngCount ($outPattern.Replace('{seed}', $_)) })
  Write-QLog "$jobName rc $code images ($seedList) = $($cnts -join '/') of $want"
  return @{ code = $code; complete = (@($cnts | Where-Object { $_ -lt $want }).Count -eq 0) }
}
Write-QLog "cp3 queue start pid $PID deadline $Deadline"
# ---------------- repro checks (own parent dirs: repro_check.py writes <parent>\repro_check.json)
$tgOk = $false; $theraOk = $false
if (Test-Go) {
  Set-QStatus 'TG repro: 3 MSRS s42 images'
  $reproDir = "$P7DIR\repro\cp3_tg\tg_msrs_seed42_repro3"
  $code = Invoke-QPy $TGBASE @('-I', "$TOOLS\tg_shim.py", "$ROOTDIR\audit\tools\tg_seed_run.py", '--names', "$P7DIR\repro_names.txt", '--limit', '3', '--seed', '42',
    '--output', $reproDir, '--skip-existing')
  $tgLine = & $THERAPY -I "$TOOLS\repro_check.py" $reproDir "$ROOTDIR\P4\runs\thermalgen_L2e20_msrsN_s42" 99 2>&1 | Select-Object -Last 1
  $tgOk = ("$tgLine" -like 'PASS*') -and ((Get-PngCount $reproDir) -ge 3) -and ($code -eq 0)
  Write-QLog "TG repro rc $code : $tgLine -> ok=$tgOk"
  if (-not $tgOk) { New-Item -ItemType File -Force "$FLAGS\TG_REPRO_FAIL_CP3" | Out-Null; Set-QStatus "TG REPRO FAILED -> no TG jobs: $tgLine" }
}
if (Test-Go) {
  Set-QStatus 'TherA repro: 3 clean98 s42 images'
  $reproDir = "$P7DIR\repro\cp3_thera\thera_clean98_seed42_repro3"
  $code = Invoke-QPy $THERAPY @('-I', "$TOOLS\thera_run_cp1.py", '--progress-csv', $PROGF, '--stop-file', $STOPF, '--job', 'REPRO', '--domain', 'msrs_clean98', '--',
    '--rgb-dir', "$ROOTDIR\P4\C1\msrs\rgb_night152", '--output-dir', $reproDir, '--cache-dir', "$ROOTDIR\P4\P5\vlm_cache\night_night152", '--init-mean', $ZBARF,
    '--num-steps', '100', '--cfg-text', '3.5', '--cfg-image', '1.5', '--seed', '42', '--names', "$P7DIR\repro_names.txt", '--skip-existing')
  $thLine = & $THERAPY -I "$TOOLS\repro_check.py" $reproDir "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_night152_s42" 60 2>&1 | Select-Object -Last 1
  $theraOk = ("$thLine" -like 'PASS*') -and ((Get-PngCount $reproDir) -ge 3) -and ($code -eq 0)
  Write-QLog "TherA repro rc $code : $thLine -> ok=$theraOk"
  if (-not $theraOk) { New-Item -ItemType File -Force "$FLAGS\THERA_REPRO_FAIL_CP3" | Out-Null; Set-QStatus "TherA REPRO FAILED -> no TherA jobs: $thLine" }
}
# ---------------- F1 TherA-B s46 FMB, F1b TG10 FMB s46-51
if ($theraOk -and (Test-Go)) { $f1 = Invoke-TherA $FMBDIR 'fmb' 46 'F1_TherA-B'; if ($f1.complete) { New-Item -ItemType File -Force "$FLAGS\F1_DONE" | Out-Null } }
if ($tgOk -and (Test-Go)) { $null = Invoke-TG $FMBDIR 'fmb' 10 '46,47,48,49,50,51' "$ROOTDIR\P4\runs\thermalgen_L2e20_fmb_s{seed}" 'F1b_TG10' }
# ---------------- loop: K1 / K2 when KAIST is ready, else F2 one seed at a time
$k1Done = $false; $k2Seeds = @(42, 43, 44, 45); $f2Seeds = @(47, 48, 49, 50, 51); $f2Next = 0; $k2Fail = $false
while (Test-Go) {
  $kReady = Test-Path "$FLAGS\KAIST_READY"
  if ($kReady -and $tgOk -and -not $k1Done) {
    Set-QStatus 'K1 VLM cache KAIST-N'
    $env:WEIGHTS_ROOT = 'G:\fresh_test\weights'; $env:THERA_ROOT = 'G:\fresh_test\TherA'; $env:HF_HUB_OFFLINE = '1'
    $code = Invoke-QPy $VLMPY @('G:\fresh_test\repo\code\thera_kit\extract_vlm_cache.py', '--images', "$KAISTDIR\rgb480", '--out', "$P7DIR\vlm_cache\kaistN", '--prompt', $VLMPROMPT, '--skip-existing')
    Remove-Item Env:\WEIGHTS_ROOT, Env:\THERA_ROOT, Env:\HF_HUB_OFFLINE -ErrorAction SilentlyContinue
    $nc = @(Get-ChildItem "$P7DIR\vlm_cache\kaistN" -Filter *.pt -ErrorAction SilentlyContinue).Count; $want = Get-NameCount $KAISTDIR
    Write-QLog "K1 VLM cache rc $code files $nc/$want"
    if ($nc -lt $want) { Set-QStatus "K1 VLM cache incomplete ($nc/$want) -> KAIST GPU jobs skipped"; New-Item -ItemType File -Force "$FLAGS\K1_FAIL" | Out-Null; $k1Done = $true; $k2Fail = $true; continue }
    if (-not (Test-Go)) { break }
    $k1 = Invoke-TG $KAISTDIR 'kaistN' 14 '42,43,44,45,46,47,48,49,50,51' "$ROOTDIR\P4\runs\thermalgen_L2e20_kaistN_s{seed}" 'K1_TG14'
    if ($k1.complete) { New-Item -ItemType File -Force "$FLAGS\K1_DONE" | Out-Null }
    $k1Done = $true; continue
  }
  if ($k1Done -and -not $k2Fail -and $theraOk) {
    $todo = @($k2Seeds | Where-Object { (Get-PngCount "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_kaistN_s$_") -lt (Get-NameCount $KAISTDIR) })
    if ($todo.Count -gt 0) {
      $sd = $todo[0]; $k2 = Invoke-TherA $KAISTDIR 'kaistN' $sd "K2_TherA-B"
      if ($k2.complete) { New-Item -ItemType File -Force "$FLAGS\K2_s${sd}_DONE" | Out-Null } elseif ($k2.code -ne 4 -and $k2.code -ne 3) { $k2Fail = $true }
      continue
    }
  }
  if (-not $theraOk) { Write-QLog 'no TherA jobs (repro failed)'; break }
  if ($f2Next -ge $f2Seeds.Count) { Write-QLog 'F2 seeds exhausted'; break }
  $sd = $f2Seeds[$f2Next]; $f2 = Invoke-TherA $FMBDIR 'fmb' $sd 'F2_TherA-B'
  if ($f2.complete) { New-Item -ItemType File -Force "$FLAGS\F2_s${sd}_DONE" | Out-Null; $f2Next++ } elseif ($f2.code -ne 4 -and $f2.code -ne 3) { Write-QLog "F2 s$sd failed rc $($f2.code)"; break }
}
Set-QStatus 'cp3 queue finished'
Write-QLog 'cp3 queue end'
