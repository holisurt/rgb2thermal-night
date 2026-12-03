# Phase 4 - Checkpoint 1: TherA condition-matched trên MSRS-C1 (run_local.ps1 -Block A).
#   powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\checkpoint1.ps1
# Block A dùng --skip-existing -> bị ngắt (crash, mất điện, Ctrl+C) thì chạy lại đúng lệnh trên là tự resume.
# Script này KHÔNG tải weights, KHÔNG chạy setup, KHÔNG đụng vào ThermalGen.
# -PreflightOnly: chỉ chạy preflight + in trạng thái, không đổi powercfg, không chạy Block A.
param([switch]$PreflightOnly)
$ErrorActionPreference = "Stop"
$ROOT     = "W:\RGB2Thermal\P4"
$THERA    = "$ROOT\TherA"
$RUNLOCAL = "$ROOT\thera_pid_kit\run_local.ps1"
$C1MSRS   = "$ROOT\C1\msrs"
$OUTDIR   = "$ROOT\runs\thera_matched_msrs_s42"
$LOGDIR   = "$ROOT\logs"
$MIN_FREE_MIB = 6000          # smoke 2026-10-26: TherA peak allocated 5372 MiB + CUDA context

New-Item -ItemType Directory -Force $LOGDIR | Out-Null
$stamp   = Get-Date -Format "yyyyMMdd_HHmmss"
$logFile = "$LOGDIR\checkpoint1_$stamp.log"
Start-Transcript -Path $logFile -Append | Out-Null

function Fail($msg) {
  Write-Host ""; Write-Host "!! PREFLIGHT FAILED: $msg" -ForegroundColor Red
  Write-Host "   Log: $logFile"; Stop-Transcript | Out-Null; exit 1
}
function Count-Png($d) { if (Test-Path $d) { @(Get-ChildItem "$d\*.png" -File).Count } else { 0 } }

try {
  Write-Host "==== Checkpoint 1 | $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') | log: $logFile"

  # ---------- Preflight ----------
  Write-Host "`n---- Preflight"
  foreach ($f in "$THERA\weights\model.pt", "$THERA\weights\palettes\NIGHT.pt", "$THERA\weights\palettes\SUNNY.pt",
                 "$THERA\.venv\Scripts\python.exe", $RUNLOCAL) {
    if (!(Test-Path $f)) { Fail "missing $f" }
    $it = Get-Item $f; Write-Host ("  OK  {0}  ({1:N1} MB)" -f $f, ($it.Length / 1MB))
  }
  if (!(Select-String -Path "$THERA\infer_custom.py" -Pattern "PATCH_RGB2THERMAL" -Quiet)) {
    Fail "TherA\infer_custom.py chưa có PATCH_RGB2THERMAL (cần --skip-existing để resume)"
  }
  Write-Host "  OK  infer_custom.py patched (PATCH_RGB2THERMAL)"

  $nNight = Count-Png "$C1MSRS\rgb_night"; $nDay = Count-Png "$C1MSRS\rgb_day"
  Write-Host "  C1\msrs\rgb_night = $nNight ảnh, C1\msrs\rgb_day = $nDay ảnh"
  if ($nNight -eq 0) { Fail "C1\msrs\rgb_night trống - chạy lại prep_c1.py" }
  if ($nNight -ne 182 -or $nDay -ne 179) { Write-Host "  [warn] kỳ vọng night=182 day=179 (MSRS test)" -ForegroundColor Yellow }

  $nvsmi = Get-Command nvidia-smi -ErrorAction SilentlyContinue
  if (!$nvsmi) { Fail "không tìm thấy nvidia-smi" }
  $q = (& nvidia-smi --query-gpu=name,memory.used,memory.total,utilization.gpu --format=csv,noheader,nounits | Select-Object -First 1).Split(",") | ForEach-Object { $_.Trim() }
  $free = [int]$q[2] - [int]$q[1]
  Write-Host "  GPU $($q[0]): used $($q[1]) / $($q[2]) MiB (free $free MiB), util $($q[3])%"
  # WDDM liệt kê mọi app đồ họa -> chỉ quan tâm python
  $apps = @(& nvidia-smi --query-compute-apps=pid,process_name --format=csv,noheader 2>$null | Where-Object { $_ -match "python" })
  if ($apps.Count -gt 0) { Write-Host "  python trên GPU:"; $apps | ForEach-Object { Write-Host "    $_" } }
  $busy = @(Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match "infer_custom\.py|tg_infer_dir\.py|eval_sampling_steps\.py" })
  if ($busy.Count -gt 0) {
    $busy | ForEach-Object { Write-Host "    PID $($_.ProcessId): $($_.CommandLine)" }
    Fail "đang có tiến trình TherA/ThermalGen khác chạy (xem PID ở trên). Đợi nó xong hoặc tắt nó rồi chạy lại."
  }
  if ($free -lt $MIN_FREE_MIB) { Fail "GPU chỉ còn $free MiB trống (< $MIN_FREE_MIB). Tắt app đang dùng GPU (game, ThermalGen, Colab local...) rồi chạy lại." }
  if ([int]$q[3] -gt 30) { Fail "GPU đang bận (util $($q[3])%). Tắt tiến trình đang dùng GPU rồi chạy lại." }

  $done0 = Count-Png $OUTDIR
  Write-Host "  Output dir: $OUTDIR (đã có $done0 / $($nNight + $nDay) ảnh -> sẽ skip)"
  if ($PreflightOnly) { Write-Host "`nPreflight OK (-PreflightOnly: dừng ở đây)." -ForegroundColor Green; return }

  # ---------- Chặn sleep/hibernate khi cắm điện ----------
  Write-Host "`n---- Power (AC): standby=0, hibernate=0"
  powercfg /change standby-timeout-ac 0
  powercfg /change hibernate-timeout-ac 0

  # ---------- Block A ----------
  Write-Host "`n---- run_local.ps1 -Block A  (start $(Get-Date -Format 'HH:mm:ss'))"
  $t0 = Get-Date
  $ErrorActionPreference = "Continue"     # tqdm ghi ra stderr; không coi là lỗi
  & $RUNLOCAL -Block A
  $ErrorActionPreference = "Stop"
  $wall = (Get-Date) - $t0

  # ---------- Tổng kết ----------
  Write-Host "`n---- Summary  (wall $([int]$wall.TotalHours)h $($wall.Minutes)m $($wall.Seconds)s)"
  $outNames = if (Test-Path $OUTDIR) { @(Get-ChildItem "$OUTDIR\*.png" -File | ForEach-Object { $_.BaseName }) } else { @() }
  $outN = @($outNames | Where-Object { $_ -match "N$" }).Count
  $outD = @($outNames | Where-Object { $_ -match "D$" }).Count
  Write-Host ("  night: {0} / {1} output/input" -f $outN, $nNight)
  Write-Host ("  day  : {0} / {1} output/input" -f $outD, $nDay)
  Write-Host ("  total: {0} / {1}" -f $outNames.Count, ($nNight + $nDay))
  $tcsv = "$OUTDIR\_timing.csv"
  if (Test-Path $tcsv) {
    $rows = @(Import-Csv $tcsv -Header name, sec, mib)
    foreach ($grp in @(@{n="night"; r=@($rows | Where-Object { $_.name -match "N\.png$" })},
                       @{n="day";   r=@($rows | Where-Object { $_.name -match "D\.png$" })},
                       @{n="all";   r=$rows})) {
      if ($grp.r.Count -gt 0) {
        $s = ($grp.r | Measure-Object -Property sec -Average).Average
        $m = ($grp.r | ForEach-Object { [double]$_.mib } | Measure-Object -Maximum).Maximum
        Write-Host ("  {0,-5} timing rows={1,3}  mean {2:N2} s/ảnh  peak VRAM {3:N0} MiB" -f $grp.n, $grp.r.Count, [double]$s, $m)
      }
    }
  } else { Write-Host "  (không có $tcsv)" }
  if ($outNames.Count -lt ($nNight + $nDay)) {
    Write-Host "  !! Chưa đủ ảnh -> xem lỗi trong log, rồi chạy lại đúng lệnh này để resume." -ForegroundColor Yellow
  } else { Write-Host "  CHECKPOINT 1 DONE." -ForegroundColor Green }
  Write-Host "  Log: $logFile"
}
finally {
  try { Stop-Transcript | Out-Null } catch {}
}
