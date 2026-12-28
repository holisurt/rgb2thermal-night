"""CP4a (new file): same as P4/P7/tools/tg_shim.py, for pythonw.exe of the same base interpreter (uv cpython 3.10.21).
On 14/12 20:27 Smart App Control blocks python.exe of that interpreter (and the venv launchers) but not its pythonw.exe;
SAC is NOT changed. pythonw has no console (sys.stdout is None), so stdout/stderr go to LOGFILE; the exit code is kept.
Usage: pythonw.exe -I tg_shimw_cp4a.py LOGFILE SCRIPT [args...]   (launch with Start-Process -Wait to get the exit code)"""
import runpy, site, sys, traceback
log = open(sys.argv[1], "a", encoding="utf-8", buffering=1)
sys.stdout = log; sys.stderr = log
SP = r"W:\RGB2Thermal\ThermalGen\.venv\Lib\site-packages"
site.addsitedir(SP)
if SP in sys.path:
    sys.path.remove(SP)
sys.path.insert(0, SP)
script = sys.argv[2]
sys.argv = sys.argv[2:]
code = 0
try:
    runpy.run_path(script, run_name="__main__")
except SystemExit as e:
    code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
except BaseException:
    traceback.print_exc(); code = 1
print(f"[tg_shimw] exit {code}", flush=True)
log.flush()
sys.exit(code)
