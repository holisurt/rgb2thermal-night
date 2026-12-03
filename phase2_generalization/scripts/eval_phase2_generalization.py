"""Run deterministic unpaired ThermalGen Phase 2 inference without paired metrics."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import random
import time
from pathlib import Path
from typing import Any

import numpy as np
import torch
from PIL import Image

from phase2_common import atomic_write_text, canonical_json, load_protocol, sha256_file
from prepare_phase2_manifest import validate_manifest, validate_reference_manifest
from utils.profiling import current_memory_mib, measure_call, reset_peak_memory, summarize_seconds


PROJECT_ROOT = Path(__file__).resolve().parent
DEFAULT_PROTOCOL = PROJECT_ROOT / "configs" / "phase2_wikimedia.yml"


def sampling_request(solver: str, requested_count: int) -> dict[str, Any]:
    normalized = solver.casefold()
    if normalized not in {"euler", "dopri5"}:
        raise ValueError("solver must be euler or dopri5")
    if requested_count <= 0:
        raise ValueError("requested_count must be positive")
    if normalized == "euler":
        return {
            "solver": normalized,
            "count_semantics": "fixed_integration_intervals",
            "requested_count": int(requested_count),
            "num_steps_passed_to_sampler": int(requested_count) + 1,
            "expected_nfe": int(requested_count),
        }
    if requested_count < 2:
        raise ValueError("Dopri5 requires at least two output points")
    return {
        "solver": normalized,
        "count_semantics": "output_points",
        "requested_count": int(requested_count),
        "num_steps_passed_to_sampler": int(requested_count),
        "expected_nfe": None,
    }


def set_reproducible_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False


def _tensor_sha256(tensor: torch.Tensor) -> str:
    array = tensor.detach().to(torch.float32).cpu().contiguous().numpy()
    return hashlib.sha256(array.tobytes()).hexdigest()


def build_config_signature(
    manifest_sha256: str,
    model_name: str,
    dataset_index: int,
    cfg_scale: float,
    solver: str,
    requested_count: int,
    sample_id: str,
    seed: int,
) -> str:
    content = canonical_json(
        {
            "manifest_sha256": manifest_sha256,
            "model": model_name,
            "dataset_index": int(dataset_index),
            "cfg_scale": float(cfg_scale),
            "solver": solver,
            "requested_count": int(requested_count),
            "sample_id": sample_id,
            "seed": int(seed),
        }
    )
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def run_single_sample(
    model: Any,
    rgb: torch.Tensor,
    sample: dict[str, Any],
    dataset_index: int,
    solver: str,
    requested_count: int,
    device: str | torch.device,
    atol: float = 1e-6,
    rtol: float = 1e-3,
) -> tuple[torch.Tensor, dict[str, Any]]:
    request = sampling_request(solver, requested_count)
    model.configure_sampling(
        sampling_method=request["solver"],
        num_steps=request["num_steps_passed_to_sampler"],
        atol=float(atol),
        rtol=float(rtol),
    )
    seed = int(sample["seed"])
    set_reproducible_seed(seed)
    target_index = torch.full((1,), int(dataset_index), dtype=torch.long, device=device)
    rgb_device = rgb.to(device)
    with torch.inference_mode():
        prediction, elapsed = measure_call(lambda: model(rgb_device, target_index), device)
        prediction = prediction.mul(0.5).add(0.5).clamp(0, 1)
        if prediction.shape[1] > 1:
            prediction = prediction[:, :1]
    prediction_cpu = prediction.detach().to(torch.float32).cpu()
    stats = dict(model.last_sampling_stats or {})
    actual_nfe = int(stats.get("nfe_model_calls", -1))
    if request["expected_nfe"] is not None and actual_nfe != request["expected_nfe"]:
        raise RuntimeError(
            f"expected exact NFE {request['expected_nfe']} for {solver}, observed {actual_nfe}"
        )
    telemetry = {
        **request,
        "sample_id": sample["sample_id"],
        "sample_seed": seed,
        "dataset_index": int(dataset_index),
        "atol": float(atol),
        "rtol": float(rtol),
        "actual_nfe_model_calls": actual_nfe,
        "effective_condition_paths": stats.get("effective_condition_paths"),
        "model_only_seconds": float(elapsed),
        "prediction_tensor_sha256": _tensor_sha256(prediction_cpu),
    }
    return prediction_cpu, telemetry


def save_inference_artifacts(
    output_path: str | Path,
    metadata_path: str | Path,
    prediction: torch.Tensor,
    metadata: dict[str, Any],
) -> dict[str, Any]:
    output = Path(output_path)
    metadata_destination = Path(metadata_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    metadata_destination.parent.mkdir(parents=True, exist_ok=True)
    array = prediction[0, 0].clamp(0, 1).mul(255).round().to(torch.uint8).numpy()
    temporary = output.with_suffix(output.suffix + ".tmp")
    Image.fromarray(array, mode="L").save(temporary, format="PNG", optimize=False)
    os.replace(temporary, output)
    complete = {
        **metadata,
        "prediction_relative_path": output.as_posix(),
        "prediction_file_sha256": sha256_file(output),
        "prediction_size": [256, 256],
    }
    atomic_write_text(metadata_destination, canonical_json(complete))
    return complete


def should_resume(output_path: str | Path, metadata_path: str | Path, expected_signature: str) -> bool:
    output = Path(output_path)
    metadata_destination = Path(metadata_path)
    if not output.is_file() or not metadata_destination.is_file():
        return False
    try:
        metadata = json.loads(metadata_destination.read_text(encoding="utf-8"))
        if metadata.get("config_signature") != expected_signature:
            return False
        if metadata.get("prediction_file_sha256") != sha256_file(output):
            return False
        with Image.open(output) as image:
            if image.size != (256, 256) or image.mode != "L":
                return False
        return metadata.get("prediction_size") == [256, 256]
    except (OSError, ValueError, json.JSONDecodeError):
        return False


def _load_rgb_tensor(path: Path) -> torch.Tensor:
    with Image.open(path) as image:
        rgb = np.asarray(image.convert("RGB"), dtype=np.float32) / 255.0
    tensor = torch.from_numpy(rgb).permute(2, 0, 1).unsqueeze(0)
    return tensor.sub(0.5).div(0.5)


def _configure_cfg(model: Any, cfg_scale: float) -> None:
    model.use_cfg = cfg_scale > 1.0
    model.model_config["cfg_scale"] = float(cfg_scale if cfg_scale > 1.0 else 1.0)


def evaluate_manifest(args: argparse.Namespace) -> Path:
    protocol = load_protocol(args.protocol)
    manifest_path = Path(args.manifest)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("stage") == "reference":
        validate_reference_manifest(manifest, protocol)
    else:
        validate_manifest(manifest, protocol, str(manifest["stage"]))
    manifest_sha256 = sha256_file(manifest_path)
    request = sampling_request(args.solver, args.requested_count)

    from thermalgen_demo import ThermalGenSIT

    device = torch.device(args.device)
    model = ThermalGenSIT.from_pretrained(args.model).to(device).eval()
    _configure_cfg(model, float(args.cfg_scale))

    output_root = Path(args.output_dir)
    telemetry_rows: list[dict[str, Any]] = []
    latencies: list[float] = []
    run_started = time.perf_counter()

    first_sample = manifest["samples"][0]
    first_rgb = _load_rgb_tensor(PROJECT_ROOT / first_sample["preprocessed_relative_path"])
    for warmup_index in range(int(args.warmup)):
        warmup_sample = {**first_sample, "seed": int(first_sample["seed"]) + 1_000_000 + warmup_index}
        run_single_sample(
            model,
            first_rgb,
            warmup_sample,
            int(args.dataset_index),
            args.solver,
            int(args.requested_count),
            device,
            float(args.atol),
            float(args.rtol),
        )
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    reset_peak_memory(device)
    memory_before = current_memory_mib(device)

    for sample in manifest["samples"]:
        signature = build_config_signature(
            manifest_sha256,
            args.model,
            int(args.dataset_index),
            float(args.cfg_scale),
            args.solver,
            int(args.requested_count),
            sample["sample_id"],
            int(sample["seed"]),
        )
        output_path = output_root / sample["condition"] / f"{sample['sample_id']}.png"
        metadata_path = output_root / "metadata" / f"{sample['sample_id']}.json"
        if args.resume and should_resume(output_path, metadata_path, signature):
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
            metadata["resumed"] = True
            telemetry_rows.append(metadata)
            latencies.append(float(metadata["model_only_seconds"]))
            continue

        rgb_path = PROJECT_ROOT / sample["preprocessed_relative_path"]
        rgb = _load_rgb_tensor(rgb_path)
        prediction, telemetry = run_single_sample(
            model,
            rgb,
            sample,
            int(args.dataset_index),
            args.solver,
            int(args.requested_count),
            device,
            float(args.atol),
            float(args.rtol),
        )
        metadata = save_inference_artifacts(
            output_path,
            metadata_path,
            prediction,
            {
                **telemetry,
                "config_signature": signature,
                "manifest_sha256": manifest_sha256,
                "model": args.model,
                "cfg_scale": float(args.cfg_scale),
                "condition": sample["condition"],
                "input_preprocessed_sha256": sample["preprocessed_sha256"],
                "input_relative_path": sample["preprocessed_relative_path"],
                "source_page_url": sample["commons_page_url"],
                "resumed": False,
            },
        )
        telemetry_rows.append(metadata)
        latencies.append(float(telemetry["model_only_seconds"]))

    memory_after = current_memory_mib(device)
    summary = {
        "protocol_id": protocol["protocol_id"],
        "manifest": manifest_path.as_posix(),
        "manifest_sha256": manifest_sha256,
        "model": args.model,
        "dataset_index": int(args.dataset_index),
        "cfg_scale": float(args.cfg_scale),
        **request,
        "atol": float(args.atol),
        "rtol": float(args.rtol),
        "samples": len(telemetry_rows),
        "latency": summarize_seconds(latencies),
        "end_to_end_seconds": time.perf_counter() - run_started,
        "memory_before": memory_before,
        "memory_after": memory_after,
        "actual_nfe_min": min(int(row["actual_nfe_model_calls"]) for row in telemetry_rows),
        "actual_nfe_max": max(int(row["actual_nfe_model_calls"]) for row in telemetry_rows),
        "actual_nfe_mean": float(np.mean([row["actual_nfe_model_calls"] for row in telemetry_rows])),
    }
    summary_path = output_root / "run_summary.json"
    atomic_write_text(summary_path, canonical_json(summary))
    csv_path = output_root / "telemetry.csv"
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "sample_id",
        "condition",
        "sample_seed",
        "solver",
        "requested_count",
        "count_semantics",
        "actual_nfe_model_calls",
        "model_only_seconds",
        "prediction_file_sha256",
        "resumed",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(telemetry_rows)
    print(canonical_json(summary))
    return summary_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--protocol", default=str(DEFAULT_PROTOCOL))
    parser.add_argument("--model", default="xjh19972/ThermalGen-L-2")
    parser.add_argument("--dataset-index", type=int, default=10)
    parser.add_argument("--cfg-scale", type=float, default=2.0)
    parser.add_argument("--solver", choices=["euler", "dopri5"], required=True)
    parser.add_argument("--requested-count", type=int, required=True)
    parser.add_argument("--atol", type=float, default=1e-6)
    parser.add_argument("--rtol", type=float, default=1e-3)
    parser.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    parser.add_argument("--warmup", type=int, default=1)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--resume", action="store_true")
    return parser.parse_args()


def main() -> int:
    evaluate_manifest(parse_args())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
