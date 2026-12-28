# CP0-finish RUN_STATUS writer (new file; status_loop2.ps1 is NOT modified). Rewrites checkpoints\RUN_STATUS.md every
# $Every seconds (default 900) until audit\STATUS_STOP exists or the filler log says 'G3 filler end' (one final write then).
# Keeps the CP0+ header/notes (from the same component files as status_loop2.ps1) and adds the CP0-finish notes
# (audit\run_notes_finish.md) and per-seed TherA-B progress. -Once = single write.
param([switch]$Once, [int]$Every = 900)
$A = 'W:\RGB2Thermal\audit'
function Get-BProg {
  $p = 'W:\RGB2Thermal\checkpoints\seed_progress.csv'
  if (-not (Test-Path $p)) { return 'no seed_progress.csv' }
  $rows = Import-Csv $p
  $tg = @($rows | Where-Object { $_.model -eq 'TG' }).Count
  $b = @($rows | Where-Object { $_.model -eq 'TherA-B' } | Group-Object seed | Sort-Object { [int]$_.Name } | ForEach-Object { "s$($_.Name) $($_.Count)/98" })
  $last = $rows[-1]
  return "TG $tg/1368 images; TherA-B: $($b -join ', '); last image $($last.model) s$($last.seed) $($last.image) at $($last.time)"
}
while ($true) {
  $now = Get-Date
  $wfree = [math]::Round((Get-PSDrive W).Free/1GB,1); $gfree = [math]::Round((Get-PSDrive G).Free/1GB,1)
  $fl = "$A\g3_filler_log.txt"
  $L = @('# RUN_STATUS (CP0+ / CP0-finish)', '', '- CP0+ T0: 2026-12-12 03:13:13 (interrupted 05:29 by Windows Update restart) | CP0-finish start 2026-12-12 14:08',
    "- Updated: $($now.ToString('yyyy-MM-dd HH:mm:ss'))", "- W: free $wfree GB | G: free $gfree GB",
    "- Phase: $((Get-Content "$A\phase_finish.txt" -Raw -ErrorAction SilentlyContinue).Trim())",
    "- GPU: $((Get-Content "$A\gpu_progress_finish.txt" -Raw -ErrorAction SilentlyContinue).Trim()) | s44 resume: $((Get-Content "$A\gpu_progress.txt" -Raw -ErrorAction SilentlyContinue).Trim())",
    "- Progress: $(Get-BProg)",
    "- Filler log tail: $((Get-Content $fl -Tail 1 -ErrorAction SilentlyContinue) -join '')",
    '- Stop the background GPU queue: create an empty file W:\RGB2Thermal\checkpoints\STOP_G3 (clean stop before the next image)',
    '', '## CP0-finish notes', (Get-Content "$A\run_notes_finish.md" -Raw -ErrorAction SilentlyContinue),
    '', '## Errors / deviations (CP0+)', (Get-Content "$A\errors.txt" -Raw -ErrorAction SilentlyContinue), '', '## Notes CP0+ (decisions taken without the user)', (Get-Content "$A\run_notes.md" -Raw -ErrorAction SilentlyContinue))
  $L | Out-File -Encoding utf8 W:\RGB2Thermal\checkpoints\RUN_STATUS.md
  $ended = (Test-Path $fl) -and (Select-String -Path $fl -Pattern '^G3 filler end' -Quiet)
  if ($Once -or (Test-Path "$A\STATUS_STOP") -or $ended) { break }
  Start-Sleep -Seconds $Every
}
