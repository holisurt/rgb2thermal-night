"""Shared deterministic helpers for the Phase 2 Wikimedia workflow."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any

import yaml


EXPECTED_CONDITION_ORDER = ["day", "night", "indoor", "low_light", "fog_rain"]


def canonical_json(data: Any) -> str:
    return json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def atomic_write_text(path: str | Path, text: str) -> None:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(destination.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8", newline="\n")
    os.replace(temporary, destination)


def uniform_positions(total: int, requested: int) -> list[int]:
    if total <= 0 or requested <= 0:
        raise ValueError("total and requested must be positive")
    if requested > total:
        raise ValueError("requested cannot exceed total")
    if requested == 1:
        return [0]
    return [(index * (total - 1)) // (requested - 1) for index in range(requested)]


def validate_protocol(protocol: dict[str, Any]) -> None:
    condition_names = list(protocol.get("conditions", {}))
    if condition_names != EXPECTED_CONDITION_ORDER:
        raise ValueError(f"condition order must be {EXPECTED_CONDITION_ORDER}")

    condition_total = 0
    for name, condition in protocol["conditions"].items():
        target = int(condition.get("target", 0))
        query_total = sum(int(query.get("target", 0)) for query in condition.get("queries", []))
        if target != query_total:
            raise ValueError(
                f"query targets for {name} sum to {query_total}, expected condition target {target}"
            )
        if target <= 0:
            raise ValueError(f"condition target for {name} must be positive")
        condition_total += target

    if int(protocol.get("total_samples", -1)) != condition_total:
        raise ValueError(
            f"total_samples is {protocol.get('total_samples')}, expected {condition_total}"
        )

    pilot_count = int(protocol.get("pilot_samples_per_condition", 0))
    if pilot_count <= 0 or any(
        pilot_count > int(condition["target"])
        for condition in protocol["conditions"].values()
    ):
        raise ValueError("pilot_samples_per_condition must fit every condition")

    licenses = protocol.get("license_whitelist", [])
    if not licenses or any(not str(value).strip() for value in licenses):
        raise ValueError("license_whitelist must contain explicit non-empty values")


def load_protocol(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        protocol = yaml.safe_load(handle)
    if not isinstance(protocol, dict):
        raise ValueError("protocol YAML must contain a top-level mapping")
    validate_protocol(protocol)
    return protocol

