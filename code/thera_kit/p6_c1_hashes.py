#!/usr/bin/env python
"""P6 S2 C1: verify local weight files against the hashes HuggingFace publishes (HfApi.model_info(files_metadata=True)):
LFS files -> sha256 vs sibling.lfs.sha256; small (non-LFS) files -> git blob sha1 vs sibling.blob_id.
Revision = the commit recorded at download time (local .cache/huggingface/download/*.metadata, or the hub-cache snapshot
name); falls back to main. NEVER re-downloads anything: mismatches are only reported.
  python p6_c1_hashes.py [--out P6/c1_hashes]"""
import argparse, csv, hashlib, json, sys, time
from pathlib import Path

HUB = Path.home() / ".cache" / "huggingface" / "hub"
TARGETS = [  # (label, repo, local root, revision source)
    ("TherA weights", "donkeymouse/TherA", Path(r"W:\RGB2Thermal\P4\TherA\weights"), "localdir"),
    ("ThermalGen L/2", "xjh19972/ThermalGen-L-2", HUB / "models--xjh19972--ThermalGen-L-2", "hubcache"),
    ("LLaVA-1.5-7B base (vlm_venv)", "liuhaotian/llava-v1.5-7b", Path(r"F:\RGB2Thermal_P5\weights\llava-v1.5-7b"), "localdir"),
    ("CLIP ViT-L/14-336 (vlm_venv)", "openai/clip-vit-large-patch14-336", HUB / "models--openai--clip-vit-large-patch14-336", "hubcache"),
]

def sha256(p, bs=16 << 20):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(bs)
            if not b: break
            h.update(b)
    return h.hexdigest()

def gitsha1(p):
    d = Path(p).read_bytes(); return hashlib.sha1(b"blob %d\0" % len(d) + d).hexdigest()

def local_rev(root, kind):
    if kind == "hubcache":
        ref = root / "refs" / "main"
        rev = ref.read_text().strip() if ref.exists() else None
        return rev, (root / "snapshots" / rev) if rev else None
    md = sorted((root / ".cache" / "huggingface" / "download").rglob("*.metadata"))
    revs = {m.read_text(encoding="utf-8").splitlines()[0].strip() for m in md}
    return (sorted(revs)[0] if len(revs) == 1 else (",".join(sorted(revs)) or None)), root

def local_etag(root, rel):
    m = root / ".cache" / "huggingface" / "download" / (rel + ".metadata")
    if m.exists():
        L = m.read_text(encoding="utf-8").splitlines(); return L[1].strip() if len(L) > 1 else ""
    return ""

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default=r"W:\RGB2Thermal\P4\P6\c1_hashes"); a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    from huggingface_hub import HfApi
    api = HfApi(); rows = []; meta = []
    for label, repo, root, kind in TARGETS:
        rev, base = local_rev(root, kind)
        try:
            info = api.model_info(repo, revision=(rev if rev and "," not in rev else None), files_metadata=True)
        except Exception as e:
            print(f"[c1] {repo} @ {rev}: {e} -> retry main", flush=True)
            info = api.model_info(repo, files_metadata=True)
        meta.append({"label": label, "repo": repo, "local_root": str(base), "local_revision": rev, "hub_revision_checked": info.sha})
        for s in info.siblings:
            p = base / s.rfilename if base else None
            r = {"label": label, "repo": repo, "file": s.rfilename, "size_hub": s.size, "local": str(p) if p else "",
                 "exists": bool(p and p.exists()), "size_local": p.stat().st_size if p and p.exists() else "",
                 "kind": "lfs" if s.lfs else "git", "hub_hash": (s.lfs.sha256 if s.lfs else s.blob_id),
                 "local_hash": "", "match": "", "local_etag": local_etag(root, s.rfilename) if kind == "localdir" else "", "sec": ""}
            if r["exists"]:
                t0 = time.time(); r["local_hash"] = sha256(p) if s.lfs else gitsha1(p); r["sec"] = f"{time.time() - t0:.1f}"
                r["match"] = r["local_hash"].lower() == str(r["hub_hash"]).lower()
            print(f"[c1] {repo} {s.rfilename}: exists={r['exists']} match={r['match']} {r['sec']}s", flush=True)
            rows.append(r)
    with open(out / "hashes.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (out / "repos.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    present = [r for r in rows if r["exists"]]; bad = [r for r in present if r["match"] is False]
    big = [r for r in present if r["kind"] == "lfs"]
    L = ["# C1: local weights vs HuggingFace published hashes", "",
         f"Checked {len(present)} local files present in the 4 repos ({len(big)} LFS by sha256, {len(present) - len(big)} small files by git blob sha1). "
         f"**Mismatches: {len(bad)}**. Nothing was re-downloaded.", "",
         "| target | repo | local revision | hub revision checked |", "|---|---|---|---|"]
    L += [f"| {m['label']} | {m['repo']} | {m['local_revision']} | {m['hub_revision_checked']} |" for m in meta]
    L += ["", "| target | file | kind | size | match | sha256 (hub, first 16) |", "|---|---|---|---|---|---|"]
    L += [f"| {r['label']} | {r['file']} | {r['kind']} | {r['size_local']} | {'OK' if r['match'] else '**MISMATCH**'} | {str(r['hub_hash'])[:16]} |" for r in big]
    if bad:
        L += ["", "## MISMATCH (báo, không tự tải lại)", ""] + [f"- {r['label']} `{r['local']}`: local {r['local_hash']} vs hub {r['hub_hash']}" for r in bad]
    small_bad = [r for r in bad if r["kind"] == "git"]
    if small_bad:
        L += ["", "Ghi chú: file nhỏ lệch git-sha1 thường do CRLF/line-ending hoặc chỉnh tay, kiểm tra trước khi coi là hỏng."]
    missing = [r for r in rows if not r["exists"] and r["kind"] == "lfs"]
    if missing: L += ["", "LFS files of the repo not present locally (not used): " + ", ".join(f"{r['repo']}:{r['file']}" for r in missing)]
    (out / "summary.md").write_text("\n".join(L), encoding="utf-8"); print("\n".join(L))

if __name__ == "__main__":
    main()
