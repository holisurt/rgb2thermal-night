"""CP6 + CP6b, before any evaluation: (1) extract the 4 code blocks from the two prompt files verbatim (UTF-8, LF) and check SHA256;
(2) append D34 / D35 to P4/P6/DECISIONS.md and #42 / #43 to P4/P6/TEST_LOG.md (append-only). Copy -> P4/P10/registry_appended_cp6.md."""
import hashlib, re, sys, time
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"W:\RGB2Thermal"); P10 = ROOT / "P4" / "P10"; T = P10 / "tools"
A, B = ROOT / "PROMPT_CP6_ClaudeCode.md", ROOT / "PROMPT_CP6b_DuSeed.md"
FILES = [(A, "cp6_eval.py", "d176b3c9b92fdf0b6bf1db454a2c0b11c19e2d25434c78bab881e94f4b913c01"),
         (A, "cp6_stats.py", "b85ebe47d518ffc01c7e350de0429f65589aa757a2a6ad00426a5fb467f49c8a"),
         (B, "cp6_sweepx.py", "70676c540e383bd7931aec0ca99a7b91307ad2ec1d84416bad2f06f19691e5e3"),
         (B, "cp6_stats10.py", "2533038a67b37a876904c99001a0455cef7d5e4fb038d1d34d37cc18c5065dd3")]


def text(p):
    return p.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")


def quote(p, start):
    """the registered '> ' block that starts with `start`, without the quote marks"""
    L = text(p).split("\n"); i = next(k for k, l in enumerate(L) if l.startswith("> " + start)); out = []
    while L[i].startswith(">"):
        out.append(L[i][1:].strip()); i += 1
    return out


for src, name, sha in FILES:
    m = re.search(r"^### " + re.escape(name) + r"\n\n```python\n(.*?)^```", text(src), re.S | re.M)
    data = m.group(1).encode("utf-8"); h = hashlib.sha256(data).hexdigest()
    print("OK " if h == sha else "BAD", name, h)
    if h != sha:
        sys.exit("SHA256 mismatch, nothing registered")
    if (T / name).exists():
        assert (T / name).read_bytes() == data
    else:
        (T / name).write_bytes(data)

DEC, TL = ROOT / "P4" / "P6" / "DECISIONS.md", ROOT / "P4" / "P6" / "TEST_LOG.md"
dt, tt = DEC.read_text(encoding="utf-8"), TL.read_text(encoding="utf-8")
assert "## D33" in dt and "| 41 |" in tt and not any(x in dt for x in ("## D34", "## D35")) and not any(x in tt for x in ("| 42 |", "| 43 |"))
now = time.strftime("%Y-%m-%d %H:%M"); vn = time.strftime("%d/%m/%Y %H:%M")
q6, q6b = quote(A, "**CP6.**"), quote(B, "**CP6b.**")
seen = ("Tình trạng lúc ghi: CP6 chưa chạy. Việc 1 (AVG) và việc 2 (sweep seed 42–43) của CP6 đều chưa có kết quả nào, nên chưa có kết quả nào được xem.")
d = (f"\n## D34 — CP6: baseline AVG và sweep α của TAB-Fuse (ghi {vn}, trước khi chạy)\n\n" + "\n".join(q6) + "\n"
     f"\n## D35 — CP6b: sweep α của TAB-Fuse đủ seed (ghi {vn}, trước khi chạy)\n\n" + "\n".join(q6b) + "\n\n" + seen + "\n")
tags = "MSRS, FMB (TG7, TG10), M3FD-N, KAIST-N, LLVIP-N"
r = (f"| 42 | {now} (ghi trước khi chạy), CP6 (D34), CPU | {tags} | TEST_LOG #42 — " + " ".join(q6) +
     " | MỚI: AVG, TAB_a0.1–0.4 và 0.6–0.9 (trong bộ nhớ); CŨ: ảnh TG, TherA-B, CSV CP1–CP5; không sinh ảnh | có | **Không**: công thức, α, seed, metric cố định trước khi chạy |\n"
     f"| 43 | {now} (ghi trước khi chạy), CP6b (D35), CPU | {tags} | TEST_LOG #43 — " + " ".join(q6b) + " " + seen +
     " | MỚI: TAB_a* seed 44–51 (trong bộ nhớ); CŨ: ảnh TG, TherA-B; không sinh ảnh | có | **Không**: quy tắc chọn số cho bài cố định trước khi chạy |\n")
with open(DEC, "a", encoding="utf-8") as f:
    f.write(d)
with open(TL, "a", encoding="utf-8") as f:
    f.write(r)
(P10 / "registry_appended_cp6.md").write_text("# Phần ghi nối CP6 và CP6b\n\n## DECISIONS.md\n" + d + "\n## TEST_LOG.md\n\n" + r, encoding="utf-8")
assert DEC.read_text(encoding="utf-8") == dt + d and TL.read_text(encoding="utf-8") == tt + r
print("registered D34 D35 #42 #43", time.strftime("%Y-%m-%dT%H:%M:%S")); print(d); print(r)
