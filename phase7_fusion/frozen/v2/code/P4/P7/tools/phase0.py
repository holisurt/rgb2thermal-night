"""CP1 phase 0: manifest re-verify + env_cp1.txt (read-only on everything except the new outputs)."""
import sys, platform, subprocess, shutil
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from pathlib import Path
from cp1_common import sha256, now, state_update, changelog, ROOT

F = ROOT / "FROZEN" / "v1"
res = {}
for man in ["MANIFEST.sha256", "MANIFEST_v1.1.sha256"]:
    ok = bad = miss = 0
    for line in (F / man).read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        h, name = line.split(None, 1)
        name = name.lstrip("*").strip()
        p = F / name
        if not p.exists():
            miss += 1
        elif sha256(p) == h.lower():
            ok += 1
        else:
            bad += 1
    res[man] = (ok, bad, miss)
    print(man, "ok", ok, "bad", bad, "missing", miss)

import numpy, scipy, PIL, torch, cv2
lines = [f"# env_cp1 {now()}", f"python {sys.version.split()[0]} ({sys.executable})", f"platform {platform.platform()}",
         f"numpy {numpy.__version__}  scipy {scipy.__version__}  PIL {PIL.__version__}  torch {torch.__version__}  cv2 {cv2.__version__}",
         f"cv2.SIFT_create available: {hasattr(cv2, 'SIFT_create')} -> D-c uses {'SIFT' if hasattr(cv2, 'SIFT_create') else 'ORB 2000'}",
         "sklearn: not installed (logistic regression written in numpy)",
         f"cuda available {torch.cuda.is_available()}  device {torch.cuda.get_device_name(0) if torch.cuda.is_available() else '-'}"]
try:
    smi = subprocess.run(["nvidia-smi", "--query-gpu=name,driver_version,memory.total,power.limit", "--format=csv,noheader"], capture_output=True, text=True).stdout.strip()
    lines.append(f"nvidia-smi: {smi}")
except Exception as e:
    lines.append(f"nvidia-smi error {e}")
for d in ["W:\\", "G:\\"]:
    u = shutil.disk_usage(d)
    lines.append(f"free {d} {u.free / 2**30:.1f} GB")
for k, v in res.items():
    lines.append(f"{k}: ok {v[0]} bad {v[1]} missing {v[2]}")
(ROOT / "checkpoints" / "env_cp1.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
state_update(phase="0", step="0-manifest-env", done="0-manifest-env", outputs={"env": "checkpoints/env_cp1.txt"})
