# P6 queue (session-based, hard stop). Stages run in the given order; each stage has a .DONE marker -> resumable.
#   powershell -ExecutionPolicy Bypass -File run_p6.ps1 -Until "2026-11-12T08:30" -Stages "B0,E1"
#   Stages: SMOKE (6b + 6c), or a run id from $RUNS (B0, E1, E2, E3a, E3b, E4, E5, E6, E7).
# Train in 1000-step segments (train_thera_lora_v2.py --stop-at), then in SEPARATE processes (train process has exited):
#   monitor every 1000 steps (val12, DDIM50, dark init, UNet fp16) -> monitor.csv + samples\step_XXXX.png
#   select at every 2000 steps + last step (val30, DDIM100, CFG 3.5/1.5, dark init, fp32 = protocol) -> select.csv;
#   at the last step also the EMA weights. Rule (p6_post.py pick): max pearson; |d| < 0.005 -> higher hot_frac.
#   E7 (zt-snr + v-pred): generation with thera_infer_lora --e7 (standard init, guidance rescale 0.7), no dark init.
# Deadline: no train segment / generation is started that cannot finish; train stops at the nearest 500-step checkpoint,
#   generation stops after the current image (--deadline, resume with --skip-existing). At the end: pack (report + zip).
# Background GPU monitor (5 s): total used (nvidia-smi) + per-python dedicated/shared; status.json every 5 min.
# Browser = warning only. Never two GPU python jobs at once (strictly sequential calls).
param([Parameter(Mandatory = $true)][string]$Until, [string]$Stages = "B0,E1", [switch]$NoPack, [int]$ReserveMin = 6)
$ErrorActionPreference = "Stop"; $env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $THERA = "$ROOT\TherA"; $P5 = "$ROOT\P5"; $P6 = "$ROOT\P6"
$PY_T = "$THERA\.venv\Scripts\python.exe"; $PY_V = "F:\RGB2Thermal_P5\vlm_venv\Scripts\python.exe"
$NIGHT = "$THERA\weights\palettes\NIGHT.pt"; $ZN = "$P5\core_sanity\overfit\train_night_latent_mean.pt"
$V30 = "$P5\C1\val30_night"; $V12 = "$P6\val12"; $LOG = "$P6\logs"; $PH = "$LOG\p6_phases.txt"; $STATUS = "$P6\status.json"
$CUR = "$LOG\current.json"; $WARNF = "$LOG\warnings.txt"; $GATE_MIB = 7885   # 7.7 GiB total (nvidia-smi memory.used)
$UNTIL_DT = [datetime]::ParseExact($Until, "yyyy-MM-ddTHH:mm", $null); $STOP = $UNTIL_DT.AddMinutes(-$ReserveMin)
New-Item -ItemType Directory -Force $LOG, "$P6\runs" | Out-Null
$NIGHT_PROMPT = "How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects"
# ---------------------------------------------------------------- run registry (B0 = see P6\B0_DEFINITION.md)
$RUNS = [ordered]@{
  B0  = @{ idea = "baseline (P5 S1 config = trainer v1 defaults)"; steps = 8000; args = @() }
  E1  = @{ idea = "min-SNR weighting gamma 5"; steps = 4000; args = @("--min-snr-gamma", "5") }
  E2  = @{ idea = "DoRA"; steps = 4000; args = @("--use-dora") }
  E3a = @{ idea = "lr 5e-5"; steps = 4000; args = @("--lr", "5e-5") }
  E3b = @{ idea = "lr 2e-4"; steps = 4000; args = @("--lr", "2e-4") }
  E4  = @{ idea = "rank 32 / alpha 32"; steps = 4000; args = @("--lora-rank", "32", "--lora-alpha", "32") }
  E5  = @{ idea = "input perturbation 0.1"; steps = 4000; args = @("--input-perturbation", "0.1") }
  E6  = @{ idea = "per-image VLM cache (night prompt) instead of palette"; steps = 4000; args = @("--cond-cache-dir", "$P6\vlm_cache\train_night") ; cache = "$P5\vlm_cache\night" }
  E7  = @{ idea = "zero-terminal-SNR + v-prediction + LoRA on convs"; steps = 4000; args = @("--zt-snr", "--prediction-type", "v_prediction", "--lora-conv"); e7 = $true }
}
function Diff-B0($id) { if ($id -eq "B0") { "-" } else { ($RUNS[$id].args -join " ") + $(if ($RUNS[$id].steps -ne 8000) { " | steps $($RUNS[$id].steps)" } else { "" }) } }

function Mark($m) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Write-Host $l; Add-Content -Encoding UTF8 $PH $l }
function Warn($m) { Mark "WARN $m"; Add-Content -Encoding UTF8 $WARNF "$(Get-Date -Format s) $m" }
function Browsers { $b = @(Get-Process chrome, msedge, firefox, brave, opera, vivaldi -ErrorAction SilentlyContinue)
  if ($b.Count) { ($b | Group-Object Name | ForEach-Object { "$($_.Name)x$($_.Count)" }) -join "," } else { "none" } }
function Warn-Browser($where) { $br = Browsers; if ($br -ne "none") { Mark "WARN browser running before $where ($br) - continuing (warn-only rule)" } }
function GpuUsed { [int]((& nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits) -replace " ", "") }
function Cur($stage, $phase, $extra = @{}) { $o = @{ stage = $stage; phase = $phase; since = (Get-Date -Format s); until = $Until } + $extra
  $o | ConvertTo-Json -Depth 4 | Set-Content -Encoding UTF8 $CUR }
function Run-Py([string]$py, [string[]]$a, $log, $cwd = $KIT) {
  $pre = GpuUsed; if ($pre -gt 2600) { Warn "GPU already uses $pre MiB before $($a[0]) (other process?)" }
  Add-Content -Encoding UTF8 $log "`n===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $($a -join ' ')"
  $o = $ErrorActionPreference; $ErrorActionPreference = "Continue"; Push-Location $cwd
  try { & $py @a 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $log; $rc = $LASTEXITCODE } finally { Pop-Location; $ErrorActionPreference = $o }
  Add-Content -Encoding UTF8 $log "===== exit=$rc $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
  if ($rc -ne 0) { throw "exit $rc -> $log" } }
function Count-Png($d) { if (Test-Path $d) { @(Get-ChildItem "$d\*.png" -File).Count } else { 0 } }
function Left-Sec { ($STOP - (Get-Date)).TotalSeconds }
function Last-Ckpt($ck) { if (!(Test-Path $ck)) { return 0 }
  $s = @(Get-ChildItem "$ck\step_*.pt" | Where-Object { $_.Name -match '^step_(\d+)\.pt$' } | ForEach-Object { [int]$matches[1] })
  if ($s.Count) { ($s | Measure-Object -Maximum).Maximum } else { 0 } }
function Sps($R) { if (Test-Path "$R\run_summary.json") { $x = (Get-Content "$R\run_summary.json" -Raw | ConvertFrom-Json).s_per_step_mean_excl_first; if ($x) { return [double]$x } }; 1.32 }
# measured durations (s), refined from the logs as the queue runs
$EST = @{ load = 70; val = 45; mon = 260; sel = 1050; img_sel = 30.5; img_mon = 9 }

# ---------------------------------------------------------------- generation + eval
function Gen($id, $ck, $outd, [string]$mode) {   # mode: mon | sel
  $R = $RUNS[$id]; $a = @("$KIT\thera_infer_lora.py", "--output-dir", $outd, "--lora", $ck, "--seed", "42", "--skip-existing", "--deadline", $STOP.ToString("yyyy-MM-ddTHH:mm"))
  if ($R.cache) { $a += @("--cache-dir", $R.cache) } else { $a += @("--reference-cache", $NIGHT) }
  if ($R.e7) { $a += @("--e7") } else { $a += @("--init-mean", $ZN) }
  if ($mode -eq "mon") { $a += @("--rgb-dir", "$V12\rgb_all", "--num-steps", "50", "--unet-fp16") } else { $a += @("--rgb-dir", "$V30\rgb_all", "--num-steps", "100") }
  Warn-Browser "gen $id $mode"; $t0 = Get-Date; Mark "start gen $id $mode $(Split-Path $ck -Leaf) -> $outd"
  $env:P6_PHASE = "gen"; Run-Py $PY_T $a "$LOG\${id}_gen.log"; $env:P6_PHASE = ""
  $n = Count-Png $outd; Mark ("end   gen $id ${mode}: {0} img, {1:N0} s" -f $n, ((Get-Date) - $t0).TotalSeconds) }
function Eval-Set($id, $pred, $evald, [string]$mode, [string]$ref = "") {
  $a = @("$KIT\diag_eval_v2.py", "--gt", "$V30\ir_all", "--rgb", "$V30\rgb_all", "--pred", "LoRA=$pred", "--out", $evald, "--device", "cuda")
  if ($mode -eq "mon") { $a += @("--names-dir", "$V12\rgb_all", "--no-kid", "--no-baselines") }
  else { $a += @("--pred", "TherA_NIGHT_darkinit=$P5\runs\thera_NIGHT_darkinit_val30N_s42", "--pair", "LoRA:TherA_NIGHT_darkinit") }
  Mark "start eval $id $mode -> $evald"; Run-Py $PY_T $a "$LOG\${id}_eval.log" $ROOT; Mark "end   eval $id $mode" }
function Monitor($id, $D, $step) {
  $st = "{0:D4}" -f $step; $mk = "$D\.mon_$st.DONE"; if (Test-Path $mk) { return $true }
  if ((Left-Sec) -lt ($EST.load + 12 * $EST.img_mon + 60)) { Mark "skip monitor $id $st (deadline)"; return $false }
  Cur $id "monitor" @{ step = $step }
  $g = "$D\gen\monitor_$st"; Gen $id "$D\ckpt\step_$st.pt" $g "mon"
  if ((Count-Png $g) -lt 12) { Mark "monitor $id $st incomplete (deadline)"; return $false }
  $e = "$D\eval\monitor_$st"; Eval-Set $id $g $e "mon"
  Run-Py $PY_T @("$KIT\p6_post.py", "monitor", "--run", $D, "--step", "$step", "--pred", $g, "--eval", $e, "--tag", "lora") "$LOG\${id}_post.log"
  New-Item -ItemType File -Force $mk | Out-Null; return $true }
function Select-Ck($id, $D, $step, [string]$w = "lora") {
  $st = "{0:D4}" -f $step; $suf = if ($w -eq "ema") { "_ema" } else { "" }; $mk = "$D\.sel_$st$suf.DONE"; if (Test-Path $mk) { return $true }
  $g = "$D\gen\select_$st$suf"; $need = (30 - (Count-Png $g)) * $EST.img_sel + $EST.load + 120
  if ((Left-Sec) -lt [math]::Min($need, $EST.load + 2 * $EST.img_sel)) { Mark "skip select $id $st$suf (deadline)"; return $false }
  Cur $id "select" @{ step = $step; weights = $w }
  Gen $id "$D\ckpt\step_$st$suf.pt" $g "sel"
  if ((Count-Png $g) -lt 30) { Mark "select $id $st$suf incomplete ($((Count-Png $g))/30, deadline) - resume next session"; return $false }
  $e = "$D\eval\select_$st$suf"; Eval-Set $id $g $e "sel"
  Run-Py $PY_T @("$KIT\p6_post.py", "select", "--run", $D, "--step", "$step", "--pred", $g, "--eval", $e, "--tag", $w) "$LOG\${id}_post.log"
  New-Item -ItemType File -Force $mk | Out-Null; return $true }

# ---------------------------------------------------------------- one training run
function Train-Run($id) {
  $R = $RUNS[$id]; $D = "$P6\runs\$id"; $S = $R.steps; New-Item -ItemType Directory -Force $D | Out-Null
  if (Test-Path "$D\.DONE") { Mark "$id already DONE"; return $true }
  for ($tg = 1000; $tg -le $S; $tg += 1000) {
    $cstep = Last-Ckpt "$D\ckpt"
    if ($cstep -lt $tg) {
      $sps = Sps $D; $left = (Left-Sec) - $EST.load
      $fit = [math]::Floor(($left / ($sps + $EST.val / 250.0)) / 500) * 500
      $to = [math]::Min($tg, $cstep + $fit)
      if ($to -le $cstep) { Mark "deadline: $id stays at step $cstep (no 500-step segment fits, $([int](Left-Sec)) s left)"; return $false }
      Warn-Browser "train $id"; Cur $id "train" @{ from = $cstep; to = $to; steps = $S; s_per_step = $sps }
      Mark "start train $id $cstep->$to / $S ($($R.args -join ' '))"
      $a = @("$KIT\train_thera_lora_v2.py", "--out", $D, "--ckpt-subdir", "ckpt", "--steps", "$S", "--stop-at", "$to", "--run-id", $id, "--idea", $R.idea) + $R.args
      $env:P6_PHASE = "train"; Run-Py $PY_T $a "$LOG\${id}_train.log"; $env:P6_PHASE = ""
      $sm = Get-Content "$D\run_summary.json" -Raw | ConvertFrom-Json
      Mark ("end   train $id ->${to}: {0:N3} s/step, torch reserved {1:N0} MiB, gpu used max {2:N0} MiB, loss first/last50 {3:N4}/{4:N4}" -f $sm.s_per_step_mean_excl_first, $sm.reserved_peak_MiB, $sm.gpu_used_max_MiB, $sm.loss_first50, $sm.loss_last50)
      if ($sm.gpu_used_max_MiB -gt $GATE_MIB) { Warn "$id train: total GPU $($sm.gpu_used_max_MiB) MiB > gate $GATE_MIB" }
      if ($to -lt $tg) { Mark "deadline: $id stopped at checkpoint $to"; Monitor $id $D $to | Out-Null; return $false }
    }
    if (-not (Monitor $id $D $tg)) { return $false }
    if (($tg % 2000) -eq 0 -or $tg -eq $S) { if (-not (Select-Ck $id $D $tg "lora")) { return $false } }
  }
  if (-not (Select-Ck $id $D $S "ema")) { return $false }
  Run-Py $PY_T @("$KIT\p6_post.py", "pick", "--run", $D) "$LOG\${id}_post.log"
  $b = Get-Content "$D\best.json" -Raw | ConvertFrom-Json
  Mark ("$id best = step {0} {1} (val30 pearson {2:N4}, hot_frac {3:N4})" -f $b.best_step, $b.best_weights, $b.pearson, $b.hot_frac)
  New-Item -ItemType File -Force "$D\.DONE" | Out-Null; return $true }

# ---------------------------------------------------------------- SMOKE (6b + 6c)
function Smoke {
  $SD = "$P6\smoke"; New-Item -ItemType Directory -Force $SD | Out-Null
  if (Test-Path "$SD\.DONE") { Mark "SMOKE already DONE"; return $true }
  # E6 caches: 8 train_night images, vlm_venv 4-bit, night prompt of 2c
  $C8 = "$P6\vlm_cache\train_night"
  if (@(Get-ChildItem "$C8\*.pt" -ErrorAction SilentlyContinue).Count -lt 8) {
    Cur "SMOKE" "vlm_extract"; Mark "start E6 VLM extract (8 train_night images)"; $env:P6_PHASE = "gen"
    try { Run-Py $PY_V @("$KIT\extract_vlm_cache.py", "--images", "$P5\C1\train_night\rgb_all", "--out", $C8, "--prompt", $NIGHT_PROMPT, "--limit", "8") "$LOG\smoke_E6_extract.log"; Mark "end   E6 VLM extract" }
    catch { Warn "E6 extract failed: $_" }
    $env:P6_PHASE = "" }
  foreach ($id in @("B0", "E1", "E2", "E3a", "E3b", "E4", "E5", "E6", "E7")) {
    $R = $RUNS[$id]; $D = "$SD\$id"; if (Test-Path "$D\.DONE") { continue }
    New-Item -ItemType Directory -Force $D | Out-Null; Cur "SMOKE" "smoke $id"
    $t0 = Get-Date; Add-Content -Encoding UTF8 "$SD\windows.csv" "$id,train,$($t0.ToString('s')),"
    try {
      $a = @("$KIT\train_thera_lora_v2.py", "--out", $D, "--ckpt-subdir", "ckpt", "--steps", "$($R.steps)", "--stop-at", "50", "--val-every", "50", "--run-id", "smoke_$id", "--no-tb") + $R.args
      $env:P6_PHASE = "train"; Mark "start smoke train $id"; Run-Py $PY_T $a "$LOG\smoke_train.log"; $env:P6_PHASE = ""
      $t1 = Get-Date; Add-Content -Encoding UTF8 "$SD\windows.csv" "$id,train_end,$($t1.ToString('s')),"
      $g = "$D\gen_val12"; Gen $id "$D\ckpt\step_0050.pt" $g "mon"
      $t2 = Get-Date; Add-Content -Encoding UTF8 "$SD\windows.csv" "$id,gen_end,$($t2.ToString('s')),"
      Eval-Set $id $g "$D\eval_val12" "mon"
      Run-Py $PY_T @("$KIT\p6_post.py", "monitor", "--run", $D, "--step", "50", "--pred", $g, "--eval", "$D\eval_val12", "--tag", "smoke") "$LOG\smoke_post.log"
      if ($id -eq "E7") {   # 6c: 3 val30 images with the E7 inference (fp32, DDIM100, CFG 3.5/1.5, standard init, rescale 0.7)
        $n3 = "$SD\E7_c_names.txt"; (Get-ChildItem "$V30\rgb_all\*.png" | Sort-Object Name | Select-Object -First 3 | ForEach-Object Name) -join "`n" | Set-Content -Encoding ASCII $n3
        $env:P6_PHASE = "gen"
        Run-Py $PY_T @("$KIT\thera_infer_lora.py", "--rgb-dir", "$V30\rgb_all", "--output-dir", "$D\c_val30", "--lora", "$D\ckpt\step_0050.pt", "--reference-cache", $NIGHT, "--seed", "42", "--e7", "--names", $n3) "$LOG\smoke_E7c.log"
        $env:P6_PHASE = ""; Add-Content -Encoding UTF8 "$SD\windows.csv" "$id,c_end,$((Get-Date).ToString('s')),"
      }
      New-Item -ItemType File -Force "$D\.DONE" | Out-Null; Mark "end   smoke $id"
    } catch { $env:P6_PHASE = ""; Warn "smoke $id FAILED: $_"; Set-Content -Encoding UTF8 "$D\FAILED.txt" "$_" }
  }
  Run-Py $PY_T @("$KIT\p6_smoke_summary.py", "--smoke", $SD, "--gpu-log", $GPUCSV) "$LOG\smoke_post.log"
  $g = Get-Content "$SD\smoke_gate.json" -Raw | ConvertFrom-Json
  Mark "SMOKE gate: B0 $($g.B0_pass) | E7 c $($g.c_pass) | $($g.summary)"
  New-Item -ItemType File -Force "$SD\.DONE" | Out-Null
  return ($g.B0_pass -and $g.c_pass) }

# ---------------------------------------------------------------- background: GPU monitor + status every 5 min
$stamp = Get-Date -Format "yyyyMMdd_HHmmss"; $GPUCSV = "$LOG\gpu_p6_$stamp.csv"; $env:P6_GPU_LOG = $GPUCSV
$mon = Start-Job -ArgumentList $GPUCSV, $STATUS, $CUR, $WARNF, $P6, $Stages, $Until -ScriptBlock {
  param($csv, $status, $cur, $warnf, $P6, $stages, $until)
  "t,mem_used_MiB,util_pct,power_W,py_dedicated_MiB,py_shared_MiB" | Set-Content -Encoding UTF8 $csv
  $shStart = $null; $lastStatus = [datetime]::MinValue; $peak = 0; $peakSh = 0
  while ($true) {
    $q = (& nvidia-smi --query-gpu=memory.used,utilization.gpu,power.draw --format=csv,noheader,nounits) -replace " ", ""
    $used = [int]($q.Split(",")[0]); if ($used -gt $peak) { $peak = $used }
    $pids = @(Get-Process python -ErrorAction SilentlyContinue | ForEach-Object { "pid_$($_.Id)_" })
    $ded = 0; $sh = 0
    # Get-Counter costs ~1.2 s CPU and slowed training ~8% (measured in smoke): during TRAIN sample it every 60 s only;
    # every 5 s in all other phases (generation, eval, smoke)
    $phNow = ""; if (Test-Path $cur) { try { $phNow = (Get-Content $cur -Raw | ConvertFrom-Json).phase } catch { } }
    $doCounter = ($phNow -ne "train") -or (-not $lastCounter) -or (((Get-Date) - $lastCounter).TotalSeconds -ge 60)
    if ($pids.Count -and -not $doCounter) { "$(Get-Date -Format HH:mm:ss),$q,," | Add-Content -Encoding UTF8 $csv; Start-Sleep 5; continue }
    $lastCounter = Get-Date
    if ($pids.Count) {
      $cs = (Get-Counter '\GPU Process Memory(*)\Dedicated Usage', '\GPU Process Memory(*)\Shared Usage' -ErrorAction SilentlyContinue).CounterSamples
      foreach ($c in $cs) { foreach ($p in $pids) { if ($c.InstanceName.StartsWith($p)) {
        if ($c.Path -match "dedicated") { $ded += $c.CookedValue } else { $sh += $c.CookedValue } } } } }
    $shM = [int]($sh / 1MB); if ($shM -gt $peakSh) { $peakSh = $shM }
    "$(Get-Date -Format HH:mm:ss),$q,$([int]($ded/1MB)),$shM" | Add-Content -Encoding UTF8 $csv
    if ($shM -gt 128) { if (-not $shStart) { $shStart = Get-Date } elseif (((Get-Date) - $shStart).TotalSeconds -gt 120) {
        $ph = if (Test-Path $cur) { (Get-Content $cur -Raw | ConvertFrom-Json).phase } else { "?" }
        Add-Content -Encoding UTF8 $warnf "$(Get-Date -Format s) shared GPU memory $shM MiB > 128 MiB for > 2 min (phase $ph)"; $shStart = Get-Date } }
    else { $shStart = $null }
    if (((Get-Date) - $lastStatus).TotalSeconds -ge 300) {
      $lastStatus = Get-Date; $s = [ordered]@{ updated = (Get-Date -Format s); until = $until; stages = $stages }
      if (Test-Path $cur) { $c = Get-Content $cur -Raw | ConvertFrom-Json; $s.stage = $c.stage; $s.phase = $c.phase; $s.phase_info = $c }
      if ($s.stage -and (Test-Path "$P6\runs\$($s.stage)\train_log.csv")) {
        $last = Get-Content "$P6\runs\$($s.stage)\train_log.csv" -Tail 1; $f = $last.Split(",")
        $s.train_step = [int]$f[0]; $s.train_loss_raw = $f[1]; $s.s_per_step = $f[11]
        if ($c.phase -eq "train" -and $c.to) { $s.eta_segment_end = (Get-Date).AddSeconds(([int]$c.to - [int]$f[0]) * [double]$f[11]).ToString("s") } }
      $s.vram_total_now_MiB = $used; $s.vram_total_peak_MiB = $peak; $s.py_shared_now_MiB = $shM; $s.py_shared_peak_MiB = $peakSh
      $s.warnings = @(if (Test-Path $warnf) { Get-Content $warnf -Tail 10 } else { @() })
      $s.done = @(Get-ChildItem "$P6\runs\*\.DONE", "$P6\smoke\.DONE" -ErrorAction SilentlyContinue | ForEach-Object { Split-Path (Split-Path $_.FullName) -Leaf })
      $s | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 $status }
    Start-Sleep 5 } }

Mark "P6 queue begin | stages $Stages | until $Until (GPU work stops by $($STOP.ToString('HH:mm'))) | gpu log $GPUCSV | browsers: $(Browsers) | pid $PID"
Set-Content -Encoding UTF8 "$LOG\queue_pid.txt" "$PID"
$ok = $true
try {
  foreach ($st in ($Stages -split ",")) {
    $st = $st.Trim(); if (-not $st) { continue }
    if ((Left-Sec) -le 0) { Mark "deadline reached before stage $st"; break }
    if ($st -eq "SMOKE") { if (-not (Smoke)) { Warn "SMOKE gate failed (B0 or E7-c) -> STOP queue (see P6\smoke\smoke_gate.json)"; $ok = $false; break }; continue }
    if (-not $RUNS.Contains($st)) { Warn "unknown stage $st"; continue }
    if ($st -ne "B0" -and (Test-Path "$P6\smoke\smoke_gate.json")) {
      $g = Get-Content "$P6\smoke\smoke_gate.json" -Raw | ConvertFrom-Json
      if ($g.skip -contains $st) { Warn "$st marked SKIP in smoke gate -> not run"; continue } }
    Mark "=== stage $st ($($RUNS[$st].idea), $($RUNS[$st].steps) steps)"
    $done = Train-Run $st
    Run-Py $PY_T @("$KIT\p6_registry.py") "$LOG\registry.log"
    if (-not $done) { Mark "stage $st not finished (deadline)"; break }
  }
} catch { Warn "ERROR: $_"; $ok = $false }
finally {
  Cur "PACK" "pack"
  try { Run-Py $PY_T @("$KIT\p6_registry.py") "$LOG\registry.log" } catch { Mark "registry failed: $_" }
  if (-not $NoPack) { try { Mark "start pack"; Run-Py $PY_T @("$KIT\pack_p6.py", "--session", "P1", "--gpu-log", $GPUCSV) "$LOG\pack.log"; Mark "end   pack" } catch { Mark "pack failed: $_" } }
  Start-Sleep 6; Stop-Job $mon; Remove-Job $mon -Force
  $s = @{}; if (Test-Path $STATUS) { (Get-Content $STATUS -Raw | ConvertFrom-Json).PSObject.Properties | ForEach-Object { $s[$_.Name] = $_.Value } }
  $s["stage"] = "STOPPED"; $s["updated"] = (Get-Date -Format s); $s["ok"] = $ok; $s | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 $STATUS
  Mark "P6 queue end (ok=$ok)" }
