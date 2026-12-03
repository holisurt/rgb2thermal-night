# CP-A step B (CPU): fusion F0-F4 with P5\fusion\selected_params.json on the REPORT split night152 (frozen test subset).
# Methods without a selected config (F3: none feasible on dev) are skipped, criterion/grid unchanged.
# 480 px (tol 4) + 256 px (tol 2, comparable with CP2/CP3) tables; pairs F4-F0, F2-F1, F2-F0. Resumable.
$ErrorActionPreference = "Stop"; $env:PYTHONUTF8 = "1"
$ROOT = "W:\RGB2Thermal\P4"; $KIT = "$ROOT\thera_pid_kit"; $MS = "$ROOT\C1\msrs"; $P5 = "$ROOT\P5"
$PY = "$ROOT\TherA\.venv\Scripts\python.exe"; $OUT = "$P5\fusion\night152"; $LOG = "$P5\logs\fusion_night152.log"
$TG = "$ROOT\runs\thermalgen_L2e20_msrsN_s42"; $TH = "$ROOT\runs\thera_matched_msrs_s42"; $N152 = "$MS\rgb_night152"
New-Item -ItemType Directory -Force $OUT | Out-Null
function L($m) { $l = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Write-Host $l; Add-Content -Encoding UTF8 $LOG $l }
function X([string[]]$a) { L ">> $($a -join ' ')"; $o = $ErrorActionPreference; $ErrorActionPreference = "Continue"
  try { & $PY @a 2>&1 | ForEach-Object { "$_" } | Out-File -Append -Encoding utf8 $LOG; $rc = $LASTEXITCODE } finally { $ErrorActionPreference = $o }
  if ($rc) { throw "exit $rc" } }
$sel = (Get-Content "$P5\fusion\selected_params.json" -Raw | ConvertFrom-Json).selected
$preds = @()
foreach ($m in "F0", "F1", "F2", "F3", "F4") {
  $s = $sel.$m
  if ($m -ne "F0" -and $null -eq $s.params) { L "SKIP $m : $($s.note)"; continue }
  $a = @("$KIT\fuse.py", "--tg", $TG, "--method", $m, "--names-dir", $N152, "--out", "$OUT\$m", "--skip-existing")
  if ($m -eq "F1") { $a += @("--guide", "$MS\rgb_all") } elseif ($m -ne "F0") { $a += @("--guide", $TH) }
  if ($s.params) { foreach ($p in $s.params.PSObject.Properties) { $a += @("--$($p.Name.Replace('_','-'))", "$($p.Value)") } }
  X $a; $preds += @("--pred", "$m=$OUT\$m")
}
$pairs = @("--pair", "F4:F0", "--pair", "F2:F1", "--pair", "F2:F0")
$common = @("--gt", "$MS\ir_all", "--rgb", "$MS\rgb_all", "--manifest", "$MS\manifest_night152.json", "--device", "cpu")
X (@("$KIT\diag_eval_v2.py") + $common + $preds + $pairs + @("--size", "480", "--tol", "4", "--out", "$P5\results\fusion_night152_480"))
X (@("$KIT\diag_eval_v2.py") + $common + $preds + $pairs + @("--size", "256", "--tol", "2", "--out", "$P5\results\fusion_night152_256"))
L "DONE fusion night152"
