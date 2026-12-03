"""Acquire and manifest the deterministic Wikimedia Commons Phase 2 image set."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

from phase2_common import (
    atomic_write_text,
    canonical_json,
    load_protocol,
    sha256_file,
    uniform_positions,
)
from phase2_commons import (
    CommonsClient,
    metadata_eligibility,
    normalize_commons_record,
    ordered_unique_candidates,
)
from phase2_images import DuplicateIndex, preprocess_rgb, validate_rgb_photo


PROJECT_ROOT = Path(__file__).resolve().parent
DEFAULT_PROTOCOL = PROJECT_ROOT / "configs" / "phase2_wikimedia.yml"
DEFAULT_OUTPUT_ROOT = PROJECT_ROOT / "results_phase2"


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _safe_filename(value: str) -> str:
    stem = re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._")
    return stem[:120] or "image.jpg"


def _relative(path: Path) -> str:
    try:
        return path.resolve().relative_to(PROJECT_ROOT.resolve()).as_posix()
    except ValueError:
        return path.resolve().as_posix()


class AcquisitionSelector:
    def __init__(self, protocol: dict[str, Any], stage: str) -> None:
        if stage not in {"pilot", "full"}:
            raise ValueError("stage must be 'pilot' or 'full'")
        self.protocol = protocol
        self.stage = stage
        self.selected: list[dict[str, Any]] = []
        self.condition_counts: Counter[str] = Counter()
        self.bucket_counts: Counter[tuple[str, str]] = Counter()
        self.author_counts: Counter[tuple[str, str]] = Counter()
        self.redistribution_enabled: set[str] = set()
        self.duplicates = DuplicateIndex(int(protocol["near_duplicate_phash_hamming"]))
        self._bucket_quotas = self._make_bucket_quotas()

    def _make_bucket_quotas(self) -> dict[tuple[str, str], int]:
        quotas: dict[tuple[str, str], int] = {}
        for condition_name, condition in self.protocol["conditions"].items():
            queries = condition["queries"]
            if self.stage == "full":
                selected_positions = set(range(len(queries)))
            else:
                selected_positions = set(
                    uniform_positions(len(queries), int(self.protocol["pilot_samples_per_condition"]))
                )
            for index, query in enumerate(queries):
                quotas[(condition_name, query["bucket"])] = (
                    int(query["target"]) if self.stage == "full" else int(index in selected_positions)
                )
        return quotas

    def target_for_condition(self, condition: str) -> int:
        if self.stage == "pilot":
            return int(self.protocol["pilot_samples_per_condition"])
        return int(self.protocol["conditions"][condition]["target"])

    def bucket_quota(self, condition: str, bucket: str) -> int:
        return int(self._bucket_quotas.get((condition, bucket), 0))

    def enable_redistribution(self, condition: str) -> None:
        if condition not in self.protocol["conditions"]:
            raise ValueError(f"unknown condition {condition}")
        self.redistribution_enabled.add(condition)

    def try_accept(self, record: dict[str, Any]) -> tuple[bool, str | None]:
        condition = str(record.get("condition"))
        bucket = str(record.get("scene_bucket"))
        if condition not in self.protocol["conditions"]:
            return False, "unknown_condition"
        if (condition, bucket) not in self._bucket_quotas:
            return False, "unknown_bucket"
        if self.condition_counts[condition] >= self.target_for_condition(condition):
            return False, "condition_quota_filled"
        if condition not in self.redistribution_enabled and self.bucket_counts[(condition, bucket)] >= self.bucket_quota(
            condition, bucket
        ):
            return False, "bucket_quota_filled"

        normalized_author = " ".join(str(record.get("author") or "").casefold().split())
        if not normalized_author:
            return False, "missing_author"
        author_key = (condition, normalized_author)
        if self.author_counts[author_key] >= int(self.protocol["maximum_author_per_condition"]):
            return False, "author_cap_reached"

        duplicate = self.duplicates.check_and_add(
            str(record.get("file_sha256") or ""),
            record.get("commons_sha1"),
            str(record.get("perceptual_hash") or ""),
            str(record.get("sample_id") or f"CAND_{record.get('pageid')}")
        )
        if duplicate is not None:
            return False, f"duplicate:{duplicate['kind']}"

        self.selected.append(copy.deepcopy(record))
        self.condition_counts[condition] += 1
        self.bucket_counts[(condition, bucket)] += 1
        self.author_counts[author_key] += 1
        return True, None


def build_manifest(
    records: Iterable[dict[str, Any]],
    protocol: dict[str, Any],
    stage: str,
    created_at_utc: str,
    code_version: str,
) -> dict[str, Any]:
    condition_order = {name: index for index, name in enumerate(protocol["conditions"])}
    ordered = sorted(
        (copy.deepcopy(record) for record in records),
        key=lambda record: (
            condition_order[record["condition"]],
            int(record["query_order"]),
            int(record["pageid"]),
            str(record["title"]).casefold(),
        ),
    )
    condition_indices: Counter[str] = Counter()
    samples: list[dict[str, Any]] = []
    for global_index, record in enumerate(ordered):
        condition = record["condition"]
        condition_index = condition_indices[condition]
        condition_indices[condition] += 1
        record.update(
            {
                "global_sample_index": global_index,
                "condition_sample_index": condition_index,
                "sample_id": f"P2A_{global_index + 1:06d}",
                "seed": int(protocol["base_seed"]) + global_index,
                "model": protocol["model"],
                "style_condition": protocol["style_condition"],
                "dataset_index": int(protocol["dataset_index"]),
                "cfg_scale": float(protocol["cfg_scale"]),
                "solver": protocol["primary_solver"],
                "nfe": int(protocol["primary_integration_intervals"]),
            }
        )
        samples.append(record)

    return {
        "protocol_id": protocol["protocol_id"],
        "track": "phase2a_unpaired",
        "stage": stage,
        "created_at_utc": created_at_utc,
        "code_version": code_version,
        "sampling_strategy": "condition-and-scene-bucket deterministic first-eligible subsampling",
        "condition_order": list(protocol["conditions"]),
        "condition_counts": {name: int(condition_indices[name]) for name in protocol["conditions"]},
        "total_samples": len(samples),
        "preprocessing_policy": protocol["preprocessing_policy"],
        "base_seed": int(protocol["base_seed"]),
        "model": protocol["model"],
        "style_condition": protocol["style_condition"],
        "dataset_index": int(protocol["dataset_index"]),
        "cfg_scale": float(protocol["cfg_scale"]),
        "primary_solver": protocol["primary_solver"],
        "primary_nfe": int(protocol["primary_integration_intervals"]),
        "samples": samples,
    }


def validate_manifest(manifest: dict[str, Any], protocol: dict[str, Any], stage: str) -> None:
    expected_per_condition = {
        name: (
            int(protocol["pilot_samples_per_condition"])
            if stage == "pilot"
            else int(condition["target"])
        )
        for name, condition in protocol["conditions"].items()
    }
    if manifest.get("condition_counts") != expected_per_condition:
        raise ValueError(
            f"condition counts are {manifest.get('condition_counts')}, expected {expected_per_condition}"
        )
    expected_total = sum(expected_per_condition.values())
    if int(manifest.get("total_samples", -1)) != expected_total or len(manifest.get("samples", [])) != expected_total:
        raise ValueError(f"manifest total must be {expected_total}")

    samples = manifest["samples"]
    for index, sample in enumerate(samples):
        if sample.get("global_sample_index") != index:
            raise ValueError("global sample indices are not contiguous")
        if sample.get("sample_id") != f"P2A_{index + 1:06d}":
            raise ValueError("sample IDs do not match manifest order")
        if int(sample.get("seed", -1)) != int(protocol["base_seed"]) + index:
            raise ValueError("sample seed does not match base_seed + global_sample_index")
        if sample.get("preprocessing", {}).get("output_size") != [256, 256]:
            raise ValueError("preprocessing output size must be 256x256")

    for field in ("sample_id", "pageid", "file_sha256", "preprocessed_sha256"):
        values = [sample.get(field) for sample in samples]
        if any(value in {None, ""} for value in values) or len(values) != len(set(values)):
            raise ValueError(f"manifest field {field} must be populated and unique")


def build_reference_manifest(
    full_manifest: dict[str, Any], protocol: dict[str, Any]
) -> dict[str, Any]:
    samples: list[dict[str, Any]] = []
    per_condition = int(protocol["reference_samples_per_condition"])
    for condition in protocol["conditions"]:
        condition_samples = sorted(
            (row for row in full_manifest["samples"] if row["condition"] == condition),
            key=lambda row: int(row["condition_sample_index"]),
        )
        positions = uniform_positions(len(condition_samples), per_condition)
        for position in positions:
            record = copy.deepcopy(condition_samples[position])
            record["reference_sample_index"] = len(samples)
            samples.append(record)
    return {
        **{key: value for key, value in full_manifest.items() if key not in {"samples", "stage", "total_samples", "condition_counts"}},
        "stage": "reference",
        "source_manifest_stage": full_manifest.get("stage"),
        "reference_selection": "uniform positions floor(j * (n - 1) / (k - 1)) within condition",
        "condition_counts": {condition: per_condition for condition in protocol["conditions"]},
        "total_samples": len(samples),
        "samples": samples,
    }


def validate_reference_manifest(manifest: dict[str, Any], protocol: dict[str, Any]) -> None:
    expected_per_condition = int(protocol["reference_samples_per_condition"])
    expected_counts = {condition: expected_per_condition for condition in protocol["conditions"]}
    if manifest.get("stage") != "reference":
        raise ValueError("reference manifest stage must be reference")
    if manifest.get("condition_counts") != expected_counts:
        raise ValueError("reference condition counts are invalid")
    if manifest.get("total_samples") != sum(expected_counts.values()):
        raise ValueError("reference total sample count is invalid")
    samples = manifest.get("samples", [])
    if len(samples) != manifest["total_samples"]:
        raise ValueError("reference sample list length is invalid")
    if len({row["sample_id"] for row in samples}) != len(samples):
        raise ValueError("reference sample IDs must be unique")
    for condition in protocol["conditions"]:
        rows = [row for row in samples if row["condition"] == condition]
        expected_positions = uniform_positions(int(protocol["conditions"][condition]["target"]), expected_per_condition)
        if [int(row["condition_sample_index"]) for row in rows] != expected_positions:
            raise ValueError(f"reference positions for {condition} are invalid")


def write_manifest(path: str | Path, manifest: dict[str, Any]) -> str:
    destination = Path(path)
    content = canonical_json(manifest)
    digest = _sha256_text(content)
    atomic_write_text(destination, content)
    atomic_write_text(destination.with_suffix(destination.suffix + ".sha256"), f"{digest}  {destination.name}\n")
    return digest


def create_reference_manifest(
    full_manifest_path: str | Path,
    protocol: dict[str, Any],
    output_root: str | Path,
) -> Path:
    source = Path(full_manifest_path)
    full_manifest = json.loads(source.read_text(encoding="utf-8"))
    validate_manifest(full_manifest, protocol, "full")
    reference = build_reference_manifest(full_manifest, protocol)
    validate_reference_manifest(reference, protocol)
    destination = Path(output_root) / "manifests" / "phase2_reference_manifest.json"
    write_manifest(destination, reference)
    return destination


def _write_snapshot(path: Path, payload: dict[str, Any]) -> str:
    content = canonical_json(payload)
    atomic_write_text(path, content)
    return _sha256_text(content)


def load_or_fetch_snapshot(
    path: Path, fetch: Any
) -> tuple[dict[str, Any], str, bool]:
    """Return an immutable API snapshot, fetching only when it does not exist."""
    if path.exists():
        payload = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError(f"cached API snapshot must contain a JSON object: {path}")
        return payload, sha256_file(path), True
    payload = fetch()
    if not isinstance(payload, dict):
        raise ValueError(f"Commons API response must be a JSON object: {path}")
    digest = _write_snapshot(path, payload)
    return payload, digest, False


def load_pre_inference_exclusions(path: Path) -> set[int]:
    if not path.exists():
        return set()
    payload = json.loads(path.read_text(encoding="utf-8"))
    records = payload.get("records", [])
    excluded: set[int] = set()
    for record in records:
        pageid = int(record["pageid"])
        if pageid in excluded:
            raise ValueError(f"duplicate manual exclusion pageid: {pageid}")
        if not str(record.get("reason") or "").strip():
            raise ValueError(f"manual exclusion {pageid} requires a non-empty reason")
        excluded.add(pageid)
    return excluded


def snapshot_candidates(protocol: dict[str, Any], output_root: Path) -> Path:
    registry_dir = output_root / "source_registry"
    snapshot_dir = registry_dir / "api_snapshots"
    snapshot_dir.mkdir(parents=True, exist_ok=True)
    transport = protocol.get("commons_transport", {})
    client = CommonsClient(
        protocol["api_endpoint"],
        protocol["user_agent"],
        min_interval_seconds=float(transport.get("request_interval_seconds", 3.0)),
        max_retries=int(transport.get("max_retries", 6)),
        backoff_initial_seconds=float(transport.get("backoff_initial_seconds", 5.0)),
        backoff_max_seconds=float(transport.get("backoff_max_seconds", 120.0)),
    )

    search_records: list[dict[str, Any]] = []
    for condition_order, (condition_name, condition) in enumerate(protocol["conditions"].items()):
        for query_order, query_spec in enumerate(condition["queries"]):
            snapshot_path = snapshot_dir / f"search_{condition_order:02d}_{query_order:02d}.json"
            payload, snapshot_hash, cache_hit = load_or_fetch_snapshot(
                snapshot_path,
                lambda query=query_spec["query"]: client.search(
                    query, int(protocol["search_limit_per_query"])
                ),
            )
            print(
                f"[{'cache' if cache_hit else 'fetch'}] {snapshot_path.name} "
                f"({condition_name}/{query_spec['bucket']})",
                flush=True,
            )
            for search_rank, row in enumerate(payload.get("query", {}).get("search", [])):
                search_records.append(
                    {
                        "condition": condition_name,
                        "condition_order": condition_order,
                        "scene_bucket": query_spec["bucket"],
                        "search_query": query_spec["query"],
                        "query_order": query_order,
                        "search_rank": search_rank,
                        "snapshot_sha256": snapshot_hash,
                        "pageid": int(row["pageid"]),
                        "title": row["title"],
                    }
                )

    ordered_search_records = ordered_unique_candidates(search_records)
    normalized_records: list[dict[str, Any]] = []
    for batch_index in range(0, len(ordered_search_records), 50):
        batch = ordered_search_records[batch_index : batch_index + 50]
        info_path = snapshot_dir / f"imageinfo_{batch_index // 50:04d}.json"
        titles = list(dict.fromkeys(row["title"] for row in batch))
        payload, info_hash, cache_hit = load_or_fetch_snapshot(
            info_path,
            lambda titles=titles: client.image_info(
                titles,
                thumb_width=int(protocol["download_max_width"]),
            ),
        )
        print(
            f"[{'cache' if cache_hit else 'fetch'}] {info_path.name} ({len(titles)} titles)",
            flush=True,
        )
        pages = {page["title"]: page for page in payload.get("query", {}).get("pages", [])}
        for context in batch:
            page = pages.get(context["title"])
            if page is None:
                continue
            record = normalize_commons_record(page, context)
            record["imageinfo_snapshot_sha256"] = info_hash
            record["metadata_eligibility"] = metadata_eligibility(record, protocol)
            normalized_records.append(record)

    registry = {
        "protocol_id": protocol["protocol_id"],
        "source": protocol["source"],
        "api_endpoint": protocol["api_endpoint"],
        "snapshot_at_utc": utc_now(),
        "records": normalized_records,
    }
    registry_path = registry_dir / "phase2_commons_candidates.json"
    write_manifest(registry_path, registry)
    return registry_path


def _download_file(url: str, destination: Path, client: CommonsClient) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(destination.suffix + ".tmp")
    try:
        with client.open_download(url) as response, temporary.open("wb") as handle:
            while True:
                block = response.read(1024 * 1024)
                if not block:
                    break
                handle.write(block)
        os.replace(temporary, destination)
    finally:
        if temporary.exists():
            temporary.unlink()


def _code_version() -> str:
    paths = [
        PROJECT_ROOT / "phase2_common.py",
        PROJECT_ROOT / "phase2_commons.py",
        PROJECT_ROOT / "phase2_images.py",
        Path(__file__),
        DEFAULT_PROTOCOL,
    ]
    digest = hashlib.sha256()
    for path in paths:
        digest.update(path.name.encode("utf-8"))
        digest.update(path.read_bytes())
    return digest.hexdigest()


def _evaluate_candidate(
    record: dict[str, Any],
    protocol: dict[str, Any],
    output_root: Path,
    client: CommonsClient,
) -> tuple[dict[str, Any] | None, str | None]:
    condition = record["condition"]
    filename = f"{int(record['pageid'])}_{_safe_filename(record['original_filename'])}"
    source_path = output_root / "source_images" / condition / filename
    if not source_path.exists():
        try:
            _download_file(str(record["download_url"]), source_path, client)
        except Exception as exc:
            return None, f"download_failed:{type(exc).__name__}:{exc}"

    validation = validate_rgb_photo(
        source_path,
        min_short_side=int(protocol["minimum_short_side"]),
        min_long_side=int(protocol["minimum_long_side"]),
    )
    if not validation["eligible"]:
        return None, "pixel_validation:" + ",".join(validation["reasons"])

    processed_name = f"{int(record['pageid'])}.png"
    processed_path = output_root / "inputs_preprocessed" / condition / processed_name
    _, preprocessing = preprocess_rgb(source_path, processed_path)

    evaluated = copy.deepcopy(record)
    evaluated.update(
        {
            "acquired_at_utc": utc_now(),
            "downloaded_relative_path": _relative(source_path),
            "file_sha256": sha256_file(source_path),
            "acquired_width": validation["width"],
            "acquired_height": validation["height"],
            "source_color_mode": validation["original_mode"],
            "perceptual_hash": validation["perceptual_hash"],
            "preprocessed_relative_path": _relative(processed_path),
            "preprocessed_sha256": sha256_file(processed_path),
            "preprocessing": preprocessing,
        }
    )
    return evaluated, None


def acquire_stage(
    protocol: dict[str, Any],
    output_root: Path,
    registry_path: Path,
    stage: str,
) -> Path:
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    exclusion_path = output_root / "source_registry" / "manual_pre_inference_exclusions.json"
    excluded_pageids = load_pre_inference_exclusions(exclusion_path)
    records = [
        row
        for row in registry["records"]
        if row["metadata_eligibility"]["eligible"] and int(row["pageid"]) not in excluded_pageids
    ]
    transport = protocol.get("commons_transport", {})
    client = CommonsClient(
        protocol["api_endpoint"],
        protocol["user_agent"],
        timeout_seconds=120.0,
        min_interval_seconds=float(transport.get("request_interval_seconds", 3.0)),
        max_retries=int(transport.get("max_retries", 6)),
        backoff_initial_seconds=float(transport.get("backoff_initial_seconds", 5.0)),
        backoff_max_seconds=float(transport.get("backoff_max_seconds", 120.0)),
    )
    selector = AcquisitionSelector(protocol, stage)
    attempts: list[dict[str, Any]] = []
    attempted_pageids: set[int] = set()

    if stage == "full":
        pilot_path = output_root / "manifests" / "phase2_pilot_manifest.json"
        if pilot_path.exists():
            pilot = json.loads(pilot_path.read_text(encoding="utf-8"))
            validate_manifest(pilot, protocol, "pilot")
            for sample in pilot["samples"]:
                accepted, reason = selector.try_accept(sample)
                if not accepted:
                    raise RuntimeError(f"could not seed full selector from pilot: {reason}")
                attempted_pageids.add(int(sample["pageid"]))

    grouped: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for record in records:
        grouped.setdefault((record["condition"], record["scene_bucket"]), []).append(record)

    def consider(record: dict[str, Any]) -> None:
        pageid = int(record["pageid"])
        if pageid in attempted_pageids:
            return
        attempted_pageids.add(pageid)
        evaluated, failure = _evaluate_candidate(record, protocol, output_root, client)
        if evaluated is None:
            attempts.append({"pageid": pageid, "accepted": False, "reason": failure})
            return
        accepted, reason = selector.try_accept(evaluated)
        attempts.append({"pageid": pageid, "accepted": accepted, "reason": reason})

    for condition_name, condition in protocol["conditions"].items():
        for query in condition["queries"]:
            bucket = query["bucket"]
            quota = selector.bucket_quota(condition_name, bucket)
            for record in grouped.get((condition_name, bucket), []):
                if selector.bucket_counts[(condition_name, bucket)] >= quota:
                    break
                consider(record)

        if selector.condition_counts[condition_name] < selector.target_for_condition(condition_name):
            selector.enable_redistribution(condition_name)
            remaining = sorted(
                (row for row in records if row["condition"] == condition_name),
                key=lambda row: (int(row["query_order"]), int(row["pageid"]), row["title"].casefold()),
            )
            for record in remaining:
                if selector.condition_counts[condition_name] >= selector.target_for_condition(condition_name):
                    break
                consider(record)

    attempt_path = output_root / "source_registry" / f"acquisition_attempts_{stage}.json"
    atomic_write_text(attempt_path, canonical_json({"stage": stage, "attempts": attempts}))

    created_at = utc_now()
    manifest = build_manifest(selector.selected, protocol, stage, created_at, _code_version())
    validate_manifest(manifest, protocol, stage)
    manifest_name = "phase2_pilot_manifest.json" if stage == "pilot" else "phase2_full_manifest.json"
    manifest_path = output_root / "manifests" / manifest_name
    write_manifest(manifest_path, manifest)
    return manifest_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["snapshot", "pilot", "full", "reference", "validate"], required=True)
    parser.add_argument("--protocol", default=str(DEFAULT_PROTOCOL))
    parser.add_argument("--output-root", default=str(DEFAULT_OUTPUT_ROOT))
    parser.add_argument("--registry", default=None)
    parser.add_argument("--manifest", default=None)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    protocol = load_protocol(args.protocol)
    output_root = Path(args.output_root)
    if args.mode == "snapshot":
        print(snapshot_candidates(protocol, output_root))
        return 0

    registry_path = Path(args.registry) if args.registry else output_root / "source_registry" / "phase2_commons_candidates.json"
    if args.mode in {"pilot", "full"}:
        print(acquire_stage(protocol, output_root, registry_path, args.mode))
        return 0

    if args.mode == "reference":
        if not args.manifest:
            raise ValueError("--manifest is required for reference mode")
        print(create_reference_manifest(args.manifest, protocol, output_root))
        return 0

    if not args.manifest:
        raise ValueError("--manifest is required for validate mode")
    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    if manifest.get("stage") == "reference":
        validate_reference_manifest(manifest, protocol)
    else:
        validate_manifest(manifest, protocol, str(manifest["stage"]))
    print(f"validated {args.manifest}: {manifest['total_samples']} samples")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
