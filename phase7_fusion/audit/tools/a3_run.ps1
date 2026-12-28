# CP0+ A3 (CPU only): A3a full re-eval night152, A3c 20-image re-run, A3b D20 re-run. Outputs only under W:\RGB2Thermal\audit\
$env:OMP_NUM_THREADS = '2'; $env:MKL_NUM_THREADS = '2'; $env:OPENBLAS_NUM_THREADS = '2'
$env:CUDA_VISIBLE_DEVICES = ''
$PY = 'W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe'
$K = 'W:\RGB2Thermal\P4\thera_pid_kit'; $MS = 'W:\RGB2Thermal\P4\C1\msrs'; $A = 'W:\RGB2Thermal\audit'
$TG = 'W:\RGB2Thermal\P4\runs\thermalgen_L2e20_msrsN_s42'; $SA = 'W:\RGB2Thermal\P4\P5\runs\thera_NIGHT_darkinit_night152_s42'; $SB = 'W:\RGB2Thermal\P4\P5\runs\thera_vlm4b_night_darkinit_night152_s42'
$log = "$A\a3_log.txt"
"A3 start $(Get-Date -Format s)" | Out-File -Encoding utf8 $log
Push-Location $K
& $PY diag_eval_v2.py --gt "$MS\ir_all" --rgb "$MS\rgb_all" --manifest "$MS\manifest_night152.json" --pred "ThermalGen=$TG" --pred "TherA_NIGHT_darkinit=$SA" --pred "TherA_VLM4b_night_darkinit=$SB" --no-kid --no-baselines --device cpu --size 256 --tol 2 --out "$A\repro_eval" 2>&1 | Out-File -Append -Encoding utf8 $log
"A3a end $(Get-Date -Format s) exit $LASTEXITCODE" | Out-File -Append -Encoding utf8 $log
# A3c: 20 first night152 stems (sorted) as a names-dir of empty marker files
New-Item -ItemType Directory -Force "$A\a3c_names" | Out-Null
(Get-ChildItem "$MS\rgb_night152" -Filter *.png | Sort-Object Name | Select-Object -First 20) | ForEach-Object { if (-not (Test-Path "$A\a3c_names\$($_.Name)")) { New-Item -ItemType File "$A\a3c_names\$($_.Name)" | Out-Null } }
& $PY diag_eval_v2.py --gt "$MS\ir_all" --rgb "$MS\rgb_all" --manifest "$MS\manifest_night152.json" --names-dir "$A\a3c_names" --pred "ThermalGen=$TG" --pred "TherA_NIGHT_darkinit=$SA" --pred "TherA_VLM4b_night_darkinit=$SB" --no-kid --no-baselines --device cpu --size 256 --tol 2 --out "$A\repro_eval20" 2>&1 | Out-File -Append -Encoding utf8 $log
"A3c end $(Get-Date -Format s) exit $LASTEXITCODE" | Out-File -Append -Encoding utf8 $log
& $PY -I "$A\tools\a3_compare.py" 2>&1 | Out-File -Append -Encoding utf8 $log
Pop-Location
& $PY "$A\tools\a3b_d20.py" "$A\repro_eval\per_image.csv" 2>&1 | Out-File -Append -Encoding utf8 $log
"A3b end $(Get-Date -Format s) exit $LASTEXITCODE" | Out-File -Append -Encoding utf8 $log
