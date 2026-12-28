# CP1 phase G (new file): detached GPU queue. Stop: create the empty file W:\RGB2Thermal\checkpoints\STOP_G3 (checked before
# every job and, inside every python runner, before every image). Hard stop 11:20 (every runner gets --deadline).
# W: must keep >= 10 GB (checked before every job and every image). --skip-existing everywhere (resume-safe).
# Progress: P4\P7\gpu_progress.csv (job,domain,seed,image,sec,status); status line: P4\P7\gpu_status.txt; log: P4\P7\g_cp1_log.txt
# Order (prompt Â§5): G1 E6 on clean98 s42 (self-test first) -> G1b E6 R2-B t200/t600 only while D23 is not registered ->
# wait for D23 -> G2 VLM cache -> G3 TG s42,43,44 -> repro check (3 clean98 s42 images, PSNR >= 60 dB) -> G4 TherA-B s42.
param([string]$Deadline = '2026-12-13T11:20')
$ErrorActionPreference = 'Continue'
$R = 'W:\RGB2Thermal'; $P7 = "$R\P4\P7"; $T = "$P7\tools"; $FL = "$P7\flags"
$STOP = "$R\checkpoints\STOP_G3"; $PROG = "$P7\gpu_progress.csv"; $LOG = "$P7\g_cp1_log.txt"
$PY = "$R\P4\TherA\.venv\Scripts\python.exe"; $TGPY = "$R\ThermalGen\.venv\Scripts\python.exe"
$MS = "$R\P4\C1\msrs"; $ZBAR = "$R\P4\P5\core_sanity\overfit\train_night_latent_mean.pt"
$DL = [datetime]::ParseExact($Deadline, 'yyyy-MM-ddTHH:mm', $null)
New-Item -ItemType Directory -Force $FL | Out-Null
if (-not (Test-Path $PROG)) { 'job,domain,seed,image,sec,status' | Out-File -Encoding utf8 $PROG }
function Log($m) { "$(Get-Date -Format s) $m" | Out-File -Append -Encoding utf8 $LOG }
function St($m) { "$m (pid $PID, $(Get-Date -Format s))" | Out-File -Encoding utf8 "$P7\gpu_status.txt"; Log $m }
function Go {   # may the next job start?
  if (Test-Path $STOP) { Log 'STOP_G3 present'; return $false }
  if ((Get-Date) -gt $DL.AddMinutes(-1)) { Log 'deadline reached'; return $false }
  $f = (Get-PSDrive W).Free / 1GB; if ($f -lt 10) { Log "W: free $([math]::Round($f,1)) GB < 10"; return $false }
  return $true
}
function D23 { return (Test-Path "$FL\D23_DONE") }
function Run-Py($exe, $argList) { & $exe @argList 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $LOG; return $LASTEXITCODE }
Log "queue start pid $PID deadline $Deadline"
$names98 = "$R\audit\gpu_tmp\clean98_names.txt"
$cache152 = "$R\P4\P5\vlm_cache\night_night152"
# ---------------- G1: E6 SDEdit on clean98 seed 42
function E6($base, $tstar) {
  $bdir = if ($base -eq 'TG') { "$R\P4\runs\thermalgen_L2e20_msrsN_s42" } else { "$R\P4\P5\fusion_region\img\R2-B" }
  $out = "$R\P4\P5\runs\thera_vlm4b_sdedit_${base}_t${tstar}_clean98_s42"
  St "G1 E6 base $base t* $tstar running -> $out"
  $rc = Run-Py $PY @('-I', "$T\thera_sdedit.py", '--rgb-dir', "$MS\rgb_night152", '--base-dir', $bdir, '--output-dir', $out, '--cache-dir', $cache152,
    '--t-star', "$tstar", '--names', $names98, '--seed', '42', '--skip-existing', '--stop-file', $STOP, '--min-free-gb', '10', '--deadline', $Deadline,
    '--progress-csv', $PROG, '--job', "E6_${base}_t$tstar", '--domain', 'msrs_clean98')
  Log "E6 $base t$tstar exit $rc"; return $rc
}
if (Go) {
  if (-not (Test-Path "$P7\tests_e6.json")) {
    St 'G1 E6 self-test'
    $rc = Run-Py $PY @('-I', "$T\thera_sdedit.py", '--rgb-dir', "$MS\rgb_night152", '--base-dir', "$R\P4\runs\thermalgen_L2e20_msrsN_s42",
      '--output-dir', "$P7\e6_selftest", '--cache-dir', $cache152, '--t-star', '400', '--names', $names98, '--seed', '42', '--self-test', "$P7\tests_e6.json")
    Log "E6 self-test exit $rc"
  }
  $ok = $false; try { $ok = (Get-Content "$P7\tests_e6.json" -Raw | ConvertFrom-Json).all_pass } catch {}
  if ($ok) { foreach ($c in @(@('TG', 200), @('TG', 400), @('TG', 600), @('R2B', 400))) { if (-not (Go)) { break }; $null = E6 $c[0] $c[1] } }
  else { Log 'E6 self-test FAILED or missing -> E6 skipped' ; New-Item -ItemType File -Force "$FL\E6_TEST_FAIL" | Out-Null }
  # ---------------- G1b: filler only while D23 is not registered
  if ($ok) { foreach ($tt in 200, 600) { if ((D23) -or -not (Go)) { break }; Log "G1b (D23 not yet registered)"; $null = E6 'R2B' $tt } }
}
while (-not (D23) -and (Go)) { St 'waiting for D23 (flags\D23_DONE)'; Start-Sleep -Seconds 60 }
$doms = @(); if (Test-Path "$FL\domains.txt") { $doms = (Get-Content "$FL\domains.txt" | Where-Object { $_.Trim() }) }
$style = @{ 'm3fdN' = 7; 'fmb' = 10; 'kaistN' = 14 }
$ddir = @{ 'm3fdN' = "$R\data\M3FD_v2"; 'fmb' = "$R\data\FMB_v2"; 'kaistN' = "$R\data\KAIST_v2" }
# ---------------- G2: VLM cache (prompt v1, G:\fresh_test environment)
$PROMPT = 'How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects'
foreach ($d in $doms) {
  if (-not (Go)) { break }
  St "G2 VLM cache $d"
  $env:WEIGHTS_ROOT = 'G:\fresh_test\weights'; $env:THERA_ROOT = 'G:\fresh_test\TherA'; $env:HF_HUB_OFFLINE = '1'
  $rc = Run-Py 'G:\fresh_test\venv_vlm\Scripts\python.exe' @('G:\fresh_test\repo\code\thera_kit\extract_vlm_cache.py', '--images', "$($ddir[$d])\rgb480", '--out', "$P7\vlm_cache\$d", '--prompt', $PROMPT, '--skip-existing')
  Remove-Item Env:\WEIGHTS_ROOT, Env:\THERA_ROOT -ErrorAction SilentlyContinue
  Log "G2 $d exit $rc"
}
# ---------------- G3: TG seeds 42,43,44
foreach ($d in $doms) {
  if (-not (Go)) { break }
  St "G3 TG $d seeds 42,43,44 style $($style[$d])"
  $rc = Run-Py $TGPY @("$T\tg_run_cp1.py", '--index-dir', "$($ddir[$d])\rgb_tg", '--output', "$R\P4\runs\thermalgen_L2e20_${d}_s{seed}", '--seeds', '42,43,44',
    '--style', "$($style[$d])", '--domain', $d, '--progress-csv', $PROG, '--skip-existing', '--stop-file', $STOP, '--deadline', $Deadline)
  Log "G3 $d exit $rc"
}
New-Item -ItemType File -Force "$FL\G3_DONE" | Out-Null
# ---------------- repro check before G4
$repro_ok = $false
if (Go) {
  St 'repro check: 3 clean98 images seed 42 via the G4 runner'
  $rn = "$P7\repro_names.txt"; (Get-Content $names98 | Select-Object -First 3) | Out-File -Encoding ascii $rn
  $rc = Run-Py $PY @('-I', "$T\thera_run_cp1.py", '--progress-csv', $PROG, '--stop-file', $STOP, '--job', 'REPRO', '--domain', 'msrs_clean98', '--',
    '--rgb-dir', "$MS\rgb_night152", '--output-dir', "$P7\repro\thera_clean98_seed42_repro3", '--cache-dir', $cache152, '--init-mean', $ZBAR,
    '--num-steps', '100', '--cfg-text', '3.5', '--cfg-image', '1.5', '--seed', '42', '--names', $rn, '--skip-existing')
  $r = & $PY -I "$T\repro_check.py" "$P7\repro\thera_clean98_seed42_repro3" "$R\P4\P5\runs\thera_vlm4b_night_darkinit_night152_s42" 60 2>&1 | Select-Object -Last 1
  Log "repro: $r"; $repro_ok = ("$r" -like 'PASS*')
  if (-not $repro_ok) { New-Item -ItemType File -Force "$FL\REPRO_FAIL" | Out-Null; St "REPRO FAILED -> G4 not started: $r" }
}
# ---------------- G4: TherA-B v1 seed 42 (M3FD -> FMB -> KAIST)
if ($repro_ok) {
  foreach ($d in @('m3fdN', 'fmb', 'kaistN')) {
    if ($doms -notcontains $d) { continue }
    if (-not (Go)) { break }
    St "G4 TherA-B s42 $d"
    $rc = Run-Py $PY @('-I', "$T\thera_run_cp1.py", '--progress-csv', $PROG, '--stop-file', $STOP, '--job', 'G4_TherA-B', '--domain', $d, '--',
      '--rgb-dir', "$($ddir[$d])\rgb480", '--output-dir', "$R\P4\P5\runs\thera_vlm4b_night_darkinit_${d}_s42", '--cache-dir', "$P7\vlm_cache\$d",
      '--init-mean', $ZBAR, '--num-steps', '100', '--cfg-text', '3.5', '--cfg-image', '1.5', '--seed', '42', '--skip-existing', '--deadline', $Deadline)
    Log "G4 $d exit $rc"
    if ($rc -eq 3 -or $rc -eq 4) { break }
  }
}
# ---------------- G5 (CP1 addition, CHANGELOG): only if G4 finished every domain before 11:20 -> TherA-B seed 43 on the new
# domains (same runner/arguments, seed 43), so that the new domains get a 2nd TherA seed for CP2. Stops at 11:20 like the rest.
if ($repro_ok -and (Go)) {
  $allG4 = $true; foreach ($d in $doms) { if (-not (Test-Path "$R\P4\P5\runs\thera_vlm4b_night_darkinit_${d}_s42")) { $allG4 = $false } else {
    $n = (Get-ChildItem "$R\P4\P5\runs\thera_vlm4b_night_darkinit_${d}_s42\*.png").Count; $m = (Get-Content "$($ddir[$d])\names.txt" | Where-Object { $_.Trim() }).Count
    if ($n -lt $m) { $allG4 = $false } } }
  if ($allG4) {
    foreach ($d in @('m3fdN', 'fmb')) {
      if ($doms -notcontains $d) { continue }
      if (-not (Go)) { break }
      St "G5 TherA-B s43 $d (extra, CHANGELOG)"
      $rc = Run-Py $PY @('-I', "$T\thera_run_cp1.py", '--progress-csv', $PROG, '--stop-file', $STOP, '--job', 'G5_TherA-B', '--domain', $d, '--',
        '--rgb-dir', "$($ddir[$d])\rgb480", '--output-dir', "$R\P4\P5\runs\thera_vlm4b_night_darkinit_${d}_s43", '--cache-dir', "$P7\vlm_cache\$d",
        '--init-mean', $ZBAR, '--num-steps', '100', '--cfg-text', '3.5', '--cfg-image', '1.5', '--seed', '43', '--skip-existing', '--deadline', $Deadline)
      Log "G5 $d exit $rc"
      if ($rc -eq 3 -or $rc -eq 4) { break }
    }
  }
}
St "queue finished"
Log "queue end"
