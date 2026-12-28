"""CP1 D-e (new file; HF_LISTING = CÓ): list FILE NAMES only via the HF API (no image / dataset download). Anonymous.
  tree <repo> <rev|-> <out.txt> [path]   : recursive tree listing (paths + sizes) -> audit/cp1/<out.txt>
  top  <repo> <rev|->                    : top-level + one level down (quick look)"""
import sys, time
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
from huggingface_hub import HfApi

OUT = Path(r"W:\RGB2Thermal\audit\cp1")
api = HfApi()


def tree(repo, rev, out, path=""):
    n = 0; t0 = time.time()
    with open(OUT / out, "w", encoding="utf-8") as f:
        for e in api.list_repo_tree(repo, repo_type="dataset", revision=None if rev == "-" else rev, path_in_repo=path or None, recursive=True):
            f.write(f"{e.path}\t{getattr(e, 'size', '')}\n"); n += 1
            if n % 20000 == 0:
                print(n, f"{time.time() - t0:.0f}s", flush=True)
    print(repo, rev, "entries", n, f"{time.time() - t0:.0f}s")


def top(repo, rev):
    info = api.dataset_info(repo, revision=None if rev == "-" else rev)
    print("sha", info.sha, "lastModified", getattr(info, "last_modified", ""))
    for e in api.list_repo_tree(repo, repo_type="dataset", revision=None if rev == "-" else rev):
        print(" ", e.path, getattr(e, "size", ""))


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "tree":
        tree(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5] if len(sys.argv) > 5 else "")
    else:
        top(sys.argv[2], sys.argv[3])
