#!/usr/bin/env python
"""P2 2c: per-image TherA-VLM hidden-state caches with TherA's own FrozenLLaVAExtractor (file not modified), 4-bit.
Run with F:\\RGB2Thermal_P5\\vlm_venv (Docker: /opt/venv-vlm). Paths: kit_paths.py (THERA_ROOT, WEIGHTS_ROOT). Output: <out>/<stem>.pt = [L,4096] fp16 (same format as palettes -> infer_custom --cache-dir).
DEVIATIONS (runtime only, logged in <out>/_extract_config.json):
  * base LLaVA-1.5-7B loaded in 4-bit NF4 (double quant, fp16 compute) via the extractor's load_4bit=True; TherA's palettes
    were presumably extracted unquantized (fp16)
  * BitsAndBytesConfig gets llm_int8_skip_modules=[mm_projector, lm_head]: otherwise the fine-tuned mm_projector from
    TherA_VLM/non_lora_trainables.bin cannot be loaded into a quantized layer
  * LoRA NOT merged (merge_lora=False): merging into NF4 peaked at 7.3 GB reserved and adds rounding error
Sanity: with the original prompt the sequence length must be 596 (= NIGHT/SUNNY palette L); last text tokens are compared
with NIGHT.pt (cosine) in _extract_config.json.
  python extract_vlm_cache.py --images P5/C1/val30_night/rgb_all --out P5/vlm_cache/orig --prompt "..."
P6 S3 (E6 full train_night): --skip-existing = resumable. Existing <stem>.pt are only reused if (a) the previous
_extract_config.json has the same prompt / base / LoRA, and (b) re-extracting that image in memory gives the SAME sha256 of
the saved fp16 tensor bytes (per-file check, costs one forward each); otherwise the file is overwritten. Result per file in
_extract_config.json["reuse_check"]; the previous config is kept as _extract_config_prev.json.
"""
import argparse, hashlib, io, json, shutil, sys, time
from pathlib import Path
import torch
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_paths as KP

THERA = KP.thera_root()       # TherA code (llava package); default W:\RGB2Thermal\P4\TherA (env THERA_ROOT)
THERA_W = KP.thera_weights()  # default THERA\weights (env THERA_WEIGHTS / WEIGHTS_ROOT)
BASE = KP.llava_base()        # default F:\RGB2Thermal_P5\weights\llava-v1.5-7b (env LLAVA_BASE / WEIGHTS_ROOT)
VLM_LORA = THERA_W / "TherA_VLM"
EXTS = (".png", ".jpg", ".jpeg")
# Vision tower: LLaVA's config names it "openai/clip-vit-large-patch14-336" and TherA's clip_encoder.py loads it BY NAME,
# i.e. at the Hub's current `main`. Pin it to the snapshot used in the project and load it from the local HF cache
# (works with HF_HUB_OFFLINE=1 and a fresh cache that only holds this revision, e.g. from scripts/download_weights.py).
CLIP_REPO = "openai/clip-vit-large-patch14-336"
CLIP_REV = "ce19dc912ca5cd21c8a653c79e251e808ccabcd1"
CLIP_FILES = ["*.json", "*.txt", "pytorch_model.bin"]


def clip_snapshot():
    """Local folder of CLIP-336 @ CLIP_REV in the HF cache (HF_HOME); downloaded (1.7 GB) only if absent and online."""
    from huggingface_hub import snapshot_download
    try:
        return snapshot_download(CLIP_REPO, revision=CLIP_REV, allow_patterns=CLIP_FILES, local_files_only=True)
    except Exception:
        return snapshot_download(CLIP_REPO, revision=CLIP_REV, allow_patterns=CLIP_FILES)


def pin_clip(local_dir):
    """Make TherA's llava clip_encoder load CLIP_REPO from `local_dir` (TherA files are not modified)."""
    import llava.model.multimodal_encoder.clip_encoder as CE

    class _Pinned:
        def __init__(self, cls): self._cls = cls
        def from_pretrained(self, name, *a, **kw):
            return self._cls.from_pretrained(local_dir if str(name) == CLIP_REPO else name, *a, **kw)
        def __getattr__(self, k): return getattr(self._cls, k)

    for n in ("CLIPVisionModel", "CLIPImageProcessor", "CLIPVisionConfig"):
        setattr(CE, n, _Pinned(getattr(CE, n)))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", required=True); ap.add_argument("--out", required=True); ap.add_argument("--prompt", required=True)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--skip-existing", action="store_true", help="resume; existing files verified by hash (see doc)")
    a = ap.parse_args()
    KP.utf8_stdio()
    KP.require(THERA, "TherA code (github.com/donkeymouse/TherA @ 48b7394, llava package)", "THERA_ROOT", "llava")
    KP.require(VLM_LORA, "TherA_VLM LoRA (HF donkeymouse/TherA @ f06978ac)", "WEIGHTS_ROOT", "adapter_model.safetensors")
    KP.require(BASE, "LLaVA-1.5-7B (HF liuhaotian/llava-v1.5-7b @ 4481d27)", "WEIGHTS_ROOT", "config.json")
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    prev = {}
    if (out / "_extract_config.json").exists():
        prev = json.loads((out / "_extract_config.json").read_text(encoding="utf-8"))
        if not (out / "_extract_config_prev.json").exists():   # keep the ORIGINAL (smoke) config once
            shutil.copy2(out / "_extract_config.json", out / "_extract_config_prev.json")
    same_cfg = bool(prev) and prev.get("prompt") == a.prompt and prev.get("base") == str(BASE) and prev.get("lora") == str(VLM_LORA)
    prev_info = {d["name"]: d for d in prev.get("images", [])} if same_cfg else {}
    def tensor_sha(t):
        b = io.BytesIO(); b.write(t.contiguous().numpy().tobytes()); return hashlib.sha256(b.getvalue()).hexdigest()
    sys.path.insert(0, str(THERA))
    import llava.model.builder as B
    _BnB = B.BitsAndBytesConfig
    B.BitsAndBytesConfig = lambda **kw: _BnB(**kw, llm_int8_skip_modules=["mm_projector", "lm_head"])
    clip_dir = clip_snapshot(); pin_clip(clip_dir)
    print(f"[vlm] vision tower {CLIP_REPO} @ {CLIP_REV[:7]} -> {clip_dir}", flush=True)
    from llava.model.frozen_llava_extractor import FrozenLLaVAExtractor
    torch.cuda.reset_peak_memory_stats(); t0 = time.perf_counter()
    # merge_lora=False: merging r128 LoRA into NF4 weights dequantizes layers (peak 7.3 GB reserved, > 6.5 GB limit, measured
    # 28/10) and adds rounding error -> keep PEFT wrappers (QLoRA-style forward)
    # LoRA layers created in fp16 (r128 on 7 proj x 32 layers ~ 320M params; fp32 pushed the peak to 6.3 GB alloc)
    torch.set_default_dtype(torch.float16)
    ex = FrozenLLaVAExtractor(str(BASE), str(VLM_LORA), device="cuda", load_4bit=True, merge_lora=False)
    torch.set_default_dtype(torch.float32)
    load_s = time.perf_counter() - t0
    imgs = sorted(p for p in Path(a.images).iterdir() if p.suffix.lower() in EXTS)
    if a.limit: imgs = imgs[:a.limit]
    night = torch.load(THERA_W / "palettes/NIGHT.pt", map_location="cpu", weights_only=True).float()
    info, Ls, cos_tail, reuse = [], set(), [], []
    n_new = n_reused = n_over = 0
    def flush_cfg(final=False):   # written every 50 images too (crash-safe resume keeps the reuse/info records)
        cfg = {"prompt": a.prompt, "base": str(BASE), "lora": str(VLM_LORA), "quant": "4-bit NF4 double-quant, fp16 compute",
               "skip_modules": ["mm_projector", "lm_head"], "load_s": load_s, "peak_alloc_MiB": torch.cuda.max_memory_allocated() / 2**20,
               "peak_reserved_MiB": torch.cuda.max_memory_reserved() / 2**20, "L_values": sorted(Ls), "night_palette_L": night.shape[0],
               "cos_text_tail15_vs_NIGHT_mean": (sum(cos_tail) / len(cos_tail)) if cos_tail else None,
               "cos_image_tokens_vs_NIGHT_note": "NIGHT comes from an unknown reference image -> image tokens not comparable",
               "clip": {"repo": CLIP_REPO, "revision": CLIP_REV}, "merge_lora": False, "n_images": len(imgs), "n_new": n_new, "n_reused_hash_ok": n_reused, "n_overwritten_hash_diff": n_over,
               "prev_config_same_prompt_base_lora": same_cfg, "complete": final, "reuse_check": reuse, "images": info}
        (out / "_extract_config.json").write_text(json.dumps(cfg, indent=1), encoding="utf-8")
        return cfg
    prev_s3 = same_cfg and "reuse_check" in prev   # previous config written by THIS (S3) code, same prompt/base/LoRA
    prev_reuse = {r["name"]: r for r in prev.get("reuse_check", [])} if prev_s3 else {}
    for i, p in enumerate(imgs):
        f = out / f"{p.stem}.pt"; existed = f.exists(); t1 = time.perf_counter()
        if existed and a.skip_existing and prev_s3 and p.name in prev_info:   # written or hash-verified by an earlier S3 run
            info.append(prev_info[p.name])
            if p.name in prev_reuse: reuse.append(prev_reuse[p.name]); n_reused += prev_reuse[p.name].get("reused", False); n_over += not prev_reuse[p.name].get("reused", False)
            else: n_new += 1
            Ls.add(prev_info[p.name].get("L", 0)); continue
        h = ex.extract_hidden_states([Image.open(p).convert("RGB")], [a.prompt])[0].detach().float().cpu()
        assert torch.isfinite(h).all(), p.name
        h16 = h.to(torch.float16).clone()
        if existed and a.skip_existing:
            old = torch.load(f, map_location="cpu", weights_only=True)
            s_old, s_new = tensor_sha(old), tensor_sha(h16)
            ok = same_cfg and s_old == s_new and tuple(old.shape) == tuple(h16.shape)
            md = float((old.float() - h.to(torch.float16).float()).abs().max()) if old.shape == h16.shape else None
            reuse.append({"name": p.name, "sha256_old": s_old, "sha256_new": s_new, "same_cfg": same_cfg, "max_abs_diff": md, "reused": ok})
            if ok: n_reused += 1
            else: torch.save(h16, f); n_over += 1
            print(f"[S3] {p.name} existing file {'REUSED (sha256 match)' if ok else 'OVERWRITTEN (sha256 differs)'} max|d|={md}", flush=True)
        else:
            torch.save(h16, f); n_new += 1
        Ls.add(h.shape[0])
        k = 15   # text tail aligned from the end (prompt tokens after the 576 image tokens)
        cos_tail.append(float(torch.nn.functional.cosine_similarity(h[-k:], night[-k:], dim=-1).mean()))
        info.append({"name": p.name, "L": h.shape[0], "s": time.perf_counter() - t1, "absmax": float(h.abs().max())})
        print(f"[2c] {p.name} L={h.shape[0]}", flush=True)
        if i % 50 == 49: flush_cfg()
    cfg = flush_cfg(final=True)
    print(json.dumps({k: v for k, v in cfg.items() if k not in ("images", "reuse_check")}, indent=1))

if __name__ == "__main__":
    main()
