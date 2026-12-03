# CP3 overnight diagnostic batch (C1 protocol, same hyperparameters as CP2). Old runs are only READ.
#   powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\run_diag_cp3.ps1 -Block prep|infer|eval|all
# All inference uses --skip-existing -> re-running a block resumes. Full logs in P4\logs\*_cp3*.log.
param([Parameter(Mandatory=$true)][ValidateSet("prep","infer","eval","all")][string]$Block)
$ErrorActionPreference = "Stop"
$env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"

$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $THERA = "$ROOT\TherA"; $PIDR = "$ROOT\PID"
$C1 = "$ROOT\C1"; $MS = "$C1\msrs"; $RUNS = "$ROOT\runs"; $RES = "$ROOT\results"; $LOG = "$ROOT\logs"
$PY_T = "$THERA\.venv\Scripts\python.exe"          # TherA venv: read-only use (TherA, prep, eval)
$PY_P = "$PIDR\.venv\Scripts\python.exe"
$PY_G = "W:\RGB2Thermal\ThermalGen\.venv\Scripts\python.exe"
$DT = "$RES\diag_timing"
New-Item -ItemType Directory -Force $RUNS, $LOG, $DT | Out-Null

function Mark($msg) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $msg"; Write-Host $l; Add-Content -Encoding UTF8 "$DT\phases.txt" $l }
function Browsers { $b = @(Get-Process chrome, msedge, firefox, brave, opera -ErrorAction SilentlyContinue)
  if ($b.Count) { ($b | Group-Object Name | ForEach-Object { "$($_.Name)x$($_.Count)" }) -join "," } else { "none" } }
function Run-Cmd($cmd, $log, $cwd) {
  Add-Content -Encoding UTF8 $log "`n===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $cmd"
  Push-Location $cwd
  try { cmd /c "`"$cmd >> `"$log`" 2>&1`""; $rc = $LASTEXITCODE } finally { Pop-Location }
  Add-Content -Encoding UTF8 $log "===== exit=$rc $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
  if ($rc -ne 0) { throw "exit $rc -> $log" }
}
function Count-Png($d) { if (Test-Path $d) { @(Get-ChildItem "$d\*.png" -File).Count } else { 0 } }
function Done($tag, $in, $out) {
  $t = "$out\_timing.csv"; $s = ""
  if (Test-Path $t) { $r = @(Import-Csv $t -Header name, sec, mib)
    $s = "mean {0:N2} s/img, peak {1:N0} MiB" -f ($r | ForEach-Object { [double]$_.sec } | Measure-Object -Average).Average,
         ($r | ForEach-Object { [double]$_.mib } | Measure-Object -Maximum).Maximum }
  Mark ("end   {0}: {1}/{2} png | {3} | browsers: {4}" -f $tag, (Count-Png $out), (Count-Png $in), $s, (Browsers))
}
function Thera($tag, $in, $out, $cache) {
  Mark "start $tag (TherA $cache seed 42) | browsers: $(Browsers)"
  Run-Cmd "`"$PY_T`" infer_custom.py --rgb-dir `"$in`" --output-dir `"$out`" --reference-cache weights\palettes\$cache.pt --checkpoint weights --seed 42 --per-image-seed --skip-existing" "$LOG\thera_cp3.log" $THERA
  Done $tag $in $out
}
function TG($tag, $in, $out) {
  Mark "start $tag (ThermalGen L/2 euler20 cfg2 MSRS seed 42) | browsers: $(Browsers)"
  Run-Cmd "`"$PY_G`" `"$KIT\tg_infer_dir.py`" --input `"$in`" --output `"$out`" --model xjh19972/ThermalGen-L-2 --solver euler --nfe 20 --cfg 2 --style MSRS --seed 42 --skip-existing" "$LOG\thermalgen_cp3.log" $ROOT
  Done $tag $in $out
}
function PIDrun($tag, $in, $out) {
  Mark "start $tag (PID FLIR c=M ddim200 eta0 seed 42) | browsers: $(Browsers)"
  $env:TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD = "1"; $env:TQDM_DISABLE = "1"
  try {
    Run-Cmd ("`"$PY_P`" scripts\rgb2ir_vqf8.py --steps 200 --ddim_eta 0.0 --config `"$PIDR\configs\latent-diffusion\PID-FLIR-c=M_P4.yaml`" " +
             "--checkpoint `"$PIDR\pretrained\PID-FLIR-c=M\flir_c_M.ckpt`" --seed 42 --skip-existing --indir `"$in`" --outdir `"$out`"") "$LOG\pid_local_$tag.log" $PIDR
  } finally { Remove-Item Env:\TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD, Env:\TQDM_DISABLE -ErrorAction SilentlyContinue }
  Done $tag $in $out
}

switch ($Block) {
 "prep" {
   & $PY_T "$KIT\make_subsets_cp3.py" day30; if ($LASTEXITCODE) { throw "day30" }
   if (!(Test-Path "$C1\flir20\manifest_c1.json")) {
     $stage = "$ROOT\_tmp_flir20_src"
     & $PY_T "$KIT\make_subsets_cp3.py" flir20 --stage $stage; if ($LASTEXITCODE) { throw "flir20 stage" }
     & $PY_T "$KIT\prep_c1.py" --dataset flir --rgb-dir "$stage\rgb" --ir-dir "$stage\ir" --names-file "$C1\flir20_names.txt" --out "$C1\flir20"
     $rc = $LASTEXITCODE
     Remove-Item -Recurse -Force $stage -Confirm:$false   # temp dir created by this script only
     if ($rc) { throw "prep_c1 flir20" }
   }
   & $PY_T "$KIT\enhance_input.py" --in "$MS\rgb_night30" --out "$MS\rgb_night30_enh" --log "$RES\diag_night30_enh\enhance_input_log.csv"
   if ($LASTEXITCODE) { throw "enhance" }
 }
 "infer" {
   $stamp = Get-Date -Format "yyyyMMdd_HHmmss"; $GPUCSV = "$DT\gpu_$stamp.csv"
   $mon = Start-Job -ArgumentList $GPUCSV -ScriptBlock {
     param($csv)
     "t,temp_C,power_W,clk_gr_MHz,clk_mem_MHz,mem_used_MiB,util_pct,event_reasons,py_dedicated_MiB,py_shared_MiB" | Set-Content -Encoding UTF8 $csv
     while ($true) {
       $q = (& nvidia-smi --query-gpu=temperature.gpu,power.draw,clocks.gr,clocks.mem,memory.used,utilization.gpu,clocks_event_reasons.active --format=csv,noheader,nounits) -replace " ", ""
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
   Mark "infer begin | gpu log $GPUCSV | browsers: $(Browsers) | $((& nvidia-smi --query-gpu=memory.used --format=csv,noheader))"
   $jobs = @(
     { TG     "tg_day30"         "$MS\rgb_day30"       "$RUNS\thermalgen_L2e20_msrsD30_s42" },
     { PIDrun "day30_s42"        "$MS\rgb_day30"       "$RUNS\pid_flirCM_msrsD30_local_s42" },
     { PIDrun "flir20_s42"       "$C1\flir20\rgb_all"  "$RUNS\pid_flirCM_flir20_local_s42" },
     { PIDrun "night30enh_s42"   "$MS\rgb_night30_enh" "$RUNS\pid_flirCM_night30enh_local_s42" },
     { Thera  "thera_day30"      "$MS\rgb_day30"       "$RUNS\thera_SUNNY_msrsD30_s42" "SUNNY" },
     { Thera  "thera_night30enh" "$MS\rgb_night30_enh" "$RUNS\thera_NIGHT_night30enh_s42" "NIGHT" })
   try {
     foreach ($j in $jobs) { try { & $j } catch { Mark "ERROR (skipped) $($j.ToString().Trim()): $_" } }   # one failing model does not stop the rest
   } finally { Stop-Job $mon; Remove-Job $mon; Mark "infer end" }
 }
 "eval" {
   $ev = { param($out) Mark "eval $out" }
   & $ev "diag_day30"
   & $PY_T "$KIT\diag_eval.py" --gt "$MS\ir_all" --rgb "$MS\rgb_all" --manifest "$MS\manifest_day30.json" --cond day `
     --pred "ThermalGen=$RUNS\thermalgen_L2e20_msrsD30_s42" --pred "TherA_SUNNY=$RUNS\thera_SUNNY_msrsD30_s42" `
     --pred "PID=$RUNS\pid_flirCM_msrsD30_local_s42" --skip-incomplete --out "$RES\diag_day30"
   if ($LASTEXITCODE) { throw "diag_day30" }
   & $ev "diag_flir20"
   & $PY_T "$KIT\diag_eval.py" --gt "$C1\flir20\ir_all" --rgb "$C1\flir20\rgb_all" --manifest "$C1\flir20\manifest_c1.json" `
     --pred "PID=$RUNS\pid_flirCM_flir20_local_s42" --skip-incomplete --out "$RES\diag_flir20"
   if ($LASTEXITCODE) { throw "diag_flir20" }
   & $ev "diag_night30_enh"
   & $PY_T "$KIT\diag_eval.py" --gt "$MS\ir_all" --rgb "$MS\rgb_all" --manifest "$MS\manifest_c1.json" --cond night --names-dir "$MS\rgb_night30" `
     --pred "TherA_enh=$RUNS\thera_NIGHT_night30enh_s42" --pred "PID_enh=$RUNS\pid_flirCM_night30enh_local_s42" `
     --pred "TherA=$RUNS\thera_matched_msrs_s42" --pred "PID=$RUNS\pid_flirCM_msrsN_local_s42" --pred "ThermalGen=$RUNS\thermalgen_L2e20_msrsN_s42" `
     --baseline-rgb "BL_RGBenh_gray=$MS\rgb_night30_enh" --pair "TherA_enh:TherA" --pair "PID_enh:PID" --skip-incomplete --out "$RES\diag_night30_enh"
   if ($LASTEXITCODE) { throw "diag_night30_enh" }
 }
 "all" {
   & $PSCommandPath -Block prep; if (!$?) { throw "prep" }
   & $PSCommandPath -Block infer; if (!$?) { throw "infer" }
   & $PSCommandPath -Block eval
 }
}
