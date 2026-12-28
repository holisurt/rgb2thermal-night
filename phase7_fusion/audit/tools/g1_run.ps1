# CP0+ G1: real timing on the first 10 clean98 images (sorted by name). Outputs only in W:\RGB2Thermal\audit\gpu_tmp\
$ErrorActionPreference = 'Continue'
$G = 'W:\RGB2Thermal\audit\gpu_tmp'
$T = 'W:\RGB2Thermal\audit\tools'
New-Item -ItemType Directory -Force $G, "$G\rgb10" | Out-Null
$keep = (Get-Content W:\RGB2Thermal\P4\P6\night152_clean\night152_clean.json -Raw | ConvertFrom-Json).keep | Sort-Object
$first10 = $keep | Select-Object -First 10
$first10 | ForEach-Object { "$_.png" } | Out-File -Encoding ascii "$G\clean98_first10.txt"
$first10 | ForEach-Object { Copy-Item "W:\RGB2Thermal\P4\C1\msrs\rgb_night152\$_.png" "$G\rgb10\$_.png" }
$log = "$G\g1_log.txt"
"G1 start $(Get-Date -Format s)" | Out-File -Encoding utf8 $log

# 1) ThermalGen, seed 42, index rule over rgb_night (182) = identical seeds to thermalgen_L2e20_msrsN_s42
$t0 = Get-Date
& W:\RGB2Thermal\ThermalGen\.venv\Scripts\python.exe "$T\tg_seed_run.py" --names "$G\clean98_first10.txt" --output "$G\TG_s42" --seed 42 --timing-json "$G\timing_TG.json" *>> $log
"TG wall $(((Get-Date)-$t0).TotalSeconds) s exit $LASTEXITCODE" | Out-File -Append -Encoding utf8 $log

# 2) VLM embedding (4-bit), G:\fresh_test\venv_vlm (read+run only), same prompt v1 as P5\vlm_cache\night_night152
$env:HF_HUB_OFFLINE = '1'; $env:TRANSFORMERS_OFFLINE = '1'
$prompt = 'How would this RGB scene appear in long-wave thermal infrared spectrum at night? Nighttime thermal scene: asphalt and walls have cooled, sky is cold, people and running vehicles are the hottest objects'
$t0 = Get-Date
& G:\fresh_test\venv_vlm\Scripts\python.exe W:\RGB2Thermal\P4\thera_pid_kit\extract_vlm_cache.py --images "$G\rgb10" --out "$G\vlm10" --prompt $prompt *>> $log
"VLM wall $(((Get-Date)-$t0).TotalSeconds) s exit $LASTEXITCODE" | Out-File -Append -Encoding utf8 $log

# 3) TherA-B v1 seed 42 (dark init, per-image VLM cache of night152), exactly the s42 run config
$t0 = Get-Date
& W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe "$T\thera_timed.py" --timing-json "$G\timing_B.json" -- --rgb-dir W:\RGB2Thermal\P4\C1\msrs\rgb_night152 --output-dir "$G\B_s42" --cache-dir W:\RGB2Thermal\P4\P5\vlm_cache\night_night152 --init-mean W:\RGB2Thermal\P4\P5\core_sanity\overfit\train_night_latent_mean.pt --num-steps 100 --cfg-text 3.5 --cfg-image 1.5 --seed 42 --names "$G\clean98_first10.txt" *>> $log
"B wall $(((Get-Date)-$t0).TotalSeconds) s exit $LASTEXITCODE" | Out-File -Append -Encoding utf8 $log
"G1 end $(Get-Date -Format s)" | Out-File -Append -Encoding utf8 $log
