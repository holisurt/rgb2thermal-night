"""CP5 phase 0: FROZEN v2 manifest re-verify + environment -> P4/P9/env_cp5.txt (new file; never overwrites: suffix if exists).
Extra lines from argv (WU / SAC state)."""
import shutil, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
from cp5_common import ROOT, P9, sha256, now

V2 = ROOT / "FROZEN" / "v2"
man = V2 / "MANIFEST_v2.sha256"
ok = bad = miss = 0
for line in man.read_text(encoding="utf-8").splitlines():
    if line.strip():
        h, p = line.split("  ", 1)
        f = V2 / p
        if not f.exists():
            miss += 1
        elif sha256(f) == h:
            ok += 1
        else:
            bad += 1
smi = subprocess.run(["nvidia-smi", "--query-gpu=name,driver_version,memory.total,utilization.gpu,memory.used", "--format=csv,noheader"],
                     capture_output=True, text=True).stdout.strip()
apps = subprocess.run(["nvidia-smi", "--query-compute-apps=pid,process_name,used_memory", "--format=csv,noheader"], capture_output=True, text=True).stdout
lines = [f"# env_cp5 {now()}", f"python {sys.version.split()[0]} ({sys.executable})", f"nvidia-smi: {smi}",
         f"python/compute processes on GPU: {[l for l in apps.splitlines() if 'python' in l.lower()]}",
         f"MANIFEST_v2.sha256 sha256 {sha256(man)}", f"FROZEN v2 manifest: ok {ok} bad {bad} missing {miss}"]
for d in ["W:\\", "G:\\"]:
    lines.append(f"free {d} {shutil.disk_usage(d).free / 2**30:.1f} GB")
lines += sys.argv[1:]
P9.mkdir(parents=True, exist_ok=True)
out = P9 / "env_cp5.txt"
k = 1
while out.exists():
    k += 1; out = P9 / f"env_cp5_{k}.txt"
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines)); print("->", out)
sys.exit(0 if (bad == 0 and miss == 0 and ok > 0) else 6)
