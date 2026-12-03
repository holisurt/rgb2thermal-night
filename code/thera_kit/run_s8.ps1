# S8 (P2b §5 decision 1, 2026-10-29): best LoRA + VLM4b night cache + dark init. Separate from run_weekend.ps1 (not modified).
#   1. waits for the weekend S7 marker ("end   S7 package" in P5\logs\weekend_phases.txt), polling every -PollMin minutes;
#   2. best LoRA = weekend_status.json overall_best -> its best.json (val30 rule already applied by the weekend, NOT re-chosen);
#   3. val30: LoRA + cache P5\vlm_cache\night + dark init (z̄ train_night) vs LoRA + palette NIGHT + dark init (weekend output),
#      paired bootstrap CI (diag_eval_v2) -> results\val30_s8;
#   4. rule fixed before any result: pair LoRA_vlm4bnight_dk - LoRA_dk with pearson OR hot_frac CI lower bound > 0
#      -> night152 with cache P5\vlm_cache\night_night152 (already extracted in 1c) -> results\night152_s8 + TEST_LOG;
#   5. pack_s8.py -> P5\S8_RESULTS.md + P4\handoff_P5_S8.zip (<= 30 MB).
# Resumable (skip-existing inference, eval skipped if summary.json exists). Browser = WARNING only. Log P5\logs\s8_phases.txt.
#   powershell -ExecutionPolicy Bypass -File run_s8.ps1 [-PollMin 10]
#   powershell -ExecutionPolicy Bypass -File run_s8.ps1 -DryRun   (smoke LoRA step_0050, 3 images, forced go, own root, no TEST_LOG)
param([int]$PollMin = 10, [switch]$DryRun)
$ErrorActionPreference = "Stop"; $env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $THERA = "$ROOT\TherA"; $P5 = "$ROOT\P5"; $MS = "$ROOT\C1\msrs"
$PY_T = "$THERA\.venv\Scripts\python.exe"; $NIGHT = "$THERA\weights\palettes\NIGHT.pt"; $ZN = "$P5\core_sanity\overfit\train_night_latent_mean.pt"
$C_VAL = "$P5\vlm_cache\night"; $C_152 = "$P5\vlm_cache\night_night152"; $LIMIT_MIB = 6656
$SETS = @{ val30 = "$P5\C1\val30_night\rgb_all"; night152 = "$MS\rgb_night152" }
$WPH = "$P5\logs\weekend_phases.txt"; $WST = "$P5\weekend_status.json"; $ZIP = "$ROOT\handoff_P5_S8.zip"
if ($DryRun) {
  $OR = "$P5\_dryrun_s8"; New-Item -ItemType Directory -Force "$OR\logs" | Out-Null
  foreach ($k in @($SETS.Keys)) { $d = "$OR\in\$k"; New-Item -ItemType Directory -Force $d | Out-Null
    Get-ChildItem "$($SETS[$k])\*.png" | Sort-Object Name | Select-Object -First 3 | Copy-Item -Destination $d -Force; $SETS[$k] = $d }
  # fake weekend outputs: smoke LoRA S1 step_0050 as "best"
  $D = "$OR\lora\lora_S1_night_r16_o0"; New-Item -ItemType Directory -Force $D | Out-Null
  Copy-Item "$P5\lora_smoke\S1_night_r16_o0\step_0050.*" $D -Force
  [ordered]@{ run = "S1"; tag = "S1_night_r16_o0"; best = "step_0050"; ckpt = "$D\step_0050.pt" } | ConvertTo-Json | Set-Content -Encoding UTF8 "$D\best.json"
  @{ overall_best = @{ run = "S1"; ckpt = "$D\step_0050.pt" }; stage = "DONE" } | ConvertTo-Json | Set-Content -Encoding UTF8 "$OR\weekend_status.json"
  "dry end   S7 package" | Set-Content -Encoding UTF8 "$OR\logs\weekend_phases.txt"
  $WPH = "$OR\logs\weekend_phases.txt"; $WST = "$OR\weekend_status.json"; $ZIP = "$OR\handoff_P5_S8_dry.zip"
} else { $OR = $P5 }
$PR = "$OR\runs"; $RES = "$OR\results"; $LOG = "$OR\logs"; $PH = "$LOG\s8_phases.txt"
New-Item -ItemType Directory -Force $PR, $RES, $LOG | Out-Null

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
function JsonFile($p) { Get-Content $p -Raw -Encoding UTF8 | ConvertFrom-Json }
function TestLog($set, $purpose, $outputs) {
  if ($DryRun) { Mark "(dry-run) test touch not logged: $set - $purpose"; return }
  Add-Content -Encoding UTF8 "$P5\TEST_LOG.md" ("| S8-{0} | {1} | **{2}** | run_s8 {3} | {4} | có | **Không**: chạy theo luật val30 định trước, LoRA chọn theo best.json của hàng đợi, không chọn gì dựa trên số test |" -f
    (Get-Date -Format 'MMddHHmm'), (Get-Date -Format 'yyyy-MM-dd HH:mm'), $set, $purpose, $outputs) }
function Infer($name, $set, $out, [string[]]$extra) {
  $n = Count-Png $SETS[$set]
  if ((Count-Png $out) -ge $n) { Mark "skip infer $name (done)"; return }
  Warn-Browser $name; Mark "start infer $name ($set, $n img)"
  Run-Py (@("$KIT\thera_infer_lora.py", "--rgb-dir", $SETS[$set], "--output-dir", $out, "--seed", "42", "--skip-existing") + $extra) "$LOG\s8_infer.log"
  $t = @(Import-Csv "$out\_timing.csv" -Header n, s, m); $pk = ($t | % { [int]$_.m } | Measure-Object -Maximum).Maximum
  Mark ("end   infer ${name}: {0}/{1}, {2:N1} s/img, torch peak {3} MiB" -f (Count-Png $out), $n, ($t | % { [double]$_.s } | Measure-Object -Average).Average, $pk)
  if ($pk -gt $LIMIT_MIB) { Mark "WARN torch peak $pk MiB > $LIMIT_MIB" } }
function Eval([string[]]$preds, [string[]]$pairs, $set, $out) {
  $g = @{ val30 = @("--gt", "$P5\C1\val30_night\ir_all", "--rgb", "$P5\C1\val30_night\rgb_all")
          night152 = @("--gt", "$MS\ir_all", "--rgb", "$MS\rgb_all", "--manifest", "$MS\manifest_night152.json") }[$set]
  if ($DryRun) { $g += @("--names-dir", $SETS[$set]) }
  Warn-Browser "eval $out"; Mark "start eval -> $out"
  Run-Py (@("$KIT\diag_eval_v2.py") + $g + $preds + $pairs + @("--device", "cuda", "--out", $out)) "$LOG\s8_eval.log" $ROOT
  Mark "end   eval -> $out" }
function Pick($cands) {   # same rule as run_weekend.ps1 (only used if overall_best is missing from weekend_status.json)
  $s = @($cands | Sort-Object { -[double]$_.pearson }); $b = $s[0]
  foreach ($c in $s[1..($s.Count - 1)]) { if ($c -and ([double]$b.pearson - [double]$c.pearson) -lt 0.005 -and [double]$c.hot_frac -gt [double]$b.hot_frac) { $b = $c } }
  $b }

Mark "S8 begin dry=$DryRun | waiting for '$WPH' to contain 'end   S7 package' (poll $PollMin min) | browsers: $(Browsers)"
try {
  # ---------------- wait for the weekend S7 marker
  $lastNote = ""
  while (-not ((Test-Path $WPH) -and (Select-String -Path $WPH -Pattern "end   S7 package" -SimpleMatch -Quiet))) {
    $note = if (Test-Path $WPH) { (Get-Content $WPH -Tail 1 -Encoding UTF8) } else { "no weekend_phases yet" }
    if ($note -ne $lastNote) { Mark "waiting (weekend last line: $note)"; $lastNote = $note }
    Start-Sleep ($PollMin * 60) }
  Mark "weekend S7 marker found"; if (-not $DryRun) { Start-Sleep 120 }   # let run_weekend finish its finally block
  # ---------------- best LoRA from the weekend (not re-chosen)
  $st = JsonFile $WST
  if ($st.overall_best -and $st.overall_best.ckpt) { $ck = $st.overall_best.ckpt; $src = "weekend_status.overall_best ($($st.overall_best.run))" }
  else {
    $LR = $st.config.lora_root
    $c = foreach ($b in Get-ChildItem "$LR\lora_*\best.json") { $B = JsonFile $b.FullName; $x = $B.candidates | Where-Object { $_.name -eq $B.best }
      @{ name = $B.ckpt; pearson = $x.pearson; hot_frac = $x.hot_frac } }
    $ck = (Pick $c).name; $src = "overall_best missing -> recomputed with the same val30 rule from best.json files" }
  $B = JsonFile "$(Split-Path $ck)\best.json"
  if ($B.ckpt -ne $ck) { throw "best.json ckpt $($B.ckpt) != overall_best ckpt $ck" }
  $tag = $B.tag; $bn = $B.best; $sN = $bn -replace "^step_", "s"
  Mark "best LoRA = $tag $bn ($ck) from $src"
  $lora = @("--lora", $ck, "--init-mean", $ZN)
  # ---------------- val30: LoRA + VLM4b night cache + dark init vs LoRA + palette NIGHT + dark init
  $oPal = "$PR\thera_lora_${tag}_${sN}_dk_val30N_s42"          # weekend output (S1-S3 eval step); regenerated only if missing
  $oVlm = "$PR\thera_lora_${tag}_${bn}_vlm4bnight_dk_val30N_s42"
  Infer "LoRA $tag $bn palette NIGHT darkinit val30" "val30" $oPal (@("--reference-cache", $NIGHT) + $lora)
  Infer "LoRA $tag $bn VLM4b night darkinit val30" "val30" $oVlm (@("--cache-dir", $C_VAL) + $lora)
  $ev = "$RES\val30_s8"
  if (!(Test-Path "$ev\summary.json")) {
    Eval @("--pred", "TherA_NIGHT_darkinit=$P5\runs\thera_NIGHT_darkinit_val30N_s42", "--pred", "TherA_VLM4b_night_darkinit=$P5\runs\thera_vlm4b_night_darkinit_val30N_s42",
           "--pred", "LoRA_dk=$oPal", "--pred", "LoRA_vlm4bnight_dk=$oVlm") `
         @("--pair", "LoRA_vlm4bnight_dk:LoRA_dk", "--pair", "LoRA_vlm4bnight_dk:TherA_VLM4b_night_darkinit", "--pair", "LoRA_dk:TherA_NIGHT_darkinit") "val30" $ev }
  $S = JsonFile "$ev\summary.json"; $d = $S.pairs."LoRA_vlm4bnight_dk-LoRA_dk"
  $go = ([double]$d.pearson[1] -gt 0) -or ([double]$d.hot_frac[1] -gt 0)
  $dec = [ordered]@{ rule = "LoRA_vlm4bnight_dk - LoRA_dk (val30): pearson OR hot_frac CI lower bound > 0 -> night152"
                     lora = @{ tag = $tag; best = $bn; ckpt = $ck; source = $src }
                     pearson = $d.pearson; hot_frac = $d.hot_frac; dists = $d.dists; mef1_stretch = $d.mef1_stretch
                     go = $go; forced = [bool]($DryRun -and -not $go) }
  if ($DryRun) { $go = $true }
  $dec | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 "$ev\decision_s8.json"
  Mark ("decision: pearson {0:+0.000;-0.000} [{1:+0.000;-0.000},{2:+0.000;-0.000}], hot_frac {3:+0.000;-0.000} [{4:+0.000;-0.000},{5:+0.000;-0.000}] -> go={6}{7}" -f
        $d.pearson[0], $d.pearson[1], $d.pearson[2], $d.hot_frac[0], $d.hot_frac[1], $d.hot_frac[2], $dec.go, $(if ($dec.forced) { " (dry-run: forced)" } else { "" }))
  # ---------------- night152 (REPORT) only if the val30 rule passed
  if ($go) {
    if (!(Test-Path "$C_152\_extract_config.json")) { throw "missing night152 VLM cache $C_152" }
    $o152d = "$PR\thera_lora_${tag}_${bn}_dk_night152_s42"     # weekend S4 output; regenerated only if missing
    $o152v = "$PR\thera_lora_${tag}_${bn}_vlm4bnight_dk_night152_s42"
    Infer "LoRA $tag $bn palette NIGHT darkinit night152" "night152" $o152d (@("--reference-cache", $NIGHT) + $lora)
    Infer "LoRA $tag $bn VLM4b night darkinit night152" "night152" $o152v (@("--cache-dir", $C_152) + $lora)
    $e152 = "$RES\night152_s8"
    if (!(Test-Path "$e152\summary.json")) {
      Eval @("--pred", "ThermalGen=$ROOT\runs\thermalgen_L2e20_msrsN_s42", "--pred", "TherA_NIGHT_darkinit=$P5\runs\thera_NIGHT_darkinit_night152_s42",
             "--pred", "TherA_VLM4b_night_darkinit=$P5\runs\thera_vlm4b_night_darkinit_night152_s42", "--pred", "LoRA_dk=$o152d", "--pred", "LoRA_vlm4bnight_dk=$o152v") `
           @("--pair", "LoRA_vlm4bnight_dk:LoRA_dk", "--pair", "LoRA_vlm4bnight_dk:TherA_VLM4b_night_darkinit", "--pair", "LoRA_vlm4bnight_dk:ThermalGen",
             "--pair", "LoRA_dk:ThermalGen") "night152" $e152
      TestLog "night152 = report" "S8: best LoRA $tag $bn + VLM4b night cache + dark init (val30 rule passed, decision_s8.json); eval vs ThermalGen, NIGHT dk, VLM4b night dk (1c), LoRA dk (S4)" "MỚI: LoRA+VLM4b night dk; CŨ: ThermalGen, #8, #10, S4 LoRA dk -> results\night152_s8" }
  } else { Mark "val30 rule not met -> night152 NOT run" }
  # ---------------- package
  Mark "start package"
  Run-Py @("$KIT\pack_s8.py", "--root", $OR, "--zip", $ZIP) "$LOG\s8_pack.log"; Mark "end   package -> $ZIP"
  Mark "S8 DONE"
} catch { Mark "ERROR: $_"; $global:Err = $true }
if ($global:Err) { exit 1 }
