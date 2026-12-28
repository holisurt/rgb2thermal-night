"""CP6 / CP6b checks, report tables and packaging (reads only P4/P10 and the registered sources; never edits an old file).
  check avg|sweep|sweepx   row counts vs the prompt tables, duplicates (config, seed, name)
  tables                   markdown tables from stats/ (and stats10/ if present) -> stdout
  pack cp6|cp6b            checkpoints/CP6[b]_<yyyymmdd-HHMM>.zip"""
import csv, hashlib, io, re, sys, time, zipfile
from collections import Counter
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"W:\RGB2Thermal"); P10 = ROOT / "P4" / "P10"; EV = P10 / "eval"
TAGS = ["msrs", "fmb7", "fmb", "m3fdN", "kaistN", "llvipN"]
NAMES = {"msrs": "MSRS", "fmb7": "FMB (style M3FD)", "fmb": "FMB (style MSRS)", "m3fdN": "M3FD-N", "kaistN": "KAIST-N", "llvipN": "LLVIP-N"}
WANT = {"avg": [980, 1750, 1750, 810, 2400, 240], "sweep": [1568, 2800, 2800, 1296, 3840, 1920], "sweepx": [6272, 11200, 11200, 5184, 15360, 0]}
MET = ["PR", "r", "DISTS", "FHR", "PSNR"]; UP = {"PR": 1, "r": 1, "DISTS": -1, "FHR": -1, "PSNR": 1}


def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def dirs(kind, tag):
    pat = {"avg": r"avg_s\d+_p\d", "sweep": r"sweep_s4[23]_p\d", "sweepx": r"sweep_s(4[4-9]|5[01])_p\d"}[kind]
    d = EV / tag
    return [x for x in sorted(d.iterdir()) if re.fullmatch(pat, x.name)] if d.exists() else []


def check(kind):
    ok = True
    for t, w in zip(TAGS, WANT[kind]):
        rows = [r for d in dirs(kind, t) for r in rd(d / "per_image.csv")]
        dup = sum(v - 1 for v in Counter((r["config"], r["seed"], r["name"]) for r in rows).values())
        per = Counter((r["config"], r["seed"]) for r in rows); even = len(set(per.values())) <= 1
        good = len(rows) == w and dup == 0 and even; ok &= good
        print("PASS" if good else "FAIL", kind, t, "rows", len(rows), "expected", w, "duplicates", dup, "(config, seed) pairs", len(per))
    print("CHECK", kind, "PASS" if ok else "FAIL"); return ok


def f(x, n=3, s=False):
    return f"{float(x):{'+' if s else ''}.{n}f}"


def tables():
    st = P10 / "stats"
    lev = {(r["tag"], r["config"], r["metric"]): float(r["mean"]) for r in rd(st / "levels.csv")}
    dl = {(r["tag"], r["b"], r["metric"]): r for r in rd(st / "deltas_avg.csv")}
    for ref, nm in (("R2-sym", "TAB-Fuse"), ("TG", "ThermalGen"), ("B", "TherA")):
        print(f"\n#### AVG so với {nm}\n\n| Setting | Metric | AVG | {nm} | AVG − {nm} [CI 95 %] | AVG |\n|---|---|---|---|---|---|")
        for t in TAGS:
            for m in MET:
                d = dl[(t, ref, m)]; lo, hi, e = float(d["lo"]), float(d["hi"]), float(d["delta"])
                v = "không khác biệt có ý nghĩa" if lo <= 0 <= hi else ("**hơn**" if e * UP[m] > 0 else "kém")
                print(f"| {NAMES[t]} | {m} | {f(lev[(t, 'AVG', m)])} | {f(lev[(t, ref, m)])} | {f(e, 3, 1)} [{f(lo, 3, 1)}; {f(hi, 3, 1)}] | {v} |")
    for name in ("stats", "stats10"):
        s = P10 / name
        if not (s / "score.csv").exists():
            continue
        print(f"\n#### {name}: J(α)\n"); R = rd(s / "score.csv"); K = list(R[0])
        print("| " + " | ".join(K) + " |\n" + "|---" * len(K) + "|")
        for r in R:
            print("| " + " | ".join([r["alpha"]] + [f(r[k]) for k in K[1:]]) + " |")
        print(); [print("-", r["check"], "=", r["value"]) for r in rd(s / "score_checks.csv")]
        print("\nĐạt tiêu chí so với TAB-Fuse:")
        for r in rd(s / "criterion_alpha.csv"):
            if r["meets_criterion_vs_TAB"] == "True":
                print("-", r["tag"], r["alpha"], "seeds", r["seeds"], {m: f"{f(r[m + '_delta'], 3, 1)} [{f(r[m + '_lo'], 3, 1)}; {f(r[m + '_hi'], 3, 1)}]" for m in MET[:4]})


def merged(z):
    """merged per_image / per_object of TG, B, R2, R2-sym (all seeds, 6 tags) through the cp5_stats loader"""
    sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
    import cp5_stats as S5
    for t in TAGS:
        D = S5.data(t)
        for nm, src in (("per_image", D.I), ("per_object", D.O)):
            rows = [r for c in ("TG", "B", "R2", "R2-sym") for s in sorted(src[c]) for r in src[c][s].values()]
            keys = list(dict.fromkeys(k for r in rows for k in r)); b = io.StringIO()
            w = csv.DictWriter(b, fieldnames=keys, lineterminator="\n"); w.writeheader(); w.writerows(rows)
            z.writestr(f"sources_merged/{t}/{nm}.csv", b.getvalue()); print("merged", t, nm, len(rows))


def pack(kind):
    x = kind == "cp6b"; T = P10 / "tools"; logs = sorted((P10 / "logs").glob("*"))
    if x:
        fs = [P10 / "CP6b_REPORT.md", T / "cp6_sweepx.py", T / "cp6_stats10.py"] + sorted((P10 / "stats10").glob("*.csv"))
        fs += [l for l in logs if l.name.startswith(("sweepx", "stats10", "supervisor", "SWEEPX"))]
        dd = [d for t in TAGS for d in dirs("sweepx", t)]
    else:
        fs = [P10 / "CP6_REPORT.md"] + sorted(T.glob("*.py")) + sorted((P10 / "stats").glob("*.csv"))
        fs += [l for l in logs if not l.name.startswith(("sweepx", "stats10", "SWEEPX"))]
        fs += [ROOT / "data" / d / "eval_set.csv" for d in ("FMB_v2", "M3FD_v2", "KAIST_v2", "LLVIP_v2")]
        dd = [d for k in ("avg", "sweep") for t in TAGS for d in dirs(k, t)]
    fs += [P10 / "registry_appended_cp6.md"] + [p for d in dd for p in sorted(d.glob("*.csv"))]
    assert all(p.suffix in (".py", ".csv", ".md", ".log", "") for p in fs)
    zp = ROOT / "checkpoints" / f"{'CP6b' if x else 'CP6'}_{time.strftime('%Y%m%d-%H%M')}.zip"; assert not zp.exists()
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for p in fs:
            z.write(p, p.relative_to(ROOT).as_posix())
        if not x:
            merged(z)
    with zipfile.ZipFile(zp) as z:
        assert z.testzip() is None; n = z.namelist(); blob = b"\n".join(z.read(i) for i in n)
    mail = set(re.findall(rb"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z.]{2,}", blob)); sec = re.findall(rb"hf_[A-Za-z0-9]{20,}|gh[po]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9-]{20,}", blob)
    print(f"{zp} | {len(n)} files | {zp.stat().st_size / 2**20:.2f} MB | email-like {mail} | secret-like {len(sec)} | sha256 {hashlib.sha256(zp.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "check":
        sys.exit(0 if check(sys.argv[2]) else 1)
    tables() if c == "tables" else pack(sys.argv[2])
