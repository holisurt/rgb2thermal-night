"""CP1 shared helpers (new file, CP1 13/12/2026). State file, changelog lines, sha256."""
import hashlib, json, time, os
from pathlib import Path

ROOT = Path(r"W:\RGB2Thermal")
P7 = ROOT / "P4" / "P7"
STATE = ROOT / "checkpoints" / "CP1_STATE.json"
CHANGELOG = P7 / "CHANGELOG.md"


def sha256(p, chunk=1 << 20):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%S")


def state_load():
    if STATE.exists():
        return json.loads(STATE.read_text(encoding="utf-8"))
    return {"phase": None, "step": None, "done": [], "outputs": {}, "bg_pids": {}, "notes": []}


def state_update(phase=None, step=None, done=None, outputs=None, bg_pids=None, note=None):
    s = state_load()
    if phase is not None:
        s["phase"] = phase
    if step is not None:
        s["step"] = step
    if done and done not in s["done"]:
        s["done"].append(done)
    if outputs:
        s["outputs"].update(outputs)
    if bg_pids:
        s["bg_pids"].update(bg_pids)
    if note:
        s["notes"].append(f"{now()} {note}")
    s["updated"] = now()
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, STATE)
    return s


RUN_STATUS = ROOT / "checkpoints" / "RUN_STATUS.md"


def status(text):
    """append-only block to checkpoints/RUN_STATUS.md (never rewrites the existing content)"""
    with open(RUN_STATUS, "a", encoding="utf-8") as f:
        f.write(f"\n- **CP1 {now()}**: {text}\n")


def changelog(module, change, reason, ref, path_for_sha=None):
    sh = sha256(path_for_sha) if path_for_sha and Path(path_for_sha).exists() else "-"
    if not CHANGELOG.exists():
        CHANGELOG.write_text("# CHANGELOG P4\\P7 (CP1 trở đi)\n\n| thời gian | file/module | thay đổi | lý do | tham chiếu (D/TEST_LOG/CP) | sha256 sau |\n|---|---|---|---|---|---|\n", encoding="utf-8")
    with open(CHANGELOG, "a", encoding="utf-8") as f:
        f.write(f"| {now()} | {module} | {change} | {reason} | {ref} | {sh} |\n")


if __name__ == "__main__":
    import sys
    if sys.argv[1] == "log":        # log MODULE CHANGE REASON REF [PATH]
        changelog(*sys.argv[2:6], sys.argv[6] if len(sys.argv) > 6 else None)
    elif sys.argv[1] == "status":   # status TEXT
        status(sys.argv[2])
    elif sys.argv[1] == "state":    # state PHASE STEP DONE
        state_update(phase=sys.argv[2], step=sys.argv[3], done=sys.argv[4] if len(sys.argv) > 4 else None)
