"""Compare paired Phase 2 solver outputs as non-semantic agreement diagnostics."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any

import cv2
import numpy as np
from PIL import Image

from phase2_common import atomic_write_text, canonical_json


def _load_gray(path: str | Path) -> np.ndarray:
    with Image.open(path) as opened:
        return np.asarray(opened.convert("L"), dtype=np.uint8)


def output_agreement(first: np.ndarray, second: np.ndarray) -> dict[str, float]:
    if first.shape != second.shape:
        raise ValueError("paired solver outputs must have identical dimensions")
    first_float = first.astype(np.float64) / 255.0
    second_float = second.astype(np.float64) / 255.0
    difference = first_float - second_float
    first_std = float(np.std(first_float))
    second_std = float(np.std(second_float))
    if first_std < 1e-12 or second_std < 1e-12:
        pearson = 1.0 if np.array_equal(first, second) else 0.0
    else:
        pearson = float(np.corrcoef(first_float.reshape(-1), second_float.reshape(-1))[0, 1])

    first_edges = cv2.Canny(first, 50, 150) > 0
    second_edges = cv2.Canny(second, 50, 150) > 0
    kernel = np.ones((3, 3), dtype=np.uint8)
    first_dilated = cv2.dilate(first_edges.astype(np.uint8), kernel) > 0
    second_dilated = cv2.dilate(second_edges.astype(np.uint8), kernel) > 0
    precision = float(np.logical_and(second_edges, first_dilated).sum() / max(1, second_edges.sum()))
    recall = float(np.logical_and(first_edges, second_dilated).sum() / max(1, first_edges.sum()))
    edge_f1 = 0.0 if precision + recall == 0 else float(2 * precision * recall / (precision + recall))
    return {
        "mean_absolute_difference": float(np.mean(np.abs(difference))),
        "root_mean_squared_difference": float(np.sqrt(np.mean(difference**2))),
        "pearson": pearson,
        "edge_f1": edge_f1,
    }


def _summary(records: list[dict[str, Any]]) -> dict[str, Any]:
    fields = [
        "mean_absolute_difference",
        "root_mean_squared_difference",
        "pearson",
        "edge_f1",
    ]
    result: dict[str, Any] = {"n": len(records)}
    for field in fields:
        values = np.asarray([float(row[field]) for row in records], dtype=np.float64)
        result[f"{field}_mean"] = float(np.mean(values))
        result[f"{field}_std"] = float(np.std(values))
    return result


def compare_solver_outputs(
    manifest_path: str | Path,
    euler_root: str | Path,
    dopri5_root: str | Path,
    output_root: str | Path,
) -> dict[str, Path]:
    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    euler = Path(euler_root)
    dopri5 = Path(dopri5_root)
    output = Path(output_root)
    output.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, Any]] = []
    for sample in manifest["samples"]:
        sample_id = str(sample["sample_id"])
        condition = str(sample["condition"])
        euler_path = euler / condition / f"{sample_id}.png"
        dopri5_path = dopri5 / condition / f"{sample_id}.png"
        if not euler_path.is_file() or not dopri5_path.is_file():
            raise FileNotFoundError(f"missing paired solver output for {sample_id}")
        records.append(
            {
                "sample_id": sample_id,
                "condition": condition,
                "seed": sample["seed"],
                **output_agreement(_load_gray(euler_path), _load_gray(dopri5_path)),
            }
        )

    conditions = {
        condition: _summary([row for row in records if row["condition"] == condition])
        for condition in dict.fromkeys(str(row["condition"]) for row in manifest["samples"])
    }
    report = {
        "diagnostic_scope": "nonsemantic_solver_output_comparison",
        "interpretation": "paired_output_agreement_not_quality; no ground-truth thermal images are used",
        "manifest": str(manifest_path),
        "total_samples": len(records),
        "overall": _summary(records),
        "conditions": conditions,
        "records": records,
    }
    json_path = output / "phase2_euler20_vs_dopri5_agreement.json"
    csv_path = output / "phase2_euler20_vs_dopri5_agreement.csv"
    atomic_write_text(json_path, canonical_json(report))
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    return {"json": json_path, "csv": csv_path}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--euler-dir", required=True)
    parser.add_argument("--dopri5-dir", required=True)
    parser.add_argument("--output-dir", required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    outputs = compare_solver_outputs(args.manifest, args.euler_dir, args.dopri5_dir, args.output_dir)
    for name, path in outputs.items():
        print(f"{name}: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
