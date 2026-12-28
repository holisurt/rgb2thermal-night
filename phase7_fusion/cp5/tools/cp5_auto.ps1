# CP5 CPU orchestrator (new file; same design as P4\P7\tools\cp3_auto.ps1): evaluates every GPU output as soon as it is complete
# (image count >= names.txt), IDLE priority, 1 thread per process, at most -MaxProc processes; never launches GPU work.
# Jobs (cp5_eval.py; outputs P4\P9\eval\<tag>\..., v3), priority order:
#   LLVIP-N (Pha V.4): full s42-43 (4 parts), E8_k3, mechanism, TG-only s44-51, TG10 sensitivity (llvipN10) s42-43, ens
#   Pha 3 (new seeds, full as CP3): FMB TG10 + TG7 s49-51, M3FD-N s44-51, KAIST-N s46-51 (full, E8_k3, mechanism)
#   D32 (only once the domain has 10 complete B seeds): disjoint E7 pairs (42,43) ... (50,51), ens recomputed with all seeds
# A job is done when its process exits 0 (marker P4\P7\flags\cp5auto\<key>.done); a failed job is retried once.
# Stops at -Until or when P4\P7\flags\STOP_CP5 exists (lets running evaluations finish). Log: audit\cp5\auto_log.txt
param([int]$MaxProc = 5, [string]$Until = '2026-12-17T12:00')
$ErrorActionPreference = 'Continue'
$ROOTDIR = 'W:\RGB2Thermal'; $PYEXE = "$ROOTDIR\P4\TherA\.venv\Scripts\python.exe"; $EV = "$ROOTDIR\P4\P9\tools\cp5_eval.py"
$AUD = "$ROOTDIR\audit\cp5"; $MARK = "$ROOTDIR\P4\P7\flags\cp5auto"; $LOGF = "$AUD\auto_log.txt"; $STOPF = "$ROOTDIR\P4\P7\flags\STOP_CP5"
New-Item -ItemType Directory -Force $MARK, "$AUD\auto" | Out-Null
$UNTIL_T = [datetime]::ParseExact($Until, 'yyyy-MM-ddTHH:mm', $null)
$env:OMP_NUM_THREADS = '1'; $env:MKL_NUM_THREADS = '1'; $env:CUDA_VISIBLE_DEVICES = ''
Remove-Item Env:CP2_EVAL_ROOT, Env:CP3_EVAL_ROOT, Env:CP5_EVAL_ROOT -ErrorAction SilentlyContinue
function Write-ALog($msg) { "$(Get-Date -Format s) $msg" | Out-File -Append -Encoding utf8 $LOGF }
function Get-PngCount($dir) { if (Test-Path -LiteralPath $dir) { return @(Get-ChildItem -LiteralPath $dir -Filter *.png).Count } else { return 0 } }
$NN = @{}
foreach ($d in @(@('llvipN', 'LLVIP_v2'), @('llvipN10', 'LLVIP_v2'), @('fmb', 'FMB_v2'), @('fmb7', 'FMB_v2'), @('m3fdN', 'M3FD_v2'), @('kaistN', 'KAIST_v2'))) {
  $NN[$d[0]] = @(Get-Content "$ROOTDIR\data\$($d[1])\names.txt" | Where-Object { $_.Trim() }).Count }
$NN['msrs'] = 98
function Get-TgDir($t, $k) {
  switch ($t) {
    'llvipN10' { return "$ROOTDIR\P4\runs\thermalgen_L2e20_llvipN_tg10_s$k" }
    'fmb7' { return "$ROOTDIR\P4\runs\thermalgen_L2e20_fmb_style7_s$k" }
    'msrs' { if ($k -eq 42) { return "$ROOTDIR\P4\runs\thermalgen_L2e20_msrsN_s42" } else { return "$ROOTDIR\P4\runs\thermalgen_L2e20_msrsN_night152_s$k" } }
    default { return "$ROOTDIR\P4\runs\thermalgen_L2e20_${t}_s$k" }
  }
}
function Get-BDir($t, $k) {
  $d = @{ 'llvipN10' = 'llvipN'; 'fmb7' = 'fmb' }[$t]; if (-not $d) { $d = $t }
  if ($t -eq 'msrs') { if ($k -eq 42) { return "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_night152_s42" } else { return "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_clean98_s$k" } }
  return "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_${d}_s$k"
}
function Test-Tg($t, $k) { if ($t -eq 'msrs') { return $true }; return (Get-PngCount (Get-TgDir $t $k)) -ge $NN[$t] }
function Test-B($t, $k) { if ($t -eq 'msrs') { return $true }; return (Get-PngCount (Get-BDir $t $k)) -ge $NN[$t] }
function Test-All10($t) { return (@(42..51 | Where-Object { -not ((Test-Tg $t $_) -and (Test-B $t $_)) }).Count -eq 0) }
$JOBS = New-Object System.Collections.ArrayList
function Add-Job($key, $argStr, [scriptblock]$ready) { [void]$JOBS.Add(@{ key = $key; args = $argStr; ready = $ready }) }
# ---- LLVIP-N (Pha V.4)
foreach ($s in 42, 43) {
  foreach ($i in 0..3) { Add-Job "l_full_s${s}_p$i" "full llvipN $s --part $i/4" ([scriptblock]::Create("(Test-Tg 'llvipN' $s) -and (Test-B 'llvipN' $s)")) }
  Add-Job "l_e8k3_s$s" "e8 llvipN $s --kappa 3" ([scriptblock]::Create("(Test-Tg 'llvipN' $s) -and (Test-B 'llvipN' $s)"))
  Add-Job "l_mech_s$s" "mech llvipN $s" ([scriptblock]::Create("(Test-Tg 'llvipN' $s) -and (Test-B 'llvipN' $s)"))
  foreach ($i in 0..1) { Add-Job "l10_full_s${s}_p$i" "full llvipN10 $s --part $i/2" ([scriptblock]::Create("(Test-Tg 'llvipN10' $s) -and (Test-B 'llvipN' $s)")) }
}
foreach ($i in 0..2) { Add-Job "l_ens_p$i" "ens llvipN --part $i/3" ([scriptblock]::Create("(@(42..51 | Where-Object { -not (Test-Tg 'llvipN' `$_) }).Count -eq 0) -and (Test-B 'llvipN' 42) -and (Test-B 'llvipN' 43)")) }
foreach ($s in 44..51) { foreach ($i in 0..1) { Add-Job "l_tgonly_s${s}_p$i" "full llvipN $s --part $i/2" ([scriptblock]::Create("Test-Tg 'llvipN' $s")) } }
# ---- Pha 3: new seeds
$P3 = @(@('fmb', 49, 51, 2), @('fmb7', 49, 51, 2), @('m3fdN', 44, 51, 2), @('kaistN', 46, 51, 4))
foreach ($p in $P3) {
  $t = $p[0]; $tg7 = $(if ($t -eq 'fmb7') { ' --tg7' } else { '' }); $dom = $(if ($t -eq 'fmb7') { 'fmb' } else { $t })
  foreach ($s in $p[1]..$p[2]) {
    $rd = [scriptblock]::Create("(Test-Tg '$t' $s) -and (Test-B '$t' $s)")
    foreach ($i in 0..($p[3] - 1)) { Add-Job "${t}_full_s${s}_p$i" "full $dom $s --part $i/$($p[3])$tg7" $rd }
    Add-Job "${t}_e8k3_s$s" "e8 $dom $s --kappa 3$tg7" $rd
    Add-Job "${t}_mech_s$s" "mech $t $s" $rd
  }
}
# ---- D32: disjoint E7 pairs + ens with all seeds (after 10 seeds)
foreach ($t in 'msrs', 'fmb', 'fmb7', 'm3fdN', 'kaistN') {
  $tg7 = $(if ($t -eq 'fmb7') { ' --tg7' } else { '' }); $dom = $(if ($t -eq 'fmb7') { 'fmb' } else { $t })
  $np = $(if ($t -eq 'kaistN') { 3 } else { 2 })
  foreach ($pr in @(@(42, 43), @(44, 45), @(46, 47), @(48, 49), @(50, 51))) {
    foreach ($i in 0..($np - 1)) { Add-Job "${t}_pair_$($pr[0])_$($pr[1])_p$i" "pair $dom $($pr[0]) $($pr[1]) --part $i/$np$tg7" ([scriptblock]::Create("Test-All10 '$t'")) }
  }
  if ($t -ne 'msrs') { foreach ($i in 0..2) { Add-Job "${t}_ens_p$i" "ens $dom --part $i/3$tg7" ([scriptblock]::Create("Test-All10 '$t'")) } }
}
foreach ($i in 0..1) { Add-Job "llvipN_pair_42_43_p$i" "pair llvipN 42 43 --part $i/2" ([scriptblock]::Create("(Test-Tg 'llvipN' 42) -and (Test-Tg 'llvipN' 43) -and (Test-B 'llvipN' 42) -and (Test-B 'llvipN' 43)")) }
Write-ALog "auto start pid $PID jobs $($JOBS.Count) maxproc $MaxProc until $Until"
$RUN = @{}; $TRIES = @{}
while ((Get-Date) -lt $UNTIL_T -and -not (Test-Path $STOPF)) {
  foreach ($k in @($RUN.Keys)) {
    $pr = $RUN[$k]
    if ($pr.HasExited) {
      $code = $pr.ExitCode
      Write-ALog "end $k exit $code :: $(Get-Content "$AUD\auto\${k}_out.txt" -Tail 1)"
      if ($code -eq 0) { New-Item -ItemType File -Force "$MARK\$k.done" | Out-Null }
      else { Get-Content "$AUD\auto\${k}_err.txt" -Tail 4 | ForEach-Object { Write-ALog "  err: $_" } }
      $RUN.Remove($k)
    }
  }
  foreach ($j in $JOBS) {
    if ($RUN.Count -ge $MaxProc) { break }
    $k = $j.key
    if ($RUN.ContainsKey($k) -or (Test-Path "$MARK\$k.done")) { continue }
    if ($TRIES[$k] -ge 2) { continue }
    $ok = $false; try { $ok = [bool](& $j.ready) } catch { $ok = $false }
    if (-not $ok) { continue }
    $argv = @('-I', $EV) + @($j.args.Split(' ') | Where-Object { $_ })
    $TRIES[$k] = 1 + [int]$TRIES[$k]
    $pr = Start-Process -FilePath $PYEXE -ArgumentList $argv -NoNewWindow -PassThru -RedirectStandardOutput "$AUD\auto\${k}_out.txt" -RedirectStandardError "$AUD\auto\${k}_err.txt"
    $null = $pr.Handle
    try { $pr.PriorityClass = 'Idle' } catch {}
    $RUN[$k] = $pr
    Write-ALog "start $k (try $($TRIES[$k])) pid $($pr.Id): $($j.args)"
  }
  $nd = @(Get-ChildItem $MARK -Filter *.done).Count
  "$(Get-Date -Format s) done $nd/$($JOBS.Count) running: $(@($RUN.Keys) -join ', ')" | Out-File -Encoding utf8 "$AUD\auto_status.txt"
  if ($nd -ge $JOBS.Count -and $RUN.Count -eq 0) { Write-ALog 'all jobs done'; break }
  Start-Sleep -Seconds 60
}
Write-ALog "auto loop end; waiting for $($RUN.Count) running"
foreach ($k in @($RUN.Keys)) { $RUN[$k].WaitForExit(); Write-ALog "end $k exit $($RUN[$k].ExitCode)" }
Write-ALog 'auto end'
