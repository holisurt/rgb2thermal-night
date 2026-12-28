"""CP3 shared helpers (new file, CP3 13-14/12/2026). Same as cp2_common but state = checkpoints/CP3_STATE.json and
RUN_STATUS blocks tagged CP3. CHANGELOG is the same P4/P7/CHANGELOG.md (append-only)."""
import json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cp1_common import sha256, now, ROOT, P7, CHANGELOG, RUN_STATUS, changelog  # noqa: F401

STATE = ROOT / "checkpoints" / "CP3_STATE.json"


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


def status(text):
    """append-only block to checkpoints/RUN_STATUS.md"""
    with open(RUN_STATUS, "a", encoding="utf-8") as f:
        f.write(f"\n- **CP3 {now()}**: {text}\n")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "log":        # log MODULE CHANGE REASON REF [PATH]
        changelog(*sys.argv[2:6], sys.argv[6] if len(sys.argv) > 6 else None)
    elif sys.argv[1] == "status":   # status TEXT
        status(sys.argv[2])
    elif sys.argv[1] == "state":    # state PHASE STEP [DONE] [NOTE]
        state_update(phase=sys.argv[2], step=sys.argv[3], done=sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] else None,
                     note=sys.argv[5] if len(sys.argv) > 5 else None)
