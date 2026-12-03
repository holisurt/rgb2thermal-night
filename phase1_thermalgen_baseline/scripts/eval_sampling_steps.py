"""Phase 1.3 sampling-compute audit and ablation for ThermalGen.

The released ThermalGen path uses adaptive Dopri5. In that protocol,
``num_steps`` is an output-grid size and is not the number of internal solver
steps. This script therefore distinguishes two experiment types:

* adaptive audit: requested counts are output points; actual NFE is measured;
* fixed-grid sweep: requested counts are integration intervals. The script
  passes ``count + 1`` time points and still records actual NFE.

The author Dopri5 baseline and a fixed-Euler compute-budget sweep are different
protocols and are deliberately labelled as such in every output file.
"""

from __future__ import annotations

import argparse
import csv
import gc
import hashlib
import importlib.metadata
import json
import math
import os
import platform
import random
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

import numpy as np
import torch
import yaml
from PIL import Image
from tqdm import tqdm

from dataloaders.STGLDataset import STGLDataset
from eval_cfg_experiments import (
    DEFAULT_SAMPLES,
    get_transforms,
    load_flir_pairs,
    load_msrs_pairs,
)
from thermalgen_demo import ThermalGenSIT
from utils.metrics import calculate_fid, calculate_lpips, calculate_psnr, calculate_ssim
from utils.profiling import current_memory_mib, measure_call, reset_peak_memory, summarize_seconds


ROOT = Path(__file__).resolve().parent
DEFAULT_OUTPUT_DIR = ROOT / "results_sampling_steps"

ADAPTIVE_SOLVERS = {"dopri8", "dopri5", "bosh3", "fehlberg2", "adaptive_heun"}
FIXED_GRID_SOLVERS = {
    "euler",
    "midpoint",
    "heun2",
    "heun3",
    "rk4",
    "explicit_adams",
    "implicit_adams",
    "fixed_adams",
}
SUPPORTED_SOLVERS = ADAPTIVE_SOLVERS | FIXED_GRID_SOLVERS

DATASET_INDEX = {"boson": 0, "msrs": 10, "flir": 21}
DEFAULT_CFG = {"boson": 2.0, "msrs": 2.0, "flir": 4.0}

BOSON_PROTOCOL_FLIGHT1 = "flight1"
BOSON_PROTOCOL_MIXED_FLIGHTS = "mixed_flights"
BOSON_PROTOCOLS = {BOSON_PROTOCOL_FLIGHT1, BOSON_PROTOCOL_MIXED_FLIGHTS}
BOSON_MIXED_FLIGHTS = (1, 3, 5)
BOSON_MIXED_TARGET_PER_FLIGHT = 400
BOSON_MIXED_TARGET_TOTAL = len(BOSON_MIXED_FLIGHTS) * BOSON_MIXED_TARGET_PER_FLIGHT


def relative_path(path: str | Path) -> str:
    candidate = Path(path)
    if not candidate.is_absolute():
        candidate = ROOT / candidate
    try:
        return candidate.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return candidate.resolve().as_posix()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def uniform_indices(total: int, requested: int | None) -> list[int]:
    if total <= 0:
        raise ValueError("Cannot sample an empty dataset")
    if requested is None or requested >= total:
        return list(range(total))
    if requested <= 0:
        raise ValueError("sample count must be positive")
    step = total / requested
    return [int(position * step) for position in range(requested)]


def write_or_validate_manifest(path: Path, content: str, overwrite: bool) -> str:
    normalized = content.replace("\r\n", "\n")
    if not normalized.endswith("\n"):
        normalized += "\n"

    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        existing = path.read_text(encoding="utf-8").replace("\r\n", "\n")
        if existing == normalized:
            return "reused"
        if not overwrite:
            raise RuntimeError(
                f"Manifest drift detected at {path}. Review the dataset/protocol, "
                "then pass --overwrite-manifest only if the change is intentional."
            )

    path.write_text(normalized, encoding="utf-8", newline="\n")
    return "written"


def _boson_test_flight_specs() -> dict[int, dict[str, Any]]:
    """Resolve Boson night test flights from the released dataset configs."""
    datasets_folder = ROOT / "datasets_preprocess" / "STGL"
    folder_config_path = datasets_folder / "folder_config.yml"
    dataset_config_path = ROOT / "configs" / "datasets" / "Boson_night.yml"
    with folder_config_path.open("r", encoding="utf-8") as handle:
        folder_config = yaml.safe_load(handle)
    with dataset_config_path.open("r", encoding="utf-8") as handle:
        dataset_config = yaml.safe_load(handle)

    target_flights = set(BOSON_MIXED_FLIGHTS)
    specs: dict[int, dict[str, Any]] = {}
    for entry in dataset_config.get("test", []):
        database_name = entry["database_name"]
        queries_name = entry["queries_name"]
        queries_key, queries_map_index_text = queries_name.rsplit("_", 1)
        queries_map_index = int(queries_map_index_text)
        source_map_filename = folder_config[queries_key]["maps"][queries_map_index]
        match = re.search(r"flight(\d+)_night_test\.png$", source_map_filename)
        if match is None:
            continue
        flight = int(match.group(1))
        if flight not in target_flights:
            continue
        if flight in specs:
            raise RuntimeError(f"Duplicate Boson test mapping for Flight {flight}")
        specs[flight] = {
            "flight": flight,
            "split": "test",
            "database_name": database_name,
            "mapping_name": queries_name,
            "source_map_filename": source_map_filename,
            "dataset_config_path": relative_path(dataset_config_path),
            "folder_config_path": relative_path(folder_config_path),
        }

    missing = target_flights - set(specs)
    if missing:
        raise RuntimeError(
            "Boson test mapping audit could not resolve Flights "
            + ", ".join(str(flight) for flight in sorted(missing))
        )

    non_test_mappings = {
        entry["queries_name"]
        for split in ("train", "val")
        for entry in dataset_config.get(split, [])
    }
    overlap = {spec["mapping_name"] for spec in specs.values()} & non_test_mappings
    if overlap:
        raise RuntimeError(f"Boson test mappings also occur in train/val: {sorted(overlap)}")
    return {flight: specs[flight] for flight in BOSON_MIXED_FLIGHTS}


def _boson_source_geometry(
    queries_name: str = "thermalmappingBosonNight_0",
    database_name: str = "satellite_0",
) -> dict[str, Any]:
    datasets_folder = ROOT / "datasets_preprocess" / "STGL"
    config_path = datasets_folder / "folder_config.yml"
    with config_path.open("r", encoding="utf-8") as handle:
        folder_config = yaml.safe_load(handle)

    database_key, database_map_index = database_name.rsplit("_", 1)
    queries_key, queries_map_index = queries_name.rsplit("_", 1)
    database_map_index = int(database_map_index)
    queries_map_index = int(queries_map_index)

    database_region = folder_config[database_key]["valid_regions"][database_map_index]
    queries_region = folder_config[queries_key]["valid_regions"][queries_map_index]
    valid_region = [
        max(database_region[0], queries_region[0]),
        max(database_region[1], queries_region[1]),
        min(database_region[2], queries_region[2]),
        min(database_region[3], queries_region[3]),
    ]
    if valid_region[2] <= valid_region[0] or valid_region[3] <= valid_region[1]:
        raise ValueError("Boson database/query regions do not overlap")

    sample_width = 512
    stride = 35
    center_region = [
        valid_region[0] + sample_width // 2,
        valid_region[1] + sample_width // 2,
        valid_region[2] - sample_width // 2,
        valid_region[3] - sample_width // 2,
    ]
    coord_y = np.arange(center_region[0], center_region[2], step=stride)
    coord_x = np.arange(center_region[1], center_region[3], step=stride)
    grid_x, grid_y = np.meshgrid(coord_x, coord_y)
    coordinates = [
        [int(y), int(x)]
        for y, x in zip(grid_y.flatten().tolist(), grid_x.flatten().tolist())
    ]

    database_map = (
        datasets_folder
        / "maps"
        / folder_config[database_key]["name"]
        / folder_config[database_key]["maps"][database_map_index]
    )
    queries_map = (
        datasets_folder
        / "maps"
        / folder_config[queries_key]["name"]
        / folder_config[queries_key]["maps"][queries_map_index]
    )
    if not database_map.is_file():
        raise FileNotFoundError(f"Boson RGB source map is missing: {database_map}")
    if not queries_map.is_file():
        raise FileNotFoundError(f"Boson thermal source map is missing: {queries_map}")
    return {
        "coordinates": coordinates,
        "database_name": database_name,
        "queries_name": queries_name,
        "database_map": relative_path(database_map),
        "queries_map": relative_path(queries_map),
        "config_path": relative_path(config_path),
        "sample_width": sample_width,
        "stride": stride,
    }


def _build_boson_flight1_selection(sample_limit: int) -> dict[str, Any]:
    """Preserve the original Phase 1.2/1.3 Flight-1 manifest schema."""
    geometry = _boson_source_geometry()
    coordinates = geometry["coordinates"]
    indices = uniform_indices(len(coordinates), sample_limit)
    records = [
        {
            "selection_position": position,
            "source_index": source_index,
            "sample_id": f"boson_source_{source_index:05d}",
            "query_coordinate_yx": coordinates[source_index],
            "database_coordinate_yx": coordinates[source_index],
        }
        for position, source_index in enumerate(indices)
    ]
    context_keys = (
        "database_name",
        "queries_name",
        "database_map",
        "queries_map",
        "config_path",
        "sample_width",
        "stride",
    )
    return {
        "dataset": "boson",
        "boson_protocol": BOSON_PROTOCOL_FLIGHT1,
        "selection_method": (
            "full_sorted_test_set"
            if len(records) == len(coordinates)
            else "deterministic_uniform_index_subsampling"
        ),
        "source_count": len(coordinates),
        "selected_count": len(records),
        "records": records,
        "context": {key: geometry[key] for key in context_keys},
    }


def _coordinate_overlap_summary(records: list[dict[str, Any]]) -> dict[str, Any]:
    coordinate_sets = {
        flight: {
            tuple(record["query_coordinate"])
            for record in records
            if record["flight"] == flight
        }
        for flight in BOSON_MIXED_FLIGHTS
    }
    pairwise = {}
    for left_index, left in enumerate(BOSON_MIXED_FLIGHTS):
        for right in BOSON_MIXED_FLIGHTS[left_index + 1 :]:
            pairwise[f"{left}&{right}"] = len(coordinate_sets[left] & coordinate_sets[right])
    all_flights = set.intersection(*(coordinate_sets[flight] for flight in BOSON_MIXED_FLIGHTS))
    return {
        "pairwise_selected_query_coordinate_overlap": pairwise,
        "all_three_selected_query_coordinate_overlap": len(all_flights),
        "any_cross_flight_coordinate_overlap": any(pairwise.values()),
    }


def _build_boson_mixed_selection(sample_limit: int) -> dict[str, Any]:
    if sample_limit <= 0 or sample_limit % len(BOSON_MIXED_FLIGHTS) != 0:
        raise ValueError(
            "Mixed-flight Boson sample count must be a positive multiple of 3 "
            "so Flights 1/3/5 remain balanced"
        )
    per_flight_target = sample_limit // len(BOSON_MIXED_FLIGHTS)
    specs = _boson_test_flight_specs()
    geometries = {
        flight: _boson_source_geometry(
            queries_name=specs[flight]["mapping_name"],
            database_name=specs[flight]["database_name"],
        )
        for flight in BOSON_MIXED_FLIGHTS
    }
    available = {
        flight: len(geometries[flight]["coordinates"])
        for flight in BOSON_MIXED_FLIGHTS
    }
    insufficient = {
        flight: count
        for flight, count in available.items()
        if count < per_flight_target
    }
    if insufficient:
        raise RuntimeError(
            "Mixed-flight Boson allocation requires redistribution; stopping as requested. "
            f"Target per flight={per_flight_target}, available={available}, insufficient={insufficient}"
        )

    records: list[dict[str, Any]] = []
    selected_per_flight: dict[int, int] = {}
    source_maps: dict[int, str] = {}
    for flight in BOSON_MIXED_FLIGHTS:
        spec = specs[flight]
        geometry = geometries[flight]
        coordinates = geometry["coordinates"]
        indices = uniform_indices(len(coordinates), per_flight_target)
        selected_per_flight[flight] = len(indices)
        source_maps[flight] = geometry["queries_map"]
        for flight_sample_index, source_index in enumerate(indices):
            global_sample_index = len(records)
            coordinate = coordinates[source_index]
            records.append(
                {
                    "global_sample_index": global_sample_index,
                    "flight": flight,
                    "flight_sample_index": flight_sample_index,
                    "mapping_name": spec["mapping_name"],
                    "source_map": geometry["queries_map"],
                    "original_dataset_index": source_index,
                    "query_coordinate": coordinate,
                    "database_coordinate": coordinate,
                    "rgb_source": geometry["database_map"],
                    "thermal_source": geometry["queries_map"],
                    "sample_id": f"boson_f{flight}_source_{source_index:05d}",
                }
            )

    pair_keys = [(record["flight"], record["original_dataset_index"]) for record in records]
    within_flight_coordinates = [
        (record["flight"], tuple(record["query_coordinate"]))
        for record in records
    ]
    duplicate_pair_count = len(pair_keys) - len(set(pair_keys))
    duplicate_within_flight_coordinate_count = (
        len(within_flight_coordinates) - len(set(within_flight_coordinates))
    )
    if duplicate_pair_count or duplicate_within_flight_coordinate_count:
        raise RuntimeError(
            "Boson mixed-flight sampling produced duplicates: "
            f"index_pairs={duplicate_pair_count}, coordinates={duplicate_within_flight_coordinate_count}"
        )

    integrity = {
        "duplicate_flight_original_index_pairs": duplicate_pair_count,
        "duplicate_query_coordinates_within_flight": duplicate_within_flight_coordinate_count,
        "all_samples_from_test_split": all(spec["split"] == "test" for spec in specs.values()),
        "sample_order": "Flight 1 block, then Flight 3 block, then Flight 5 block; uniform indices ascending",
        **_coordinate_overlap_summary(records),
    }
    return {
        "dataset": "boson",
        "boson_protocol": BOSON_PROTOCOL_MIXED_FLIGHTS,
        "protocol_name": "boson_mixed_flights_1200" if sample_limit == 1200 else f"boson_mixed_flights_{sample_limit}",
        "selection_method": "flight-stratified deterministic uniform-index subsampling",
        "source_count": sum(available.values()),
        "selected_count": len(records),
        "target_samples_per_flight": per_flight_target,
        "records": records,
        "context": {
            "flights": list(BOSON_MIXED_FLIGHTS),
            "resolution": [256, 256],
            "database_name": "satellite_0",
            "database_map": geometries[1]["database_map"],
            "source_maps": source_maps,
            "available_samples_per_flight": available,
            "selected_samples_per_flight": selected_per_flight,
            "mapping_names": {flight: specs[flight]["mapping_name"] for flight in BOSON_MIXED_FLIGHTS},
            "dataset_config_path": specs[1]["dataset_config_path"],
            "folder_config_path": specs[1]["folder_config_path"],
            "sample_width": geometries[1]["sample_width"],
            "stride": geometries[1]["stride"],
            "integrity_checks": integrity,
        },
    }


def build_selection(
    dataset: str,
    sample_limit: int,
    boson_protocol: str = BOSON_PROTOCOL_FLIGHT1,
) -> dict[str, Any]:
    dataset = dataset.lower()
    if dataset == "msrs":
        source = load_msrs_pairs()
        indices = uniform_indices(len(source), sample_limit)
        records = [
            {
                "selection_position": position,
                "source_index": source_index,
                "sample_id": source[source_index][2],
                "rgb_path": relative_path(source[source_index][0]),
                "thermal_path": relative_path(source[source_index][1]),
            }
            for position, source_index in enumerate(indices)
        ]
        context: dict[str, Any] = {}
    elif dataset == "flir":
        source = load_flir_pairs()
        indices = uniform_indices(len(source), sample_limit)
        records = [
            {
                "selection_position": position,
                "source_index": source_index,
                "sample_id": source[source_index][2],
                "rgb_path": relative_path(source[source_index][0]),
                "thermal_path": relative_path(source[source_index][1]),
            }
            for position, source_index in enumerate(indices)
        ]
        context = {
            "validation_list": "datasets_raw/FLIR/align/align_validation.txt",
        }
    elif dataset == "boson":
        if boson_protocol == BOSON_PROTOCOL_FLIGHT1:
            return _build_boson_flight1_selection(sample_limit)
        if boson_protocol == BOSON_PROTOCOL_MIXED_FLIGHTS:
            return _build_boson_mixed_selection(sample_limit)
        raise ValueError(f"Unsupported Boson protocol: {boson_protocol}")
    else:
        raise ValueError(f"Unsupported dataset: {dataset}")

    return {
        "dataset": dataset,
        "selection_method": (
            "full_sorted_test_set"
            if len(records) == len(source)
            else "deterministic_uniform_index_subsampling"
        ),
        "source_count": len(source),
        "selected_count": len(records),
        "records": records,
        "context": context,
    }


def manifest_filename(selection: dict[str, Any]) -> str:
    dataset = selection["dataset"]
    count = selection["selected_count"]
    if selection.get("boson_protocol") == BOSON_PROTOCOL_MIXED_FLIGHTS:
        return f"boson_mixed_flights_{count}.json"
    return f"{dataset}_{count}.json" if dataset == "boson" else f"{dataset}_{count}.txt"


def code_version() -> str:
    commit = git_commit()
    if commit:
        return f"git:{commit}"
    return f"sha256:{sha256_file(Path(__file__))}"


def serialize_manifest(
    selection: dict[str, Any],
    created_at: str | None = None,
) -> tuple[str, str]:
    dataset = selection["dataset"]
    count = selection["selected_count"]
    if dataset in {"msrs", "flir"}:
        lines = [
            f"# dataset={dataset}",
            f"# selection_method={selection['selection_method']}",
            f"# source_count={selection['source_count']}",
            f"# selected_count={count}",
            "selection_position\tsource_index\tsample_id\trgb_path\tthermal_path",
        ]
        for record in selection["records"]:
            lines.append(
                "\t".join(
                    str(record[key])
                    for key in (
                        "selection_position",
                        "source_index",
                        "sample_id",
                        "rgb_path",
                        "thermal_path",
                    )
                )
            )
        return manifest_filename(selection), "\n".join(lines) + "\n"

    if selection.get("boson_protocol") == BOSON_PROTOCOL_MIXED_FLIGHTS:
        if created_at is None:
            raise ValueError("created_at is required for the mixed-flight manifest")
        context = selection["context"]
        payload = {
            "protocol_name": selection["protocol_name"],
            "dataset": dataset,
            "boson_protocol": BOSON_PROTOCOL_MIXED_FLIGHTS,
            "sampling_strategy": selection["selection_method"],
            "total_available_samples": selection["source_count"],
            "total_samples": count,
            "target_samples_per_flight": selection["target_samples_per_flight"],
            "flights": context["flights"],
            "resolution": context["resolution"],
            "database_name": context["database_name"],
            "database_map": context["database_map"],
            "source_maps": context["source_maps"],
            "mapping_names": context["mapping_names"],
            "available_samples_per_flight": context["available_samples_per_flight"],
            "selected_samples_per_flight": context["selected_samples_per_flight"],
            "dataset_config_path": context["dataset_config_path"],
            "folder_config_path": context["folder_config_path"],
            "sample_width": context["sample_width"],
            "stride": context["stride"],
            "created_at": created_at,
            "code_version": code_version(),
            "manifest_sha256": None,
            "manifest_sha256_scope": "canonical compact sorted-key JSON with manifest_sha256 omitted",
            "integrity_checks": {
                **context["integrity_checks"],
                "deterministic_regeneration_byte_identical": True,
            },
            "samples": selection["records"],
        }
        hash_payload = {key: value for key, value in payload.items() if key != "manifest_sha256"}
        canonical = json.dumps(
            hash_payload,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        payload["manifest_sha256"] = sha256_bytes(canonical)
        return manifest_filename(selection), json.dumps(payload, indent=2, ensure_ascii=False) + "\n"

    payload = {
        "dataset": dataset,
        "selection_method": selection["selection_method"],
        "source_count": selection["source_count"],
        "selected_count": count,
        "context": selection["context"],
        "records": selection["records"],
    }
    return manifest_filename(selection), json.dumps(payload, indent=2, ensure_ascii=False) + "\n"


def create_manifest(
    selection: dict[str, Any],
    manifest_dir: Path,
    overwrite: bool,
) -> dict[str, Any]:
    filename = manifest_filename(selection)
    path = manifest_dir / filename
    created_at = None
    if selection.get("boson_protocol") == BOSON_PROTOCOL_MIXED_FLIGHTS:
        if path.exists():
            try:
                existing_payload = json.loads(path.read_text(encoding="utf-8"))
                created_at = existing_payload.get("created_at")
            except (json.JSONDecodeError, OSError):
                created_at = None
        if not created_at:
            created_at = datetime.now().astimezone().isoformat(timespec="seconds")
    _, content = serialize_manifest(selection, created_at=created_at)
    status = write_or_validate_manifest(path, content, overwrite)
    _, regenerated = serialize_manifest(selection, created_at=created_at)
    deterministic_regeneration = regenerated.encode("utf-8") == content.encode("utf-8")
    if not deterministic_regeneration:
        raise RuntimeError("Manifest serialization is not byte-for-byte deterministic")
    logical_sha256 = None
    if selection.get("boson_protocol") == BOSON_PROTOCOL_MIXED_FLIGHTS:
        logical_sha256 = json.loads(content)["manifest_sha256"]
    return {
        "path": relative_path(path),
        "sha256": sha256_file(path),
        "logical_sha256": logical_sha256,
        "status": status,
        "selection_method": selection["selection_method"],
        "source_count": selection["source_count"],
        "selected_count": selection["selected_count"],
        "deterministic_regeneration_byte_identical": deterministic_regeneration,
    }


def materialize_data_items(dataset: str, selection: dict[str, Any]) -> list[dict[str, Any]]:
    eval_transform, thermal_gt_transform = get_transforms()
    items: list[dict[str, Any]] = []

    if dataset in {"msrs", "flir"}:
        for record in tqdm(selection["records"], desc=f"Loading {dataset.upper()} on CPU"):
            with Image.open(ROOT / record["rgb_path"]) as image:
                rgb = eval_transform(image.convert("RGB")).unsqueeze(0).cpu()
            with Image.open(ROOT / record["thermal_path"]) as image:
                thermal = thermal_gt_transform(image.convert("L")).unsqueeze(0).cpu()
            items.append(
                {
                    "rgb": rgb,
                    "thermal": thermal,
                    "sample_id": record["sample_id"],
                    "provenance": record,
                }
            )
        return items

    records = selection["records"]
    protocol = selection.get("boson_protocol", BOSON_PROTOCOL_FLIGHT1)
    if protocol == BOSON_PROTOCOL_FLIGHT1:
        flight_groups = [
            {
                "flight": 1,
                "mapping_name": "thermalmappingBosonNight_0",
                "records": records,
                "available_count": selection["source_count"],
                "source_index_key": "source_index",
                "query_coordinate_key": "query_coordinate_yx",
                "database_coordinate_key": "database_coordinate_yx",
            }
        ]
    elif protocol == BOSON_PROTOCOL_MIXED_FLIGHTS:
        flight_groups = []
        for flight in BOSON_MIXED_FLIGHTS:
            flight_records = [record for record in records if record["flight"] == flight]
            mappings = {record["mapping_name"] for record in flight_records}
            if len(mappings) != 1:
                raise RuntimeError(f"Flight {flight} does not resolve to exactly one mapping: {mappings}")
            flight_groups.append(
                {
                    "flight": flight,
                    "mapping_name": mappings.pop(),
                    "records": flight_records,
                    "available_count": selection["context"]["available_samples_per_flight"][flight],
                    "source_index_key": "original_dataset_index",
                    "query_coordinate_key": "query_coordinate",
                    "database_coordinate_key": "database_coordinate",
                }
            )
    else:
        raise ValueError(f"Unsupported Boson protocol: {protocol}")

    for group in flight_groups:
        boson_ds = STGLDataset(
            datasets_folder=str(ROOT / "datasets_preprocess" / "STGL"),
            split="test",
            image_size=256,
            transform=eval_transform,
            database_name="satellite_0",
            queries_name=group["mapping_name"],
            dataset_index=0,
            shuffle=False,
        )
        group_records = group["records"]
        source_indices = [record[group["source_index_key"]] for record in group_records]
        original_queries = boson_ds.queries_folder_coords
        original_database = boson_ds.database_folder_coords
        if len(original_queries) != group["available_count"]:
            raise RuntimeError(
                f"Boson Flight {group['flight']} coordinate count changed since manifest construction: "
                f"observed={len(original_queries)}, expected={group['available_count']}"
            )

        for record in group_records:
            source_index = record[group["source_index_key"]]
            observed_query = [int(value) for value in original_queries[source_index]]
            observed_database = [int(value) for value in original_database[source_index]]
            if observed_query != record[group["query_coordinate_key"]]:
                raise RuntimeError(
                    f"Boson Flight {group['flight']} query-coordinate drift at source index {source_index}"
                )
            if observed_database != record[group["database_coordinate_key"]]:
                raise RuntimeError(
                    f"Boson Flight {group['flight']} database-coordinate drift at source index {source_index}"
                )

        boson_ds.queries_folder_coords = [original_queries[index] for index in source_indices]
        boson_ds.database_folder_coords = [original_database[index] for index in source_indices]
        loaded_count = 0
        for (rgb, thermal, _), record in tqdm(
            zip(boson_ds, group_records),
            total=len(group_records),
            desc=f"Loading BOSON Flight {group['flight']} on CPU",
        ):
            rgb_batch = rgb.unsqueeze(0).cpu()
            gt = (thermal.unsqueeze(0).cpu() * 0.5 + 0.5).clamp(0, 1)
            if gt.shape[1] > 1:
                gt = gt[:, :1, :, :]
            if tuple(rgb_batch.shape) != (1, 3, 256, 256):
                raise RuntimeError(
                    f"Invalid Boson RGB shape for {record['sample_id']}: {tuple(rgb_batch.shape)}"
                )
            if tuple(gt.shape) != (1, 1, 256, 256):
                raise RuntimeError(
                    f"Invalid Boson thermal shape for {record['sample_id']}: {tuple(gt.shape)}"
                )
            if not torch.isfinite(rgb_batch).all() or not torch.isfinite(gt).all():
                raise RuntimeError(f"Non-finite Boson tensor values for {record['sample_id']}")
            items.append(
                {
                    "rgb": rgb_batch,
                    "thermal": gt,
                    "sample_id": record["sample_id"],
                    "provenance": record,
                }
            )
            loaded_count += 1
        if loaded_count != len(group_records):
            raise RuntimeError(
                f"Boson Flight {group['flight']} yielded {loaded_count}/{len(group_records)} samples"
            )
        del boson_ds
        gc.collect()
    return items


def set_reproducible_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False


def resolve_sampling_request(solver: str, requested_count: int) -> dict[str, Any]:
    solver = solver.lower()
    if solver not in SUPPORTED_SOLVERS:
        raise ValueError(f"Unsupported solver {solver!r}; choose from {sorted(SUPPORTED_SOLVERS)}")
    if requested_count <= 0:
        raise ValueError("Sampling counts must be positive")

    if solver in ADAPTIVE_SOLVERS:
        if requested_count < 2:
            raise ValueError("Adaptive output grids need at least two points")
        return {
            "count_semantics": "output_points",
            "requested_count": requested_count,
            "num_steps_passed_to_sampler": requested_count,
            "nominal_integration_intervals": None,
        }

    return {
        "count_semantics": "fixed_integration_intervals",
        "requested_count": requested_count,
        "num_steps_passed_to_sampler": requested_count + 1,
        "nominal_integration_intervals": requested_count,
    }


def configure_cfg(model: ThermalGenSIT, cfg: float) -> None:
    model.use_cfg = cfg > 1.0
    model.model_config["cfg_scale"] = float(cfg if cfg > 1.0 else 1.0)


def tensor_sha256(tensor: torch.Tensor) -> str:
    array = tensor.detach().to(torch.float32).cpu().contiguous().numpy()
    return sha256_bytes(array.tobytes())


def compute_metrics(
    predictions: list[torch.Tensor],
    targets: list[torch.Tensor],
    sample_ids: list[str],
    device: str,
    skip_fid: bool,
    skip_lpips: bool,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    psnr_metric = None
    ssim_metric = None
    fid_metric = None
    lpips_metric = None
    single_psnr = None
    single_ssim = None
    single_lpips = None
    per_image: list[dict[str, Any]] = []

    for prediction_cpu, target_cpu, sample_id in tqdm(
        zip(predictions, targets, sample_ids),
        total=len(predictions),
        desc="Metrics",
    ):
        prediction = prediction_cpu.to(device)
        target = target_cpu.to(device)
        psnr_metric = calculate_psnr(prediction, target, psnr_metric)
        ssim_metric = calculate_ssim(prediction, target, ssim_metric)
        if not skip_fid:
            fid_metric = calculate_fid(prediction, target, fid_metric)
        if not skip_lpips:
            lpips_metric = calculate_lpips(prediction, target, lpips_metric)

        single_psnr = calculate_psnr(prediction, target, single_psnr)
        single_ssim = calculate_ssim(prediction, target, single_ssim)
        image_row = {
            "sample_id": sample_id,
            "psnr": float(single_psnr.compute().item()),
            "ssim": float(single_ssim.compute().item()),
        }
        single_psnr.reset()
        single_ssim.reset()

        if not skip_lpips:
            single_lpips = calculate_lpips(prediction, target, single_lpips)
            image_row["lpips"] = float(single_lpips.compute().item())
            single_lpips.reset()
        else:
            image_row["lpips"] = None
        per_image.append(image_row)

    psnr_values = [row["psnr"] for row in per_image]
    ssim_values = [row["ssim"] for row in per_image]
    lpips_values = [row["lpips"] for row in per_image if row["lpips"] is not None]

    try:
        fid_value = None if fid_metric is None else float(fid_metric.compute().item())
    except Exception as exc:
        print(f"[warning] FID could not be computed for this run: {exc}")
        fid_value = None

    metrics = {
        "aggregate_psnr": float(psnr_metric.compute().item()),
        "per_image_psnr_mean": float(np.mean(psnr_values)),
        "per_image_psnr_std": float(np.std(psnr_values, ddof=1)) if len(psnr_values) > 1 else 0.0,
        "aggregate_ssim": float(ssim_metric.compute().item()),
        "per_image_ssim_mean": float(np.mean(ssim_values)),
        "per_image_ssim_std": float(np.std(ssim_values, ddof=1)) if len(ssim_values) > 1 else 0.0,
        "fid": fid_value,
        "aggregate_lpips": None if lpips_metric is None else float(lpips_metric.compute().item()),
        "per_image_lpips_mean": None if not lpips_values else float(np.mean(lpips_values)),
        "per_image_lpips_std": (
            None
            if not lpips_values
            else float(np.std(lpips_values, ddof=1)) if len(lpips_values) > 1 else 0.0
        ),
    }
    return metrics, per_image


def save_prediction(path: Path, prediction: torch.Tensor) -> None:
    image = prediction[0, 0].detach().cpu().clamp(0, 1).mul(255).round().to(torch.uint8).numpy()
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(image, mode="L").save(path)


def evaluate_count(
    model: ThermalGenSIT,
    data_items: list[dict[str, Any]],
    dataset: str,
    cfg: float,
    solver: str,
    requested_count: int,
    seed: int,
    warmup: int,
    atol: float,
    rtol: float,
    device: str,
    skip_fid: bool,
    skip_lpips: bool,
    image_dir: Path | None,
) -> tuple[
    dict[str, Any],
    dict[str, torch.Tensor],
    tuple[list[torch.Tensor], list[torch.Tensor], list[str]],
]:
    request = resolve_sampling_request(solver, requested_count)
    model.configure_sampling(
        sampling_method=solver,
        num_steps=request["num_steps_passed_to_sampler"],
        atol=atol,
        rtol=rtol,
    )
    configure_cfg(model, cfg)
    target_index = torch.full(
        (1,),
        DATASET_INDEX[dataset],
        dtype=torch.long,
        device=device,
    )

    first_rgb = data_items[0]["rgb"].to(device)
    for warmup_index in range(warmup):
        set_reproducible_seed(seed + 1_000_000 + warmup_index)
        with torch.inference_mode():
            model(first_rgb, target_index)
    del first_rgb
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    reset_peak_memory(device)
    memory_before = current_memory_mib(device)

    latencies: list[float] = []
    predictions: list[torch.Tensor] = []
    targets: list[torch.Tensor] = []
    sample_ids: list[str] = []
    telemetry_rows: list[dict[str, Any]] = []
    prediction_cache: dict[str, torch.Tensor] = {}

    for sample_index, item in enumerate(tqdm(data_items, desc=f"{solver} count={requested_count}")):
        set_reproducible_seed(seed + sample_index)
        rgb = item["rgb"].to(device)
        with torch.inference_mode():
            prediction, elapsed = measure_call(lambda: model(rgb, target_index), device)
            prediction = prediction.mul(0.5).add(0.5).clamp(0, 1)
            if prediction.shape[1] > 1:
                prediction = prediction[:, :1, :, :]
        prediction_cpu = prediction.detach().to(torch.float32).cpu()
        telemetry = dict(model.last_sampling_stats or {})
        telemetry.update(
            {
                "sample_id": item["sample_id"],
                "sample_seed": seed + sample_index,
                "model_only_seconds": elapsed,
                "prediction_sha256": tensor_sha256(prediction_cpu),
            }
        )
        telemetry_rows.append(telemetry)
        latencies.append(elapsed)
        predictions.append(prediction_cpu)
        targets.append(item["thermal"])
        sample_ids.append(item["sample_id"])
        prediction_cache[item["sample_id"]] = prediction_cpu

        if image_dir is not None:
            save_prediction(image_dir / f"{item['sample_id']}.png", prediction_cpu)
        del rgb, prediction

    memory_after_inference = current_memory_mib(device)
    per_image = []
    for item, telemetry in zip(data_items, telemetry_rows):
        per_image.append(
            {
                **telemetry,
                "provenance": item["provenance"],
            }
        )

    nfe_values = [row["nfe_model_calls"] for row in telemetry_rows]
    effective_paths = [row["effective_condition_paths"] for row in telemetry_rows]
    result = {
        **request,
        "solver": solver,
        "adaptive_solver": solver in ADAPTIVE_SOLVERS,
        "atol": atol,
        "rtol": rtol,
        "cfg": cfg,
        "cfg_enabled": cfg > 1.0,
        "cfg_batch_multiplier": 2 if cfg > 1.0 else 1,
        "samples": len(data_items),
        "seed": seed,
        "actual_nfe_model_calls_mean": float(np.mean(nfe_values)),
        "actual_nfe_model_calls_min": int(min(nfe_values)),
        "actual_nfe_model_calls_max": int(max(nfe_values)),
        "effective_condition_paths_mean": float(np.mean(effective_paths)),
        "latency": summarize_seconds(latencies),
        "model_memory_before": memory_before,
        "model_memory_profile": memory_after_inference,
        "metrics": None,
        "per_image": per_image,
    }
    metric_inputs = (predictions, targets, sample_ids)
    return result, prediction_cache, metric_inputs


def attach_metrics(
    result: dict[str, Any],
    metric_inputs: tuple[list[torch.Tensor], list[torch.Tensor], list[str]],
    device: str,
    skip_fid: bool,
    skip_lpips: bool,
) -> None:
    predictions, targets, sample_ids = metric_inputs
    metrics, per_image_metrics = compute_metrics(
        predictions=predictions,
        targets=targets,
        sample_ids=sample_ids,
        device=device,
        skip_fid=skip_fid,
        skip_lpips=skip_lpips,
    )
    result["metrics"] = metrics
    metric_by_id = {row["sample_id"]: row for row in per_image_metrics}
    for row in result["per_image"]:
        row.update(metric_by_id[row["sample_id"]])


def compare_audit_predictions(
    prediction_sets: dict[int, dict[str, torch.Tensor]],
) -> list[dict[str, Any]]:
    counts = list(prediction_sets)
    if len(counts) < 2:
        return []
    reference_count = counts[0]
    reference = prediction_sets[reference_count]
    comparisons = []
    for count in counts[1:]:
        candidate = prediction_sets[count]
        per_image = []
        for sample_id in sorted(set(reference) & set(candidate)):
            delta = candidate[sample_id] - reference[sample_id]
            mse = float(delta.square().mean().item())
            per_image.append(
                {
                    "sample_id": sample_id,
                    "identical": bool(torch.equal(candidate[sample_id], reference[sample_id])),
                    "mean_absolute_delta": float(delta.abs().mean().item()),
                    "max_absolute_delta": float(delta.abs().max().item()),
                    "rmse": math.sqrt(mse),
                    "prediction_psnr_db": None if mse == 0 else 10.0 * math.log10(1.0 / mse),
                }
            )
        comparisons.append(
            {
                "reference_count": reference_count,
                "candidate_count": count,
                "all_predictions_bitwise_identical": all(row["identical"] for row in per_image),
                "mean_absolute_delta": float(np.mean([row["mean_absolute_delta"] for row in per_image])),
                "max_absolute_delta": float(max(row["max_absolute_delta"] for row in per_image)),
                "per_image": per_image,
            }
        )
    return comparisons


def package_version(name: str) -> str | None:
    try:
        return importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:
        return None


def git_commit() -> str | None:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            cwd=ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except Exception:
        return None


def runtime_provenance(device: str) -> dict[str, Any]:
    gpu_name = None
    gpu_total_mib = None
    if torch.cuda.is_available() and torch.device(device).type == "cuda":
        gpu_name = torch.cuda.get_device_name(torch.device(device))
        gpu_total_mib = torch.cuda.get_device_properties(torch.device(device)).total_memory / (1024.0 ** 2)
    return {
        "git_commit": git_commit(),
        "python": platform.python_version(),
        "platform": platform.platform(),
        "torch": torch.__version__,
        "torchvision": package_version("torchvision"),
        "torchmetrics": package_version("torchmetrics"),
        "torchdiffeq": package_version("torchdiffeq"),
        "diffusers": package_version("diffusers"),
        "cuda_runtime": torch.version.cuda,
        "cudnn": torch.backends.cudnn.version(),
        "device": device,
        "gpu": gpu_name,
        "gpu_total_mib": gpu_total_mib,
    }


def flatten_summary(result: dict[str, Any]) -> dict[str, Any]:
    latency = result["latency"]
    memory = result["model_memory_profile"]
    metrics = result["metrics"]
    return {
        "solver": result["solver"],
        "count_semantics": result["count_semantics"],
        "requested_count": result["requested_count"],
        "num_steps_passed_to_sampler": result["num_steps_passed_to_sampler"],
        "actual_nfe_mean": result["actual_nfe_model_calls_mean"],
        "actual_nfe_min": result["actual_nfe_model_calls_min"],
        "actual_nfe_max": result["actual_nfe_model_calls_max"],
        "effective_condition_paths_mean": result["effective_condition_paths_mean"],
        "cfg": result["cfg"],
        "samples": result["samples"],
        "seed": result["seed"],
        "latency_mean_seconds": latency["mean_seconds"],
        "latency_std_seconds": latency["std_seconds"],
        "latency_median_seconds": latency["median_seconds"],
        "peak_allocated_mib": memory["peak_allocated_mib"],
        "peak_reserved_mib": memory["peak_reserved_mib"],
        "aggregate_psnr": metrics["aggregate_psnr"],
        "per_image_psnr_mean": metrics["per_image_psnr_mean"],
        "aggregate_ssim": metrics["aggregate_ssim"],
        "per_image_ssim_mean": metrics["per_image_ssim_mean"],
        "fid": metrics["fid"],
        "aggregate_lpips": metrics["aggregate_lpips"],
        "per_image_lpips_mean": metrics["per_image_lpips_mean"],
    }


def safe_name(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "-", value).strip("-")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["manifest", "audit", "sweep"], default="audit")
    parser.add_argument("--dataset", choices=["msrs", "flir", "boson", "all"], default="msrs")
    parser.add_argument(
        "--boson-protocol",
        choices=sorted(BOSON_PROTOCOLS),
        default=BOSON_PROTOCOL_FLIGHT1,
        help="Keep 'flight1' for legacy reproducibility or choose 'mixed_flights' for Flights 1/3/5.",
    )
    parser.add_argument("--model", default="xjh19972/ThermalGen-L-2")
    parser.add_argument("--cfg", type=float, default=None)
    parser.add_argument("--solver", choices=sorted(SUPPORTED_SOLVERS), default="dopri5")
    parser.add_argument("--counts", nargs="+", type=int, default=[20, 100])
    parser.add_argument("--samples", type=int, default=None)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--warmup", type=int, default=1)
    parser.add_argument("--atol", type=float, default=1e-6)
    parser.add_argument("--rtol", type=float, default=1e-3)
    parser.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR))
    parser.add_argument("--skip-fid", action="store_true")
    parser.add_argument("--skip-lpips", action="store_true")
    parser.add_argument("--save-images", action="store_true")
    parser.add_argument("--overwrite-manifest", action="store_true")
    parser.add_argument("--allow-download", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.dataset not in {"boson", "all"} and args.boson_protocol != BOSON_PROTOCOL_FLIGHT1:
        raise ValueError("--boson-protocol applies only to --dataset boson or all")
    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir
    manifest_dir = output_dir / "sample_manifests"
    datasets = ["msrs", "flir", "boson"] if args.dataset == "all" else [args.dataset]

    manifest_results = {}
    selections = {}
    for dataset in datasets:
        if dataset == "boson" and args.boson_protocol == BOSON_PROTOCOL_MIXED_FLIGHTS:
            default_count = BOSON_MIXED_TARGET_TOTAL
            audit_count = 9
        else:
            default_count = DEFAULT_SAMPLES[dataset]
            audit_count = 3
        sample_limit = args.samples if args.samples is not None else (audit_count if args.mode == "audit" else default_count)
        selection = build_selection(dataset, sample_limit, boson_protocol=args.boson_protocol)
        selections[dataset] = selection
        manifest = create_manifest(selection, manifest_dir, args.overwrite_manifest)
        manifest_results[dataset] = manifest
        print(
            f"[{manifest['status']}] {manifest['path']} | "
            f"{manifest['selected_count']}/{manifest['source_count']} samples | "
            f"sha256={manifest['sha256']}"
        )

    if args.mode == "manifest":
        return 0
    if args.dataset == "all":
        raise ValueError("Use one dataset per audit/sweep run; --dataset all is manifest-only")
    if not torch.cuda.is_available() and torch.device(args.device).type == "cuda":
        raise RuntimeError("CUDA was requested but is not available")

    dataset = args.dataset
    cfg = DEFAULT_CFG[dataset] if args.cfg is None else args.cfg
    data_items = materialize_data_items(dataset, selections[dataset])
    print(f"Loading model {args.model} on {args.device} ...")
    model = ThermalGenSIT.from_pretrained(
        args.model,
        local_files_only=not args.allow_download,
    ).to(args.device)
    model.eval()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    protocol_label = "adaptive-output-grid" if args.solver in ADAPTIVE_SOLVERS else "fixed-compute-budget"
    run_stem = "_".join(
        [
            args.mode,
            dataset,
            *( [args.boson_protocol] if dataset == "boson" else [] ),
            safe_name(args.model.split("/")[-1]),
            args.solver,
            f"cfg{cfg:g}",
            f"seed{args.seed}",
            timestamp,
        ]
    )
    run_dir = output_dir / run_stem
    run_dir.mkdir(parents=True, exist_ok=True)

    results = []
    deferred_metric_inputs = []
    prediction_sets: dict[int, dict[str, torch.Tensor]] = {}
    for requested_count in args.counts:
        image_dir = run_dir / "images" / f"count_{requested_count}" if args.save_images else None
        result, predictions, metric_inputs = evaluate_count(
            model=model,
            data_items=data_items,
            dataset=dataset,
            cfg=cfg,
            solver=args.solver,
            requested_count=requested_count,
            seed=args.seed,
            warmup=args.warmup,
            atol=args.atol,
            rtol=args.rtol,
            device=args.device,
            skip_fid=args.skip_fid,
            skip_lpips=args.skip_lpips,
            image_dir=image_dir,
        )
        results.append(result)
        deferred_metric_inputs.append(metric_inputs)
        if args.mode == "audit":
            prediction_sets[requested_count] = predictions
        print(
            f"count={requested_count} ({result['count_semantics']}) | "
            f"NFE={result['actual_nfe_model_calls_mean']:.1f} | "
            f"latency={result['latency']['mean_seconds']:.4f}s"
        )
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    print("Model profiling is complete; computing metrics in a separate pass ...")
    for result, metric_inputs in zip(results, deferred_metric_inputs):
        attach_metrics(
            result=result,
            metric_inputs=metric_inputs,
            device=args.device,
            skip_fid=args.skip_fid,
            skip_lpips=args.skip_lpips,
        )
        print(
            f"count={result['requested_count']} | "
            f"PSNR={result['metrics']['aggregate_psnr']:.4f} | "
            f"SSIM={result['metrics']['aggregate_ssim']:.4f} | "
            f"FID={result['metrics']['fid']} | "
            f"LPIPS={result['metrics']['aggregate_lpips']}"
        )

    comparisons = compare_audit_predictions(prediction_sets) if args.mode == "audit" else []
    payload = {
        "protocol": {
            "experiment_mode": args.mode,
            "protocol_label": protocol_label,
            "author_reference_protocol": {
                "solver": "dopri5",
                "output_points": 50,
                "atol": 1e-6,
                "rtol": 1e-3,
                "note": "Released ThermalGen behavior; output_points are not actual integration steps.",
            },
            "dataset": dataset,
            "boson_protocol": args.boson_protocol if dataset == "boson" else None,
            "model_id": args.model,
            "cfg": cfg,
            "resolution": [256, 256],
            "seed": args.seed,
            "paired_sample_seed_rule": "seed + sample_index",
            "solver": args.solver,
            "requested_counts": args.counts,
            "atol": args.atol,
            "rtol": args.rtol,
            "manifest": manifest_results[dataset],
            "timestamp": timestamp,
        },
        "runtime": runtime_provenance(args.device),
        "results": results,
        "audit_comparisons": comparisons,
    }

    json_path = run_dir / "results_full.json"
    csv_path = run_dir / "results_summary.csv"
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    rows = [flatten_summary(result) for result in results]
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved: {relative_path(json_path)}")
    print(f"Saved: {relative_path(csv_path)}")
    if comparisons:
        for comparison in comparisons:
            print(
                f"Audit {comparison['reference_count']} vs {comparison['candidate_count']}: "
                f"identical={comparison['all_predictions_bitwise_identical']}, "
                f"max_abs_delta={comparison['max_absolute_delta']:.8g}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
