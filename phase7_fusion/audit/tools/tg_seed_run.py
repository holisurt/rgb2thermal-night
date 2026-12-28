#!/usr/bin/env python
"""CP0+ wrapper (new file; tg_infer_dir.py is NOT modified). Same ThermalGen protocol as tg_infer_dir.py
(L/2, euler NFE20, CFG 2, style MSRS=10, 256x256, warmup 2, output PNG) and the SAME seed rule as the s42 run:
    sample seed = seed + index of the image in the sorted file list of --index-dir
(--index-dir defaults to P4\\C1\\msrs\\rgb_night, the 182-image dir used by thermalgen_L2e20_msrsN_s42), but only the
images listed in --names (one stem or file name per line / JSON list / night152_clean.json "keep") are generated.
Extra over tg_infer_dir: timing of model load, optional per-image progress CSV (seed,image,sec,status).
Run with W:\\RGB2Thermal\\ThermalGen\\.venv\\Scripts\\python.exe.
"""
import sys
sys.dont_write_bytecode = True
import argparse, json, os, time
from pathlib import Path

os.environ.setdefault("HF_HUB_OFFLINE", "1")
TG_ROOT = Path(r"W:\RGB2Thermal\ThermalGen")
sys.path.insert(0, str(TG_ROOT))
EXTS = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")


def read_names(path):
    p = Path(path)
    txt = p.read_text(encoding="utf-8")
    if p.suffix.lower() == ".json":
        obj = json.loads(txt)
        names = obj["keep"] if isinstance(obj, dict) else obj
    else:
        names = txt.split()
    return {Path(n).stem for n in names}


def main():
    t_start = time.perf_counter()
    ap = argparse.ArgumentParser()
    ap.add_argument("--index-dir", default=r"W:\RGB2Thermal\P4\C1\msrs\rgb_night")
    ap.add_argument("--names", default=None)
    ap.add_argument("--limit", type=int, default=0, help="only the first N selected names (sorted)")
    ap.add_argument("--output", required=True)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--seeds", default=None, help="comma list; --output must then contain {seed}; model loaded once, each seed run exactly as a separate --seed run (warmup seed+1e6, per-image seed+index)")
    ap.add_argument("--progress-csv", default=None)
    ap.add_argument("--timing-json", default=None)
    ap.add_argument("--skip-existing", action="store_true")
    a = ap.parse_args()
    # Runtime-only shim (no file modified): ThermalGen/utils/metrics.py imports torchmetrics -> regex/_regex.pyd, which Smart
    # App Control blocks on reputation (hash matches the wheel RECORD). The metric functions are never called at inference,
    # so a stub module with the same names is registered before eval_cfg_experiments / eval_sampling_steps are imported.
    import types
    try:
        import utils.metrics  # noqa: F401
    except ImportError as e:
        stub = types.ModuleType("utils.metrics")
        def _unavailable(*_a, **_k):
            raise RuntimeError("metric stub (SAC-blocked torchmetrics): not available in tg_seed_run")
        for _n in ("calculate_psnr", "calculate_ssim", "calculate_fid", "calculate_lpips"):
            setattr(stub, _n, _unavailable)
        sys.modules["utils.metrics"] = stub
        print(f"[tg_seed] utils.metrics stubbed ({str(e)[:90]})", flush=True)
    import torch
    from PIL import Image
    from eval_cfg_experiments import get_transforms
    from eval_sampling_steps import configure_cfg, resolve_sampling_request, save_prediction, set_reproducible_seed
    from thermalgen_demo import ThermalGenSIT
    t_import = time.perf_counter() - t_start

    files = sorted(p for p in Path(a.index_dir).iterdir() if p.suffix.lower() in EXTS)
    sel = read_names(a.names) if a.names else {p.stem for p in files}
    todo = [(i, p) for i, p in enumerate(files) if p.stem in sel]
    if a.limit:
        todo = todo[:a.limit]
    seeds = [int(s) for s in a.seeds.split(",")] if a.seeds else [a.seed]
    todo_all = todo
    dev = "cuda"
    t0 = time.perf_counter()
    eval_transform, _ = get_transforms()
    request = resolve_sampling_request("euler", 20)
    model = ThermalGenSIT.from_pretrained("xjh19972/ThermalGen-L-2", local_files_only=True).to(dev).eval()
    model.configure_sampling(sampling_method="euler", num_steps=request["num_steps_passed_to_sampler"])
    configure_cfg(model, 2.0)
    target = torch.full((1,), 10, dtype=torch.long, device=dev)
    torch.cuda.synchronize()
    t_load = time.perf_counter() - t0
    timing_all = {}
    for seed in seeds:
        a.seed = seed
        out = Path(a.output.format(seed=seed))
        if "_s42" in out.name and "gpu_tmp" not in str(out):
            raise SystemExit("refusing to write into an s42 directory")
        out.mkdir(parents=True, exist_ok=True)
        todo = [(i, p) for i, p in todo_all if not (a.skip_existing and (out / f"{p.stem}.png").exists())]
        print(f"[tg_seed] seed={a.seed} {len(todo)} to run (index dir {len(files)} files) -> {out}", flush=True)
        timing_all[seed] = run_seed(a, out, todo, files, model, target, eval_transform, set_reproducible_seed, save_prediction, torch, Image, dev)
    if a.timing_json:
        Path(a.timing_json).write_text(json.dumps({"import_s": t_import, "model_load_s": t_load, "seeds": timing_all}, indent=1), encoding="utf-8")


def run_seed(a, out, todo, files, model, target, eval_transform, set_reproducible_seed, save_prediction, torch, Image, dev):
    (out / "_run_config.json").write_text(json.dumps({
        "wrapper": str(Path(__file__).resolve()), "protocol": "identical to tg_infer_dir.py (L/2 euler20 cfg2 MSRS idx10 256px warmup2)",
        "seed": a.seed, "sample_seed_rule": "seed + index in sorted file list of index_dir", "index_dir": a.index_dir,
        "n_index": len(files), "names": a.names, "n_selected": len(todo)}, indent=1), encoding="utf-8")

    def load(p):
        with Image.open(p) as im:
            return eval_transform(im.convert("RGB")).unsqueeze(0).to(dev)

    t0 = time.perf_counter()
    if todo:
        first = load(todo[0][1])
        for w in range(2):
            set_reproducible_seed(a.seed + 1_000_000 + w)
            with torch.inference_mode():
                model(first, target)
        del first
        torch.cuda.empty_cache()
    torch.cuda.synchronize()
    t_warm = time.perf_counter() - t0
    per = []
    for i, p in todo:
        set_reproducible_seed(a.seed + i)
        rgb = load(p)
        torch.cuda.synchronize(); t1 = time.perf_counter()
        with torch.inference_mode():
            pred = model(rgb, target).mul(0.5).add(0.5).clamp(0, 1)[:, :1]
        torch.cuda.synchronize(); dt = time.perf_counter() - t1
        nfe = int((model.last_sampling_stats or {}).get("nfe_model_calls", -1))
        if nfe != 20:
            raise RuntimeError(f"expected NFE 20, got {nfe}")
        save_prediction(out / f"{p.stem}.png", pred.float().cpu())
        per.append(dt)
        with open(out / "_timing.csv", "a", encoding="utf-8") as f:
            f.write(f"{p.stem}.png,{dt:.3f},{torch.cuda.max_memory_allocated() / 2**20:.0f}\n")
        with open(out / "_seeds.csv", "a", encoding="utf-8") as f:
            f.write(f"{p.stem}.png,{a.seed + i},{nfe}\n")
        if a.progress_csv:
            with open(a.progress_csv, "a", encoding="utf-8") as f:
                f.write(f"TG,{a.seed},{p.stem}.png,{time.strftime('%Y-%m-%dT%H:%M:%S')},{dt:.3f},done\n")
    print(f"[tg_seed] done -> {out} mean={sum(per)/max(1,len(per)):.3f}s", flush=True)
    return {"warmup_s": t_warm, "per_image_s": per, "n": len(per)}


if __name__ == "__main__":
    main()
