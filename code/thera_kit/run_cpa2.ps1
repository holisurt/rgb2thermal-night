# CP-A round 2 (decision 2026-10-29): dark init = OFFICIAL eval mode for all TherA variants (standard init = ablation).
#   zbar : z̄ from 10 uniform-index train_night images (+ full train_night recomputed = check vs core_sanity file)
#   1a   : night152 (REPORT) TherA NIGHT + dark init (z̄ train_night) -> diag_eval_v2 with ThermalGen, TherA NIGHT, TherA RAINY;
#          pairs darkinit-NIGHT, darkinit-ThermalGen. Then fusion F0/F2/F4 (1d) is started in the background on CPU.
#   1b   : val30 dark init + VLM4b night / orig caches, RAINY + dark init, NIGHT + dark init with z̄ from 10 images -> one eval
#   1c   : ONLY IF (VLM4b night + darkinit) - darkinit has pearson OR hot_frac with 95% CI > 0 on val30: extract 152 night-prompt
#          caches + inference on night152 + eval. Decision written to results\val30_darkinit_ab\decision_1c.json.
#   zbar2: z̄ from train_day (all) and FLIR train (align_train.txt, center square) for P3 S6.
# Browser: WARNING only (logged), the job is never stopped. Resumable (skip-existing everywhere).
param([ValidateSet("all","zbar","1a","1b","1c","zbar2")][string]$Stage = "all")
$ErrorActionPreference = "Stop"; $env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $THERA = "$ROOT\TherA"; $P5 = "$ROOT\P5"; $MS = "$ROOT\C1\msrs"
$V30 = "$P5\C1\val30_night"; $PR = "$P5\runs"; $RES = "$P5\results"; $LOG = "$P5\logs"; $ZD = "$P5\darkinit"
$PY_T = "$THERA\.venv\Scripts\python.exe"; $PY_V = "F:\RGB2Thermal_P5\vlm_venv\Scripts\python.exe"
$NIGHT = "$THERA\weights\palettes\NIGHT.pt"; $RAINY = "$THERA\weights\palettes\RAINY.pt"
$ZB = "$P5\core_sanity\overfit\train_night_latent_mean.pt"; $ZB10 = "$ZD\zbar_train_night_n10.pt"
$PH = "$LOG\cpa2_phases.txt"
$PROMPT_NIGHT = "How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects"
New-Item -ItemType Directory -Force $PR, $RES, $LOG, $ZD | Out-Null

function Mark($m) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Write-Host $l; Add-Content -Encoding UTF8 $PH $l }
function Browsers { $b = @(Get-Process chrome, msedge, firefox, brave, opera, vivaldi -ErrorAction SilentlyContinue)
  if ($b.Count) { ($b | Group-Object Name | ForEach-Object { "$($_.Name)x$($_.Count)" }) -join "," } else { "none" } }
function Warn-Browser($where) { $br = Browsers; if ($br -ne "none") { Mark "WARN browser running before $where ($br) - continuing (warn-only rule)" } }
function Run-Py($py, [string[]]$a, $log, $cwd) {
  Add-Content -Encoding UTF8 $log "`n===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $py $($a -join ' ')"
  $o = $ErrorActionPreference; $ErrorActionPreference = "Continue"; Push-Location $cwd
  try { & $py @a 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $log; $rc = $LASTEXITCODE } finally { Pop-Location; $ErrorActionPreference = $o }
  Add-Content -Encoding UTF8 $log "===== exit=$rc $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
  if ($rc -ne 0) { throw "exit $rc -> $log" } }
function Count-Png($d) { if (Test-Path $d) { @(Get-ChildItem "$d\*.png" -File).Count } else { 0 } }
function Timing($d) { $t = @(Import-Csv "$d\_timing.csv" -Header n, s, m)
  "{0:N2} s/img, torch peak {1} MiB" -f ($t | % { [double]$_.s } | Measure-Object -Average).Average, ($t | % { [int]$_.m } | Measure-Object -Maximum).Maximum }
function Infer($name, $rgbDir, $out, $n, [string[]]$extra) {
  if ((Count-Png $out) -ge $n) { Mark "skip $name ($n/$n done)"; return }
  Warn-Browser $name; Mark "start $name"
  Run-Py $PY_T (@("$KIT\thera_infer_lora.py", "--rgb-dir", $rgbDir, "--output-dir", $out, "--seed", "42", "--skip-existing") + $extra) "$LOG\cpa2_infer.log" $KIT
  Mark "end   ${name}: $(Count-Png $out)/$n, $(Timing $out)" }

$stamp = Get-Date -Format "yyyyMMdd_HHmmss"; $GPUCSV = "$LOG\gpu_cpa2_$stamp.csv"
$mon = Start-Job -ArgumentList $GPUCSV -ScriptBlock {
  param($csv)
  "t,mem_used_MiB,util_pct,power_W,py_dedicated_MiB,py_shared_MiB" | Set-Content -Encoding UTF8 $csv
  while ($true) {
    $q = (& nvidia-smi --query-gpu=memory.used,utilization.gpu,power.draw --format=csv,noheader,nounits) -replace " ", ""
    $pids = @(Get-Process python -ErrorAction SilentlyContinue | ForEach-Object { "pid_$($_.Id)_" })
    $ded = 0; $sh = 0
    if ($pids.Count) {
      $cs = (Get-Counter '\GPU Process Memory(*)\Dedicated Usage', '\GPU Process Memory(*)\Shared Usage' -ErrorAction SilentlyContinue).CounterSamples
      foreach ($c in $cs) { foreach ($p in $pids) { if ($c.InstanceName.StartsWith($p)) {
        if ($c.Path -match "dedicated") { $ded += $c.CookedValue } else { $sh += $c.CookedValue } } } }
    }
    "$(Get-Date -Format HH:mm:ss),$q,$([int]($ded/1MB)),$([int]($sh/1MB))" | Add-Content -Encoding UTF8 $csv
    Start-Sleep 2
  }
}
Mark "cpa2 begin stage=$Stage | gpu log $GPUCSV | browsers: $(Browsers)"
try {
  # ---------------- zbar (10 images) + reproducibility check of the full train_night z̄
  if ($Stage -in "all", "zbar") {
    if (!(Test-Path $ZB10)) { Mark "start zbar n10"
      Run-Py $PY_T @("$KIT\latent_mean.py", "--ir-dir", "$P5\C1\train_night\ir_all", "--n", "10", "--out", $ZB10) "$LOG\cpa2_zbar.log" $KIT
      Mark "end   zbar n10: $((Get-Content ($ZB10 -replace '\.pt$','.json') -Raw | ConvertFrom-Json).channel_mean -join ', ')" }
    $ZALL = "$ZD\zbar_train_night_all_recheck.pt"
    if (!(Test-Path $ZALL)) { Mark "start zbar all (recheck)"
      Run-Py $PY_T @("$KIT\latent_mean.py", "--ir-dir", "$P5\C1\train_night\ir_all", "--out", $ZALL) "$LOG\cpa2_zbar.log" $KIT
      Mark "end   zbar all: $((Get-Content ($ZALL -replace '\.pt$','.json') -Raw | ConvertFrom-Json).channel_mean -join ', ')" }
  }
  # ---------------- 1a: night152 REPORT
  $D152 = "$PR\thera_NIGHT_darkinit_night152_s42"
  if ($Stage -in "all", "1a") {
    Infer "1a TherA NIGHT darkinit night152" "$MS\rgb_night152" $D152 152 @("--reference-cache", $NIGHT, "--init-mean", $ZB)
    if (!(Test-Path "$RES\night152_darkinit\summary.json")) { Warn-Browser "eval 1a"; Mark "start eval 1a night152"
      Run-Py $PY_T @("$KIT\diag_eval_v2.py", "--gt", "$MS\ir_all", "--rgb", "$MS\rgb_all", "--manifest", "$MS\manifest_night152.json",
        "--pred", "ThermalGen=$ROOT\runs\thermalgen_L2e20_msrsN_s42", "--pred", "TherA_NIGHT=$ROOT\runs\thera_matched_msrs_s42",
        "--pred", "TherA_RAINY=$PR\thera_RAINY_night152_s42", "--pred", "TherA_NIGHT_darkinit=$D152",
        "--pair", "TherA_NIGHT_darkinit:TherA_NIGHT", "--pair", "TherA_NIGHT_darkinit:ThermalGen", "--pair", "TherA_NIGHT_darkinit:TherA_RAINY",
        "--device", "cuda", "--out", "$RES\night152_darkinit") "$LOG\cpa2_eval.log" $ROOT
      Mark "end   eval 1a" }
    if (!(Test-Path "$RES\fusion_night152_darkinit_256\summary.json")) {
      Mark "start 1d fusion F0/F2/F4 (CPU, background process)"
      Start-Process powershell -WindowStyle Hidden -ArgumentList @("-ExecutionPolicy", "Bypass", "-File", "$KIT\run_fusion_darkinit152.ps1") `
        -RedirectStandardOutput "$LOG\fusion_night152_darkinit_console.log" -RedirectStandardError "$LOG\fusion_night152_darkinit_console.err" | Out-Null }
  }
  # ---------------- 1b: val30 ablations (~15 min each)
  $B = [ordered]@{
    "TherA_VLM4b_night_darkinit" = @("$PR\thera_vlm4b_night_darkinit_val30N_s42", @("--cache-dir", "$P5\vlm_cache\night", "--init-mean", $ZB))
    "TherA_VLM4b_orig_darkinit"  = @("$PR\thera_vlm4b_orig_darkinit_val30N_s42", @("--cache-dir", "$P5\vlm_cache\orig", "--init-mean", $ZB))
    "TherA_RAINY_darkinit"       = @("$PR\thera_RAINY_darkinit_val30N_s42", @("--reference-cache", $RAINY, "--init-mean", $ZB))
    "TherA_NIGHT_darkinit_n10"   = @("$PR\thera_NIGHT_darkinit_n10_val30N_s42", @("--reference-cache", $NIGHT, "--init-mean", $ZB10)) }
  if ($Stage -in "all", "1b") {
    foreach ($k in $B.Keys) { Infer "1b $k val30" "$V30\rgb_all" $B[$k][0] 30 $B[$k][1] }
    if (!(Test-Path "$RES\val30_darkinit_ab\summary.json")) { Warn-Browser "eval 1b"; Mark "start eval 1b val30"
      $ea = @("$KIT\diag_eval_v2.py", "--gt", "$V30\ir_all", "--rgb", "$V30\rgb_all",
        "--pred", "TherA_NIGHT=$PR\thera_NIGHT_val30N_s42", "--pred", "TherA_NIGHT_darkinit=$PR\thera_NIGHT_darkinit_val30N_s42",
        "--pred", "TherA_RAINY=$PR\thera_RAINY_val30N_s42", "--pred", "TherA_VLM4b_night=$PR\thera_vlm4b_night_val30N_s42",
        "--pred", "TherA_VLM4b_orig=$PR\thera_vlm4b_orig_val30N_s42")
      foreach ($k in $B.Keys) { $ea += @("--pred", "$k=$($B[$k][0])") }
      $ea += @("--pair", "TherA_VLM4b_night_darkinit:TherA_NIGHT_darkinit", "--pair", "TherA_VLM4b_orig_darkinit:TherA_NIGHT_darkinit",
               "--pair", "TherA_RAINY_darkinit:TherA_NIGHT_darkinit", "--pair", "TherA_NIGHT_darkinit_n10:TherA_NIGHT_darkinit",
               "--pair", "TherA_VLM4b_night_darkinit:TherA_VLM4b_night", "--pair", "TherA_RAINY_darkinit:TherA_RAINY",
               "--device", "cuda", "--out", "$RES\val30_darkinit_ab")
      Run-Py $PY_T $ea "$LOG\cpa2_eval.log" $ROOT
      Mark "end   eval 1b" }
  }
  # ---------------- 1c: conditional night152 run of dark init + VLM4b night
  if ($Stage -in "all", "1c") {
    $S = Get-Content "$RES\val30_darkinit_ab\summary.json" -Raw | ConvertFrom-Json
    $p = $S.pairs."TherA_VLM4b_night_darkinit-TherA_NIGHT_darkinit"
    $go = ([double]$p.pearson[1] -gt 0) -or ([double]$p.hot_frac[1] -gt 0)
    [ordered]@{ rule = "run on night152 iff pearson or hot_frac CI lower bound > 0 for (VLM4b night + darkinit) - darkinit, val30"
                pearson = $p.pearson; hot_frac = $p.hot_frac; run_night152 = $go; at = (Get-Date -Format s) } |
      ConvertTo-Json | Set-Content -Encoding UTF8 "$RES\val30_darkinit_ab\decision_1c.json"
    Mark ("1c decision: pearson {0:+0.000;-0.000} [{1:+0.000;-0.000},{2:+0.000;-0.000}] hot_frac {3:+0.000;-0.000} [{4:+0.000;-0.000},{5:+0.000;-0.000}] -> run_night152={6}" -f
          $p.pearson[0], $p.pearson[1], $p.pearson[2], $p.hot_frac[0], $p.hot_frac[1], $p.hot_frac[2], $go)
    if ($go) {
      $C152 = "$P5\vlm_cache\night_night152"; $O152 = "$PR\thera_vlm4b_night_darkinit_night152_s42"
      if (!(Test-Path "$C152\_extract_config.json")) { Warn-Browser "1c extract"; Mark "start 1c extract night-prompt caches night152"
        Run-Py $PY_V @("$KIT\extract_vlm_cache.py", "--images", "$MS\rgb_night152", "--out", $C152, "--prompt", $PROMPT_NIGHT) "$LOG\cpa2_extract152.log" $KIT
        Mark "end   1c extract: $(@(Get-ChildItem "$C152\*.pt").Count) caches" }
      Infer "1c TherA VLM4b night darkinit night152" "$MS\rgb_night152" $O152 152 @("--cache-dir", $C152, "--init-mean", $ZB)
      if (!(Test-Path "$RES\night152_darkinit_2c\summary.json")) { Warn-Browser "eval 1c"; Mark "start eval 1c night152"
        Run-Py $PY_T @("$KIT\diag_eval_v2.py", "--gt", "$MS\ir_all", "--rgb", "$MS\rgb_all", "--manifest", "$MS\manifest_night152.json",
          "--pred", "ThermalGen=$ROOT\runs\thermalgen_L2e20_msrsN_s42", "--pred", "TherA_NIGHT_darkinit=$D152", "--pred", "TherA_VLM4b_night_darkinit=$O152",
          "--pair", "TherA_VLM4b_night_darkinit:TherA_NIGHT_darkinit", "--pair", "TherA_VLM4b_night_darkinit:ThermalGen",
          "--device", "cuda", "--out", "$RES\night152_darkinit_2c") "$LOG\cpa2_eval.log" $ROOT
        Mark "end   eval 1c" }
    }
  }
  # ---------------- zbar2: target-sensor z̄ for P3 S6 (day30, flir20)
  if ($Stage -in "all", "zbar2") {
    $ZDAY = "$ZD\zbar_train_day.pt"; $ZFL = "$ZD\zbar_flir_train.pt"
    if (!(Test-Path $ZDAY)) { Mark "start zbar train_day"
      Run-Py $PY_T @("$KIT\latent_mean.py", "--ir-dir", "$P5\C1\train_day\ir_all", "--out", $ZDAY) "$LOG\cpa2_zbar.log" $KIT; Mark "end   zbar train_day" }
    $FA = "W:\RGB2Thermal\ThermalGen\datasets_raw\FLIR\align"
    if (!(Test-Path $ZFL) -and (Test-Path "$FA\align_train.txt")) { Mark "start zbar FLIR train"
      Run-Py $PY_T @("$KIT\latent_mean.py", "--list", "$FA\align_train.txt", "--img-dir", "$FA\JPEGImages", "--suffix", ".jpeg", "--center-square", "--out", $ZFL) "$LOG\cpa2_zbar.log" $KIT
      Mark "end   zbar FLIR train" }
  }
  Mark "cpa2 DONE stage=$Stage"
} catch { Mark "ERROR: $_"; $global:Err = $true }
finally { Stop-Job $mon; Remove-Job $mon; Mark "cpa2 end" }
if ($global:Err) { exit 1 }
