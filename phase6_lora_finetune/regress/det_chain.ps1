$env:PYTHONUTF8="1"; $py="W:\RGB2Thermal\P4\TherA\.venv\Scripts\python.exe"; Set-Location W:\RGB2Thermal\P4\thera_pid_kit

foreach ($r in @(@("v1det_a","train_thera_lora.py"), @("v1det_b","train_thera_lora.py"), @("v2det","train_thera_lora_v2.py"))) {
  $o = "W:\RGB2Thermal\P4\P6\regress\$($r[0])"
  $extra = @(); if ($r[1] -like "*v2*") { $extra = @("--no-tb") }
  & $py p6_det_run.py $r[1] --out $o --steps 4000 --stop-at 30 --no-val @extra *> "W:\RGB2Thermal\P4\P6\logs\regress_$($r[0]).log"
}
"DONE" | Set-Content W:\RGB2Thermal\P4\P6\regress\det.DONE

