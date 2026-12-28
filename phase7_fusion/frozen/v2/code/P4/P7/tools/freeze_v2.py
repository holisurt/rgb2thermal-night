"""FROZEN v2 (14/12 evening): check v2_draft, build FROZEN\\v2, lock, log, pack a small zip for Claude.
No image generation, no evaluation, no number changes. Read-only on every source; writes only to
FROZEN\\v2 (new), audit\\freeze_v2 (new), checkpoints\\FREEZE_v2_*.zip (new) and appends to CHANGELOG/RUN_STATUS.
usage: freeze_v2.py check | build | lock | log | zip"""
import ast, csv, hashlib, io, os, shutil, stat, subprocess, sys, time, zipfile
from pathlib import Path

ROOT = Path(r"W:\RGB2Thermal")
P7 = ROOT / "P4" / "P7"
FZ = ROOT / "FROZEN"
DRAFT = FZ / "v2_draft"
V2 = FZ / "v2"
AUD = ROOT / "audit" / "freeze_v2"
REPO = ROOT / "repo" / "rgb2thermal-night"
CHANGELOG = P7 / "CHANGELOG.md"
RUN_STATUS = ROOT / "checkpoints" / "RUN_STATUS.md"
LEDGER_SHA = "79e5e77540f3a13bb1b11818d4fdde6437f29538b42b4b44654f1c7722080500"
AUDIT_MD = FZ / "FROZEN_v2_AUDIT_14-12.md"
IMG_EXT = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".npy", ".bmp", ".gif", ".webp"}
SEARCH = [P7 / "tools", ROOT / "P4" / "thera_pid_kit", ROOT / "audit" / "tools"]  # same order as the tools' sys.path inserts


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%S")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def rel(p, base):
    return p.relative_to(base).as_posix()


def files_under(d):
    return sorted((p for p in d.rglob("*") if p.is_file()), key=lambda p: rel(p, d))


def changelog(module, change, reason, ref, sh):
    for s in (module, change, reason, ref, sh):
        assert "|" not in s, "N7: no '|' inside CHANGELOG cells"
    with open(CHANGELOG, "a", encoding="utf-8") as f:
        f.write(f"| {now()} | {module} | {change} | {reason} | {ref} | {sh} |\n")


def status(text):
    with open(RUN_STATUS, "a", encoding="utf-8") as f:
        f.write(f"\n- **FREEZE-v2 {now()}**: {text}\n")


# ---------------------------------------------------------------- step 1
def check():
    AUD.mkdir(parents=True, exist_ok=True)
    man = {}
    for line in (DRAFT / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
        if line.strip():
            h, p = line.split("  ", 1)
            man[p] = h
    on_disk = {rel(p, DRAFT) for p in files_under(DRAFT)} - {"MANIFEST.sha256"}
    ok, bad, missing = 0, [], []
    for p, h in sorted(man.items()):
        f = DRAFT / p
        if not f.exists():
            missing.append(p)
        elif sha(f) == h:
            ok += 1
        else:
            bad.append(p)
    extra = sorted(on_disk - set(man))
    led = sha(DRAFT / "FROZEN_LEDGER_v2_draft.md")
    msha = sha(DRAFT / "MANIFEST.sha256")
    passed = not bad and not missing and not extra and led == LEDGER_SHA and len(man) == 105
    out = [f"# FROZEN v2_draft check {now()}",
           f"manifest lines: {len(man)} (expected 105)",
           f"match: {ok} / {len(man)}",
           f"mismatch: {len(bad)} {bad}",
           f"missing: {len(missing)} {missing}",
           f"extra on disk (not in manifest): {len(extra)} {extra}",
           f"ledger sha256: {led}",
           f"ledger expected: {LEDGER_SHA}",
           f"ledger ok: {led == LEDGER_SHA}",
           f"MANIFEST.sha256 sha256: {msha}",
           f"RESULT: {'PASS' if passed else 'FAIL'}"]
    (AUD / "draft_check.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))
    if not passed:
        status(f"FROZEN v2 DỪNG ở bước 1: v2_draft không khớp manifest ({ok}/{len(man)} khớp, lệch {len(bad)}, thiếu {len(missing)}, thừa {len(extra)}, ledger ok {led == LEDGER_SHA}). Chưa tạo v2.")
        sys.exit(3)


# ---------------------------------------------------------------- step 2
def imports_of(py):
    try:
        tree = ast.parse(py.read_text(encoding="utf-8-sig"))
    except Exception as e:  # noqa: BLE001
        print(f"WARN parse {py}: {e}")
        return set()
    mods = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            mods |= {a.name.split(".")[0] for a in n.names}
        elif isinstance(n, ast.ImportFrom) and n.module and n.level == 0:
            mods.add(n.module.split(".")[0])
    return mods


def resolve(mod):
    for d in SEARCH:
        f = d / f"{mod}.py"
        if f.exists():
            return f
    return None


def code_files():
    tools = P7 / "tools"
    seeds = [p for p in tools.iterdir() if p.is_file() and p.suffix.lower() in (".py", ".ps1", ".json")]
    seeds.append(ROOT / "P4" / "thera_pid_kit" / "struct_eval.py")
    seen, todo = set(), [p for p in seeds if p.suffix == ".py"]
    allf = set(seeds)
    while todo:
        p = todo.pop()
        if p in seen:
            continue
        seen.add(p)
        for m in imports_of(p):
            f = resolve(m)
            if f and f not in allf:
                allf.add(f)
            if f and f not in seen:
                todo.append(f)
    return sorted(allf, key=lambda p: rel(p, ROOT))


def git(*a):
    r = subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True)
    return r.returncode, r.stdout


def copy(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    assert sha(src) == sha(dst), f"copy mismatch {src}"


def build():
    if V2.exists():
        sys.exit(f"{V2} already exists: refusing to overwrite")
    assert "RESULT: PASS" in (AUD / "draft_check.txt").read_text(encoding="utf-8"), "step 1 not passed"
    assert AUDIT_MD.exists(), "audit file missing"
    V2.mkdir()
    copy(DRAFT / "FROZEN_LEDGER_v2_draft.md", V2 / "FROZEN_LEDGER_v2.md")
    copy(AUDIT_MD, V2 / AUDIT_MD.name)
    for f in files_under(DRAFT / "raw"):
        copy(f, V2 / "raw" / rel(f, DRAFT / "raw"))
    n_eval = 0
    for d in sorted(P7.glob("eval*")):
        if d.is_dir():
            for f in sorted(d.rglob("*")):
                if f.is_file() and f.name in ("per_image.csv", "per_object.csv"):
                    copy(f, V2 / "raw_eval" / rel(f, P7)); n_eval += 1
    reg = [ROOT / "P4" / "P6" / "DECISIONS.md", ROOT / "P4" / "P6" / "TEST_LOG.md", CHANGELOG,
           ROOT / "checkpoints" / "DATA_PROVENANCE.md", ROOT / "data" / "KAIST_v2" / "eval_set.csv"]
    for f in reg:
        copy(f, V2 / "registry" / f.name)
    cf = code_files()
    for f in cf:
        copy(f, V2 / "code" / rel(f, ROOT))
    # repo copy of struct_eval, for comparison with the one the tools actually import
    rse = REPO / "code" / "thera_kit" / "struct_eval.py"
    kse = ROOT / "P4" / "thera_pid_kit" / "struct_eval.py"
    same = rse.exists() and sha(rse) == sha(kse)
    if rse.exists() and not same:
        copy(rse, V2 / "code" / rel(rse, ROOT))
    rc1, head = git("rev-parse", "HEAD")
    rc2, br = git("rev-parse", "--abbrev-ref", "HEAD")
    rc3, st = git("status", "--porcelain")
    gs = [f"# GIT_STATE {now()}", f"repo: {REPO}",
          f"git rev-parse HEAD (rc {rc1}):", head.strip(),
          f"branch (rc {rc2}): {br.strip()}",
          f"git status --porcelain (rc {rc3}):", st.rstrip() if st.strip() else "(empty: clean)",
          "",
          "Note: the CP1-CP3 tools import struct_eval from P4/thera_pid_kit (sys.path order: P4/P7/tools, P4/thera_pid_kit, audit/tools);",
          f"repo copy code/thera_kit/struct_eval.py sha256 {sha(rse) if rse.exists() else 'absent'}",
          f"P4/thera_pid_kit/struct_eval.py sha256 {sha(kse)}",
          f"identical: {same}",
          f"code files copied ({len(cf)}), paths relative to W:/RGB2Thermal; tools' *.py/*.ps1/*.json plus their transitive local imports."]
    (V2 / "code" / "GIT_STATE.txt").write_text("\n".join(gs) + "\n", encoding="utf-8")
    readme = f"""# FROZEN v2 (tạo {now()})

1. v2 là bản đóng băng chính thức các kết quả CP1–CP3 (MSRS, FMB, FMB-TG7, M3FD-N, KAIST-N), chuyển từ `FROZEN\\v2_draft` (13:45 ngày 14/12) sau khi Claude kiểm độc lập.
2. `FROZEN_LEDGER_v2.md`: bản sao nguyên byte của `v2_draft\\FROZEN_LEDGER_v2_draft.md` (sha256 {LEDGER_SHA}); chỉ đổi tên file.
3. `FROZEN_v2_AUDIT_14-12.md`: biên bản kiểm của Claude, chép nguyên byte; các ghi chú N1–N8 và giới hạn V1–V3 là một phần của v2.
4. `raw\\`: bản sao nguyên của `v2_draft\\raw\\` (bảng final, stats, CSV KAIST, audit CP3).
5. `raw_eval\\`: mọi `per_image.csv`, `per_object.csv` dưới `P4\\P7\\eval*\\` (CP1, CP2, CP3), đường dẫn tính từ `P4\\P7\\`.
6. `registry\\`: bản chụp DECISIONS, TEST_LOG, CHANGELOG, DATA_PROVENANCE, `eval_set.csv` KAIST tại thời điểm tạo v2 (CHANGELOG chưa có dòng tạo v2).
7. `code\\`: script `P4\\P7\\tools\\` (*.py, *.ps1, *.json) và các module dùng chung chúng import, đường dẫn tính từ `W:\\RGB2Thermal`; `code\\GIT_STATE.txt` ghi HEAD và trạng thái repo.
8. Không chứa ảnh, dataset, weights hay secret.
9. Đối chiếu: trong `FROZEN\\v2\\`, tính SHA256 từng file và so với `MANIFEST_v2.sha256` (định dạng `sha256  đường/dẫn`, sắp theo tên, không gồm chính manifest).
10. PowerShell: `Get-FileHash -Algorithm SHA256 <file>`; Python: `hashlib.sha256(open(f,'rb').read()).hexdigest()`.
11. Toàn bộ `v2\\` đặt chỉ đọc (attrib +R); `v1\\` và `v2_draft\\` giữ nguyên.
12. Quy tắc: kết quả mới (seed thêm, sửa pipeline TG trên KAIST, đêm tối…) ghi ở v3, **không sửa v2**.
"""
    (V2 / "README_v2.md").write_text(readme, encoding="utf-8")
    imgs = [f for f in files_under(V2) if f.suffix.lower() in IMG_EXT]
    assert not imgs, f"images in v2: {imgs[:5]}"
    lines = [f"{sha(f)}  {rel(f, V2)}" for f in files_under(V2)]
    (V2 / "MANIFEST_v2.sha256").write_text("\n".join(lines) + "\n", encoding="utf-8")
    allf = files_under(V2)
    size = sum(f.stat().st_size for f in allf)
    print(f"raw_eval csv: {n_eval}; code files: {len(cf)}; struct_eval repo==kit: {same}")
    print(f"v2 files: {len(allf)} (manifest lines {len(lines)}); size {size} B = {size / 2**20:.2f} MiB")
    print(f"MANIFEST_v2 sha256: {sha(V2 / 'MANIFEST_v2.sha256')}")


# ---------------------------------------------------------------- step 3
def lock():
    r = subprocess.run(["attrib", "+R", "/S", "/D", str(V2 / "*")], capture_output=True, text=True)
    print("attrib rc", r.returncode, r.stdout.strip(), r.stderr.strip())
    allp = list(V2.rglob("*"))
    notro = [p for p in allp if p.is_file() and os.stat(p).st_mode & stat.S_IWRITE]
    print(f"items {len(allp)}; files still writable: {len(notro)}")
    if r.returncode != 0 or notro:
        sys.exit(4)


def log():
    allf = files_under(V2)
    size = sum(f.stat().st_size for f in allf)
    msha = sha(V2 / "MANIFEST_v2.sha256")
    changelog("FROZEN/v2", f"FROZEN v2 tạo từ v2_draft + biên bản Claude (FROZEN_v2_AUDIT_14-12.md); {len(allf)} file, {size / 2**20:.2f} MiB, attrib +R; sha256 cột cuối = MANIFEST_v2.sha256",
              "đóng băng chính thức sau kiểm độc lập (v2_draft khớp 105/105)", "prompt FREEZE v2 14/12 tối; D28 D29", msha)
    status(f"FROZEN v2 xong lúc {time.strftime('%H:%M')}: `FROZEN\\v2\\` {len(allf)} file, {size / 2**20:.2f} MiB, chỉ đọc; MANIFEST_v2.sha256 = {msha}.")
    print("logged", msha)


# ---------------------------------------------------------------- step 4
def pack():
    allf = files_under(V2)
    lst = io.StringIO()
    w = csv.writer(lst, lineterminator="\n")
    w.writerow(["path", "bytes"])
    for f in allf:
        w.writerow([rel(f, V2), f.stat().st_size])
    ev = [f for f in allf if rel(f, V2).startswith("raw_eval/")]
    ev_size = sum(f.stat().st_size for f in ev)
    zp = ROOT / "checkpoints" / f"FREEZE_v2_{time.strftime('%Y%m%d-%H%M')}.zip"
    assert not zp.exists()
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(V2 / "MANIFEST_v2.sha256", "MANIFEST_v2.sha256")
        z.write(V2 / "README_v2.md", "README_v2.md")
        z.write(V2 / "code" / "GIT_STATE.txt", "code/GIT_STATE.txt")
        z.writestr("v2_filelist.csv", lst.getvalue())
        z.write(AUD / "draft_check.txt", "step1_draft_check.txt")
        if ev_size <= 8 * 2**20:
            for f in ev:
                z.write(f, rel(f, V2))
        else:
            z.writestr("raw_eval_sha256.txt",
                       f"# raw_eval total {ev_size} B = {ev_size / 2**20:.2f} MiB > 8 MiB: list only\n"
                       + "".join(f"{sha(f)}  {f.stat().st_size}  {rel(f, V2)}\n" for f in ev))
    with zipfile.ZipFile(zp) as z:
        assert z.testzip() is None
        names = z.namelist()
    sz = zp.stat().st_size
    assert sz <= 10 * 2**20
    print(f"zip {zp} {sz} B = {sz / 2**20:.2f} MiB; entries {names}; raw_eval {len(ev)} files {ev_size / 2**20:.2f} MiB")
    print("zip sha256", sha(zp))
    changelog(f"checkpoints/{zp.name}", f"zip cho Claude kiểm FROZEN v2 ({len(names)} mục; raw_eval {ev_size / 2**20:.1f} MiB nên chỉ đưa danh sách SHA256)" if ev_size > 8 * 2**20 else f"zip cho Claude kiểm FROZEN v2 ({len(names)} mục)",
              "bước 4 prompt FREEZE v2", "FROZEN/v2", sha(zp))


if __name__ == "__main__":
    {"check": check, "build": build, "lock": lock, "log": log, "zip": pack}[sys.argv[1]]()
