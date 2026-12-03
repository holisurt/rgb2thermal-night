"""Compute non-semantic OpenCV diagnostics and prioritize Phase 2 human review."""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any, Iterable

import cv2
import numpy as np
from PIL import Image

from phase2_common import atomic_write_text, canonical_json


PROJECT_ROOT = Path(__file__).resolve().parent
CONDITION_ORDER = ["day", "night", "indoor", "low_light", "fog_rain"]


def _load_rgb_luminance(path: str | Path) -> np.ndarray:
    with Image.open(path) as image:
        rgb = np.asarray(image.convert("RGB"), dtype=np.float32) / 255.0
    return 0.2126 * rgb[:, :, 0] + 0.7152 * rgb[:, :, 1] + 0.0722 * rgb[:, :, 2]


def _load_gray(path: str | Path) -> np.ndarray:
    with Image.open(path) as image:
        return np.asarray(image.convert("L"), dtype=np.float32) / 255.0


def _pearson(first: np.ndarray, second: np.ndarray) -> float:
    first_flat = first.reshape(-1).astype(np.float64)
    second_flat = second.reshape(-1).astype(np.float64)
    if np.std(first_flat) < 1e-12 or np.std(second_flat) < 1e-12:
        return 0.0
    return float(np.corrcoef(first_flat, second_flat)[0, 1])


def _edge_diagnostics(rgb_luminance: np.ndarray, thermal: np.ndarray) -> dict[str, float]:
    rgb_edges = cv2.Canny(np.round(rgb_luminance * 255).astype(np.uint8), 50, 150) > 0
    thermal_edges = cv2.Canny(np.round(thermal * 255).astype(np.uint8), 50, 150) > 0
    kernel = np.ones((3, 3), dtype=np.uint8)
    rgb_dilated = cv2.dilate(rgb_edges.astype(np.uint8), kernel) > 0
    thermal_dilated = cv2.dilate(thermal_edges.astype(np.uint8), kernel) > 0
    precision = float(np.logical_and(thermal_edges, rgb_dilated).sum() / max(1, thermal_edges.sum()))
    recall = float(np.logical_and(rgb_edges, thermal_dilated).sum() / max(1, rgb_edges.sum()))
    f1 = 0.0 if precision + recall == 0 else float(2 * precision * recall / (precision + recall))

    def centroid(edges: np.ndarray) -> np.ndarray | None:
        points = np.argwhere(edges)
        return None if len(points) == 0 else points.mean(axis=0)

    rgb_centroid = centroid(rgb_edges)
    thermal_centroid = centroid(thermal_edges)
    if rgb_centroid is None or thermal_centroid is None:
        displacement = 1.0
    else:
        displacement = float(
            np.linalg.norm(rgb_centroid - thermal_centroid) / max(rgb_luminance.shape)
        )
    return {
        "edge_precision": precision,
        "edge_recall": recall,
        "edge_f1": f1,
        "edge_centroid_displacement": displacement,
        "rgb_edge_fraction": float(rgb_edges.mean()),
        "thermal_edge_fraction": float(thermal_edges.mean()),
    }


def _entropy(gray: np.ndarray) -> float:
    histogram = np.bincount(np.round(gray * 255).astype(np.uint8).reshape(-1), minlength=256)
    probabilities = histogram[histogram > 0] / histogram.sum()
    return float(-(probabilities * np.log2(probabilities)).sum())


def _local_rms_contrast(gray: np.ndarray, block: int = 16) -> float:
    values = []
    for top in range(0, gray.shape[0], block):
        for left in range(0, gray.shape[1], block):
            values.append(float(np.std(gray[top : top + block, left : left + block])))
    return float(np.mean(values)) if values else 0.0


def _block_boundary_excess(gray: np.ndarray, block: int = 8) -> float:
    horizontal = np.abs(np.diff(gray, axis=0))
    vertical = np.abs(np.diff(gray, axis=1))
    boundary_horizontal = horizontal[block - 1 :: block]
    boundary_vertical = vertical[:, block - 1 :: block]
    mask_h = np.ones(horizontal.shape[0], dtype=bool)
    mask_h[block - 1 :: block] = False
    mask_v = np.ones(vertical.shape[1], dtype=bool)
    mask_v[block - 1 :: block] = False
    boundary_mean = float(
        np.mean(
            np.concatenate(
                [boundary_horizontal.reshape(-1), boundary_vertical.reshape(-1)]
            )
        )
    )
    interior_mean = float(
        np.mean(np.concatenate([horizontal[mask_h].reshape(-1), vertical[:, mask_v].reshape(-1)]))
    )
    return max(0.0, boundary_mean - interior_mean)


def compute_diagnostics(rgb_path: str | Path, thermal_path: str | Path) -> dict[str, Any]:
    rgb_luminance = _load_rgb_luminance(rgb_path)
    thermal = _load_gray(thermal_path)
    if rgb_luminance.shape != thermal.shape:
        raise ValueError("RGB and generated thermal dimensions must match")

    laplacian_output = cv2.Laplacian(thermal, cv2.CV_32F)
    laplacian_input = cv2.Laplacian(rgb_luminance, cv2.CV_32F)
    gradients_x = np.abs(np.diff(thermal, axis=1))
    gradients_y = np.abs(np.diff(thermal, axis=0))
    gradient_magnitude = np.zeros_like(thermal)
    gradient_magnitude[:, 1:] += gradients_x
    gradient_magnitude[1:, :] += gradients_y
    diagnostics = {
        "diagnostic_scope": "heuristic_nonsemantic",
        "grayscale_pearson": _pearson(rgb_luminance, thermal),
        "grayscale_normalized_rmse": float(np.sqrt(np.mean((rgb_luminance - thermal) ** 2))),
        **_edge_diagnostics(rgb_luminance, thermal),
        "output_global_contrast": float(np.std(thermal)),
        "output_local_rms_contrast": _local_rms_contrast(thermal),
        "output_entropy": _entropy(thermal),
        "clipped_pixel_fraction": float(np.logical_or(thermal <= 1 / 255, thermal >= 254 / 255).mean()),
        "flat_region_fraction": float((gradient_magnitude <= 1 / 255).mean()),
        "high_frequency_ratio": float(np.mean(np.abs(laplacian_output)) / (np.std(thermal) + 1e-8)),
        "block_boundary_excess": _block_boundary_excess(thermal),
        "input_mean_luminance": float(np.mean(rgb_luminance)),
        "input_rms_contrast": float(np.std(rgb_luminance)),
        "input_laplacian_variance": float(np.var(laplacian_input)),
        "thermal_plausibility_assessment": "not_semantically_assessed",
        "hallucination_assessment": "not_semantically_assessed",
        "object_position_assessment": "not_semantically_assessed",
    }
    return diagnostics


def _robust_z(values: list[float]) -> np.ndarray:
    array = np.asarray(values, dtype=np.float64)
    median = float(np.median(array))
    mad = float(np.median(np.abs(array - median)))
    scale = 1.4826 * mad
    if scale < 1e-12:
        scale = float(np.std(array))
    if scale < 1e-12:
        return np.zeros_like(array)
    return (array - median) / scale


def score_diagnostics(records: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    scored = [dict(record) for record in records]
    groups: dict[str, list[int]] = {}
    for index, record in enumerate(scored):
        groups.setdefault(str(record["condition"]), []).append(index)

    fields = [
        "grayscale_pearson",
        "grayscale_normalized_rmse",
        "edge_f1",
        "edge_centroid_displacement",
        "output_global_contrast",
        "output_local_rms_contrast",
        "output_entropy",
        "clipped_pixel_fraction",
        "flat_region_fraction",
        "high_frequency_ratio",
        "block_boundary_excess",
        "input_mean_luminance",
        "input_rms_contrast",
        "input_laplacian_variance",
    ]
    for indices in groups.values():
        z = {
            field: _robust_z([float(scored[index][field]) for index in indices])
            for field in fields
        }
        for local_index, global_index in enumerate(indices):
            grayscale_anomaly = float(
                np.mean([z["grayscale_pearson"][local_index], -z["grayscale_normalized_rmse"][local_index]])
            )
            structural_anomaly = float(
                np.mean([-z["edge_f1"][local_index], z["edge_centroid_displacement"][local_index]])
            )
            contrast_anomaly = float(
                np.mean(
                    [
                        -z["output_global_contrast"][local_index],
                        -z["output_local_rms_contrast"][local_index],
                        -z["output_entropy"][local_index],
                    ]
                )
            )
            artifact_anomaly = float(
                np.mean(
                    [
                        z["clipped_pixel_fraction"][local_index],
                        z["flat_region_fraction"][local_index],
                        z["high_frequency_ratio"][local_index],
                        z["block_boundary_excess"][local_index],
                    ]
                )
            )
            input_difficulty = float(
                np.mean(
                    [
                        -z["input_mean_luminance"][local_index],
                        -z["input_rms_contrast"][local_index],
                        -z["input_laplacian_variance"][local_index],
                    ]
                )
            )
            diagnostic_vector = np.asarray(
                [z[field][local_index] for field in fields[:11]], dtype=np.float64
            )
            record = scored[global_index]
            record.update(
                {
                    "diagnostic_scope": "heuristic_nonsemantic",
                    "grayscale_copy_anomaly": grayscale_anomaly,
                    "structural_anomaly": structural_anomaly,
                    "contrast_anomaly": contrast_anomaly,
                    "artifact_anomaly": artifact_anomaly,
                    "input_difficulty": input_difficulty,
                    "review_priority": float(
                        np.mean([grayscale_anomaly, structural_anomaly, contrast_anomaly, artifact_anomaly])
                    ),
                    "diagnostic_distance_to_condition_median": float(
                        math.sqrt(float(np.mean(diagnostic_vector**2)))
                    ),
                    "thermal_plausibility_assessment": record.get(
                        "thermal_plausibility_assessment", "not_semantically_assessed"
                    ),
                    "hallucination_assessment": record.get(
                        "hallucination_assessment", "not_semantically_assessed"
                    ),
                    "object_position_assessment": record.get(
                        "object_position_assessment", "not_semantically_assessed"
                    ),
                }
            )
    return scored


def select_human_review_subset(
    records: Iterable[dict[str, Any]], per_condition: int = 12
) -> list[dict[str, Any]]:
    if per_condition != 12:
        raise ValueError("the frozen human-review allocation is 12 per condition")
    rows = [dict(record) for record in records]
    selected: list[dict[str, Any]] = []
    conditions = [name for name in CONDITION_ORDER if any(row["condition"] == name for row in rows)]
    conditions.extend(sorted({row["condition"] for row in rows} - set(conditions)))

    for condition in conditions:
        pool = [row for row in rows if row["condition"] == condition]
        if len(pool) < per_condition:
            raise ValueError(f"condition {condition} has only {len(pool)} records")
        used: set[str] = set()

        def take(count: int, key, stratum: str, reason: str) -> None:
            candidates = sorted((row for row in pool if row["sample_id"] not in used), key=key)
            for row in candidates[:count]:
                used.add(row["sample_id"])
                selected.append(
                    {
                        **row,
                        "selection_stratum": stratum,
                        "selection_reason": reason,
                    }
                )

        take(
            5,
            lambda row: (-float(row["review_priority"]), str(row["sample_id"])),
            "suspicious",
            "highest within-condition heuristic review priority; requires human verification",
        )
        take(
            4,
            lambda row: (
                float(row["diagnostic_distance_to_condition_median"]),
                str(row["sample_id"]),
            ),
            "representative",
            "nearest remaining samples to the condition median diagnostic vector",
        )
        take(
            3,
            lambda row: (-float(row["input_difficulty"]), str(row["sample_id"])),
            "difficult_input",
            "highest remaining low-light/low-contrast/blur input-difficulty signal",
        )
    return selected


def select_pilot_review_subset(records: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    condition_rank = {condition: index for index, condition in enumerate(CONDITION_ORDER)}
    return [
        {
            **row,
            "selection_stratum": "pilot_all",
            "selection_reason": "all pilot samples require pre-full-run visual validation",
        }
        for row in sorted(
            (dict(record) for record in records),
            key=lambda row: (condition_rank.get(row["condition"], len(CONDITION_ORDER)), row["sample_id"]),
        )
    ]


def run_screening(
    manifest_path: Path,
    predictions_dir: Path,
    output_dir: Path,
    selection_mode: str = "full",
) -> None:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    rows: list[dict[str, Any]] = []
    for sample in manifest["samples"]:
        rgb_path = PROJECT_ROOT / sample["preprocessed_relative_path"]
        thermal_path = predictions_dir / sample["condition"] / f"{sample['sample_id']}.png"
        if not thermal_path.exists():
            raise FileNotFoundError(f"missing prediction: {thermal_path}")
        rows.append(
            {
                "sample_id": sample["sample_id"],
                "condition": sample["condition"],
                "rgb_relative_path": sample["preprocessed_relative_path"],
                "thermal_path": thermal_path.as_posix(),
                **compute_diagnostics(rgb_path, thermal_path),
            }
        )
    scored = score_diagnostics(rows)
    if selection_mode == "full":
        selected = select_human_review_subset(scored, per_condition=12)
    elif selection_mode == "pilot_all":
        selected = select_pilot_review_subset(scored)
    else:
        raise ValueError(f"unsupported selection mode: {selection_mode}")
    output_dir.mkdir(parents=True, exist_ok=True)
    atomic_write_text(output_dir / "phase2_ai_diagnostics.json", canonical_json({"records": scored}))
    atomic_write_text(
        output_dir / "phase2_human_review_selection.json",
        canonical_json({"records": selected}),
    )

    csv_path = output_dir / "phase2_ai_diagnostics.csv"
    fields = list(scored[0]) if scored else []
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(scored)

    summaries = {}
    for condition in CONDITION_ORDER:
        condition_rows = [row for row in scored if row["condition"] == condition]
        if not condition_rows:
            continue
        summaries[condition] = {
            "n": len(condition_rows),
            "review_priority_mean": float(np.mean([row["review_priority"] for row in condition_rows])),
            "review_priority_std": float(np.std([row["review_priority"] for row in condition_rows], ddof=1)),
            "grayscale_pearson_mean": float(np.mean([row["grayscale_pearson"] for row in condition_rows])),
            "edge_f1_mean": float(np.mean([row["edge_f1"] for row in condition_rows])),
            "output_contrast_mean": float(np.mean([row["output_global_contrast"] for row in condition_rows])),
        }
    atomic_write_text(
        output_dir / "phase2_condition_diagnostic_summary.json",
        canonical_json(
            {
                "diagnostic_scope": "heuristic_nonsemantic",
                "limitations": "No semantic thermal plausibility, object correctness, or hallucination judgment is made.",
                "conditions": summaries,
            }
        ),
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--predictions-dir", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--selection-mode", choices=["full", "pilot_all"], default="full")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    run_screening(
        Path(args.manifest),
        Path(args.predictions_dir),
        Path(args.output_dir),
        selection_mode=args.selection_mode,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
