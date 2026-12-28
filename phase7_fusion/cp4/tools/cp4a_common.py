"""CP4a (14-15/12/2026) shared helpers. New folder P4/P8 (code, eval, stats, figures). Append-only writes to CHANGELOG / RUN_STATUS.
CHANGELOG time = system clock (time.strftime), cells must not contain '|' (N7)."""
import hashlib, json, sys, time
from pathlib import Path

ROOT = Path(r"W:\RGB2Thermal")
P7 = ROOT / "P4" / "P7"
P8 = ROOT / "P4" / "P8"
TOOLS7 = P7 / "tools"
CHANGELOG = P7 / "CHANGELOG.md"
RUN_STATUS = ROOT / "checkpoints" / "RUN_STATUS.md"
FLAGS = P7 / "flags"
STATE = P8 / "CP4a_STATE.json"
AUD = ROOT / "audit" / "cp4a"
for p in (str(TOOLS7), str(ROOT / "P4" / "thera_pid_kit"), str(ROOT / "audit" / "tools")):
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
    cells = [module, change, reason, ref, sh]
    cells = [c.replace("|", "/") for c in cells]  # N7: never a '|' inside a cell
    with open(CHANGELOG, "a", encoding="utf-8") as f:
        f.write(f"| {now()} | " + " | ".join(cells) + " |\n")


def status(text):
    with open(RUN_STATUS, "a", encoding="utf-8") as f:
        f.write(f"\n- **CP4a {now()}**: {text}\n")


def state_update(**kw):
    s = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {"steps": []}
    s["steps"].append({"time": now(), **kw})
    STATE.write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding="utf-8")
