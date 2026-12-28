# CP0+ RUN_STATUS writer: overwrites checkpoints\RUN_STATUS.md every 15 min until 08:13 or audit\STATUS_STOP exists
$A='W:\RGB2Thermal\audit'
while ($true) {
  $now = Get-Date
  $wfree = [math]::Round((Get-PSDrive W).Free/1GB,1); $gfree = [math]::Round((Get-PSDrive G).Free/1GB,1)
  $L = @('# RUN_STATUS (CP0+)', '', '- T0: 2026-12-12 03:13:13 | hard deadline 08:13 | GPU stop 07:48 | zip 07:58',
    "- Updated: $($now.ToString('yyyy-MM-dd HH:mm:ss'))", "- W: free $wfree GB | G: free $gfree GB",
    "- Phase: $((Get-Content "$A\phase.txt" -Raw -ErrorAction SilentlyContinue).Trim())",
    "- GPU: $((Get-Content "$A\gpu_progress.txt" -Raw -ErrorAction SilentlyContinue).Trim())",
    "- Downloads: $((Get-Content "$A\dl_status.txt" -Tail 2 -ErrorAction SilentlyContinue) -join ' || ')",
    '', '## Errors / deviations', (Get-Content "$A\errors.txt" -Raw -ErrorAction SilentlyContinue), '', '## Notes (decisions taken without the user)', (Get-Content "$A\run_notes.md" -Raw -ErrorAction SilentlyContinue))
  $L | Out-File -Encoding utf8 W:\RGB2Thermal\checkpoints\RUN_STATUS.md
  if ((Test-Path "$A\STATUS_STOP") -or $now -gt [datetime]'2026-12-12 08:13') { break }
  Start-Sleep -Seconds 900
}
