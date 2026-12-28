# CP3 final chain (new file): stats for every tag, mechanism summaries, hypotheses, tables, report parts, figures.
# usage: powershell -File cp3_finalize.ps1 [-NoFigs]
param([switch]$NoFigs)
$ErrorActionPreference = 'Continue'
$py = 'W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe'
$tools = 'W:\RGB2Thermal\P4\P7\tools'
$env:OMP_NUM_THREADS = '1'
$failed = @()
function Invoke-Step([string]$label, [string[]]$pyArgs) {
    $t0 = Get-Date
    $out = & $py -I @pyArgs 2>&1
    $rc = $LASTEXITCODE
    $last = ($out | Where-Object { $_ -is [string] } | Select-Object -Last 1)
    "{0} rc {1} {2:N0}s :: {3}" -f $label, $rc, ((Get-Date) - $t0).TotalSeconds, $last
    if ($rc -ne 0) { $script:failed += $label }
}
foreach ($t in 'msrs', 'fmb', 'fmb7', 'm3fdN', 'kaistN') { Invoke-Step "stats $t" @("$tools\cp3_stats.py", $t) }
foreach ($t in 'fmb', 'fmb7') { Invoke-Step "stats $t ZS" @("$tools\cp3_stats.py", $t, 'ZS') }
foreach ($t in 'msrs', 'fmb', 'fmb7', 'm3fdN', 'kaistN') { Invoke-Step "mech $t" @("$tools\cp3_mech.py", 'summarize', $t) }
Invoke-Step 'hyp' @("$tools\cp3_hyp.py")
Invoke-Step 'tables' @("$tools\cp3_final.py", 'tables')
Invoke-Step 'parts' @("$tools\cp3_parts.py")
if (-not $NoFigs) { Invoke-Step 'figs' @("$tools\cp3_final.py", 'figs') }
if ($failed.Count) { "FAILED: $($failed -join ', ')"; exit 1 } else { 'ALL OK'; exit 0 }
