# CP-A step C: TherA RAINY on the REPORT split night152 (DDIM100, 3.5/1.5, seed 42 per-image) + diag_eval_v2 night152 with
# TherA NIGHT (CP2 run runs\thera_matched_msrs_s42, not re-run), ThermalGen (CP2 run); pair RAINY-NIGHT. Resumable.
$ErrorActionPreference = "Stop"; $env:PYTHONUTF8 = "1"
$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $THERA = "$ROOT\TherA"; $MS = "$ROOT\C1\msrs"; $P5 = "$ROOT\P5"
$PY = "$THERA\.venv\Scripts\python.exe"; $OUT = "$P5\runs\thera_RAINY_night152_s42"; $PH = "$P5\logs\rainy152_phases.txt"
function Mark($m) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Write-Host $l; Add-Content -Encoding UTF8 $PH $l }
function Run-Cmd($cmd, $log, $cwd) {
  Add-Content -Encoding UTF8 $log "`n===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $cmd"
  Push-Location $cwd; try { cmd /c "`"$cmd >> `"$log`" 2>&1`""; $rc = $LASTEXITCODE } finally { Pop-Location }
  if ($rc -ne 0) { throw "exit $rc -> $log" } }
$b = @(Get-Process chrome, msedge, firefox, brave, opera, vivaldi -ErrorAction SilentlyContinue)
if ($b.Count) { Mark "PAUSE: browser running"; exit 3 }
Mark "start TherA RAINY night152"
Run-Cmd "`"$PY`" infer_custom.py --rgb-dir `"$MS\rgb_night152`" --output-dir `"$OUT`" --reference-cache weights\palettes\RAINY.pt --checkpoint weights --seed 42 --per-image-seed --skip-existing" "$P5\logs\thera_rainy152.log" $THERA
$n = @(Get-ChildItem "$OUT\*.png").Count; $t = @(Import-Csv "$OUT\_timing.csv" -Header n, s, m)
Mark ("end   TherA RAINY night152: {0}/152, mean {1:N2} s/img, peak {2} MiB" -f $n, ($t | % { [double]$_.s } | Measure-Object -Average).Average, ($t | % { [int]$_.m } | Measure-Object -Maximum).Maximum)
Mark "start eval night152"
Run-Cmd ("`"$PY`" `"$KIT\diag_eval_v2.py`" --gt `"$MS\ir_all`" --rgb `"$MS\rgb_all`" --manifest `"$MS\manifest_night152.json`" " +
         "--pred `"ThermalGen=$ROOT\runs\thermalgen_L2e20_msrsN_s42`" --pred `"TherA_NIGHT=$ROOT\runs\thera_matched_msrs_s42`" --pred `"TherA_RAINY=$OUT`" " +
         "--pair TherA_RAINY:TherA_NIGHT --pair TherA_RAINY:ThermalGen --device cuda --out `"$P5\results\night152_rainy`"") "$P5\logs\eval_rainy152.log" $ROOT
Mark "end   eval night152"
