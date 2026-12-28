#!/usr/bin/env python
"""CP2 (new file; tg_run_cp1.py kept unchanged) = tg_run_cp1.py + --job label for the progress csv. CP1 G3 (D23): ThermalGen L/2 on the new domains. New file; copied from audit/tools/tg_seed_run.py (NOT modified) with:
  --style N (dataset_index; D23: M3FD 7 TARDAL, FMB 10 MSRS, KAIST 14), per-image STOP_G3 / free-space / deadline check,
  progress rows in P4/P7/gpu_progress.csv format (job, domain, seed, image, sec, status).
Protocol unchanged otherwise: euler NFE 20, CFG 2, 256 px, warm-up 2 (seed+1e6+w), per-image seed = seed + index in the
sorted file list of --index-dir (the domain's rgb_tg dir = exactly the eval set)."""
import sys
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8", errors="replace"); sys.stderr.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, r"W:\RGB2Thermal\ThermalGen")
import argparse, json, os, shutil, time
os.environ.setdefault("HF_HUB_OFFLINE", "1")
from datetime import datetime, timedelta
from pathlib import Path
EXTS = {".png", ".jpg", ".jpeg", ".bmp"}


def main():
    t_start = time.perf_counter()
    ap = argparse.ArgumentParser()
    ap.add_argument("--index-dir", required=True); ap.add_argument("--output", required=True)
    ap.add_argument("--seeds", required=True); ap.add_argument("--style", type=int, required=True)
    ap.add_argument("--domain", required=True); ap.add_argument("--progress-csv", default=None); ap.add_argument("--job", default="TG")
    ap.add_argument("--skip-existing", action="store_true"); ap.add_argument("--stop-file", default=None)
    ap.add_argument("--min-free-gb", type=float, default=10.0); ap.add_argument("--deadline", default=None)
    a = ap.parse_args()
    import types  # same runtime-only shim as tg_seed_run.py (torchmetrics -> regex/_regex.pyd blocked by Smart App Control)
    try:
        import utils.metrics  # noqa: F401
    except ImportError:
        def _unavailable(*_a, **_k):
            raise RuntimeError("metric unavailable in this run")
        m = types.ModuleType("utils.metrics")
        for n in ("calculate_psnr", "calculate_ssim", "calculate_fid", "calculate_lpips"):
            setattr(m, n, _unavailable)
        sys.modules["utils.metrics"] = m
    import torch
    from PIL import Image
    from eval_cfg_experiments import get_transforms
    from eval_sampling_steps import configure_cfg, resolve_sampling_request, save_prediction, set_reproducible_seed
    from thermalgen_demo import ThermalGenSIT
    files = sorted(p for p in Path(a.index_dir).iterdir() if p.suffix.lower() in EXTS)
    dev = "cuda"
    eval_transform, _ = get_transforms()
    request = resolve_sampling_request("euler", 20)
    model = ThermalGenSIT.from_pretrained("xjh19972/ThermalGen-L-2", local_files_only=True).to(dev).eval()
    model.configure_sampling(sampling_method="euler", num_steps=request["num_steps_passed_to_sampler"])
    configure_cfg(model, 2.0)
    target = torch.full((1,), a.style, dtype=torch.long, device=dev)

    def load(p):
        with Image.open(p) as im:
            return eval_transform(im.convert("RGB")).unsqueeze(0).to(dev)

    tl = []
    for seed in [int(s) for s in a.seeds.split(",")]:
        out = Path(a.output.format(seed=seed)); out.mkdir(parents=True, exist_ok=True)
        todo = [(i, p) for i, p in enumerate(files) if not (a.skip_existing and (out / f"{p.stem}.png").exists())]
        (out / "_run_config.json").write_text(json.dumps({
            "wrapper": str(Path(__file__).resolve()), "protocol": "tg_seed_run.py protocol (L/2 euler20 cfg2 256px warmup2) + style",
            "style_dataset_index": a.style, "domain": a.domain, "seed": seed, "sample_seed_rule": "seed + index in sorted file list of index_dir",
            "index_dir": a.index_dir, "n_index": len(files), "n_todo_this_call": len(todo)}, indent=1), encoding="utf-8")
        print(f"[tg_cp2] {a.domain} seed={seed} style={a.style} {len(todo)} to run -> {out}", flush=True)
        if todo:
            first = load(todo[0][1])
            for w in range(2):
                set_reproducible_seed(seed + 1_000_000 + w)
                with torch.inference_mode():
                    model(first, target)
            del first; torch.cuda.empty_cache()
        for i, p in todo:
            stop = None
            if a.stop_file and Path(a.stop_file).exists():
                stop = "stop file"
            elif shutil.disk_usage("W:\\").free / 2**30 < a.min_free_gb:
                stop = "W: free < min"
            elif a.deadline and datetime.now() + timedelta(seconds=5) > datetime.fromisoformat(a.deadline):
                stop = "deadline"
            if stop:
                (out / "_STOP").write_text(f"{stop}: before {p.name} {datetime.now().isoformat()}", encoding="utf-8")
                print(f"[tg_cp2] {stop}: stop before {p.name}", flush=True); sys.exit(3)
            set_reproducible_seed(seed + i)
            rgb = load(p)
            torch.cuda.synchronize(); t1 = time.perf_counter()
            with torch.inference_mode():
                pred = model(rgb, target).mul(0.5).add(0.5).clamp(0, 1)[:, :1]
            torch.cuda.synchronize(); dt = time.perf_counter() - t1
            nfe = int((model.last_sampling_stats or {}).get("nfe_model_calls", -1))
            if nfe != 20:
                raise RuntimeError(f"expected NFE 20, got {nfe}")
            save_prediction(out / f"{p.stem}.png", pred.float().cpu())
            tl.append(dt)
            with open(out / "_timing.csv", "a", encoding="utf-8") as f:
                f.write(f"{p.stem}.png,{dt:.3f},{seed + i},{nfe}\n")
            if a.progress_csv:
                with open(a.progress_csv, "a", encoding="utf-8") as f:
                    f.write(f"{a.job},{a.domain},{seed},{p.stem}.png,{dt:.3f},done\n")
        print(f"[tg_cp2] done seed {seed}", flush=True)


if __name__ == "__main__":
    main()
