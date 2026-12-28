"""CP3 append-only registration (new file): appends a text block to P4/P6/DECISIONS.md or P4/P6/TEST_LOG.md (append only, never
rewrites) and to the CP3 copy P4/P7/{DECISIONS,TEST_LOG}_appended_cp3.md; CHANGELOG line with the sha256 after.
  python cp3_register.py decisions|testlog FILE_WITH_BLOCK"""
import sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp3_common import ROOT, changelog, sha256

kind, src = sys.argv[1], Path(sys.argv[2])
block = src.read_text(encoding="utf-8").strip("\n")
tgt = ROOT / "P4" / "P6" / ("DECISIONS.md" if kind == "decisions" else "TEST_LOG.md")
cp = ROOT / "P4" / "P7" / ("DECISIONS_appended_cp3.md" if kind == "decisions" else "TEST_LOG_appended_cp3.md")
before = tgt.read_bytes()
sep = "\n" if kind == "testlog" else "\n\n"
with open(tgt, "a", encoding="utf-8", newline="\n") as f:
    f.write(("" if before.endswith(b"\n") else "\n") + (block + "\n" if kind == "testlog" else "\n" + block + "\n"))
assert tgt.read_bytes().startswith(before), "append-only violated"
if not cp.exists():
    cp.write_text(f"# Phần ghi nối thêm vào P4\\P6\\{tgt.name} ở CP3\n", encoding="utf-8")
with open(cp, "a", encoding="utf-8", newline="\n") as f:
    f.write("\n" + block + "\n")
first = block.splitlines()[0][:60]
changelog(f"P4/P6/{tgt.name}", f"ghi nối thêm: {first}", "đăng ký trước (prompt CP3 §8)", "CP3", str(tgt))
print("appended", len(block), "chars to", tgt)
