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
# Session 2 (P6\DECISIONS.md): ablations E* = 4000 steps, select ONLY at 4000, no EMA select (D2, D3); E7 also gets an aux
#   select with "dark init" (select_aux.csv, never used by pick); stage B0_N152 = night152 report for B0 step 6000 (D1, D5);
#   -Session names the pack (SESSION_<S>_REPORT.md, handoff_P6_<S>.zip); -WaitPid waits for another queue to exit first.
#   Session-1 version kept as run_p6_P1.ps1.
# Session 3: stage I1 (inference only: B0 step 6000 + per-image VLM night cache P5\vlm_cache\night + dark init, val30, DDIM100,
#   CFG 3.5/1.5 -> P6\inf\I1; eval with B0@6000 (NIGHT palette), VLM night + dk (base model), NIGHT + dk (base model)).
#   E6: before training, the VLM night cache of ALL train_night images (517) is extracted with vlm_venv 4-bit (resumable;
#   the 8 smoke files are kept only if their sha256 matches a re-extraction); E6 trains only when the cache is complete.
# Session 4 (D10-D12; session-3 version kept as run_p6_P3.ps1):
#   DAY = B0 config (lr 1e-4, rank 16, palette NIGHT) trained on P5\C1\train_day (536 day images), 4000 steps, select on
#     val30 (NIGHT images) at 4000, same protocol -> paired DAY@4000 - B0@4000 (generic D4 loop).
#   I1_N152 = B0 step 6000 + per-image VLM night cache (P5\vlm_cache\night_night152) + dark init on night152 -> P6\n152\I1_s6000;
#   E7_N152 = E7 step 4000, E7 inference (standard init, guidance rescale 0.7) on night152 -> P6\n152\E7_s4000.
#     Both: diag_eval_v2 256 (tol 2) / 480 (tol 4) on night152 + night152-clean with B0_s6000 + ThermalGen + NIGHT+dk + VLM+dk,
#     pairs new - each; TEST_LOG row at start; then on CPU (1 thread, IDLE) p6_objects_v2 (+ new model) and p6_objects_paired.
# Session 5a (D13-D16; session-4 version kept as run_p6_P4.ps1): F = E3b config; F_s0 = runs\E3b (not retrained);
#   F_S1 / F_S2 = new train seeds (--seed k --init-seed k), select val30 @4000 only, no EMA.
#   F_N152 = E3b lora@4000 + NIGHT + dark init on night152 (refs + I1_s6000); FV_N152 = E3b lora@4000 + VLM night cache
#   per-image + dark init (refs + F_s0 + I1_s6000). -ZipTag names the handoff zip (default = -Session).
# Session 5b (D17-D19; session-5a version kept as run_p6_P5a.ps1): FS_N152 = F_s1, F_s2 on night152; FVS_N152 = FV_s1, FV_s2;
#   both with -MustFit (no generation is started that cannot finish; a partial set is never evaluated). -FinalAt: every
#   non-FINAL GPU stage stops by FinalAt - 5 min; FINAL (Final-Stage) always runs after the stage loop.
param([Parameter(Mandatory = $true)][string]$Until, [string]$Stages = "B0,E1", [switch]$NoPack, [int]$ReserveMin = 6,
      [string]$Session = "P2", [int]$WaitPid = 0, [string]$ZipTag = "", [string]$FinalAt = "")
$ErrorActionPreference = "Stop"; $env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $THERA = "$ROOT\TherA"; $P5 = "$ROOT\P5"; $P6 = "$ROOT\P6"
$PY_T = "$THERA\.venv\Scripts\python.exe"; $PY_V = "F:\RGB2Thermal_P5\vlm_venv\Scripts\python.exe"
$NIGHT = "$THERA\weights\palettes\NIGHT.pt"; $ZN = "$P5\core_sanity\overfit\train_night_latent_mean.pt"
$V30 = "$P5\C1\val30_night"; $V12 = "$P6\val12"; $LOG = "$P6\logs"; $PH = "$LOG\p6_phases.txt"; $STATUS = "$P6\status.json"
$CUR = "$LOG\current.json"; $WARNF = "$LOG\warnings.txt"; $GATE_MIB = 7885   # 7.7 GiB total (nvidia-smi memory.used)
$UNTIL_DT = [datetime]::ParseExact($Until, "yyyy-MM-ddTHH:mm", $null); $STOP = $UNTIL_DT.AddMinutes(-$ReserveMin)
# S5b: FINAL must start by -FinalAt -> every other GPU stage uses STOP = FinalAt - 5 min (train stops at a checkpoint,
#   generation after the current image, no eval started < 7 min before); FINAL itself runs against the -Until deadline.
$FINAL_DT = $null; if ($FinalAt) { $FINAL_DT = [datetime]::ParseExact($FinalAt, "yyyy-MM-ddTHH:mm", $null)
  if ($FINAL_DT.AddMinutes(-5) -lt $STOP) { $STOP = $FINAL_DT.AddMinutes(-5) } }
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
  DAY = @{ idea = "day-data control: B0 config (lr 1e-4, r16, palette NIGHT) trained on train_day (536)"; steps = 4000; args = @("--train", "$P5\C1\train_day") }
  # S5a (D14): final config F = E3b (r16, a16, lr 2e-4, cosine warmup 100, 4000 steps, bs1 x accum4); F_s0 = runs\E3b (seed 0)
  F_S1 = @{ idea = "F seed 1 (= E3b config; data seed 1, LoRA init seed 1)"; steps = 4000; args = @("--lr", "2e-4", "--seed", "1", "--init-seed", "1") }
  F_S2 = @{ idea = "F seed 2 (= E3b config; data seed 2, LoRA init seed 2)"; steps = 4000; args = @("--lr", "2e-4", "--seed", "2", "--init-seed", "2") }
}
foreach ($k in @($RUNS.Keys)) { if ($k -ne "B0") { $RUNS[$k].sel = @(4000); $RUNS[$k].ema = $false } }   # D2 + D3
$MS = "$ROOT\C1\msrs"; $N152_CLEAN = "$P6\night152_clean\names"
$N152_REF = [ordered]@{ ThermalGen = "$ROOT\runs\thermalgen_L2e20_msrsN_s42"; TherA_NIGHT_darkinit = "$P5\runs\thera_NIGHT_darkinit_night152_s42"
  TherA_VLM4b_night_darkinit = "$P5\runs\thera_vlm4b_night_darkinit_night152_s42" }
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
function Gen($id, $ck, $outd, [string]$mode, [switch]$Dark) {   # mode: mon | sel ; -Dark: E7 aux (--e7-dark-init)
  $R = $RUNS[$id]; $a = @("$KIT\thera_infer_lora.py", "--output-dir", $outd, "--lora", $ck, "--seed", "42", "--skip-existing", "--deadline", $STOP.ToString("yyyy-MM-ddTHH:mm"))
  if ($R.cache) { $a += @("--cache-dir", $R.cache) } else { $a += @("--reference-cache", $NIGHT) }
  if ($R.e7) { $a += @("--e7"); if ($Dark) { $a += @("--e7-dark-init", $ZN) } } else { $a += @("--init-mean", $ZN) }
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
  $st = "{0:D4}" -f $step; $suf = if ($w -eq "ema") { "_ema" } elseif ($w -eq "lora_darkinit") { "_darkinit" } else { "" }
  $cks = if ($w -eq "ema") { "_ema" } else { "" }; $mk = "$D\.sel_$st$suf.DONE"; if (Test-Path $mk) { return $true }
  $g = "$D\gen\select_$st$suf"; $need = (30 - (Count-Png $g)) * $EST.img_sel + $EST.load + 120
  if ((Left-Sec) -lt [math]::Min($need, $EST.load + 2 * $EST.img_sel)) { Mark "skip select $id $st$suf (deadline)"; return $false }
  Cur $id "select" @{ step = $step; weights = $w }
  Gen $id "$D\ckpt\step_$st$cks.pt" $g "sel" -Dark:($w -eq "lora_darkinit")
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
    $selNow = if ($R.sel) { $R.sel -contains $tg } else { (($tg % 2000) -eq 0) -or ($tg -eq $S) }
    if ($selNow) { if (-not (Select-Ck $id $D $tg "lora")) { return $false } }
    if ($R.e7 -and $tg -eq $S) { if (-not (Select-Ck $id $D $tg "lora_darkinit")) { return $false } }   # aux ablation (select_aux.csv)
  }
  if ($R.ema -ne $false) { if (-not (Select-Ck $id $D $S "ema")) { return $false } }
  Run-Py $PY_T @("$KIT\p6_post.py", "pick", "--run", $D) "$LOG\${id}_post.log"
  $b = Get-Content "$D\best.json" -Raw | ConvertFrom-Json
  Mark ("$id best = step {0} {1} (val30 pearson {2:N4}, hot_frac {3:N4})" -f $b.best_step, $b.best_weights, $b.pearson, $b.hot_frac)
  New-Item -ItemType File -Force "$D\.DONE" | Out-Null; return $true }

# ---------------------------------------------------------------- B0_N152: night152 report for B0 step 6000 (D1, D5)
# DDIM100, CFG 3.5/1.5, dark init, palette NIGHT, fp32, seed 42 per-image (= P5 night152 protocol). Eval in a separate
# process: diag_eval_v2 at 256 (tol 2) and 480 (tol 4) on night152 and night152-clean (n = 98), with ThermalGen,
# TherA NIGHT + dk, VLM night + dk; paired B0 - each. TEST_LOG row written at start. Then C2 (objects v2) on CPU, IDLE.
function B0-N152 {
  $D = "$P6\n152\B0_s6000"; New-Item -ItemType Directory -Force $D | Out-Null
  if (Test-Path "$D\.DONE") { Mark "B0_N152 already DONE"; return $true }
  $b = Get-Content "$P6\runs\B0\best.json" -Raw | ConvertFrom-Json
  if ([int]$b.best_step -ne 6000 -or $b.best_weights -ne "lora") { Warn "B0 best.json is not step 6000 lora (D1) -> using step 6000 anyway" }
  $ck = "$P6\runs\B0\ckpt\step_6000.pt"; $g = "$D\pred"
  if (-not (Test-Path "$D\.testlog")) {
    $row = "| 16 | $(Get-Date -Format 'yyyy-MM-dd HH:mm') (GPU, run_p6 B0_N152) | **night152 = report** | P6 S2 B0_N152: sinh 152 ảnh night152 bằng B0 step 6000 (ckpt chọn theo val30, D1; DDIM100, CFG 3.5/1.5, khởi tạo tối, NIGHT) -> ``P6\n152\B0_s6000\pred``; diag_eval_v2 256/480 trên night152 và night152-clean (n = 98, D5) cùng ThermalGen, TherA NIGHT + dk, VLM night + dk; paired B0 - mỗi model -> ``P6\n152\B0_s6000\eval_*`` | MỚI: B0 s6000; CŨ: 3 output #8/#10 | có | **Không**: ckpt đã chốt theo val30 trước khi chạm night152 |"
    Add-Content -Encoding UTF8 "$P6\TEST_LOG.md" $row; New-Item -ItemType File -Force "$D\.testlog" | Out-Null }
  if ((Count-Png $g) -lt 152) {
    if ((Left-Sec) -lt ($EST.load + 3 * $EST.img_sel)) { Mark "skip B0_N152 gen (deadline)"; return $false }
    Cur "B0_N152" "gen_night152" @{ step = 6000 }
    $a = @("$KIT\thera_infer_lora.py", "--rgb-dir", "$MS\rgb_night152", "--output-dir", $g, "--lora", $ck, "--reference-cache", $NIGHT,
           "--init-mean", $ZN, "--num-steps", "100", "--seed", "42", "--skip-existing", "--deadline", $STOP.ToString("yyyy-MM-ddTHH:mm"))
    Warn-Browser "gen B0_N152"; $t0 = Get-Date; Mark "start gen B0_N152 step_6000.pt -> $g"
    $env:P6_PHASE = "gen"; Run-Py $PY_T $a "$LOG\B0_N152_gen.log"; $env:P6_PHASE = ""
    Mark ("end   gen B0_N152: {0} img, {1:N0} s" -f (Count-Png $g), ((Get-Date) - $t0).TotalSeconds)
    if ((Count-Png $g) -lt 152) { Mark "B0_N152 gen incomplete ($((Count-Png $g))/152, deadline) - resume next session"; return $false } }
  Cur "B0_N152" "eval_night152"
  foreach ($set in @("full", "clean")) { foreach ($sz in @(@(256, 2), @(480, 4))) {
    $e = "$D\eval_${set}_$($sz[0])"; if (Test-Path "$e\summary.json") { continue }
    $a = @("$KIT\diag_eval_v2.py", "--gt", "$MS\ir_all", "--rgb", "$MS\rgb_all", "--manifest", "$MS\manifest_night152.json",
           "--size", "$($sz[0])", "--tol", "$($sz[1])", "--device", "cuda", "--out", $e, "--pred", "B0_s6000=$g")
    foreach ($k in $N152_REF.Keys) { $a += @("--pred", "$k=$($N152_REF[$k])", "--pair", "B0_s6000:$k") }
    if ($set -eq "clean") { $a += @("--names-dir", $N152_CLEAN) }
    Mark "start eval B0_N152 $set $($sz[0])px -> $e"; Run-Py $PY_T $a "$LOG\B0_N152_eval.log" $ROOT; Mark "end   eval B0_N152 $set $($sz[0])px" } }
  New-Item -ItemType File -Force "$D\.DONE" | Out-Null
  try {   # C2 (objects v2) incl. B0 on CPU: 1 thread, IDLE priority class, independent of this queue
    $si = ([wmiclass]"Win32_ProcessStartup").CreateInstance(); $si.PriorityClass = 64
    $cmd = "cmd /c `"`"$PY_T`" `"$KIT\p6_objects_v2.py`" --threads 1 --with-b0 > `"$LOG\C2_objects_v2_b0.log`" 2>&1`""
    $r = ([wmiclass]"Win32_Process").Create($cmd, $KIT, $si); Mark "C2 objects v2 (+B0) started on CPU, IDLE, pid $($r.ProcessId)"
  } catch { Warn "C2 launch failed: $_" }
  return $true }

# ---------------------------------------------------------------- I1 (S3): inference only, no training
function I1 {
  $D = "$P6\inf\I1"; New-Item -ItemType Directory -Force $D | Out-Null
  if (Test-Path "$D\.DONE") { Mark "I1 already DONE"; return $true }
  $ck = "$P6\runs\B0\ckpt\step_6000.pt"; $g = "$D\pred"; $VC = "$P5\vlm_cache\night"
  if ((Count-Png $g) -lt 30) {
    if ((Left-Sec) -lt ($EST.load + 3 * $EST.img_sel)) { Mark "skip I1 gen (deadline)"; return $false }
    Cur "I1" "gen_val30" @{ step = 6000 }
    $a = @("$KIT\thera_infer_lora.py", "--rgb-dir", "$V30\rgb_all", "--output-dir", $g, "--lora", $ck, "--cache-dir", $VC,
           "--init-mean", $ZN, "--num-steps", "100", "--seed", "42", "--skip-existing", "--deadline", $STOP.ToString("yyyy-MM-ddTHH:mm"))
    Warn-Browser "gen I1"; $t0 = Get-Date; Mark "start gen I1 (B0 step_6000 + VLM night cache + dark init, val30) -> $g"
    $env:P6_PHASE = "gen"; Run-Py $PY_T $a "$LOG\I1_gen.log"; $env:P6_PHASE = ""
    Mark ("end   gen I1: {0} img, {1:N0} s" -f (Count-Png $g), ((Get-Date) - $t0).TotalSeconds)
    if ((Count-Png $g) -lt 30) { Mark "I1 gen incomplete ($((Count-Png $g))/30, deadline)"; return $false } }
  Cur "I1" "eval_val30"; $e = "$D\eval"
  $a = @("$KIT\diag_eval_v2.py", "--gt", "$V30\ir_all", "--rgb", "$V30\rgb_all", "--out", $e, "--device", "cuda", "--pred", "I1=$g",
         "--pred", "B0_s6000=$P6\runs\B0\gen\select_6000", "--pred", "TherA_VLM4b_night_darkinit=$P5\runs\thera_vlm4b_night_darkinit_val30N_s42",
         "--pred", "TherA_NIGHT_darkinit=$P5\runs\thera_NIGHT_darkinit_val30N_s42",
         "--pair", "I1:B0_s6000", "--pair", "I1:TherA_VLM4b_night_darkinit", "--pair", "I1:TherA_NIGHT_darkinit")
  Mark "start eval I1 -> $e"; Run-Py $PY_T $a "$LOG\I1_eval.log" $ROOT; Mark "end   eval I1"
  New-Item -ItemType File -Force "$D\.DONE" | Out-Null; return $true }

# ---------------------------------------------------------------- S4: night152 report for one new model (I1_N152, E7_N152)
# $name = model name in the eval tables; $genArgs = conditioning/init args for thera_infer_lora; $objPairs = refs for objects.
# S5a: $extraRefs = additional prediction dirs for the eval (name -> dir, paired new - each); $objModels = extra models
#      for the objects job (name -> dir); $ckNote = why the ckpt is fixed (TEST_LOG last column).
# S5b: $objTag = suffix of cpu\objects_v2_<tag> (default: first part of $name, as S4/S5a); -MustFit: do not START the
#      generation if (152 - done) images x 31.5 s + load cannot finish before STOP (no partial set is ever evaluated).
function N152-Model($stage, $name, $ck, [string[]]$genArgs, [string[]]$objRefs, $desc, $extraRefs = $null, $objModels = $null,
                    $ckNote = "ckpt đã chốt theo val30 (B0: D1; E7: 4000 theo D2) trước khi chạm night152", $objTag = "", [switch]$MustFit) {
  $D = "$P6\n152\$name"
  if (Test-Path "$D\.DONE") { Mark "$stage $name already DONE"; return $true }
  if (!(Test-Path $ck)) { Warn "$stage checkpoint missing: $ck"; return $false }
  $g = "$D\pred"
  if ($MustFit) { $need = (152 - (Count-Png $g)) * 31.5 + $EST.load + 60
    if ((Left-Sec) -lt $need) { Mark ("skip $stage $name gen: needs ~{0:N0} min, only {1:N0} min until {2} (MustFit; no partial set)" -f ($need / 60), ((Left-Sec) / 60), $STOP.ToString('HH:mm')); return $false } }
  New-Item -ItemType Directory -Force $D | Out-Null; $otag = if ($objTag) { $objTag } else { $name.Split('_')[0] }
  if (-not (Test-Path "$D\.testlog")) {
    $nums = @(Select-String -Path "$P6\TEST_LOG.md" -Pattern '^\| (\d+) \|' | ForEach-Object { [int]$_.Matches[0].Groups[1].Value })
    $nr = if ($nums.Count) { ($nums | Measure-Object -Maximum).Maximum + 1 } else { 18 }
    $row = "| $nr | $(Get-Date -Format 'yyyy-MM-dd HH:mm') (GPU, run_p6 $stage; sau đó CPU p6_objects_v2 + p6_objects_paired, 1 luồng, IDLE) | **night152 = report** | P6 $Session ${stage}: sinh 152 ảnh night152 bằng $desc -> ``P6\n152\$name\pred``; diag_eval_v2 256/480 trên night152 và night152-clean (n = 98, D5) cùng B0 s6000, ThermalGen, TherA NIGHT + dk, VLM night + dk; paired $name - mỗi model -> ``P6\n152\$name\eval_*``; theo vật thể (D9/D12): ``P6\cpu\objects_v2_$otag``, ``P6\cpu\objects_paired_$otag`` | MỚI: $name; CŨ: B0 s6000 (#16), 3 output #8/#10$(if ($extraRefs) { ', ' + ($extraRefs.Keys -join ', ') + ' (đã có)' }) | có | **Không**: $ckNote |"
    Add-Content -Encoding UTF8 "$P6\TEST_LOG.md" $row; New-Item -ItemType File -Force "$D\.testlog" | Out-Null; Mark "TEST_LOG row #$nr ($stage)" }
  if ((Count-Png $g) -lt 152) {
    if ((Left-Sec) -lt ($EST.load + 3 * $EST.img_sel)) { Mark "skip $stage gen (deadline)"; return $false }
    Cur $stage "gen_night152"
    $a = @("$KIT\thera_infer_lora.py", "--rgb-dir", "$MS\rgb_night152", "--output-dir", $g, "--lora", $ck, "--num-steps", "100", "--seed", "42",
           "--skip-existing", "--deadline", $STOP.ToString("yyyy-MM-ddTHH:mm")) + $genArgs
    Warn-Browser "gen $stage"; $t0 = Get-Date; Mark "start gen $stage ($desc) -> $g"
    $env:P6_PHASE = "gen"; Run-Py $PY_T $a "$LOG\${stage}_gen.log"; $env:P6_PHASE = ""
    Mark ("end   gen ${stage}: {0} img, {1:N0} s" -f (Count-Png $g), ((Get-Date) - $t0).TotalSeconds)
    if ((Count-Png $g) -lt 152) { Mark "$stage gen incomplete ($((Count-Png $g))/152, deadline) - resume next session"; return $false } }
  Cur $stage "eval_night152"
  $refs = [ordered]@{ B0_s6000 = "$P6\n152\B0_s6000\pred" }
  if ($extraRefs) { foreach ($k in $extraRefs.Keys) { if ((Count-Png $extraRefs[$k]) -lt 152) { Warn "$stage ref $k incomplete ($($extraRefs[$k]))" }; $refs[$k] = $extraRefs[$k] } }
  foreach ($k in $N152_REF.Keys) { $refs[$k] = $N152_REF[$k] }
  foreach ($set in @("full", "clean")) { foreach ($sz in @(@(256, 2), @(480, 4))) {
    $e = "$D\eval_${set}_$($sz[0])"; if (Test-Path "$e\summary.json") { continue }
    if ((Left-Sec) -lt 420) { Mark "skip eval $stage $set $($sz[0])px (deadline)"; return $false }
    $a = @("$KIT\diag_eval_v2.py", "--gt", "$MS\ir_all", "--rgb", "$MS\rgb_all", "--manifest", "$MS\manifest_night152.json",
           "--size", "$($sz[0])", "--tol", "$($sz[1])", "--device", "cuda", "--out", $e, "--pred", "$name=$g")
    foreach ($k in $refs.Keys) { $a += @("--pred", "$k=$($refs[$k])", "--pair", "${name}:$k") }
    if ($set -eq "clean") { $a += @("--names-dir", $N152_CLEAN) }
    Mark "start eval $stage $set $($sz[0])px -> $e"; Run-Py $PY_T $a "$LOG\${stage}_eval.log" $ROOT; Mark "end   eval $stage $set $($sz[0])px" } }
  New-Item -ItemType File -Force "$D\.DONE" | Out-Null
  try {   # objects v2 (+ new model) then paired per object, CPU: 1 thread, IDLE priority class, independent of this queue
    $sh = if ($objTag) { $objTag } else { $name.Split('_')[0] }; $ol = "$LOG\objects_$sh.log"
    $pairs = ($objRefs | ForEach-Object { "${name}:$_" }) -join ","
    $si = ([wmiclass]"Win32_ProcessStartup").CreateInstance(); $si.PriorityClass = 64
    $mods = "--model `"$name=$g`""; if ($objModels) { foreach ($k in $objModels.Keys) { $mods += " --model `"$k=$($objModels[$k])`"" } }
    $cmd = "cmd /c `"`"$PY_T`" `"$KIT\p6_objects_v2.py`" --threads 1 --with-b0 $mods --out-name objects_v2_$sh > `"$ol`" 2>&1 && " +
           "`"$PY_T`" `"$KIT\p6_objects_paired.py`" --threads 1 --src-name objects_v2_$sh --pairs $pairs --out-name objects_paired_$sh >> `"$ol`" 2>&1`""
    $r = ([wmiclass]"Win32_Process").Create($cmd, $KIT, $si); Mark "objects v2 + paired ($name vs $($objRefs -join '/')) started on CPU, IDLE, pid $($r.ProcessId)"
  } catch { Warn "objects launch failed: $_" }
  return $true }

# ---------------------------------------------------------------- S5b FINAL: final report (after every other GPU stage)
# 1) TEST_LOG row (before touching night152 GT); 2) GPU, short: diag_eval_v2 256/480 x full/clean for TherA NIGHT std and
#    GT blur s4 (+ the automatic baselines) so that the final table uses GPU-evaluated rows only (the session-1 CPU eval
#    differs by ~1e-4 in LPIPS); skipped if < 40 min to -Until; 3) CPU, many threads: p6_final.py (objects v2 for all
#    models, tables with CI, seed tables, SVG figures, PIL strip, P6_FINAL_REPORT.md). Pack (zip) follows in finally.
function Final-Stage {
  $F = "$P6\final"; New-Item -ItemType Directory -Force $F | Out-Null; Mark "=== stage FINAL (final report; GPU stages are over)"
  if (-not (Test-Path "$F\.testlog")) {
    $nums = @(Select-String -Path "$P6\TEST_LOG.md" -Pattern '^\| (\d+) \|' | ForEach-Object { [int]$_.Matches[0].Groups[1].Value })
    $nr = ($nums | Measure-Object -Maximum).Maximum + 1
    $row = "| $nr | $(Get-Date -Format 'yyyy-MM-dd HH:mm') (GPU ngắn + CPU, run_p6 FINAL) | **night152 = report** | P6 $Session FINAL: (1) diag_eval_v2 256/480 trên night152 và night152-clean cho TherA NIGHT std (``P4\runs\thera_matched_msrs_s42``) và GT blur σ4 (``P6\cpu\bl_gtblur_s4``) + baseline tự động -> ``P6\final\eval_extra_*`` (chỉ để mọi hàng bảng cuối cùng được eval trên GPU); (2) ``p6_final.py``: p6_objects_v2 cho mọi model -> ``P6\cpu\objects_v2_final``, paired theo vật thể, bảng chính / paired / seed (đọc lại per_image của #16, #18–#21 và các dòng FS/FVS phiên 5b), hình, strip định tính -> ``P6\P6_FINAL_REPORT.md`` | CŨ: mọi output night152 đã sinh (không sinh ảnh mới) | có | **Không**: chỉ báo cáo; mọi ckpt/biến thể đã chốt trước (D1, D2, D14, D15, D19) |"
    Add-Content -Encoding UTF8 "$P6\TEST_LOG.md" $row; New-Item -ItemType File -Force "$F\.testlog" | Out-Null; Mark "TEST_LOG row #$nr (FINAL)" }
  $refsX = [ordered]@{ TherA_NIGHT = "$ROOT\runs\thera_matched_msrs_s42"; BL_GTblur_s4 = "$P6\cpu\bl_gtblur_s4" }
  foreach ($set in @("full", "clean")) { foreach ($sz in @(@(256, 2), @(480, 4))) {
    $e = "$F\eval_extra_${set}_$($sz[0])"; if (Test-Path "$e\summary.json") { continue }
    if (($UNTIL_DT - (Get-Date)).TotalMinutes -lt 40) { Mark "skip FINAL extra eval $set $($sz[0]) (< 40 min to $Until)"; continue }
    Cur "FINAL" "eval_extra"
    $a = @("$KIT\diag_eval_v2.py", "--gt", "$MS\ir_all", "--rgb", "$MS\rgb_all", "--manifest", "$MS\manifest_night152.json",
           "--size", "$($sz[0])", "--tol", "$($sz[1])", "--device", "cuda", "--out", $e)
    foreach ($k in $refsX.Keys) { $a += @("--pred", "$k=$($refsX[$k])") }
    if ($set -eq "clean") { $a += @("--names-dir", $N152_CLEAN) }
    Mark "start eval FINAL extra $set $($sz[0])px -> $e"; Run-Py $PY_T $a "$LOG\FINAL_eval.log" $ROOT; Mark "end   eval FINAL extra $set $($sz[0])px" } }
  Cur "FINAL" "report"; Mark "start p6_final.py (CPU)"
  Run-Py $PY_T @("$KIT\p6_final.py", "--threads", "8", "--session", $Session) "$LOG\FINAL_report.log"; Mark "end   p6_final.py" }

# ---------------------------------------------------------------- E6 cache (S3): VLM night cache for all train_night images
function E6-Cache {
  $C8 = "$P6\vlm_cache\train_night"; $n = @(Get-ChildItem "$P5\C1\train_night\rgb_all\*.png").Count
  $cfgp = "$C8\_extract_config.json"
  $complete = $false; if (Test-Path $cfgp) { try { $c = Get-Content $cfgp -Raw | ConvertFrom-Json; $complete = ($c.complete -eq $true) -and ($c.n_images -eq $n) } catch { } }
  if ($complete -and @(Get-ChildItem "$C8\*.pt").Count -ge $n) { Mark "E6 cache complete ($n files)"; return $true }
  if ((Left-Sec) -lt 900) { Mark "skip E6 cache extraction (deadline)"; return $false }
  Cur "E6" "vlm_extract"; Warn-Browser "E6 VLM extract"; $t0 = Get-Date
  Mark "start E6 VLM extract (train_night, $n images, vlm_venv 4-bit, night prompt of 2c, resumable, smoke files reused only on sha256 match)"
  $env:P6_PHASE = "gen"
  try { Run-Py $PY_V @("$KIT\extract_vlm_cache.py", "--images", "$P5\C1\train_night\rgb_all", "--out", $C8, "--prompt", $NIGHT_PROMPT, "--skip-existing") "$LOG\E6_extract.log" }
  catch { $env:P6_PHASE = ""; Warn "E6 extract failed: $_"; return $false }
  $env:P6_PHASE = ""
  $c = Get-Content $cfgp -Raw | ConvertFrom-Json
  Mark ("end   E6 VLM extract: {0:N0} s; new {1}, reused (sha256 match) {2}, overwritten (sha256 differs) {3}; L {4}; files {5}/{6}" -f ((Get-Date) - $t0).TotalSeconds, $c.n_new, $c.n_reused_hash_ok, $c.n_overwritten_hash_diff, ($c.L_values -join "/"), @(Get-ChildItem "$C8\*.pt").Count, $n)
  return (($c.complete -eq $true) -and (@(Get-ChildItem "$C8\*.pt").Count -ge $n)) }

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
if ($WaitPid) { Mark "waiting for queue pid $WaitPid to exit before starting (stages $Stages)"
  while (Get-Process -Id $WaitPid -ErrorAction SilentlyContinue) { Start-Sleep 20 } }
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
      $s.warnings = @(if (Test-Path $warnf) { Get-Content $warnf -Tail 10 | ForEach-Object { [string]"$_" } } else { @() })   # S2 fix: plain strings (S1 serialised PS provider objects, 4.5 MB)
      $s.done = @(Get-ChildItem "$P6\runs\*\.DONE", "$P6\smoke\.DONE" -ErrorAction SilentlyContinue | ForEach-Object { Split-Path (Split-Path $_.FullName) -Leaf })
      $s | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 $status }
    Start-Sleep 5 } }

Mark "P6 queue begin | session $Session | stages $Stages | until $Until (GPU work stops by $($STOP.ToString('HH:mm'))) | gpu log $GPUCSV | browsers: $(Browsers) | pid $PID"
Set-Content -Encoding UTF8 "$LOG\queue_pid.txt" "$PID"
$ok = $true
try { try {
  foreach ($st in ($Stages -split ",")) {
    $st = $st.Trim(); if (-not $st) { continue }
    if ((Left-Sec) -le 0) { Mark "deadline reached before stage $st"; break }
    if ($st -eq "SMOKE") { if (-not (Smoke)) { Warn "SMOKE gate failed (B0 or E7-c) -> STOP queue (see P6\smoke\smoke_gate.json)"; $ok = $false; break }; continue }
    if ($st -eq "B0_N152") { Mark "=== stage B0_N152 (night152 report, B0 step 6000)"; $done = B0-N152
      Run-Py $PY_T @("$KIT\p6_registry.py") "$LOG\registry.log"; if (-not $done) { Mark "stage B0_N152 not finished (deadline)"; break }; continue }
    if ($st -eq "I1") { Mark "=== stage I1 (inference only: B0 s6000 + VLM night cache + dark init, val30)"; $done = I1
      if (-not $done) { Mark "stage I1 not finished (deadline)"; break }; continue }
    if ($st -eq "I1_N152") { Mark "=== stage I1_N152 (B0 s6000 + VLM night cache per-image + dark init, night152)"
      $done = N152-Model "I1_N152" "I1_s6000" "$P6\runs\B0\ckpt\step_6000.pt" @("--cache-dir", "$P5\vlm_cache\night_night152", "--init-mean", $ZN) `
              @("B0_s6000", "TherA_VLM4b_night_darkinit", "ThermalGen") "B0 step 6000 + cache VLM night per-image (P5\vlm_cache\night_night152) + khởi tạo tối (DDIM100, CFG 3.5/1.5)"
      Run-Py $PY_T @("$KIT\p6_registry.py") "$LOG\registry.log"; if (-not $done) { Mark "stage I1_N152 not finished (deadline)"; break }; continue }
    if ($st -eq "E7_N152") { Mark "=== stage E7_N152 (E7 step 4000, E7 inference, night152)"
      $done = N152-Model "E7_N152" "E7_s4000" "$P6\runs\E7\ckpt\step_4000.pt" @("--reference-cache", $NIGHT, "--e7") `
              @("B0_s6000", "TherA_NIGHT_darkinit", "ThermalGen") "E7 step 4000 + palette NIGHT, inference E7 (khởi tạo chuẩn, guidance rescale 0.7; DDIM100, CFG 3.5/1.5)"
      Run-Py $PY_T @("$KIT\p6_registry.py") "$LOG\registry.log"; if (-not $done) { Mark "stage E7_N152 not finished (deadline)"; break }; continue }
    if ($st -eq "F_N152") { Mark "=== stage F_N152 (F_s0 = E3b lora@4000 + NIGHT + dark init, night152; D14/D15 main variant)"
      $done = N152-Model "F_N152" "F_s0" "$P6\runs\E3b\ckpt\step_4000.pt" @("--reference-cache", $NIGHT, "--init-mean", $ZN) `
              @("B0_s6000", "ThermalGen", "TherA_VLM4b_night_darkinit", "TherA_NIGHT_darkinit") `
              "F_s0 = E3b lora step 4000 + palette NIGHT + khởi tạo tối (DDIM100, CFG 3.5/1.5)" `
              ([ordered]@{ I1_s6000 = "$P6\n152\I1_s6000\pred" }) $null "F chốt ở D14 (E3b@4000, chọn theo val30) trước khi chạm night152"
      Run-Py $PY_T @("$KIT\p6_registry.py") "$LOG\registry.log"; if (-not $done) { Mark "stage F_N152 not finished (deadline)"; break }; continue }
    if ($st -eq "FV_N152") { Mark "=== stage FV_N152 (F_s0 + VLM night cache per-image + dark init, night152; D15 secondary variant)"
      $done = N152-Model "FV_N152" "FV_s0" "$P6\runs\E3b\ckpt\step_4000.pt" @("--cache-dir", "$P5\vlm_cache\night_night152", "--init-mean", $ZN) `
              @("F_s0", "I1_s6000", "ThermalGen", "TherA_VLM4b_night_darkinit") `
              "F_s0 (E3b lora step 4000) + cache VLM night per-image (P5\vlm_cache\night_night152) + khởi tạo tối (DDIM100, CFG 3.5/1.5)" `
              ([ordered]@{ F_s0 = "$P6\n152\F_s0\pred"; I1_s6000 = "$P6\n152\I1_s6000\pred" }) `
              ([ordered]@{ F_s0 = "$P6\n152\F_s0\pred"; I1_s6000 = "$P6\n152\I1_s6000\pred" }) "F chốt ở D14, biến thể FV đăng ký trước ở D15 (báo cả F và FV)"
      Run-Py $PY_T @("$KIT\p6_registry.py") "$LOG\registry.log"; if (-not $done) { Mark "stage FV_N152 not finished (deadline)"; break }; continue }
    if ($st -eq "FS_N152") { Mark "=== stage FS_N152 (F_s1, F_s2 lora@4000 + NIGHT + dark init, night152)"; $done = $true
      foreach ($s in @(1, 2)) {
        $ok1 = N152-Model "FS_N152" "F_s$s" "$P6\runs\F_S$s\ckpt\step_4000.pt" @("--reference-cache", $NIGHT, "--init-mean", $ZN) `
               @("B0_s6000", "ThermalGen", "TherA_VLM4b_night_darkinit", "TherA_NIGHT_darkinit") `
               "F_s$s = F_S$s lora step 4000 + palette NIGHT + khởi tạo tối (DDIM100, CFG 3.5/1.5)" `
               ([ordered]@{ I1_s6000 = "$P6\n152\I1_s6000\pred"; F_s0 = "$P6\n152\F_s0\pred" }) $null `
               "F chốt ở D14; seed F_S$s chọn trước (D14), ckpt 4000 theo D2, trước khi chạm night152" "F_s$s" -MustFit
        Run-Py $PY_T @("$KIT\p6_registry.py") "$LOG\registry.log"; if (-not $ok1) { $done = $false; break } }
      if (-not $done) { Mark "stage FS_N152 not finished (deadline)"; break }; continue }
    if ($st -eq "FVS_N152") { Mark "=== stage FVS_N152 (FV_s1, FV_s2 = F_si + VLM night cache per-image + dark init, night152; D19 pre-registered)"; $done = $true
      foreach ($s in @(1, 2)) {
        $ok1 = N152-Model "FVS_N152" "FV_s$s" "$P6\runs\F_S$s\ckpt\step_4000.pt" @("--cache-dir", "$P5\vlm_cache\night_night152", "--init-mean", $ZN) `
               @("F_s$s", "I1_s6000", "ThermalGen", "TherA_VLM4b_night_darkinit") `
               "FV_s$s = F_S$s lora step 4000 + cache VLM night per-image (P5\vlm_cache\night_night152) + khởi tạo tối (DDIM100, CFG 3.5/1.5)" `
               ([ordered]@{ "F_s$s" = "$P6\n152\F_s$s\pred"; I1_s6000 = "$P6\n152\I1_s6000\pred" }) `
               ([ordered]@{ "F_s$s" = "$P6\n152\F_s$s\pred"; I1_s6000 = "$P6\n152\I1_s6000\pred" }) `
               "FV cho F_s1/F_s2 đăng ký trước ở D19 (báo bất kể kết quả)" "FV_s$s" -MustFit
        Run-Py $PY_T @("$KIT\p6_registry.py") "$LOG\registry.log"; if (-not $ok1) { $done = $false; break } }
      if (-not $done) { Mark "stage FVS_N152 not finished (deadline / MustFit) - FV reported with the finished seeds only"; break }; continue }
    if ($st -eq "FINAL") { continue }   # S5b: always run after the loop (below), even if a stage stopped at the deadline
    if ($st -eq "E6" -and -not (Test-Path "$P6\runs\E6\.DONE")) {
      if (-not (E6-Cache)) { Warn "E6 cache incomplete -> E6 not trained this session"; if ((Left-Sec) -lt 900) { break }; continue } }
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
if (($Stages -split ",") -contains "FINAL") {
  try { Final-Stage } catch { Warn "FINAL ERROR: $_"; $ok = $false } }
}   # outer try (S5b)
finally {
  Cur "PACK" "pack"
  try { Run-Py $PY_T @("$KIT\p6_registry.py") "$LOG\registry.log" } catch { Mark "registry failed: $_" }
  if (-not $NoPack) { try { Mark "start pack"; Run-Py $PY_T (@("$KIT\pack_p6.py", "--session", $Session, "--gpu-log", $GPUCSV) + $(if ($ZipTag) { @("--zip-tag", $ZipTag) } else { @() })) "$LOG\pack.log"; Mark "end   pack" } catch { Mark "pack failed: $_" } }
  Start-Sleep 6; Stop-Job $mon; Remove-Job $mon -Force
  $s = @{}; if (Test-Path $STATUS) { (Get-Content $STATUS -Raw | ConvertFrom-Json).PSObject.Properties | ForEach-Object { $s[$_.Name] = $_.Value } }
  $s["stage"] = "STOPPED"; $s["updated"] = (Get-Date -Format s); $s["ok"] = $ok; $s | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 $STATUS
  Mark "P6 queue end (ok=$ok)" }
