"""CP3 phase 0: manifest re-verify + checkpoints/env_cp3.txt (read-only on everything except the new outputs)."""
import sys, platform, shutil, subprocess
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp3_common import sha256, now, state_update, ROOT

F = ROOT / "FROZEN" / "v1"
res = {}
for man in ["MANIFEST.sha256", "MANIFEST_v1.1.sha256"]:
    ok = bad = miss = 0
    for line in (F / man).read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        h, name = line.split(None, 1)
        p = F / name.lstrip("*").strip()
        if not p.exists():
            miss += 1
        elif sha256(p) == h.lower():
            ok += 1
        else:
            bad += 1
    res[man] = (ok, bad, miss)
lines = [f"# env_cp3 {now()}", f"python {sys.version.split()[0]} ({sys.executable})", f"platform {platform.platform()}"]
smi = subprocess.run(["nvidia-smi", "--query-gpu=name,driver_version,memory.total,utilization.gpu,memory.used", "--format=csv,noheader"],
                     capture_output=True, text=True).stdout.strip()
lines.append(f"nvidia-smi: {smi}")
for d in ["W:\\", "G:\\"]:
    lines.append(f"free {d} {shutil.disk_usage(d).free / 2**30:.1f} GB")
for k, v in res.items():
    lines.append(f"{k}: ok {v[0]} bad {v[1]} missing {v[2]}")
lines += sys.argv[1:]  # extra lines from the caller (WU state, desktop apps)
(ROOT / "checkpoints" / "env_cp3.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
state_update(phase="0", step="0-manifest-env", done="0-manifest-env", outputs={"env": "checkpoints/env_cp3.txt"})
