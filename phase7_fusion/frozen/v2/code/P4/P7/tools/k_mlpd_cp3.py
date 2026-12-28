"""CP3 §3 KAIST (new file; KAIST_SOURCE = MLPD, approved by the user 13/12 23:07).
  tree  <owner/repo>                 : GitHub API repo info + recursive tree -> audit/cp3/gh_<name>_tree.txt (listing only)
  get   <owner/repo> <sha> <path> .. : download ONLY the named files (raw.githubusercontent.com at the pinned commit sha),
                                       each <= 20 MB in total, into data/KAIST_v2/annot_src/; sha256 -> audit/cp3/downloads.csv
Anonymous, generic User-Agent."""
import csv, hashlib, json, sys, time, urllib.request, urllib.parse
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"W:\RGB2Thermal")
OUT = ROOT / "audit" / "cp3"; OUT.mkdir(parents=True, exist_ok=True)
DST = ROOT / "data" / "KAIST_v2" / "annot_src"
UA = {"User-Agent": "rgb2thermal-listing-script", "Accept": "application/vnd.github+json"}
CAP = 20 * 2**20


def get(url, raw=False):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        b = r.read()
    return b if raw else json.loads(b.decode("utf-8"))


def tree(repo):
    info = get(f"https://api.github.com/repos/{repo}")
    ref = info["default_branch"]; lic = (info.get("license") or {}).get("spdx_id")
    sha = get(f"https://api.github.com/repos/{repo}/branches/{ref}")["commit"]["sha"]
    tr = get(f"https://api.github.com/repos/{repo}/git/trees/{sha}?recursive=1")
    name = repo.replace("/", "__")
    with open(OUT / f"gh_{name}_tree.txt", "w", encoding="utf-8") as f:
        f.write(f"# {repo} ref {ref} commit {sha} license {lic} truncated {tr.get('truncated')} listed {time.strftime('%Y-%m-%dT%H:%M:%S')}\n")
        for e in tr["tree"]:
            f.write(f"{e['path']}\t{e['type']}\t{e.get('size', '')}\n")
    print(repo, ref, sha, "license", lic, "entries", len(tr["tree"]), "truncated", tr.get("truncated"))


def fetch(repo, sha, *paths):
    DST.mkdir(parents=True, exist_ok=True)
    log = OUT / "downloads.csv"; new = not log.exists(); total = 0
    with open(log, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["time", "repo", "commit", "path", "bytes", "sha256", "saved_as"])
        for p in paths:
            url = f"https://raw.githubusercontent.com/{repo}/{sha}/{urllib.parse.quote(p)}"
            b = get(url, raw=True); total += len(b)
            if total > CAP:
                raise SystemExit(f"cap exceeded at {p}: {total} bytes")
            dst = DST / f"{repo.split('/')[1]}__{p.replace('/', '__')}"
            if dst.exists():
                raise SystemExit(f"refusing to overwrite {dst}")
            dst.write_bytes(b)
            h = hashlib.sha256(b).hexdigest()
            w.writerow([time.strftime("%Y-%m-%dT%H:%M:%S"), repo, sha, p, len(b), h, str(dst)])
            print(p, len(b), h)


if __name__ == "__main__":
    {"tree": tree, "get": fetch}[sys.argv[1]](*sys.argv[2:])
