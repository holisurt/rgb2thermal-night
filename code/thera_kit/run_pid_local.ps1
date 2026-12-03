# PID (FLIR c=M) local runner trên RTX 5060 Ti. Mọi lệnh dùng --skip-existing -> chạy lại là resume.
#   powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\run_pid_local.ps1 -Block smoke|night|seeds|all
# Log đầy đủ (stdout+stderr) ở P4\logs\pid_local_<tag>.log; màn hình chỉ in tóm tắt sau mỗi tập.
param([Parameter(Mandatory=$true)][ValidateSet("smoke","night","seeds","all")][string]$Block)
$ErrorActionPreference = "Stop"
$env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
$env:TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD = "1"; $env:TQDM_DISABLE = "1"

$ROOT = "W:\RGB2Thermal\P4"
$PID_ROOT = "$ROOT\PID"
$PY   = "$PID_ROOT\.venv\Scripts\python.exe"
$CFG  = "$PID_ROOT\configs\latent-diffusion\PID-FLIR-c=M_P4.yaml"
$CKPT = "$PID_ROOT\pretrained\PID-FLIR-c=M\flir_c_M.ckpt"
$C1   = "$ROOT\C1\msrs"
$RUNS = "$ROOT\runs"
$LOG  = "$ROOT\logs"
New-Item -ItemType Directory -Force $RUNS, $LOG | Out-Null
foreach ($f in $PY, $CFG, $CKPT) { if (!(Test-Path $f)) { throw "missing $f" } }

function Count-Png($d) { if (Test-Path $d) { @(Get-ChildItem "$d\*.png" -File).Count } else { 0 } }

function Summary($in, $out) {
  $nIn = Count-Png $in; $nOut = Count-Png $out
  $t = "$out\_timing.csv"; $mean = [double]::NaN; $peak = 0; $rows = 0
  if (Test-Path $t) {
    $r = @(Import-Csv $t -Header name, sec, mib); $rows = $r.Count
    if ($rows) { $mean = ($r | Measure-Object -Property sec -Average).Average
                 $peak = ($r | ForEach-Object { [double]$_.mib } | Measure-Object -Maximum).Maximum }
  }
  Write-Host ("  {0}: output {1} / input {2} | timing rows {3} | mean {4:N2} s/ảnh | peak {5:N0} MiB" -f
              (Split-Path $out -Leaf), $nOut, $nIn, $rows, $mean, $peak)
  return $mean
}

function Run-PID($tag, $in, $out, $seed) {
  $log = "$LOG\pid_local_$tag.log"
  $cmd = "`"$PY`" scripts\rgb2ir_vqf8.py --steps 200 --ddim_eta 0.0 --config `"$CFG`" --checkpoint `"$CKPT`" " +
         "--seed $seed --skip-existing --indir `"$in`" --outdir `"$out`""
  Write-Host ">> [$tag] seed=$seed  $in -> $out  (log: $log)  start $(Get-Date -Format 'HH:mm:ss')"
  Add-Content -Path $log -Encoding UTF8 -Value "`n===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $cmd"
  Push-Location $PID_ROOT
  try { cmd /c "`"$cmd >> `"$log`" 2>&1`""; $rc = $LASTEXITCODE } finally { Pop-Location }
  Add-Content -Path $log -Encoding UTF8 -Value "===== exit=$rc $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
  if ($rc -ne 0) { Write-Host "  !! exit code $rc -> xem $log" -ForegroundColor Red }
  return (Summary $in $out)
}

switch ($Block) {
  "smoke" {
    $sm = "$ROOT\_smoke_pid_in"; New-Item -ItemType Directory -Force $sm | Out-Null
    Get-ChildItem "$C1\rgb_night30\*.png" | Sort-Object Name | Select-Object -First 5 | Copy-Item -Destination $sm
    $m = Run-PID "smoke" $sm "$RUNS\_smoke_pid_local" 42
    $eta = $m * (182 + 60)
    Write-Host ("  ETA (182 night + 2x30 seeds) = {0:N0} s = {1:N2} h" -f $eta, ($eta / 3600))
  }
  "night" { Run-PID "night_s42" "$C1\rgb_night" "$RUNS\pid_flirCM_msrsN_local_s42" 42 | Out-Null }
  "seeds" {
    foreach ($s in 123, 456) { Run-PID "night30_s$s" "$C1\rgb_night30" "$RUNS\pid_flirCM_night30_local_s$s" $s | Out-Null }
  }
  "all" {
    & $PSCommandPath -Block night
    & $PSCommandPath -Block seeds
  }
}
