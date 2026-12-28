"""CP5 (15-17/12/2026) shared helpers. New folder P4/P9 (code, eval, stats, figures) = results v3. Append-only CHANGELOG / RUN_STATUS.
CHANGELOG time = system clock (time.strftime = Get-Date -Format s); cells never contain '|'."""
import hashlib, json, sys, time
from pathlib import Path

ROOT = Path(r"W:\RGB2Thermal")
P7 = ROOT / "P4" / "P7"
P8 = ROOT / "P4" / "P8"
P9 = ROOT / "P4" / "P9"
TOOLS7 = P7 / "tools"
CHANGELOG = P7 / "CHANGELOG.md"
RUN_STATUS = ROOT / "checkpoints" / "RUN_STATUS.md"
FLAGS = P7 / "flags"
AUD = ROOT / "audit" / "cp5"
for p in (str(P9 / "tools"), str(TOOLS7), str(ROOT / "P4" / "thera_pid_kit"), str(ROOT / "audit" / "tools")):
    if p not in sys.path:
        sys.path.append(p)


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%S")


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def changelog(module, change, reason, ref, path_for_sha=None, sh=None):
    if sh is None:
        sh = sha256(path_for_sha) if path_for_sha and Path(path_for_sha).exists() else "-"
    cells = [c.replace("|", "/") for c in (module, change, reason, ref, sh)]
    with open(CHANGELOG, "a", encoding="utf-8") as f:
        f.write(f"| {now()} | " + " | ".join(cells) + " |\n")


def status(text):
    with open(RUN_STATUS, "a", encoding="utf-8") as f:
        f.write(f"\n- **CP5 {now()}**: {text}\n")
