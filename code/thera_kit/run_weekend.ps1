# P3 weekend queue (CP-A round 2, decided 2026-10-29). Dark init = official eval mode (standard init = ablation).
#   S1 LoRA-night r16, noise offset 0      S2 LoRA-night r16, offset 0.1      S3 LoRA-day r16, offset 0 (control)
#      each: 4000 steps, bs 1, grad-accum 4, crop 256, lr 1e-4 cosine, warmup 100, checkpoint every 500 (train_thera_lora.py);
#      val30 image eval at 2000 and 4000 with dark init (z̄ train_night) -> checkpoint choice; + standard init at the last ckpt.
#      checkpoint rule (val30 only): max pearson (dark init); if |Δpearson| < 0.005 the higher hot_frac.
#   S4 night152 (REPORT): best ckpt of S1, S2, S3 with dark init + S1 best with standard init -> eval vs ThermalGen / TherA.
#   S5 fusion F0/F2/F4 with guide = best LoRA (best of S1-S3 by the val30 rule, NOT by night152), selected_params unchanged.
#   S6 generalisation: best LoRA vs TherA base, both dark init, on day30 (z̄ train_day) and flir20 (z̄ FLIR train from
#      ThermalGen\datasets_raw if present, else standard init for both - logged).
#   S7 package: WEEKEND_RESULTS.md + handoff_P5_weekend.zip.
# Every test touch (S4-S6) is appended to P5\TEST_LOG.md automatically. Browser = WARNING only. Resumable at any point.
#   powershell -ExecutionPolicy Bypass -File run_weekend.ps1 [-Stage all|S1..S7] [-NotBefore "2026-10-30 19:00"]
#   powershell -ExecutionPolicy Bypass -File run_weekend.ps1 -DryRun     (20 steps, eval at 10/20, 3 images, own output root)
param([ValidateSet("all","S1","S2","S3","S4","S5","S6","S7")][string]$Stage = "all", [switch]$DryRun, [string]$NotBefore = "")
$ErrorActionPreference = "Stop"; $env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $THERA = "$ROOT\TherA"; $P5 = "$ROOT\P5"; $MS = "$ROOT\C1\msrs"
$PY_T = "$THERA\.venv\Scripts\python.exe"; $NIGHT = "$THERA\weights\palettes\NIGHT.pt"
$ZN = "$P5\core_sanity\overfit\train_night_latent_mean.pt"; $ZDAY = "$P5\darkinit\zbar_train_day.pt"; $ZFL = "$P5\darkinit\zbar_flir_train.pt"
$FA = "W:\RGB2Thermal\ThermalGen\datasets_raw\FLIR\align"; $LIMIT_MIB = 6656
$SETS = @{ val30 = "$P5\C1\val30_night\rgb_all"; night152 = "$MS\rgb_night152"; day30 = "$MS\rgb_day30"; flir20 = "$ROOT\C1\flir20\rgb_all" }
if ($DryRun) {
  $STEPS = 20; $SAVE = 10; $EVAL_AT = @(10, 20); $OR = "$P5\_dryrun_weekend"; $LR = "$OR\lora"; $NIMG = 3
  New-Item -ItemType Directory -Force "$OR\in" | Out-Null
  foreach ($k in @($SETS.Keys)) { $d = "$OR\in\$k"; New-Item -ItemType Directory -Force $d | Out-Null
    Get-ChildItem "$($SETS[$k])\*.png" | Sort-Object Name | Select-Object -First 3 | Copy-Item -Destination $d -Force; $SETS[$k] = $d }
} else {
  $STEPS = 4000; $SAVE = 500; $EVAL_AT = @(2000, 4000); $OR = $P5; $NIMG = 0
  $wfree = (Get-PSDrive W).Free / 1GB
  $LR = if ($wfree -ge 15) { "$P5\lora" } else { "F:\RGB2Thermal_P5\lora" }
}
$PR = "$OR\runs"; $RES = "$OR\results"; $LOG = "$OR\logs"; $PH = "$LOG\weekend_phases.txt"; $STATUS = "$OR\weekend_status.json"
New-Item -ItemType Directory -Force $PR, $RES, $LOG, $LR | Out-Null
$RUNS = [ordered]@{
  S1 = @{ tag = "S1_night_r16_o0";   train = "$P5\C1\train_night"; offset = "0" }
  S2 = @{ tag = "S2_night_r16_o0.1"; train = "$P5\C1\train_night"; offset = "0.1" }
  S3 = @{ tag = "S3_day_r16_o0";     train = "$P5\C1\train_day";   offset = "0" } }

function Mark($m) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Write-Host $l; Add-Content -Encoding UTF8 $PH $l }
function Browsers { $b = @(Get-Process chrome, msedge, firefox, brave, opera, vivaldi -ErrorAction SilentlyContinue)
  if ($b.Count) { ($b | Group-Object Name | ForEach-Object { "$($_.Name)x$($_.Count)" }) -join "," } else { "none" } }
function Warn-Browser($where) { $br = Browsers; if ($br -ne "none") { Mark "WARN browser running before $where ($br) - continuing (warn-only rule)" } }
function Run-Py([string[]]$a, $log, $cwd = $KIT) {
  Add-Content -Encoding UTF8 $log "`n===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $($a -join ' ')"
  $o = $ErrorActionPreference; $ErrorActionPreference = "Continue"; Push-Location $cwd
  try { & $PY_T @a 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $log; $rc = $LASTEXITCODE } finally { Pop-Location; $ErrorActionPreference = $o }
  Add-Content -Encoding UTF8 $log "===== exit=$rc $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
  if ($rc -ne 0) { throw "exit $rc -> $log" } }
function Count-Png($d) { if (Test-Path $d) { @(Get-ChildItem "$d\*.png" -File).Count } else { 0 } }
function Status($k, $v) { $s = @{}; if (Test-Path $STATUS) { (Get-Content $STATUS -Raw | ConvertFrom-Json).PSObject.Properties | ForEach-Object { $s[$_.Name] = $_.Value } }
  $s[$k] = $v; $s["updated"] = (Get-Date -Format s); $s | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 $STATUS }
function TestLog($set, $purpose, $outputs) {
  if ($DryRun) { Mark "(dry-run) test touch not logged: $set - $purpose"; return }
  Add-Content -Encoding UTF8 "$P5\TEST_LOG.md" ("| W-{0} | {1} | **{2}** | run_weekend {3} | {4} | có | **Không**: cấu hình chọn trên val30 trước khi chạy test, không chọn gì dựa trên số test |" -f
    (Get-Date -Format 'MMddHHmm'), (Get-Date -Format 'yyyy-MM-dd HH:mm'), $set, $purpose, $outputs) }
function Infer($name, $set, $out, [string[]]$extra) {
  $n = Count-Png $SETS[$set]
  if ((Count-Png $out) -ge $n) { return }
  Warn-Browser $name; Mark "start infer $name ($set, $n img)"
  Run-Py (@("$KIT\thera_infer_lora.py", "--rgb-dir", $SETS[$set], "--output-dir", $out, "--reference-cache", $NIGHT, "--seed", "42", "--skip-existing") + $extra) "$LOG\weekend_infer.log"
  $t = @(Import-Csv "$out\_timing.csv" -Header n, s, m)
  Mark ("end   infer ${name}: {0}/{1}, {2:N1} s/img, torch peak {3} MiB" -f (Count-Png $out), $n, ($t | % { [double]$_.s } | Measure-Object -Average).Average, ($t | % { [int]$_.m } | Measure-Object -Maximum).Maximum) }
function Eval([string[]]$preds, [string[]]$pairs, $set, $out, [string[]]$extra = @()) {
  $g = @{ val30 = @("--gt", "$P5\C1\val30_night\ir_all", "--rgb", "$P5\C1\val30_night\rgb_all")
          night152 = @("--gt", "$MS\ir_all", "--rgb", "$MS\rgb_all", "--manifest", "$MS\manifest_night152.json")
          day30 = @("--gt", "$MS\ir_all", "--rgb", "$MS\rgb_all", "--manifest", "$MS\manifest_day30.json")
          flir20 = @("--gt", "$ROOT\C1\flir20\ir_all", "--rgb", "$ROOT\C1\flir20\rgb_all", "--manifest", "$ROOT\C1\flir20\manifest_c1.json") }[$set]
  if ($DryRun) { $g += @("--names-dir", $SETS[$set]) }
  Warn-Browser "eval $out"; Mark "start eval -> $out"
  Run-Py (@("$KIT\diag_eval_v2.py") + $g + $preds + $pairs + $extra + @("--device", "cuda", "--out", $out)) "$LOG\weekend_eval.log" $ROOT
  Mark "end   eval -> $out" }
function Pick($cands) {   # cands: list of @{name; pearson; hot_frac}; rule: max pearson, |Δ| < 0.005 -> higher hot_frac
  $s = @($cands | Sort-Object { -[double]$_.pearson }); $b = $s[0]
  foreach ($c in $s[1..($s.Count - 1)]) { if ($c -and ([double]$b.pearson - [double]$c.pearson) -lt 0.005 -and [double]$c.hot_frac -gt [double]$b.hot_frac) { $b = $c } }
  $b }
function Base-Dk($set) { @{ val30 = "$P5\runs\thera_NIGHT_darkinit_val30N_s42"; night152 = "$P5\runs\thera_NIGHT_darkinit_night152_s42" }[$set] }

function Train-Run($key) {
  $R = $RUNS[$key]; $tag = $R.tag; $D = "$LR\lora_$tag"; $ev = "$RES\val30_lora_$tag"
  foreach ($seg in $EVAL_AT) {
    $ck = "$D\step_$("{0:D4}" -f $seg).pt"
    if (!(Test-Path $ck)) {
      Warn-Browser "train $tag ->$seg"; Mark "start train $tag ->$seg (offset $($R.offset), data $($R.train))"
      $a = @("$KIT\train_thera_lora.py", "--train", $R.train, "--out", $D, "--steps", "$STEPS", "--stop-at", "$seg", "--save-every", "$SAVE",
             "--val-every", "$SAVE", "--noise-offset", $R.offset)
      Run-Py $a "$LOG\weekend_train_$tag.log"
      $S = Get-Content "$D\run_summary.json" -Raw | ConvertFrom-Json
      Mark ("end   train $tag ->${seg}: {0:N2} s/step, torch reserved peak {1:N0} MiB, loss first/last50 {2:N4}/{3:N4}" -f $S.s_per_step_mean_excl_first, $S.reserved_peak_MiB, $S.loss_mse_first50, $S.loss_mse_last50)
      if ($S.reserved_peak_MiB -gt $LIMIT_MIB) { Mark "WARN torch reserved peak $($S.reserved_peak_MiB) MiB > $LIMIT_MIB" }
      Status "train_$key" @{ step = $S.step; s_per_step = $S.s_per_step_mean_excl_first; reserved_peak_MiB = $S.reserved_peak_MiB; dir = $D }
    }
    Infer "$tag s$seg darkinit" "val30" "$PR\thera_lora_${tag}_s$("{0:D4}" -f $seg)_dk_val30N_s42" @("--lora", $ck, "--init-mean", $ZN)
  }
  $last = $EVAL_AT[-1]; $lt = "{0:D4}" -f $last
  Infer "$tag s$last standard-init" "val30" "$PR\thera_lora_${tag}_s${lt}_std_val30N_s42" @("--lora", "$D\step_$lt.pt")
  if (!(Test-Path "$ev\summary.json")) {
    $preds = @("--pred", "TherA_NIGHT=$P5\runs\thera_NIGHT_val30N_s42", "--pred", "TherA_NIGHT_darkinit=$(Base-Dk 'val30')"); $pairs = @()
    foreach ($seg in $EVAL_AT) { $st = "{0:D4}" -f $seg; $preds += @("--pred", "LoRA_s${st}_dk=$PR\thera_lora_${tag}_s${st}_dk_val30N_s42"); $pairs += @("--pair", "LoRA_s${st}_dk:TherA_NIGHT_darkinit") }
    $preds += @("--pred", "LoRA_s${lt}_std=$PR\thera_lora_${tag}_s${lt}_std_val30N_s42")
    $pairs += @("--pair", "LoRA_s${lt}_std:TherA_NIGHT", "--pair", "LoRA_s${lt}_dk:LoRA_s${lt}_std")
    Eval $preds $pairs "val30" $ev
  }
  $S = Get-Content "$ev\summary.json" -Raw | ConvertFrom-Json
  $c = foreach ($seg in $EVAL_AT) { $st = "{0:D4}" -f $seg; $m = $S.models."LoRA_s${st}_dk"
    @{ name = "step_$st"; step = $seg; pearson = $m.pearson[0]; hot_frac = $m.hot_frac[0]; dists = $m.dists[0]; mef1_stretch = $m.mef1_stretch[0]; mean_int = $m.mean_int[0] } }
  $b = Pick $c
  $best = [ordered]@{ run = $key; tag = $tag; rule = "val30 dark init: max pearson; |dpearson|<0.005 -> higher hot_frac"; best = $b.name
                      ckpt = "$D\$($b.name).pt"; candidates = $c; base_darkinit = @{ pearson = $S.models.TherA_NIGHT_darkinit.pearson[0]; hot_frac = $S.models.TherA_NIGHT_darkinit.hot_frac[0] } }
  $best | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 "$D\best.json"
  Mark ("$tag best = $($b.name) (val30 dk pearson {0:N3}, hot_frac {1:N3})" -f $b.pearson, $b.hot_frac)
  Status "best_$key" $best }
function Best($key) { Get-Content "$LR\lora_$($RUNS[$key].tag)\best.json" -Raw | ConvertFrom-Json }
function Overall-Best { $c = foreach ($k in $RUNS.Keys) { $b = Best $k; $x = $b.candidates | Where-Object { $_.name -eq $b.best }
    @{ name = $k; pearson = $x.pearson; hot_frac = $x.hot_frac } }
  (Pick $c).name }

if ($NotBefore) { $nb = [datetime]::Parse($NotBefore); Mark "waiting until $nb (NotBefore)"; while ((Get-Date) -lt $nb) { Start-Sleep 60 } }
$free = @{ W = [math]::Round((Get-PSDrive W).Free / 1GB, 1); F = [math]::Round((Get-PSDrive F).Free / 1GB, 1) }
$stamp = Get-Date -Format "yyyyMMdd_HHmmss"; $GPUCSV = "$LOG\gpu_weekend_$stamp.csv"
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
    Start-Sleep 5
  }
}
Mark "weekend begin stage=$Stage dry=$DryRun | lora root $LR | free W $($free.W) GB, F $($free.F) GB | gpu log $GPUCSV | browsers: $(Browsers)"
Status "config" @{ dry = [bool]$DryRun; lora_root = $LR; steps = $STEPS; eval_at = $EVAL_AT; free_GB = $free; gpu_log = $GPUCSV }
try {
  if (-not $DryRun -and $free.W -lt 15 -and $free.F -lt 15) { throw "disk: < 15 GB free on both W: and F:" }
  foreach ($k in $RUNS.Keys) { if ($Stage -in "all", $k) { Status "stage" $k; Train-Run $k } }
  # ---------------- S4 night152 REPORT
  if ($Stage -in "all", "S4") {
    Status "stage" "S4"; $runs4 = [ordered]@{}
    foreach ($k in $RUNS.Keys) { $b = Best $k; $o = "$PR\thera_lora_$($RUNS[$k].tag)_$($b.best)_dk_night152_s42"
      Infer "$k best $($b.best) darkinit" "night152" $o @("--lora", $b.ckpt, "--init-mean", $ZN); $runs4["${k}_dk"] = $o }
    $b1 = Best "S1"; $o = "$PR\thera_lora_$($RUNS.S1.tag)_$($b1.best)_std_night152_s42"
    Infer "S1 best $($b1.best) standard-init" "night152" $o @("--lora", $b1.ckpt); $runs4["S1_std"] = $o
    if (!(Test-Path "$RES\night152_lora\summary.json")) {
      $preds = @("--pred", "ThermalGen=$ROOT\runs\thermalgen_L2e20_msrsN_s42", "--pred", "TherA_NIGHT=$ROOT\runs\thera_matched_msrs_s42",
                 "--pred", "TherA_NIGHT_darkinit=$(Base-Dk 'night152')")
      foreach ($k in $runs4.Keys) { $preds += @("--pred", "LoRA_$k=$($runs4[$k])") }
      $pairs = @("--pair", "LoRA_S1_dk:TherA_NIGHT_darkinit", "--pair", "LoRA_S2_dk:TherA_NIGHT_darkinit", "--pair", "LoRA_S3_dk:TherA_NIGHT_darkinit",
                 "--pair", "LoRA_S1_std:TherA_NIGHT", "--pair", "LoRA_S1_dk:LoRA_S1_std", "--pair", "LoRA_S2_dk:LoRA_S1_dk", "--pair", "LoRA_S1_dk:LoRA_S3_dk",
                 "--pair", "LoRA_S1_dk:ThermalGen", "--pair", "LoRA_S2_dk:ThermalGen", "--pair", "LoRA_S3_dk:ThermalGen")
      Eval $preds $pairs "night152" "$RES\night152_lora"
      TestLog "night152 = report" "S4: best ckpt (val30 rule) of S1/S2/S3 with dark init + S1 standard init; eval vs ThermalGen, TherA NIGHT (std/dk)" "MỚI: 4 run LoRA; CŨ: ThermalGen, TherA NIGHT, TherA NIGHT darkinit -> results\night152_lora"
    }
  }
  # ---------------- S5 fusion with the best LoRA guide
  if ($Stage -in "all", "S5") {
    Status "stage" "S5"; $ob = Overall-Best; $b = Best $ob
    $guide = "$PR\thera_lora_$($RUNS[$ob].tag)_$($b.best)_dk_night152_s42"
    Mark "S5 guide = $ob $($b.best) (val30 rule) -> $guide"; Status "overall_best" @{ run = $ob; ckpt = $b.ckpt; guide = $guide }
    if (!(Test-Path "$RES\fusion_night152_lora_best_256\summary.json")) {
      $fa = @("-ExecutionPolicy", "Bypass", "-File", "$KIT\run_fusion_darkinit152.ps1", "-Guide", $guide, "-Tag", "night152_lora_best",
              "-OldF4", "$P5\fusion\night152_darkinit\F4", "-OldF4Name", "F4_guideDarkinit", "-OutRoot", $OR, "-NamesDir", $SETS.night152)
      Mark "start S5 fusion (CPU)"; & powershell @fa *>> "$LOG\weekend_fusion.log"; if ($LASTEXITCODE) { throw "fusion exit $LASTEXITCODE" }; Mark "end   S5 fusion"
      TestLog "night152 = report" "S5: fusion F0/F2/F4 (selected_params.json unchanged), guide = best LoRA $ob dark init" "MỚI: fusion\night152_lora_best -> results\fusion_night152_lora_best_{480,256}"
    }
  }
  # ---------------- S6 generalisation day30 / flir20
  if ($Stage -in "all", "S6") {
    Status "stage" "S6"; $ob = Overall-Best; $b = Best $ob; $t6 = "$($RUNS[$ob].tag)_$($b.best)"
    if (!(Test-Path $ZDAY)) { Mark "compute z̄ train_day"; Run-Py @("$KIT\latent_mean.py", "--ir-dir", "$P5\C1\train_day\ir_all", "--out", $ZDAY) "$LOG\weekend_zbar.log" }
    if (!(Test-Path $ZFL) -and (Test-Path "$FA\align_train.txt")) { Mark "compute z̄ FLIR train"
      Run-Py @("$KIT\latent_mean.py", "--list", "$FA\align_train.txt", "--img-dir", "$FA\JPEGImages", "--suffix", ".jpeg", "--center-square", "--out", $ZFL) "$LOG\weekend_zbar.log" }
    # day30
    $iD = @("--init-mean", $ZDAY); $bD = "$PR\thera_base_NIGHT_dkday_day30_s42"; $lD = "$PR\thera_lora_${t6}_dkday_day30_s42"
    Infer "S6 base darkinit(day) day30" "day30" $bD $iD; Infer "S6 $ob LoRA darkinit(day) day30" "day30" $lD (@("--lora", $b.ckpt) + $iD)
    if (!(Test-Path "$RES\day30_lora\summary.json")) {
      Eval @("--pred", "ThermalGen=$ROOT\runs\thermalgen_L2e20_msrsD30_s42", "--pred", "TherA_SUNNY_std=$ROOT\runs\thera_SUNNY_msrsD30_s42",
             "--pred", "TherA_NIGHT_dkday=$bD", "--pred", "LoRA_best_dkday=$lD") @("--pair", "LoRA_best_dkday:TherA_NIGHT_dkday", "--pair", "LoRA_best_dkday:ThermalGen") "day30" "$RES\day30_lora"
      TestLog "day30 (MSRS test day)" "S6: best LoRA $ob vs TherA base, both NIGHT palette + dark init z̄ train_day" "MỚI: 2 run -> results\day30_lora" }
    # flir20
    if (Test-Path $ZFL) { $iF = @("--init-mean", $ZFL); $mode = "dkflir" } else { $iF = @(); $mode = "std"; Mark "S6 flir20: no FLIR train z̄ -> standard init for both (logged)" }
    $bF = "$PR\thera_base_NIGHT_${mode}_flir20_s42"; $lF = "$PR\thera_lora_${t6}_${mode}_flir20_s42"
    Infer "S6 base $mode flir20" "flir20" $bF $iF; Infer "S6 $ob LoRA $mode flir20" "flir20" $lF (@("--lora", $b.ckpt) + $iF)
    if (!(Test-Path "$RES\flir20_lora\summary.json")) {
      Eval @("--pred", "TherA_NIGHT_$mode=$bF", "--pred", "LoRA_best_$mode=$lF") @("--pair", "LoRA_best_${mode}:TherA_NIGHT_$mode") "flir20" "$RES\flir20_lora"
      TestLog "flir20 (FLIR val)" "S6: best LoRA $ob vs TherA base, NIGHT palette, init = $mode" "MỚI: 2 run -> results\flir20_lora" }
    Status "s6" @{ best = $ob; flir_init = $mode }
  }
  # ---------------- S7 package
  if ($Stage -in "all", "S7") {
    Status "stage" "S7"; Mark "start S7 package"
    $pa = @("$KIT\pack_weekend.py", "--root", $OR, "--lora-root", $LR, "--zip", $(if ($DryRun) { "$OR\handoff_P5_weekend_dry.zip" } else { "$ROOT\handoff_P5_weekend.zip" }))
    Run-Py $pa "$LOG\weekend_pack.log"; Mark "end   S7 package"
  }
  Status "stage" "DONE"; Mark "weekend DONE stage=$Stage"
} catch { Mark "ERROR: $_"; Status "error" "$_"; $global:Err = $true }
finally { Stop-Job $mon; Remove-Job $mon; Mark "weekend end" }
if ($global:Err) { exit 1 }
