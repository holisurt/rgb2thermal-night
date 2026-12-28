"""CP2 §6 (new file; KAIST_ANNOT_SEARCH = CÓ): list file trees only (no download of content).
  hf  <repo>                 : HF dataset tree (paths + sizes) -> audit/cp2/hf_<name>_tree.txt (+ revision sha)
  gh  <owner/repo> [ref]     : GitHub API (repo info + git/trees recursive) -> audit/cp2/gh_<name>_tree.txt
Anonymous, generic User-Agent, nothing but listings."""
import json, sys, time, urllib.request
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(r"W:\RGB2Thermal\audit\cp2"); OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "rgb2thermal-listing-script", "Accept": "application/vnd.github+json"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def gh(repo, ref=None):
    info = get(f"https://api.github.com/repos/{repo}")
    ref = ref or info["default_branch"]
    lic = (info.get("license") or {}).get("spdx_id")
    br = get(f"https://api.github.com/repos/{repo}/branches/{ref}")
    sha = br["commit"]["sha"]
    tr = get(f"https://api.github.com/repos/{repo}/git/trees/{sha}?recursive=1")
    name = repo.replace("/", "__")
    with open(OUT / f"gh_{name}_tree.txt", "w", encoding="utf-8") as f:
        f.write(f"# {repo} ref {ref} commit {sha} license {lic} truncated {tr.get('truncated')} listed {time.strftime('%Y-%m-%dT%H:%M:%S')}\n")
        for e in tr["tree"]:
            f.write(f"{e['path']}\t{e['type']}\t{e.get('size', '')}\n")
    print(repo, ref, sha, "license", lic, "entries", len(tr["tree"]), "truncated", tr.get("truncated"))


def hf(repo):
    from huggingface_hub import HfApi
    api = HfApi()
    info = api.dataset_info(repo)
    n = 0
    with open(OUT / f"hf_{repo.replace('/', '__')}_tree.txt", "w", encoding="utf-8") as f:
        f.write(f"# {repo} sha {info.sha} lastModified {getattr(info, 'last_modified', '')} card_license {getattr(info.card_data, 'license', None) if info.card_data else None}\n")
        for e in api.list_repo_tree(repo, repo_type="dataset", recursive=True):
            f.write(f"{e.path}\t{getattr(e, 'size', '')}\n"); n += 1
    print(repo, info.sha, "entries", n)


if __name__ == "__main__":
    {"gh": gh, "hf": hf}[sys.argv[1]](*sys.argv[2:])
