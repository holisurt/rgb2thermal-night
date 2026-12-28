# CP3 CPU orchestrator (new file): evaluates each GPU output as soon as it is complete (image count = names.txt), at IDLE
# priority, 1 thread per process, at most -MaxProc processes. Jobs (priority order): KAIST-N (full in 4 parts, E8_k3, mechanism;
# TG-only seeds in 2 parts; ensembles after B s43 and after B s45), then FMB new seeds (TG10 and TG7 pipelines, E8_k3, mechanism).
# A job is done when its process exits 0 (marker P4\P7\flags\cp3auto\<key>.done); a failed job is retried once.
# Stops at -Until or when P4\P7\flags\STOP_EVAL exists; never launches GPU work. Log: audit\cp3\auto_log.txt
param([int]$MaxProc = 5, [string]$Until = '2026-12-14T14:05')
$ErrorActionPreference = 'Continue'
$ROOTDIR = 'W:\RGB2Thermal'; $PYEXE = "$ROOTDIR\P4\TherA\.venv\Scripts\python.exe"; $TOOLS = "$ROOTDIR\P4\P7\tools"
$AUD = "$ROOTDIR\audit\cp3"; $MARK = "$ROOTDIR\P4\P7\flags\cp3auto"; $LOGF = "$AUD\auto_log.txt"
New-Item -ItemType Directory -Force $MARK | Out-Null
$UNTIL_T = [datetime]::ParseExact($Until, 'yyyy-MM-ddTHH:mm', $null)
$env:OMP_NUM_THREADS = '1'; $env:MKL_NUM_THREADS = '1'; $env:CUDA_VISIBLE_DEVICES = ''
Remove-Item Env:CP2_EVAL_ROOT, Env:CP3_EVAL_ROOT -ErrorAction SilentlyContinue
function Write-ALog($msg) { "$(Get-Date -Format s) $msg" | Out-File -Append -Encoding utf8 $LOGF }
function Get-PngCount($dir) { if (Test-Path -LiteralPath $dir) { return @(Get-ChildItem -LiteralPath $dir -Filter *.png).Count } else { return 0 } }
$NK = @(Get-Content "$ROOTDIR\data\KAIST_v2\names.txt" | Where-Object { $_.Trim() }).Count
$NF = @(Get-Content "$ROOTDIR\data\FMB_v2\names.txt" | Where-Object { $_.Trim() }).Count
function Test-TgK($sd) { return (Get-PngCount "$ROOTDIR\P4\runs\thermalgen_L2e20_kaistN_s$sd") -ge $NK }
function Test-BK($sd) { return (Get-PngCount "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_kaistN_s$sd") -ge $NK }
function Test-TgF($sd) { return (Get-PngCount "$ROOTDIR\P4\runs\thermalgen_L2e20_fmb_s$sd") -ge $NF }
function Test-BF($sd) { return (Get-PngCount "$ROOTDIR\P4\P5\runs\thera_vlm4b_night_darkinit_fmb_s$sd") -ge $NF }
# ---- job table: key, args (cp3_eval args or 'py script args'), readiness scriptblock
$JOBS = New-Object System.Collections.ArrayList
function Add-Job($key, $argStr, [scriptblock]$ready) { [void]$JOBS.Add(@{ key = $key; args = $argStr; ready = $ready }) }
foreach ($sd in 42..45) {
  $s = $sd
  foreach ($i in 0..3) { Add-Job "k_full_s${s}_p$i" "full kaistN $s --part $i/4" ([scriptblock]::Create("(Test-TgK $s) -and (Test-BK $s)")) }
  Add-Job "k_e8k3_s$s" "e8 kaistN $s --kappa 3" ([scriptblock]::Create("(Test-TgK $s) -and (Test-BK $s)"))
  Add-Job "k_mech_s$s" "py cp3_mech.py run kaistN $s" ([scriptblock]::Create("(Test-TgK $s) -and (Test-BK $s)"))
}
foreach ($i in 0..2) {
  Add-Job "k_ens_b2_p$i" "ens kaistN --part $i/3" ([scriptblock]::Create('(@(42..51 | Where-Object { -not (Test-TgK $_) }).Count -eq 0) -and (Test-BK 42) -and (Test-BK 43)'))
  Add-Job "k_ens_b4_p$i" "ens kaistN --part $i/3" ([scriptblock]::Create('(@(42..51 | Where-Object { -not (Test-TgK $_) }).Count -eq 0) -and (@(42..45 | Where-Object { -not (Test-BK $_) }).Count -eq 0)'))
}
foreach ($sd in 46..51) {
  $s = $sd
  foreach ($i in 0..1) { Add-Job "k_tgonly_s${s}_p$i" "full kaistN $s --part $i/2" ([scriptblock]::Create("(Test-TgK $s) -and -not (Test-BK $s)")) }
}
foreach ($sd in 46..51) {
  $s = $sd
  foreach ($i in 0..1) {
    Add-Job "f10_full_s${s}_p$i" "full fmb $s --part $i/2" ([scriptblock]::Create("(Test-TgF $s) -and (Test-BF $s)"))
    Add-Job "f7_full_s${s}_p$i" "full fmb $s --tg7 --part $i/2" ([scriptblock]::Create("Test-BF $s"))
  }
  Add-Job "f10_e8k3_s$s" "e8 fmb $s --kappa 3" ([scriptblock]::Create("(Test-TgF $s) -and (Test-BF $s)"))
  Add-Job "f7_e8k3_s$s" "e8 fmb $s --kappa 3 --tg7" ([scriptblock]::Create("Test-BF $s"))
  Add-Job "f10_mech_s$s" "py cp3_mech.py run fmb $s" ([scriptblock]::Create("(Test-TgF $s) -and (Test-BF $s)"))
  Add-Job "f7_mech_s$s" "py cp3_mech.py run fmb7 $s" ([scriptblock]::Create("Test-BF $s"))
}
Write-ALog "auto start pid $PID jobs $($JOBS.Count) maxproc $MaxProc until $Until"
$RUN = @{}; $TRIES = @{}
while ((Get-Date) -lt $UNTIL_T -and -not (Test-Path "$ROOTDIR\P4\P7\flags\STOP_EVAL")) {
  foreach ($k in @($RUN.Keys)) {
    $pr = $RUN[$k]
    if ($pr.HasExited) {
      $code = $pr.ExitCode
      Write-ALog "end $k exit $code :: $(Get-Content "$AUD\auto_${k}_out.txt" -Tail 1)"
      if ($code -eq 0) { New-Item -ItemType File -Force "$MARK\$k.done" | Out-Null }
      else { Get-Content "$AUD\auto_${k}_err.txt" -Tail 4 | ForEach-Object { Write-ALog "  err: $_" } }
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
    $tok = @($j.args.Split(' ') | Where-Object { $_ })
    if ($tok[0] -eq 'py') { $argv = @('-I', "$TOOLS\$($tok[1])") + $tok[2..($tok.Count - 1)] } else { $argv = @('-I', "$TOOLS\cp3_eval.py") + $tok }
    $TRIES[$k] = 1 + [int]$TRIES[$k]
    $pr = Start-Process -FilePath $PYEXE -ArgumentList $argv -NoNewWindow -PassThru -RedirectStandardOutput "$AUD\auto_${k}_out.txt" -RedirectStandardError "$AUD\auto_${k}_err.txt"
    $null = $pr.Handle
    try { $pr.PriorityClass = 'Idle' } catch {}
    $RUN[$k] = $pr
    Write-ALog "start $k (try $($TRIES[$k])) pid $($pr.Id): $($j.args)"
  }
  "$(Get-Date -Format s) running: $(@($RUN.Keys) -join ', ')" | Out-File -Encoding utf8 "$AUD\auto_status.txt"
  Start-Sleep -Seconds 60
}
Write-ALog "auto loop end (time or STOP_EVAL); waiting for $($RUN.Count) running"
foreach ($k in @($RUN.Keys)) { $RUN[$k].WaitForExit(); Write-ALog "end $k exit $($RUN[$k].ExitCode)" }
Write-ALog 'auto end'
