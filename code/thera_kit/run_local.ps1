# Phase 4 local runner (RTX 5060 Ti 8GB, Windows PowerShell). Usage:
#   .\run_local.ps1 -Block setup | smoke | A | B | C | D | eval
# Every inference call uses --skip-existing -> safe to re-run a block after a crash.
param([Parameter(Mandatory=$true)][string]$Block)
$env:PYTHONUTF8="1"; $env:PYTHONIOENCODING="utf-8"
$ErrorActionPreference = "Continue"
$ROOT   = "W:\RGB2Thermal\P4"                     # <-- chỉnh nếu khác
$KIT    = "$ROOT\thera_pid_kit"
$THERA  = "$ROOT\TherA"
$C1     = "$ROOT\C1"
$RUNS   = "$ROOT\runs"
$RES    = "$ROOT\results"
$LOG    = "$ROOT\logs"
$PIDRUNS = "$ROOT\pid_runs"                        # máy này không có Drive for desktop: tải MyDrive\RGB2Thermal_P4\runs\pid_* từ Colab về đây
# ThermalGen: điền đúng lệnh inference Phase 1.3 của bạn (L/2, Euler20). {IN} {OUT} {CFG} {STYLE} {SEED} sẽ được thay.
#   Wrapper tg_infer_dir.py chỉ import hàm Phase 1.3 (eval_sampling_steps.py), không sửa code ThermalGen.
$TG_CMD = "W:\RGB2Thermal\ThermalGen\.venv\Scripts\python.exe W:\RGB2Thermal\P4\thera_pid_kit\tg_infer_dir.py --input `"{IN}`" --output `"{OUT}`" --model xjh19972/ThermalGen-L-2 --solver euler --nfe 20 --cfg {CFG} --style {STYLE} --seed {SEED} --skip-existing"
New-Item -ItemType Directory -Force $RUNS,$RES,$LOG | Out-Null

$THERA_EXTRA = @()                                 # OOM ở smoke -> đổi thành @("--target-size","384")
function Thera($in, $out, $cache, $seed) {
  Push-Location $THERA
  $ck = if (Test-Path "$THERA\weights\model.pt") { "weights" } else { "weights\checkpoint" }
  & "$THERA\.venv\Scripts\python.exe" infer_custom.py --rgb-dir $in --output-dir $out `
      --reference-cache "weights\palettes\$cache.pt" --checkpoint $ck @THERA_EXTRA `
      --seed $seed --per-image-seed --skip-existing 2>&1 | Tee-Object -Append "$LOG\thera.log"
  Pop-Location
}
function TG($in, $out, $cfg, $style, $seed) {
  $c = $TG_CMD.Replace("{IN}",$in).Replace("{OUT}",$out).Replace("{CFG}",$cfg).Replace("{STYLE}",$style).Replace("{SEED}",$seed)
  Write-Host ">> $c"; cmd /c "$c 2>&1" | Tee-Object -Append "$LOG\thermalgen.log"
}
function Ev($tag, $ds, $pred) {
  $py = "$THERA\.venv\Scripts\python.exe"
  if (!(Test-Path $pred)) { Write-Host "skip eval $tag (missing $pred)"; return }
  & $py "$KIT\eval_common.py" --gt "$C1\$ds\ir_all" --pred $pred --manifest "$C1\$ds\manifest_c1.json" --tag $tag --out "$RES\common"
  & $py "$KIT\struct_eval.py" --rgb "$C1\$ds\rgb_all" --gt "$C1\$ds\ir_all" --pred $pred --manifest "$C1\$ds\manifest_c1.json" --tag $tag --out "$RES\struct"
}
function Seeds($tag, $dirs) {
  $py = "$THERA\.venv\Scripts\python.exe"
  $ok = $true; foreach ($d in $dirs) { if (!(Test-Path $d)) { $ok = $false } }
  if ($ok) { & $py "$KIT\struct_eval.py" --rgb "$C1\msrs\rgb_all" --seed-dirs $dirs --tag $tag --out "$RES\struct" }
  else { Write-Host "skip seeds $tag (missing dirs)" }
}

switch ($Block) {
 "setup" {
   Set-Location $ROOT
   if (!(Test-Path $THERA)) { git clone https://github.com/donkeymouse/TherA.git }
   Set-Location $THERA; git log -1 --format="TherA commit %H %cd"
   python -m venv .venv
   & .\.venv\Scripts\python.exe -m pip install --upgrade pip
   # RTX 50xx (sm_120) cần PyTorch build CUDA 12.8+
   & .\.venv\Scripts\pip.exe install torch torchvision --index-url https://download.pytorch.org/whl/cu128
   & .\.venv\Scripts\pip.exe install -r requirements.txt
   & .\.venv\Scripts\pip.exe install -U huggingface_hub torchmetrics torch-fidelity lpips scikit-image opencv-python piq
   & .\.venv\Scripts\python.exe -c "import torch;print(torch.__version__, torch.cuda.get_device_name(0), torch.cuda.get_device_capability())"
   # bỏ TherA-VLM (chỉ cần cho chế độ LLaVA on-the-fly) để tải nhanh hơn
   if (Test-Path .\.venv\Scripts\hf.exe) { & .\.venv\Scripts\hf.exe download donkeymouse/TherA --local-dir weights --exclude "TherA-VLM/*" }
   else { & .\.venv\Scripts\huggingface-cli.exe download donkeymouse/TherA --local-dir weights --exclude "TherA-VLM/*" }
   if (!(Test-Path weights\model.pt) -and !(Test-Path weights\checkpoint\model.pt)) { Write-Host "!! model.pt not found - check download layout" }
   Get-ChildItem weights\reference_caches
   powercfg /change standby-timeout-ac 0; powercfg /change hibernate-timeout-ac 0   # không cho PC ngủ khi chạy qua đêm
   & .\.venv\Scripts\python.exe "$KIT\patch_thera.py"
 }
 "smoke" {   # 5 night images -> s/img + peak VRAM in _timing.csv
   $sm = "$ROOT\smoke_in"; New-Item -ItemType Directory -Force $sm | Out-Null
   Get-ChildItem "$C1\msrs\rgb_night30\*.png" | Select-Object -First 5 | Copy-Item -Destination $sm
   Thera $sm "$RUNS\_smoke_thera" "NIGHT" 42
   Get-Content "$RUNS\_smoke_thera\_timing.csv"
 }
 "A" {   # 15:15-19:00 unattended: condition-matched TherA on MSRS-C1 (night->NIGHT cache, day->SUNNY cache)
   Thera "$C1\msrs\rgb_night" "$RUNS\thera_matched_msrs_s42" "NIGHT" 42
 }
 "B" {   # 19:00-21:00 at home: ThermalGen on the SAME C1 inputs (anchor to frozen phases), then first evals
   TG "$C1\msrs\rgb_all" "$RUNS\thermalgen_L2e20_msrs_s42" 2 "MSRS" 42
   TG "$C1\flir\rgb_all" "$RUNS\thermalgen_L2e20_flir_s42" 4 "FLIR" 42
   Ev "ThermalGen_L2e20_MSRS" "msrs" "$RUNS\thermalgen_L2e20_msrs_s42"
   Ev "TherA_matched_MSRS"    "msrs" "$RUNS\thera_matched_msrs_s42"
   Ev "PID_flirCM_MSRS"       "msrs" "$PIDRUNS\pid_flirCM_msrs_s42"
 }
 "C" {   # 21:00-02:00: seed stability + NIGHT-vs-SUNNY cache ablation on night images
   foreach ($s in 123,456) {
     Thera "$C1\msrs\rgb_night30" "$RUNS\thera_matched_night30_s$s" "NIGHT" $s
     TG    "$C1\msrs\rgb_night30" "$RUNS\thermalgen_L2e20_night30_s$s" 2 "MSRS" $s
   }
   Thera "$C1\msrs\rgb_night" "$RUNS\thera_SUNNYonNight_msrs_s42" "SUNNY" 42
 }
 "D" {   # 02:00-morning unattended: TherA FLIR-C1 (cache NIGHT, declared), then all evals
   Thera "$C1\flir\rgb_all" "$RUNS\thera_NIGHT_flir_s42" "NIGHT" 42
   & $PSCommandPath -Block eval
 }
 "eval" {
   Ev "ThermalGen_L2e20_MSRS" "msrs" "$RUNS\thermalgen_L2e20_msrs_s42"
   Ev "TherA_matched_MSRS"    "msrs" "$RUNS\thera_matched_msrs_s42"
   Ev "TherA_SUNNYonNight"    "msrs" "$RUNS\thera_SUNNYonNight_msrs_s42"
   Ev "PID_flirCM_MSRS"       "msrs" "$PIDRUNS\pid_flirCM_msrs_s42"
   Ev "ThermalGen_L2e20_FLIR" "flir" "$RUNS\thermalgen_L2e20_flir_s42"
   Ev "TherA_NIGHT_FLIR"      "flir" "$RUNS\thera_NIGHT_flir_s42"
   Ev "PID_flirCM_FLIR"       "flir" "$PIDRUNS\pid_flirCM_flir_s42"
   # night30 seed-42 dirs: struct_eval matches by filename, so the full-run dir works as seed 42
   Seeds "Seeds_TherA"      @("$RUNS\thera_matched_msrs_s42","$RUNS\thera_matched_night30_s123","$RUNS\thera_matched_night30_s456")
   Seeds "Seeds_ThermalGen" @("$RUNS\thermalgen_L2e20_msrs_s42","$RUNS\thermalgen_L2e20_night30_s123","$RUNS\thermalgen_L2e20_night30_s456")
   Seeds "Seeds_PID"        @("$PIDRUNS\pid_flirCM_msrs_s42","$PIDRUNS\pid_flirCM_night30_s123","$PIDRUNS\pid_flirCM_night30_s456")
 }
 default { Write-Host "unknown block" }
}
