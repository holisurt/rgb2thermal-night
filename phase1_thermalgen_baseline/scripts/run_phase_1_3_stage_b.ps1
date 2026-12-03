param(
    [switch]$ValidateOnly
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

Set-Location $PSScriptRoot
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force

. .\.venv\Scripts\Activate.ps1

$venvRoot = (Resolve-Path .\.venv).Path
if (-not $env:VIRTUAL_ENV -or $env:VIRTUAL_ENV -ne $venvRoot) {
    throw "ThermalGen virtual environment was not activated."
}

$requiredStageAResults = @(
    ".\results_sampling_steps\sweep_msrs_ThermalGen-L-2_euler_cfg2_seed42_20260919_025414\results_full.json",
    ".\results_sampling_steps\sweep_flir_ThermalGen-L-2_euler_cfg4_seed42_20260919_044803\results_full.json",
    ".\results_sampling_steps\sweep_boson_mixed_flights_ThermalGen-L-2_euler_cfg2_seed42_20260919_072448\results_full.json"
)

foreach ($resultPath in $requiredStageAResults) {
    if (-not (Test-Path -LiteralPath $resultPath -PathType Leaf)) {
        throw "Required Stage-A seed-42 result is missing: $resultPath"
    }
}

$experiments = @(
    @{
        Name = "MSRS"
        Dataset = "msrs"
        CFG = "2.0"
        Samples = "361"
        Counts = @("20", "30", "50")
        ExtraArguments = @()
    },
    @{
        Name = "FLIR"
        Dataset = "flir"
        CFG = "4.0"
        Samples = "361"
        Counts = @("20", "30", "50")
        ExtraArguments = @()
    },
    @{
        Name = "Boson mixed Flights 1/3/5"
        Dataset = "boson"
        CFG = "2.0"
        Samples = "1200"
        Counts = @("20", "30")
        ExtraArguments = @("--boson-protocol", "mixed_flights")
    }
)

$stageBSeeds = @(123, 456)
$stageStarted = Get-Date
$runStamp = Get-Date -Format "yyyyMMdd_HHmmss"
$transcriptPath = ".\results_sampling_steps\phase_1_3_stage_b_$runStamp.log"
$transcriptStarted = $false

function Invoke-CheckedPython {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Label,

        [Parameter(Mandatory = $true)]
        [string[]]$CommandArguments
    )

    Write-Host ""
    Write-Host "============================================================"
    Write-Host $Label
    Write-Host "Started: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
    Write-Host "============================================================"

    & python @CommandArguments

    if ($LASTEXITCODE -ne 0) {
        throw "$Label failed with exit code $LASTEXITCODE."
    }

    Write-Host "Completed: $Label"
    Write-Host "Time: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
}

if ($ValidateOnly) {
    Write-Host "Stage-B runner validation passed."
    Write-Host "Seeds: $($stageBSeeds -join ', ')"
    foreach ($experiment in $experiments) {
        Write-Host "$($experiment.Name): $($experiment.Counts -join '/')"
    }
    return
}

try {
    Start-Transcript -Path $transcriptPath -Force | Out-Null
    $transcriptStarted = $true

    Write-Host "Phase 1.3 Stage B"
    Write-Host "Existing seed: 42 (reused from Stage A)"
    Write-Host "New seeds: 123, 456"
    Write-Host "MSRS shortlist: 20, 30, 50"
    Write-Host "FLIR shortlist: 20, 30, 50"
    Write-Host "Boson mixed shortlist: 20, 30"
    Write-Host "Virtual environment: $env:VIRTUAL_ENV"

    & python -c "import torch; print('PyTorch:', torch.__version__); print('CUDA:', torch.cuda.is_available()); print('GPU:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'NONE'); assert torch.cuda.is_available(), 'CUDA is unavailable'"
    if ($LASTEXITCODE -ne 0) {
        throw "CUDA verification failed."
    }

    foreach ($stageSeed in $stageBSeeds) {
        foreach ($experiment in $experiments) {
            $commandArguments = @(
                ".\eval_sampling_steps.py",
                "--mode", "sweep",
                "--dataset", $experiment.Dataset
            )

            $commandArguments += $experiment.ExtraArguments

            $commandArguments += @(
                "--model", "xjh19972/ThermalGen-L-2",
                "--cfg", $experiment.CFG,
                "--solver", "euler",
                "--counts"
            )

            $commandArguments += $experiment.Counts

            $commandArguments += @(
                "--samples", $experiment.Samples,
                "--seed", $stageSeed.ToString(),
                "--warmup", "2"
            )

            Invoke-CheckedPython `
                -Label "$($experiment.Name) - Euler $($experiment.Counts -join '/') - seed $stageSeed" `
                -CommandArguments $commandArguments
        }
    }

    $newSummaries = @(
        Get-ChildItem .\results_sampling_steps -Recurse -Filter results_summary.csv |
            Where-Object {
                $_.LastWriteTime -ge $stageStarted -and
                $_.FullName -match "\\sweep_" -and
                ($_.FullName -match "seed123" -or $_.FullName -match "seed456")
            } |
            Sort-Object LastWriteTime
    )

    Write-Host ""
    Write-Host "============================================================"
    Write-Host "PHASE 1.3 STAGE B RUNS FINISHED"
    Write-Host "============================================================"

    $newSummaries |
        Select-Object LastWriteTime, FullName |
        Format-Table -AutoSize

    if ($newSummaries.Count -ne 6) {
        throw "Expected 6 new Stage-B summary files, but found $($newSummaries.Count). Review the transcript."
    }

    Write-Host ""
    Write-Host "Six Stage-B result tables were created."
    Write-Host "Transcript: $transcriptPath"
    Write-Host "Return to Codex and say: Stage B finished"
}
finally {
    if ($transcriptStarted) {
        try {
            Stop-Transcript | Out-Null
        }
        catch {
        }
    }
}
