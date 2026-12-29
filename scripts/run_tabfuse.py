#!/usr/bin/env python
"""TAB-Fuse and the pixel average (T + B) / 2 on YOUR RGB images: ThermalGen (T) + night-time TherA (B) -> fusion.

  python scripts/run_tabfuse.py setup                                      # once: upstream code + weights (about 30 GB)
  python scripts/run_tabfuse.py run  --input RGB_DIR --output OUT          # RGB -> T, B, TAB-Fuse, average
  python scripts/run_tabfuse.py fuse --t T_DIR --b B_DIR --output OUT      # only the fusion of images you already have (CPU)

Settings (phase7_fusion/paper_analysis/config/EXPERIMENT_CONFIG.md):
  T  ThermalGen-L/2, Euler 20 steps, guidance 2, 256 px, --style = dataset index; sample seed = seed + index of the image in
     the sorted file list of the folder (so the SAME folder content is needed to get the same T again)
  B  TherA WITHOUT the night LoRA, per-image TherA-VLM features (night prompt), DDIM 100, guidance 3.5 (text) / 1.5 (image),
     480 px, initial latent from the mean night latent; seed = seed + crc32(file name)
  TAB-Fuse = both outputs matched to the average mean / SD, then averaged.  AVG = (T + B) / 2.  Both at 256 px, 8 bit.
The generation code is the project's own (code/thera_kit/{tg_infer_dir,thera_infer_lora,extract_vlm_cache}.py), called unchanged.
Python: .venv (main) and .venv-vlm (VLM features), see docs/RUN_TABFUSE.md.
"""
import argparse, json, os, shutil, subprocess, sys, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
KIT = REPO / "code" / "thera_kit"
CFG = REPO / "checkpoints" / "lora_config.json"        # only the mean night latent and the VLM prompt are read from it
TG_URL, TG_COMMIT = "https://github.com/arplaboratory/ThermalGen", "681f8f96be1bb55779b49e10af0a273ff8e74895"
TG_REPO, TG_REV = "xjh19972/ThermalGen-L-2", "a57367b490e6dd0eacbd415cd8594b601ca259fe"
TG_SHA = "fe205a8c2e62f941a54c27cb653512c42ac674d83b090ab4758fff96ebf27a53"
TG_OVERLAY = {"thermalgen_demo.py": REPO / "code/thermalgen_scripts/modified_upstream/thermalgen_demo.py",
              "utils/profiling.py": REPO / "code/thermalgen_scripts/utils/profiling.py",
              "eval_cfg_experiments.py": REPO / "phase1_thermalgen_baseline/scripts/eval_cfg_experiments.py",
              "eval_sampling_steps.py": REPO / "phase1_thermalgen_baseline/scripts/eval_sampling_steps.py"}
STYLES = {"MSRS": 10, "M3FD": 7, "KAIST": 14, "LLVIP": 5}
EXTS = (".png", ".jpg", ".jpeg", ".bmp", ".webp")


def die(msg):
    print(f"\nERROR: {msg}", flush=True); sys.exit(1)


def call(cmd, env=None):
    cmd = [str(c) for c in cmd]
    print("\n$ " + " ".join(f'"{c}"' if " " in c else c for c in cmd), flush=True)
    rc = subprocess.run(cmd, env=env).returncode
    if rc: die(f"step failed (exit code {rc}): {Path(cmd[1]).name}")


# ---------------------------------------------------------------- fusion (paper Eq. 1, 2 with alpha = 0.5; Eq. AVG)
def to_u8(x):
    import numpy as np
    return np.clip(np.round(x), 0, 255).astype(np.uint8)


def tab_fuse(t, b):
    import numpy as np
    t, b = np.asarray(t, np.float64), np.asarray(b, np.float64)
    mu, sd = (t.mean() + b.mean()) / 2, (t.std() + b.std()) / 2
    def tone(x):
        s = x.std()
        return (x - x.mean()) / s * sd + mu if s > 1e-9 else np.full_like(x, mu)
    return to_u8(0.5 * tone(t) + 0.5 * tone(b))


def average(t, b):
    import numpy as np
    return to_u8(0.5 * np.asarray(t, np.float64) + 0.5 * np.asarray(b, np.float64))


def load_gray(p, size=256):
    import numpy as np
    from PIL import Image
    return np.asarray(Image.open(p).convert("L").resize((size, size), Image.BICUBIC), dtype=np.uint8)


def fuse_dirs(td, bd, out, rgb=None):
    from PIL import Image
    ix = lambda d: {p.stem: p for p in Path(d).iterdir() if p.suffix.lower() in EXTS}
    T, B = ix(td), ix(bd)
    names = sorted(set(T) & set(B))
    if not names: die(f"no image name is in both {td} and {bd}")
    if set(T) ^ set(B): print(f"WARNING: skipped, present on one side only: {sorted(set(T) ^ set(B))[:10]}", flush=True)
    for d in ("tabfuse", "average", "compare"): (out / d).mkdir(parents=True, exist_ok=True)
    R = ix(rgb) if rgb else {}
    for n in names:
        t, b = load_gray(T[n]), load_gray(B[n]); f, a = tab_fuse(t, b), average(t, b)
        Image.fromarray(f).save(out / "tabfuse" / f"{n}.png"); Image.fromarray(a).save(out / "average" / f"{n}.png")
        tiles = ([Image.open(R[n]).convert("RGB").resize((256, 256), Image.BICUBIC)] if n in R else []) + [
            Image.fromarray(x).convert("RGB") for x in (t, b, a, f)]
        c = Image.new("RGB", (256 * len(tiles), 256))
        for k, im in enumerate(tiles): c.paste(im, (256 * k, 0))
        c.save(out / "compare" / f"{n}.png")
    print(f"[fuse] {len(names)} image(s) -> {out / 'tabfuse'} and {out / 'average'}\n"
          f"       compare/ = {'RGB | ' if R else ''}ThermalGen | TherA (night) | average | TAB-Fuse", flush=True)


# ---------------------------------------------------------------- setup
def roots(a):
    wr = Path(a.weights_root or os.environ.get("WEIGHTS_ROOT") or REPO / "weights").resolve()
    return wr, REPO / "third_party" / "TherA", REPO / "third_party" / "ThermalGen"


def setup_tg_code(root):
    if not (root / "thermalgen_demo.py").exists():
        if not shutil.which("git"): die("git is needed (https://git-scm.com)")
        root.parent.mkdir(parents=True, exist_ok=True)
        call(["git", "clone", "--quiet", TG_URL, root]); call(["git", "-C", root, "checkout", "--quiet", TG_COMMIT])
    for rel, src in TG_OVERLAY.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(src, root / rel)


def setup(a):
    from huggingface_hub import snapshot_download
    from run_thermal import ensure_thera_code, sha256
    wr, thera, tg = roots(a)
    ensure_thera_code(thera, True); setup_tg_code(tg)
    call([sys.executable, REPO / "scripts" / "download_weights.py", "--dest", wr])          # TherA + LLaVA + CLIP
    d = wr / "ThermalGen-L-2"
    print(f"\n[setup] {TG_REPO} @ {TG_REV[:7]} -> {d}", flush=True)
    snapshot_download(TG_REPO, revision=TG_REV, local_dir=str(d))
    if sha256(d / "model.safetensors") != TG_SHA: die(f"{d / 'model.safetensors'}: SHA256 mismatch, delete it and run setup again")
    c = json.loads((d / "config.json").read_text(encoding="utf-8")); c = c.get("model_config", c)
    vae = f"stabilityai/sd-vae-ft-{c['vae']}"     # ThermalGen loads it by name from the Hugging Face cache
    print(f"[setup] {vae} -> Hugging Face cache", flush=True)
    snapshot_download(vae, allow_patterns=["config.json", "diffusion_pytorch_model.safetensors"])
    print("\nsetup done. Next: run_tabfuse.py run --input RGB_DIR --output OUT", flush=True)


# ---------------------------------------------------------------- run
def run(a):
    import torch
    from PIL import Image, ImageOps
    from run_thermal import ensure_thera_code, venv_python
    if not torch.cuda.is_available(): die("no CUDA GPU visible to torch (NVIDIA, >= 8 GB)")
    wr, thera, tg = roots(a)
    style = int(a.style) if a.style.isdigit() else STYLES.get(a.style.upper())
    if style is None: die(f"--style: {' | '.join(STYLES)} or a dataset index")
    vlm = Path(a.vlm_python or os.environ.get("PY_VLM") or venv_python(REPO / ".venv-vlm"))
    miss = [p for p in (wr / "TherA" / "model.pt", wr / "TherA" / "TherA_VLM" / "adapter_model.safetensors",
                        wr / "llava-v1.5-7b" / "config.json", wr / "ThermalGen-L-2" / "model.safetensors",
                        tg / "eval_sampling_steps.py", vlm) if not p.exists()]
    if miss: die("missing:\n  " + "\n  ".join(map(str, miss)) + "\nRun `run_tabfuse.py setup` and create .venv-vlm (docs/RUN_TABFUSE.md)")
    ensure_thera_code(thera, True)
    src, out = Path(a.input), Path(a.output).resolve()
    files = sorted(p for p in src.iterdir() if p.suffix.lower() in EXTS) if src.is_dir() else []
    if not files: die(f"no images in {src}")
    if len({p.stem for p in files}) != len(files): die("two input files share a name (a.jpg and a.png)")
    # settings of this output folder; a rerun with the same settings resumes, any change needs a new folder
    conf = {"inputs": [p.name for p in files], "style": style, "seed": a.seed, "thermalgen": TG_REV, "thermalgen_code": TG_COMMIT}
    cf = out / "_run_config.json"
    if out.exists() and any(out.iterdir()) and not (cf.exists() and json.loads(cf.read_text(encoding="utf-8")) == conf):
        die(f"{out} holds a run with other images or settings. Use a new --output folder.")
    out.mkdir(parents=True, exist_ok=True); cf.write_text(json.dumps(conf, indent=1), encoding="utf-8")
    r480, rtg = out / "_rgb480", out / "_rgb_tg"; r480.mkdir(exist_ok=True); rtg.mkdir(exist_ok=True)
    for p in files:                                   # centre square; T gets it at native size, B at 480 px (as in the paper)
        im = ImageOps.exif_transpose(Image.open(p)).convert("RGB"); w, h = im.size; s = min(w, h)
        im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s))
        im.save(rtg / f"{p.stem}.png"); (im if s == 480 else im.resize((480, 480), Image.BICUBIC)).save(r480 / f"{p.stem}.png")
    t0 = time.time(); prompt = json.loads(CFG.read_text(encoding="utf-8"))["vlm_features"]["prompt"]
    env = {**os.environ, "WEIGHTS_ROOT": str(wr), "THERA_ROOT": str(thera), "THERMALGEN_ROOT": str(tg), "PYTHONUTF8": "1"}
    for k in ("THERA_WEIGHTS", "LLAVA_BASE"): env.pop(k, None)
    print(f"{len(files)} image(s), style {style}, seed {a.seed}, {torch.cuda.get_device_name(0)}", flush=True)
    print("\n[1/4] ThermalGen", flush=True)
    call([sys.executable, KIT / "tg_infer_dir.py", "--input", rtg, "--output", out / "thermalgen", "--model", wr / "ThermalGen-L-2",
          "--cfg", 2, "--style", style, "--seed", a.seed, "--skip-existing"], env)
    print("\n[2/4] TherA-VLM features", flush=True)
    call([vlm, KIT / "extract_vlm_cache.py", "--images", r480, "--out", out / "_vlm_cache", "--prompt", prompt, "--skip-existing"], env)
    print("\n[3/4] TherA, night-time configuration, no LoRA (slowest step)", flush=True)
    call([sys.executable, KIT / "thera_infer_lora.py", "--rgb-dir", r480, "--output-dir", out / "thera_night",
          "--cache-dir", out / "_vlm_cache", "--init-mean", CFG, "--num-steps", 100, "--cfg-text", 3.5, "--cfg-image", 1.5,
          "--seed", a.seed, "--skip-existing"], env)
    print("\n[4/4] fusion", flush=True)
    fuse_dirs(out / "thermalgen", out / "thera_night", out, rgb=r480)
    print(f"done in {(time.time() - t0) / 60:.1f} min -> {out}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("setup"); r = sub.add_parser("run"); f = sub.add_parser("fuse")
    for x in (s, r): x.add_argument("--weights-root", default=None, help="default <repo>/weights or $WEIGHTS_ROOT")
    r.add_argument("--input", required=True); r.add_argument("--output", required=True)
    r.add_argument("--style", default="MSRS", help="ThermalGen style: MSRS (default) | M3FD | KAIST | LLVIP | dataset index")
    r.add_argument("--seed", type=int, default=42); r.add_argument("--vlm-python", default=None)
    f.add_argument("--t", required=True, help="ThermalGen images"); f.add_argument("--b", required=True, help="night-time TherA images")
    f.add_argument("--output", required=True)
    a = ap.parse_args()
    {"setup": setup, "run": run, "fuse": lambda a: fuse_dirs(a.t, a.b, Path(a.output))}[a.cmd](a)


if __name__ == "__main__":
    main()
