#!/usr/bin/env python
"""Folder-level ThermalGen inference with the frozen Phase 1.3 protocol (no ThermalGen code is modified).

Reuses the Phase 1.3 functions from ThermalGen/eval_sampling_steps.py:
  ThermalGen-L/2, fixed Euler with --nfe integration intervals (num_steps = nfe + 1, exact NFE checked),
  CFG per domain, style index from ThermalGen/configs/datasets/*.yml, RGB resized 256x256 bilinear+antialias,
  sample seed = seed + sample_index (index in sorted-by-filename order, same rule as Phase 1.3),
  output = clamp((pred+1)/2) channel 0 -> 8-bit grayscale PNG named <input stem>.png.
Must run with the ThermalGen venv python:
  W:\\RGB2Thermal\\ThermalGen\\.venv\\Scripts\\python.exe tg_infer_dir.py --input IN --output OUT --cfg 2 --style MSRS --seed 42
"""
import sys
sys.dont_write_bytecode = True          # do not write __pycache__ into the frozen ThermalGen tree
import argparse, json, os, time
from pathlib import Path

os.environ.setdefault("HF_HUB_OFFLINE", "1")
TG_ROOT = Path(os.environ.get("THERMALGEN_ROOT", r"W:\RGB2Thermal\ThermalGen"))
sys.path.insert(0, str(TG_ROOT))

import torch
from PIL import Image
from tqdm import tqdm
from eval_cfg_experiments import get_transforms
from eval_sampling_steps import (configure_cfg, resolve_sampling_request, save_prediction,
                                 set_reproducible_seed)
from thermalgen_demo import ThermalGenSIT

# ThermalGen/configs/datasets/<NAME>.yml -> dataset_index
STYLE_INDEX = {"BOSON": 0, "BOSON_NIGHT": 0, "LLVIP": 5, "MSRS": 10, "FLIR": 21}
EXTS = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True); ap.add_argument("--output", required=True)
    ap.add_argument("--cfg", type=float, required=True)
    ap.add_argument("--style", required=True, help="MSRS | FLIR | LLVIP | BOSON or an integer dataset_index")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--model", default="xjh19972/ThermalGen-L-2")
    ap.add_argument("--solver", default="euler"); ap.add_argument("--nfe", type=int, default=20)
    ap.add_argument("--warmup", type=int, default=2)
    ap.add_argument("--skip-existing", action="store_true")
    ap.add_argument("--device", default="cuda")
    a = ap.parse_args()

    style_idx = int(a.style) if a.style.lstrip("-").isdigit() else STYLE_INDEX[a.style.upper()]
    inp, out = Path(a.input), Path(a.output)
    out.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in inp.iterdir() if p.suffix.lower() in EXTS)
    if not files:
        raise SystemExit(f"no images in {inp}")
    todo = [(i, p) for i, p in enumerate(files) if not (a.skip_existing and (out / f"{p.stem}.png").exists())]
    print(f"[tg] {len(files)} inputs, {len(files) - len(todo)} existing, {len(todo)} to run | "
          f"style={a.style}->{style_idx} cfg={a.cfg} {a.solver}{a.nfe} seed={a.seed}+index")
    if not todo:
        return

    eval_transform, _ = get_transforms()
    request = resolve_sampling_request(a.solver, a.nfe)
    model = ThermalGenSIT.from_pretrained(a.model, local_files_only=True).to(a.device).eval()
    model.configure_sampling(sampling_method=a.solver, num_steps=request["num_steps_passed_to_sampler"])
    configure_cfg(model, a.cfg)
    target = torch.full((1,), style_idx, dtype=torch.long, device=a.device)
    (out / "_run_config.json").write_text(json.dumps({
        "wrapper": str(Path(__file__).resolve()), "thermalgen_root": str(TG_ROOT), "model": a.model,
        "arch": model.model_config.get("arch"), "patch_size": model.model_config.get("patch_size"),
        "solver": a.solver, "nfe": a.nfe, "num_steps_passed_to_sampler": request["num_steps_passed_to_sampler"],
        "cfg": a.cfg, "style": a.style, "dataset_index": style_idx, "seed": a.seed,
        "sample_seed_rule": "seed + index in sorted input filenames", "resolution": [256, 256],
        "input": str(inp), "n_inputs": len(files)}, indent=1), encoding="utf-8")

    def load(p):
        with Image.open(p) as im:
            return eval_transform(im.convert("RGB")).unsqueeze(0).to(a.device)

    first = load(todo[0][1])
    for w in range(a.warmup):
        set_reproducible_seed(a.seed + 1_000_000 + w)
        with torch.inference_mode():
            model(first, target)
    del first
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    for i, p in tqdm(todo, desc="ThermalGen"):
        set_reproducible_seed(a.seed + i)
        rgb = load(p)
        if torch.cuda.is_available():
            torch.cuda.reset_peak_memory_stats(); torch.cuda.synchronize()
        t0 = time.perf_counter()
        with torch.inference_mode():
            pred = model(rgb, target).mul(0.5).add(0.5).clamp(0, 1)[:, :1]
        if torch.cuda.is_available():
            torch.cuda.synchronize()
        dt = time.perf_counter() - t0
        nfe = int((model.last_sampling_stats or {}).get("nfe_model_calls", -1))
        if a.solver == "euler" and nfe != a.nfe:
            raise RuntimeError(f"expected exact NFE {a.nfe}, observed {nfe}")
        save_prediction(out / f"{p.stem}.png", pred.float().cpu())
        mem = torch.cuda.max_memory_allocated() / 2**20 if torch.cuda.is_available() else 0
        with open(out / "_timing.csv", "a", encoding="utf-8") as f:   # same format as TherA: name,sec,MiB
            f.write(f"{p.stem}.png,{dt:.3f},{mem:.0f}\n")
        with open(out / "_seeds.csv", "a", encoding="utf-8") as f:    # name,sample_seed,nfe
            f.write(f"{p.stem}.png,{a.seed + i},{nfe}\n")
    print(f"[tg] done -> {out}")


if __name__ == "__main__":
    main()
