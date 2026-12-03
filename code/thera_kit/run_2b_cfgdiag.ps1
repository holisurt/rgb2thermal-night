# 2b diagnostic (val30 only, 4 images): is the washed-out output of learned palettes caused by CFG extrapolation?
# NIGHT vs learned palette, each at (cfg-text, cfg-image) = (0,0) [= eps_full only, what training optimizes] and (1,0).
# The (3.5,1.5) outputs already exist from run_2b.ps1 / run_p1_overnight.ps1. Pauses if a browser is running.
#   powershell -ExecutionPolicy Bypass -File W:\RGB2Thermal\P4\thera_pid_kit\run_2b_cfgdiag.ps1 -Palette W:\...\step_2000.pt -Tag s2000
param([Parameter(Mandatory=$true)][string]$Palette, [Parameter(Mandatory=$true)][string]$Tag)
$ErrorActionPreference = "Stop"; $env:PYTHONUTF8 = "1"
$ROOT = "W:\RGB2Thermal\P4"; $THERA = "$ROOT\TherA"; $P5 = "$ROOT\P5"; $PY_T = "$THERA\.venv\Scripts\python.exe"
$D = "$P5\palette_learn\_diag"; $IN = "$D\names"; $LOG = "$P5\logs\thera_2b_cfgdiag.log"
$b = @(Get-Process chrome, msedge, firefox, brave, opera, vivaldi -ErrorAction SilentlyContinue)
if ($b.Count) { Write-Host "PAUSE: browser running"; exit 3 }
$jobs = @(@("NIGHT", "$THERA\weights\palettes\NIGHT.pt"), @($Tag, $Palette))
foreach ($j in $jobs) { foreach ($cf in @(@(0, 0), @(1, 0))) {
  $out = "$D\cfg_$($j[0])_t$($cf[0])_i$($cf[1])"
  Push-Location $THERA
  try { cmd /c "`"`"$PY_T`" infer_custom.py --rgb-dir `"$IN`" --output-dir `"$out`" --reference-cache `"$($j[1])`" --checkpoint weights --seed 42 --per-image-seed --skip-existing --cfg-text $($cf[0]) --cfg-image $($cf[1]) >> `"$LOG`" 2>&1`""
        if ($LASTEXITCODE) { throw "exit $LASTEXITCODE ($out)" } } finally { Pop-Location }
  Write-Host "done $out"
} }
