"""CP0+ A6 + V16 (read-only). Syntax check = compile() in memory (py_compile would write __pycache__ into project dirs).
Out: audit/a6_hygiene.json and audit/a6_hygiene.md (pieces of audit_extended.md)."""
import json, os, re, subprocess, zipfile
from pathlib import Path

W = Path(r"W:\RGB2Thermal"); REPO = W / "repo" / "rgb2thermal-night"
SKIPD = {".venv", "venv", "site-packages", "__pycache__", ".git", "node_modules", "vlm_venv", "venv_vlm"}
R = {}


def walk(root, exts):
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d.lower() not in SKIPD and not d.lower().startswith(".venv")]
        for fn in fns:
            if fn.lower().endswith(exts):
                yield Path(dp) / fn


# ---- 1. syntax
bad, n = [], 0
for p in walk(W, (".py",)):
    n += 1
    try:
        src = p.read_bytes()
        compile(src, str(p), "exec", dont_inherit=True)
    except SyntaxError as e:
        bad.append(f"{p}:{e.lineno}: {e.msg}")
    except Exception as e:  # noqa
        bad.append(f"{p}: {type(e).__name__}: {str(e)[:120]}")
R["syntax"] = {"n_py_files": n, "n_errors": len(bad), "errors": bad}


def git(*a):
    return subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout


# ---- 2. secrets in tracked repo files
tracked = [l for l in git("ls-files").splitlines() if l]
PATS = {"hf_": r"\bhf_[A-Za-z0-9]{12,}", "ghp_": r"\bghp_[A-Za-z0-9]{12,}", "github_pat_": r"github_pat_[A-Za-z0-9_]{12,}",
        "sk-": r"\bsk-[A-Za-z0-9_\-]{16,}", "api_key": r"(?i)api[_-]?key\s*[:=]", "token=": r"(?i)\btoken\s*=", "password": r"(?i)password",
        "email": r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}"}
hits = []
for f in tracked:
    p = REPO / f
    if not p.is_file() or p.stat().st_size > 5 * 2**20:
        continue
    try:
        txt = p.read_text(encoding="utf-8", errors="strict")
    except Exception:
        continue
    for i, line in enumerate(txt.splitlines(), 1):
        for k, pat in PATS.items():
            for m in re.finditer(pat, line):
                v = m.group(0)
                if k == "email" and (v.lower().endswith("noreply.github.com") or v.lower().endswith("@example.com")):
                    continue
                hits.append({"file": f, "line": i, "kind": k, "masked": v[:3] + "***"})
R["secrets_tracked"] = {"n_tracked_files": len(tracked), "n_hits": len(hits), "hits": hits[:200]}
# ---- 3. large files / .gitignore
others = [l for l in git("ls-files", "--others", "--exclude-standard").splitlines() if l]
big = []
for f, kind in [(x, "tracked") for x in tracked] + [(x, "untracked") for x in others]:
    p = REPO / f
    if p.is_file() and p.stat().st_size > 5 * 2**20:
        big.append({"file": f, "kind": kind, "MB": round(p.stat().st_size / 2**20, 1)})
gi = (REPO / ".gitignore").read_text(encoding="utf-8", errors="replace") if (REPO / ".gitignore").exists() else ""
probe = {"image (x.png)": "x.png", "image (x.jpg)": "x.jpg", "dataset dir (datasets/a.bin)": "datasets/a.bin", "data dir (data/a.bin)": "data/a.bin",
         "weights (.pt)": "w.pt", "weights (.safetensors)": "w.safetensors", "weights (.ckpt)": "w.ckpt", "venv (.venv/x)": ".venv/x", "venv (venv/x)": "venv/x"}
ign = {}
for k, v in probe.items():
    r = subprocess.run(["git", "-C", str(REPO), "check-ignore", "--no-index", "-q", v], capture_output=True)
    ign[k] = (r.returncode == 0)
R["gitignore"] = {"files_gt_5MB": big, "n_tracked_png_jpg": sum(1 for f in tracked if f.lower().endswith((".png", ".jpg", ".jpeg"))),
                  "probe_ignored": ign, "gitignore_lines": [l for l in gi.splitlines() if l.strip() and not l.startswith("#")][:60]}
# ---- 4. superseded phrases in docs (.md, .docx)
needles = ["−0,033", "-0.033", "136 ảnh", "chỉ xuất hiện sau khi fine-tune"]
doc_hits = []
for p in walk(W, (".md", ".docx")):
    try:
        if p.suffix.lower() == ".docx":
            with zipfile.ZipFile(p) as z:
                txt = re.sub(r"<[^>]+>", " ", z.read("word/document.xml").decode("utf-8", "replace"))
        else:
            txt = p.read_text(encoding="utf-8", errors="replace")
    except Exception:
        continue
    for nd in needles:
        c = txt.count(nd)
        if c:
            doc_hits.append({"file": str(p), "needle": nd, "count": c})
R["superseded_phrases"] = doc_hits
# ---- 5. DECISIONS / TEST_LOG consistency
dec = (W / "P4" / "P6" / "DECISIONS.md").read_text(encoding="utf-8")
dcodes = [int(x) for x in re.findall(r"^\|\s*D(\d+)\s*\|", dec, re.M)] + [int(x) for x in re.findall(r"^##\s*D(\d+)\b", dec, re.M)]
dset = sorted(set(dcodes))
R["decisions"] = {"codes_in_order": dcodes, "duplicates": sorted({d for d in dcodes if dcodes.count(d) > 1}),
                  "gaps": [d for d in range(1, max(dset) + 1) if d not in dset]}
tl = []
for f in (W / "P4" / "P5" / "TEST_LOG.md", W / "P4" / "P6" / "TEST_LOG.md"):
    for line in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*(\d+)\s*\|\s*([^|]*)\|", line)
        if m:
            refs = sorted(set(int(x) for x in re.findall(r"\bD(\d+)\b", line)))
            dm = re.search(r"(20\d\d-\d\d-\d\d)", m.group(2)) or re.search(r"(\d\d)/(\d\d)/(20\d\d)", m.group(2))
            date = dm.group(1) if dm and dm.lastindex == 1 else (f"{dm.group(3)}-{dm.group(2)}-{dm.group(1)}" if dm else None)
            tl.append({"file": f.parent.name, "n": int(m.group(1)), "date": date, "D_refs": refs, "bad_refs": [d for d in refs if d not in dset]})
nums = [t["n"] for t in tl]
dates = [t["date"] for t in tl if t["date"]]
R["test_log"] = {"numbers": nums, "duplicates": sorted({x for x in nums if nums.count(x) > 1}),
                 "gaps": [x for x in range(1, max(nums) + 1) if x not in nums], "dates_non_decreasing": dates == sorted(dates),
                 "date_inversions": [(a["n"], a["date"], b["n"], b["date"]) for a, b in zip(tl, tl[1:]) if a["date"] and b["date"] and b["date"] < a["date"]],
                 "entries_with_invalid_D_refs": [t for t in tl if t["bad_refs"]],
                 "entries_without_D_ref": [t["n"] for t in tl if not t["D_refs"]]}
# ---- 6. V16
log = git("log", "--all", "--format=%h %ae %ce").splitlines()
pers = [l.split()[0] for l in log if any(("noreply" not in e) for e in l.split()[1:])]
R["V16"] = {"n_commits_all": len(log), "n_commits_with_non_noreply_email": len(pers), "hashes": pers,
            "distinct_non_noreply_emails_masked": sorted({e.split("@")[0][:2] + "***@" + e.split("@")[1] for l in log for e in l.split()[1:] if "noreply" not in e})}
Path(r"W:\RGB2Thermal\audit\a6_hygiene.json").write_text(json.dumps(R, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps({k: (v if k not in ("secrets_tracked",) else {"n_hits": v["n_hits"]}) for k, v in R.items()}, ensure_ascii=False)[:6000])
