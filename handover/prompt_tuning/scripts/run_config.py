#!/usr/bin/env python
"""Run one handover config (configs/*.json): optional TherA-VLM feature extraction, then TherA inference.
It only BUILDS AND CALLS the existing, unmodified scripts of the repo:
  code/thera_kit/extract_vlm_cache.py   (VLM env: transformers 4.37.2 + bitsandbytes, 4-bit NF4 as in every baseline)
  code/thera_kit/thera_infer_lora.py    (main env: diffusers / peft; DDIM, CFG, dark init, per-image seed)
Nothing about sampling, VLM or evaluation is re-implemented here.

Layout (nothing is ever overwritten):
  <cache-root>/<prompt_version>_<sha8(prompt)>/<stem>.pt          VLM features; seed-independent, shared by all seeds
  <out-root>/<config name>/<prompt_version|palette>/seed<k>/<name>.png
  .../seed<k>/_handover_run.json                                    config + exact commands + repo commit
An existing non-empty output dir is refused unless --resume (then --skip-existing is passed to the scripts, which
skips finished images). A cache dir whose _extract_config.json has a DIFFERENT prompt is always refused.

  python handover/prompt_tuning/scripts/run_config.py configs/R3_vlm_v1_darkinit.json \
      --rgb-dir DATA/C1/val30_night/rgb_all --out-root runs_ho --cache-root vlm_cache_ho \
      --py-vlm .venv-vlm/Scripts/python.exe --seed 42 [--names names.txt] [--dry-run]
Paths of TherA code / weights: env THERA_ROOT, WEIGHTS_ROOT (see INSTALL.md), read by the scripts themselves.
"""
import argparse, hashlib, json, os, subprocess, sys, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
KIT = REPO / "code" / "thera_kit"

def sha8(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()[:8]

def git_commit():
    try:
        return subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return None

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config"); ap.add_argument("--rgb-dir", required=True); ap.add_argument("--out-root", required=True)
    ap.add_argument("--cache-root", default=None, help="needed when the config uses the VLM")
    ap.add_argument("--seed", type=int, default=None, help="inference base seed (default: the config's, 42)")
    ap.add_argument("--names", default=None, help="text file with image file names to process (thera_infer_lora --names)")
    ap.add_argument("--py-main", default=sys.executable, help="python of the main (TherA) env")
    ap.add_argument("--py-vlm", default=None, help="python of the VLM env (extract_vlm_cache.py)")
    ap.add_argument("--resume", action="store_true", help="continue an unfinished output dir (--skip-existing)")
    ap.add_argument("--dry-run", action="store_true", help="print the commands only")
    a = ap.parse_args()
    # the scripts run with cwd = code/thera_kit: make every user path absolute first
    a.rgb_dir = str(Path(a.rgb_dir).resolve()); a.out_root = str(Path(a.out_root).resolve())
    if a.cache_root: a.cache_root = str(Path(a.cache_root).resolve())
    if a.names: a.names = str(Path(a.names).resolve())

    cfg_path = Path(a.config)
    if not cfg_path.is_absolute() and not cfg_path.exists():
        cfg_path = Path(__file__).resolve().parents[1] / a.config
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    inf, vlm = cfg["infer"], cfg.get("vlm")
    seed = inf["seed"] if a.seed is None else a.seed
    tag = vlm["prompt_version"] if vlm else "palette_" + inf["palette"]
    out = Path(a.out_root) / cfg["name"] / tag / f"seed{seed}"
    cmds = []

    cache = None
    if vlm:
        if not (a.cache_root and a.py_vlm):
            raise SystemExit("this config uses the VLM: give --cache-root and --py-vlm")
        if vlm.get("quant") != "4bit-nf4":
            raise SystemExit("extract_vlm_cache.py only supports 4-bit NF4 (see INSTALL.md, 'VRAM lớn')")
        cache = Path(a.cache_root) / f"{vlm['prompt_version']}_{sha8(vlm['prompt'])}"
        ec = cache / "_extract_config.json"
        if ec.exists():
            old = json.loads(ec.read_text(encoding="utf-8")).get("prompt")
            if old != vlm["prompt"]:
                raise SystemExit(f"{cache} was extracted with another prompt:\n  {old!r}\nrefusing to overwrite it")
        cmds.append(("vlm", [a.py_vlm, str(KIT / "extract_vlm_cache.py"), "--images", a.rgb_dir, "--out", str(cache),
                             "--prompt", vlm["prompt"], "--skip-existing"]))

    ia = [a.py_main, str(KIT / "thera_infer_lora.py"), "--rgb-dir", a.rgb_dir, "--output-dir", str(out),
          "--num-steps", str(inf["num_steps"]), "--cfg-text", str(inf["cfg_text"]), "--cfg-image", str(inf["cfg_image"]),
          "--seed", str(seed)]
    if vlm:
        ia += ["--cache-dir", str(cache)]
    else:
        wr = os.environ.get("THERA_WEIGHTS") or (str(Path(os.environ["WEIGHTS_ROOT"]) / "TherA") if os.environ.get("WEIGHTS_ROOT") else None)
        if not wr:
            raise SystemExit("set WEIGHTS_ROOT (folder with TherA/) or THERA_WEIGHTS, see INSTALL.md")
        ia += ["--reference-cache", str(Path(wr) / "palettes" / f"{inf['palette']}.pt")]
    if inf["dark_init"]:
        ia.append("--init-mean=" + ",".join(repr(float(x)) for x in inf["zbar"]))
    if inf.get("lora"):
        lp = Path(inf["lora"])
        if not lp.is_absolute():
            lp = Path(os.environ.get("WEIGHTS_ROOT", REPO / "weights")) / inf["lora"]
        ia += ["--lora", str(lp)]
    if a.names:
        ia += ["--names", a.names]
    if a.resume:
        ia.append("--skip-existing")
    cmds.append(("infer", ia))

    if out.exists() and any(out.iterdir()) and not a.resume and not a.dry_run:
        raise SystemExit(f"{out} is not empty: choose another --out-root / --seed, or --resume an unfinished run")
    for k, c in cmds:
        print(f"[{k}] " + " ".join(f'"{x}"' if " " in x else x for x in c), flush=True)
    if a.dry_run:
        return
    out.mkdir(parents=True, exist_ok=True)
    rec = {"config_file": str(cfg_path), "config": cfg, "seed": seed, "rgb_dir": a.rgb_dir, "cache_dir": str(cache) if cache else None,
           "commands": [c for _, c in cmds], "repo_commit": git_commit(), "started": time.strftime("%Y-%m-%dT%H:%M:%S"), "steps": []}
    for k, c in cmds:
        t0 = time.time(); rc = subprocess.run(c, cwd=str(KIT)).returncode
        rec["steps"].append({"step": k, "returncode": rc, "seconds": round(time.time() - t0, 1)})
        (out / "_handover_run.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
        if rc != 0:
            raise SystemExit(f"{k} failed with exit code {rc}")
    print(f"-> {out}")

if __name__ == "__main__":
    main()
