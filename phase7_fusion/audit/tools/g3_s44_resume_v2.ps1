# CP0-finish step 1 (new file): resume TherA-B s44 on clean98 = the TherA line of g3_queue.ps1 with --seed 44 and a new --deadline.
$A = 'W:\RGB2Thermal\audit'; $T = "$A\tools"; $G = "$A\gpu_tmp"; $PROG = 'W:\RGB2Thermal\checkpoints\seed_progress.csv'
$log = "$A\g3_resume_log.txt"; $out = 'W:\RGB2Thermal\P4\P5\runs\thera_vlm4b_night_darkinit_clean98_s44'
"s44 resume start $(Get-Date -Format s) deadline 2026-12-12T15:24" | Out-File -Append -Encoding utf8 $log
"CP0-finish: TherA-B s44 resume running (started $(Get-Date -Format HH:mm))" | Out-File -Encoding utf8 "$A\gpu_progress.txt"
& W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe "$T\thera_timed.py" --timing-json "$G\timing_B_s44_resume.json" --progress-csv $PROG -- --rgb-dir W:\RGB2Thermal\P4\C1\msrs\rgb_night152 --output-dir $out --cache-dir W:\RGB2Thermal\P4\P5\vlm_cache\night_night152 --init-mean W:\RGB2Thermal\P4\P5\core_sanity\overfit\train_night_latent_mean.pt --num-steps 100 --cfg-text 3.5 --cfg-image 1.5 --seed 44 --names "$G\clean98_names.txt" --skip-existing --deadline 2026-12-12T15:24 2>&1 | Out-File -Append -Encoding utf8 $log
$v = & W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe -I "$T\verify_dir.py" $out 98 2>&1 | Select-Object -Last 1
"TherA-B s44 resume exit $LASTEXITCODE verify: $v $(Get-Date -Format s)" | Out-File -Append -Encoding utf8 $log
"CP0-finish: TherA-B s44 resume finished: $v ($(Get-Date -Format HH:mm))" | Out-File -Encoding utf8 "$A\gpu_progress.txt"
