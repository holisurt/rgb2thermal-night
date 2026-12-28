# CP0+ G3 seed queue (D21). Never writes into *_s42 dirs. Stop: create W:\RGB2Thermal\audit\GPU_STOP (checked between seeds);
# TherA runs use thera_infer_lora --deadline (no image started that cannot end before 07:48).
$ErrorActionPreference = 'Continue'
$A = 'W:\RGB2Thermal\audit'; $T = "$A\tools"; $G = "$A\gpu_tmp"
$PROG = 'W:\RGB2Thermal\checkpoints\seed_progress.csv'
$DEADLINE = [datetime]'2026-12-12 07:48'
if (-not (Test-Path $PROG)) { 'model,seed,image,time,sec,status' | Out-File -Encoding utf8 $PROG }
function Set-Gpu($m) { "$m (updated $(Get-Date -Format HH:mm))" | Out-File -Encoding utf8 "$A\gpu_progress.txt" }
function Test-Space { $f = (Get-PSDrive W).Free / 1GB; if ($f -lt 10) { "$(Get-Date -Format s) STOP G3: W: free $([math]::Round($f,1)) GB < 10" | Add-Content -Encoding utf8 "$A\errors.txt"; return $false }; return $true }
function Test-Seed($dir, $n) {
  $py = 'W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe'
  $r = & $py -I "$T\verify_dir.py" $dir $n 2>&1 | Select-Object -Last 1
  return "$r"
}
$log = "$A\g3_log.txt"
"G3 start $(Get-Date -Format s)" | Out-File -Encoding utf8 $log
# ---- 1) ThermalGen seeds 43-51 on night152 (one process, model loaded once)
if (Test-Space) {
  Set-Gpu 'G3 TG seeds 43-51 on night152 running'
  $seeds = '43,44,45,46,47,48,49,50,51'
  & W:\RGB2Thermal\ThermalGen\.venv\Scripts\python.exe "$T\tg_seed_run.py" --names "$G\night152_names.txt" --seeds $seeds --output 'W:\RGB2Thermal\P4\runs\thermalgen_L2e20_msrsN_night152_s{seed}' --progress-csv $PROG --timing-json "$G\timing_TG_G3.json" --skip-existing 2>&1 | Out-File -Append -Encoding utf8 $log
  "TG exit $LASTEXITCODE $(Get-Date -Format s)" | Out-File -Append -Encoding utf8 $log
  foreach ($s in 43..51) { $v = Test-Seed "W:\RGB2Thermal\P4\runs\thermalgen_L2e20_msrsN_night152_s$s" 152; "TG s$s verify: $v" | Out-File -Append -Encoding utf8 $log }
}
# ---- 2) TherA-B v1 seeds 43, 44, ... on clean98 until the deadline
$done = @()
foreach ($k in 43..60) {
  if (Test-Path "$A\GPU_STOP") { "GPU_STOP flag -> stop before seed $k" | Out-File -Append -Encoding utf8 $log; break }
  if ((Get-Date).AddMinutes(2) -gt $DEADLINE) { "deadline reached before seed $k" | Out-File -Append -Encoding utf8 $log; break }
  if (-not (Test-Space)) { break }
  Set-Gpu "G3 TherA-B seed $k on clean98 running; finished TherA seeds: $($done -join ',')"
  $out = "W:\RGB2Thermal\P4\P5\runs\thera_vlm4b_night_darkinit_clean98_s$k"
  & W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe "$T\thera_timed.py" --timing-json "$G\timing_B_s$k.json" --progress-csv $PROG -- --rgb-dir W:\RGB2Thermal\P4\C1\msrs\rgb_night152 --output-dir $out --cache-dir W:\RGB2Thermal\P4\P5\vlm_cache\night_night152 --init-mean W:\RGB2Thermal\P4\P5\core_sanity\overfit\train_night_latent_mean.pt --num-steps 100 --cfg-text 3.5 --cfg-image 1.5 --seed $k --names "$G\clean98_names.txt" --skip-existing --deadline 2026-12-12T07:48 2>&1 | Out-File -Append -Encoding utf8 $log
  $v = Test-Seed $out 98
  "TherA-B s$k exit $LASTEXITCODE verify: $v $(Get-Date -Format s)" | Out-File -Append -Encoding utf8 $log
  if ($v -like 'COMPLETE*') { $done += $k } else { break }
}
Set-Gpu "G3 finished; TG seeds 43-51 (see g3_log); TherA-B complete seeds: $($done -join ',')"
"G3 end $(Get-Date -Format s) TherA complete: $($done -join ',')" | Out-File -Append -Encoding utf8 $log
