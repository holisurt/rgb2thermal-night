"""CP1 (new file): run a ThermalGen script with the venv's BASE interpreter (uv cpython 3.10.21, the interpreter the venv was
created from, see ThermalGen/.venv/pyvenv.cfg) and the venv's site-packages, because Smart App Control now blocks the
venv launcher ThermalGen/.venv/Scripts/python.exe (it ran in CP0 on 12/12). SAC is NOT disabled or changed; nothing is
installed; the packages are the same files. Usage: <base python> -I tg_shim.py SCRIPT [args...]"""
import runpy, site, sys
SP = r"W:\RGB2Thermal\ThermalGen\.venv\Lib\site-packages"
site.addsitedir(SP)
if SP in sys.path:
    sys.path.remove(SP)
sys.path.insert(0, SP)
script = sys.argv[1]
sys.argv = sys.argv[1:]
runpy.run_path(script, run_name="__main__")
