# CP0+ RUN_STATUS writer v2 (replaces status_loop.ps1): adds GPU % progress computed from checkpoints\seed_progress.csv.
# Overwrites checkpoints\RUN_STATUS.md every 15 min until 08:13 or audit\STATUS_STOP exists. Run once with -Once for an immediate write.
param([switch]$Once)
$A='W:\RGB2Thermal\audit'
function Get-GpuPct {
  $p = 'W:\RGB2Thermal\checkpoints\seed_progress.csv'
  if (-not (Test-Path $p)) { return 'no seed_progress.csv yet' }
  $rows = Import-Csv $p
  $tg = @($rows | Where-Object { $_.model -eq 'TG' }).Count
  $b = $rows | Where-Object { $_.model -eq 'TherA-B' }
  $bySeed = $b | Group-Object seed | ForEach-Object { "s$($_.Name) $($_.Count)/98" }
  $nb = @($b).Count
  # plan: TG 9 seeds x 152; TherA-B as many seeds of 98 as fit before 07:48 (estimate 4 = 392 images)
  $planB = 392; $tot = 1368 + $planB
  $pct = [math]::Round(100 * ($tg + [math]::Min($nb, $planB)) / $tot, 1)
  return "GPU progress ~$pct% of plan (TG $tg/1368 images = $([math]::Round(100*$tg/1368,1))%; TherA-B $nb images, est. plan ${planB}: $($bySeed -join ', '))"
}
while ($true) {
  $now = Get-Date
  $wfree = [math]::Round((Get-PSDrive W).Free/1GB,1); $gfree = [math]::Round((Get-PSDrive G).Free/1GB,1)
  $L = @('# RUN_STATUS (CP0+)', '', '- T0: 2026-12-12 03:13:13 | hard deadline 08:13 | GPU stop 07:48 | zip 07:58',
    "- Updated: $($now.ToString('yyyy-MM-dd HH:mm:ss'))", "- W: free $wfree GB | G: free $gfree GB",
    "- Phase: $((Get-Content "$A\phase.txt" -Raw -ErrorAction SilentlyContinue).Trim())",
    "- GPU: $((Get-Content "$A\gpu_progress.txt" -Raw -ErrorAction SilentlyContinue).Trim())",
    "- $(Get-GpuPct)",
    "- Downloads: $((Get-Content "$A\dl_status.txt" -Tail 2 -ErrorAction SilentlyContinue) -join ' || ')",
    '', '## Errors / deviations', (Get-Content "$A\errors.txt" -Raw -ErrorAction SilentlyContinue), '', '## Notes (decisions taken without the user)', (Get-Content "$A\run_notes.md" -Raw -ErrorAction SilentlyContinue))
  if (Test-Path "$A\FINAL_LINE.txt") { $L += @('', (Get-Content "$A\FINAL_LINE.txt" -Raw).Trim()) }
  $L | Out-File -Encoding utf8 W:\RGB2Thermal\checkpoints\RUN_STATUS.md
  if ($Once -or (Test-Path "$A\STATUS_STOP") -or $now -gt [datetime]'2026-12-12 08:13') { break }
  Start-Sleep -Seconds 900
}
