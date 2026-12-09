#!/usr/bin/env python
"""Thermal images from YOUR RGB images (photos, simulator renders, ...) with the released night LoRA, in one command.

  python scripts/run_thermal.py --input MY_RGB_DIR --output OUT                 # F  (TherA + night LoRA + NIGHT palette)
  python scripts/run_thermal.py --input MY_RGB_DIR --output OUT --model FV      # FV (+ per-image TherA-VLM features)
  options: --seed-lora 0|1|2 (which of the 3 released F LoRAs, default 0)  --steps 100 (DDIM steps)
           --weights-root DIR  --lora-dir DIR  --thera-root DIR  --vlm-python EXE  --overwrite

Run it with the TherA env's python (docs/QUICKSTART.md). It only wraps the project scripts; the inference logic is in
code/thera_kit/thera_infer_lora.py and code/thera_kit/extract_vlm_cache.py, called unchanged with the published protocol:
DDIM, --cfg-text 3.5 --cfg-image 1.5, fp32, seed 42 (+ crc32 of the file name), dark init z-bar from lora_config.json.

1. Checks: CUDA GPU; TherA code (--thera-root / $THERA_ROOT / <repo>/third_party/TherA; the default location is cloned at
   the pinned commit and patched automatically); weights (--weights-root / $WEIGHTS_ROOT / <repo>/weights): TherA/ (+
   llava-v1.5-7b/ and CLIP-336 for FV) -> if missing, prints the scripts/download_weights.py command and stops (10-26 GB
   are never downloaded implicitly); lora/ -> if missing, runs scripts/download_checkpoints.py --https (13 MB).
2. Preprocess every .png/.jpg/.jpeg/.bmp/.webp in --input: EXIF orientation, RGB, center-square crop, resize to 480x480
   (LANCZOS) unless the crop is already 480 px -> OUT/_input_preprocessed/<stem>.png. For 640x480 MSRS frames this is
   exactly protocol C1 (crop only, no resize), so outputs match the project's.
3. FV only: OUT/_vlm_cache/<stem>.pt with the night-aware prompt of lora_config.json, in the VLM env
   (--vlm-python / $PY_VLM / <repo>/.venv-vlm).
4. Inference -> OUT/_raw/<stem>.png (3-channel, as written by the pipeline).
5. OUT/<stem>.png = grayscale thermal image; OUT/_side_by_side/<stem>.png = RGB | thermal; OUT/_run_config.json.
"""
import argparse, datetime, hashlib, json, os, shutil, subprocess, sys, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
KIT = REPO / "code" / "thera_kit"
THERA_URL = "https://github.com/donkeymouse/TherA"
THERA_COMMIT = "48b73942d2ac09c777da17aa6104961dc6395fde"
CLIP_REPO, CLIP_REV = "openai/clip-vit-large-patch14-336", "ce19dc912ca5cd21c8a653c79e251e808ccabcd1"
SIZE = 480                      # protocol C1 crop size of MSRS (640x480 -> 480x480); all reported results use it
CFG_TEXT, CFG_IMAGE, SEED = 3.5, 1.5, 42
EXTS = (".png", ".jpg", ".jpeg", ".bmp", ".webp")
# measured on an RTX 5060 Ti 8 GB (Windows): start-up + model load ~35 s, ~32 s per 480x480 image at 100 steps;
# VLM env start-up + LLaVA load ~35 s, ~0.4 s per image
T_LOAD, T_IMG_100, T_VLM_LOAD, T_VLM_IMG = 35, 32, 35, 0.4

sys.path.insert(0, str(Path(__file__).resolve().parent))
from download_checkpoints import PINNED   # noqa: E402  (pinned SHA256 of the released .safetensors)


def die(msg, code=1):
    print(f"\nERROR: {msg}", flush=True)
    sys.exit(code)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 22), b""): h.update(c)
    return h.hexdigest()


def venv_python(venv):
    return venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def run(cmd, env):
    print("\n$ " + " ".join(f'"{c}"' if " " in str(c) else str(c) for c in cmd), flush=True)
    rc = subprocess.run([str(c) for c in cmd], env=env).returncode
    if rc: die(f"step failed (exit code {rc}): {Path(str(cmd[1])).name}", rc)


def ensure_thera_code(root, is_default):
    if (root / "infer_custom.py").exists():
        return
    if not is_default:
        die(f"TherA code not found in {root} (--thera-root / THERA_ROOT). Clone {THERA_URL} @ {THERA_COMMIT[:7]} and run "
            f"code/thera_kit/patch_thera.py in it, or drop the option to use {REPO / 'third_party' / 'TherA'}.")
    if not shutil.which("git"):
        die("git is needed to fetch the TherA code (https://git-scm.com).")
    print(f"[setup] TherA code -> {root} ({THERA_URL} @ {THERA_COMMIT[:7]}, MIT, ~30 MB)", flush=True)
    root.parent.mkdir(parents=True, exist_ok=True)
    for cmd in (["git", "clone", "--quiet", THERA_URL, str(root)], ["git", "-C", str(root), "checkout", "--quiet", THERA_COMMIT]):
        if subprocess.run(cmd).returncode: die(f"failed: {' '.join(cmd)}")
    if subprocess.run([sys.executable, str(KIT / "patch_thera.py")], cwd=root).returncode:
        die("patch_thera.py failed")


def preprocess(src, dst):
    """center-square crop (same formula as code/thera_kit/prep_c1.py), resize to SIZE if needed -> PNG"""
    from PIL import Image, ImageOps
    im = Image.open(src)
    im = ImageOps.exif_transpose(im).convert("RGB")
    w, h = im.size; s = min(w, h); l, t = (w - s) // 2, (h - s) // 2
    im = im.crop((l, t, l + s, t + s))
    if s != SIZE:
        im = im.resize((SIZE, SIZE), Image.LANCZOS)
    im.save(dst)
    return {"source": src.name, "orig_size": [w, h], "crop_box": [l, t, l + s, t + s], "resized_from": s if s != SIZE else None}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter,
                                 epilog="Details: docs/QUICKSTART.md")
    ap.add_argument("--input", required=True, help="folder of RGB images (or one image file)")
    ap.add_argument("--output", required=True, help="output folder (new or empty, or use --overwrite)")
    ap.add_argument("--model", choices=["F", "FV"], default="F", help="F (default) or FV = F + TherA-VLM features")
    ap.add_argument("--seed-lora", type=int, choices=[0, 1, 2], default=0, help="released F LoRA seed (default 0)")
    ap.add_argument("--steps", type=int, default=100, help="DDIM steps (default 100 = reported protocol)")
    ap.add_argument("--weights-root", default=None, help="folder with TherA/, llava-v1.5-7b/, lora/ "
                    "(default $WEIGHTS_ROOT, else <repo>/weights)")
    ap.add_argument("--lora-dir", default=None, help="released LoRA + lora_config.json (default <weights-root>/lora)")
    ap.add_argument("--thera-root", default=None, help="TherA code (default $THERA_ROOT, else <repo>/third_party/TherA)")
    ap.add_argument("--vlm-python", default=None, help="python of the VLM env for FV (default $PY_VLM, else <repo>/.venv-vlm)")
    ap.add_argument("--overwrite", action="store_true", help="allow a non-empty --output (files of this run are replaced)")
    a = ap.parse_args()
    t_start = time.time()

    # ---------- 1. checks
    try:
        import torch
    except ImportError:
        die("torch is not installed in this Python. Run the script with the TherA env (docs/QUICKSTART.md), e.g.\n"
            "  .venv\\Scripts\\python scripts\\run_thermal.py ...   (Windows)\n  .venv/bin/python scripts/run_thermal.py ...   (Linux)")
    if not torch.cuda.is_available():
        die("no CUDA GPU visible to torch. An NVIDIA GPU with >= 8 GB and a driver for CUDA 12.8+ is required; "
            "CPU inference is not supported.")
    gpu = torch.cuda.get_device_name(0)

    src = Path(a.input)
    files = [src] if src.is_file() else sorted(p for p in src.iterdir() if p.suffix.lower() in EXTS) if src.is_dir() else []
    if not files:
        die(f"no images ({', '.join(EXTS)}) in {src}")
    stems = [p.stem for p in files]
    if len(set(stems)) != len(stems):
        die("two input files share a name (e.g. a.jpg and a.png); rename one.")
    out = Path(a.output)
    if out.exists() and any(out.iterdir()) and not a.overwrite:
        die(f"{out} is not empty. Use a new --output folder, or --overwrite.")

    wr_src = "--weights-root" if a.weights_root else "WEIGHTS_ROOT" if os.environ.get("WEIGHTS_ROOT") else "default"
    wr = Path(a.weights_root or os.environ.get("WEIGHTS_ROOT") or REPO / "weights").resolve()
    tr_default = not (a.thera_root or os.environ.get("THERA_ROOT"))
    tr = Path(a.thera_root or os.environ.get("THERA_ROOT") or REPO / "third_party" / "TherA").resolve()
    ensure_thera_code(tr, tr_default)

    try:   # show the interpreter the way the user typed it, e.g. .venv\Scripts\python
        py_show = os.path.relpath(sys.executable)
        py_show = sys.executable if py_show.startswith("..") else py_show
    except ValueError:   # other drive (Windows)
        py_show = sys.executable
    dl = f'{py_show} scripts/download_weights.py --dest "{wr}"'
    tw = wr / "TherA"
    need = [tw / "model.pt", tw / "merged_models" / "unet", tw / "merged_models" / "adapter", tw / "stable-diffusion" / "vae",
            tw / "stable-diffusion" / "scheduler", tw / "palettes" / "NIGHT.pt"]
    if [p for p in need if not p.exists()]:
        die(f"TherA weights not found in {tw} (weights root from {wr_src}). Download them (10.4 GB) with\n"
            f"  {dl}{'' if a.model == 'FV' else ' --no-vlm'}\nor pass --weights-root / set WEIGHTS_ROOT to the folder that "
            f"contains TherA/.")
    vlm_py = None
    if a.model == "FV":
        vlm_py = Path(a.vlm_python or os.environ.get("PY_VLM") or venv_python(REPO / ".venv-vlm"))
        if not vlm_py.exists():
            die(f"FV needs the VLM env (transformers 4.37.2, bitsandbytes), not found: {vlm_py}\n"
                "  create it as in docs/QUICKSTART.md (section 'FV (optional)'), or pass --vlm-python,\n"
                "  or run the main model without it: --model F")
        if not (wr / "llava-v1.5-7b" / "config.json").exists() or not (tw / "TherA_VLM" / "adapter_model.safetensors").exists():
            die(f"LLaVA-1.5-7B / TherA_VLM not found under {wr}. Download them (15 GB more) with\n  {dl}")
        from huggingface_hub import try_to_load_from_cache
        if not isinstance(try_to_load_from_cache(CLIP_REPO, "pytorch_model.bin", revision=CLIP_REV), str):
            die(f"CLIP-336 @ {CLIP_REV[:7]} is not in the Hugging Face cache ({os.environ.get('HF_HOME') or 'default HF_HOME'}). "
                f"Download it with\n  {dl}\n(set the same HF_HOME for both commands, or leave it unset for both)")

    lora_dir = Path(a.lora_dir).resolve() if a.lora_dir else wr / "lora"
    lora = lora_dir / f"thera-night-lora-F-s{a.seed_lora}.safetensors"
    cfg_path = lora_dir / "lora_config.json"
    if not lora.exists() or not cfg_path.exists():
        print(f"[setup] LoRA F-s{a.seed_lora} not in {lora_dir} -> downloading from the GitHub release (13 MB)", flush=True)
        run([sys.executable, REPO / "scripts" / "download_checkpoints.py", "--https", "--only", f"F-s{a.seed_lora}",
             "--dest", lora_dir], os.environ.copy())
    lora_sha = sha256(lora)
    if lora_sha != PINNED[lora.name]:
        die(f"{lora} has SHA256 {lora_sha}, expected {PINNED[lora.name]}. Delete it and run again to re-download.")
    lcfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    zbar = lcfg["inference"]["dark_init"]["zbar"]; prompt = lcfg["vlm_features"]["prompt"]

    # ---------- estimate
    n = len(files)
    est = T_LOAD + n * T_IMG_100 * a.steps / 100 + ((T_VLM_LOAD + n * T_VLM_IMG) if a.model == "FV" else 0)
    print(f"\nmodel {a.model}, LoRA F-s{a.seed_lora}, {n} image(s), {a.steps} steps, GPU {gpu}\n"
          f"expected time: about {est / 60:.1f} min (~{T_IMG_100 * a.steps / 100:.0f} s per image on an RTX 5060 Ti 8 GB; "
          f"other GPUs differ)\noutput: {out.resolve()}\n", flush=True)

    # ---------- 2. preprocess
    pre = out / "_input_preprocessed"; pre.mkdir(parents=True, exist_ok=True)
    items = []
    for p in files:
        try:
            items.append({"name": f"{p.stem}.png", **preprocess(p, pre / f"{p.stem}.png")})
        except Exception as e:   # unreadable file -> stop with its name
            die(f"cannot read {p}: {e}")
    names = out / "_names.txt"
    names.write_text("\n".join(i["name"] for i in items) + "\n", encoding="utf-8")
    print(f"[1/3] preprocessed {n} image(s) -> {pre} (center-square crop, {SIZE}x{SIZE})", flush=True)

    env = os.environ.copy()
    env.update(THERA_ROOT=str(tr), WEIGHTS_ROOT=str(wr), PYTHONUTF8="1")
    for k in ("THERA_WEIGHTS", "LLAVA_BASE"):   # the folders checked above are the ones used
        env.pop(k, None)
    t = {}

    # ---------- 3. VLM features (FV)
    cond = ["--reference-cache", tw / "palettes" / "NIGHT.pt"]
    if a.model == "FV":
        t0 = time.time(); vc = out / "_vlm_cache"
        print("[2/3] TherA-VLM features (LLaVA-1.5-7B, 4-bit, night-aware prompt)", flush=True)
        run([vlm_py, KIT / "extract_vlm_cache.py", "--images", pre, "--out", vc, "--prompt", prompt, "--skip-existing"], env)
        cond = ["--cache-dir", vc]; t["vlm_s"] = round(time.time() - t0, 1)
    else:
        print("[2/3] F: fixed NIGHT palette (no VLM step)", flush=True)

    # ---------- 4. inference
    t0 = time.time(); raw = out / "_raw"
    print("[3/3] thermal inference (TherA + night LoRA, dark init)", flush=True)
    run([sys.executable, KIT / "thera_infer_lora.py", "--rgb-dir", pre, "--output-dir", raw, "--lora", lora, *cond,
         "--init-mean", cfg_path, "--num-steps", a.steps, "--cfg-text", CFG_TEXT, "--cfg-image", CFG_IMAGE,
         "--seed", SEED, "--names", names], env)
    t["inference_s"] = round(time.time() - t0, 1)

    # ---------- 5. outputs
    from PIL import Image
    sbs = out / "_side_by_side"; sbs.mkdir(exist_ok=True)
    for i in items:
        g = Image.open(raw / i["name"]).convert("L")
        g.save(out / i["name"])
        rgb = Image.open(pre / i["name"]).convert("RGB")
        canvas = Image.new("RGB", (rgb.width + g.width, max(rgb.height, g.height)))
        canvas.paste(rgb, (0, 0)); canvas.paste(g.convert("RGB"), (rgb.width, 0))
        canvas.save(sbs / i["name"])
    try:
        commit = subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip() or None
    except OSError:
        commit = None
    t["total_s"] = round(time.time() - t_start, 1)
    rc = {"tool": "scripts/run_thermal.py", "repo_commit": commit, "date": datetime.datetime.now().isoformat(timespec="seconds"),
          "model": a.model, "lora": str(lora), "lora_sha256": lora_sha, "seed_lora": a.seed_lora, "release_config": lcfg.get("release"),
          "steps": a.steps, "cfg_text": CFG_TEXT, "cfg_image": CFG_IMAGE, "seed": SEED, "per_image_seed": "(seed + crc32(name)) % 2**31",
          "dark_init": {"source": str(cfg_path), "zbar": zbar}, "condition": "TherA-VLM per image" if a.model == "FV" else "NIGHT.pt",
          "vlm_prompt": prompt if a.model == "FV" else None, "preprocess": f"center-square crop, resize to {SIZE} if needed (LANCZOS)",
          "size": SIZE, "weights_root": str(wr), "thera_root": str(tr), "gpu": gpu, "estimate_s": round(est), "time_s": t,
          "outputs": {"thermal": "<stem>.png (grayscale)", "side_by_side": "_side_by_side/", "raw": "_raw/ (3-channel)",
                      "inputs": "_input_preprocessed/"}, "images": items}
    (out / "_run_config.json").write_text(json.dumps(rc, indent=1), encoding="utf-8")
    print(f"\ndone in {t['total_s'] / 60:.1f} min: {n} thermal image(s) in {out.resolve()}\n"
          f"  <name>.png = thermal (grayscale), _side_by_side/ = RGB | thermal, _run_config.json = settings", flush=True)


if __name__ == "__main__":
    main()
