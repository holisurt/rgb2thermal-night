import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from phase2_common import canonical_json, load_protocol
from prepare_phase2_manifest import (
    AcquisitionSelector,
    build_manifest,
    build_reference_manifest,
    create_reference_manifest,
    load_pre_inference_exclusions,
    load_or_fetch_snapshot,
    validate_manifest,
    validate_reference_manifest,
    write_manifest,
)


ROOT = Path(__file__).resolve().parents[1]
PROTOCOL = load_protocol(ROOT / "configs" / "phase2_wikimedia.yml")


def candidate(condition, bucket, index, author=None):
    condition_order = list(PROTOCOL["conditions"]).index(condition)
    query_order = next(
        i
        for i, query in enumerate(PROTOCOL["conditions"][condition]["queries"])
        if query["bucket"] == bucket
    )
    identity = f"{condition}|{bucket}|{index}".encode("utf-8")
    digest = hashlib.sha256(identity).hexdigest()
    return {
        "condition": condition,
        "condition_order": condition_order,
        "scene_bucket": bucket,
        "query_order": query_order,
        "pageid": condition_order * 10_000 + query_order * 100 + index,
        "title": f"File:{condition}-{bucket}-{index}.jpg",
        "original_filename": f"{condition}-{bucket}-{index}.jpg",
        "author": author or f"Author {condition}-{bucket}-{index}",
        "license": "CC BY 4.0",
        "license_url": "https://creativecommons.org/licenses/by/4.0/",
        "commons_page_url": "https://commons.wikimedia.org/wiki/example",
        "direct_url": "https://upload.wikimedia.org/original/example.jpg",
        "download_url": "https://upload.wikimedia.org/thumb/example.jpg",
        "commons_sha1": digest[:40],
        "file_sha256": digest,
        "perceptual_hash": digest[:16],
        "original_width": 1600,
        "original_height": 1200,
        "downloaded_relative_path": f"results_phase2/source_images/{condition}/{index}.jpg",
        "preprocessed_relative_path": f"results_phase2/inputs_preprocessed/{condition}/{index}.png",
        "preprocessed_sha256": hashlib.sha256(identity + b"|preprocessed").hexdigest(),
        "preprocessing": {"output_size": [256, 256]},
        "search_query": f"query {bucket}",
        "search_rank": index,
        "snapshot_sha256": "a" * 64,
        "acquired_at_utc": "2026-09-26T00:00:00Z",
    }


def fill_selector(stage):
    selector = AcquisitionSelector(PROTOCOL, stage)
    for condition_name, condition in PROTOCOL["conditions"].items():
        for query in condition["queries"]:
            bucket = query["bucket"]
            quota = selector.bucket_quota(condition_name, bucket)
            for index in range(quota):
                accepted, reason = selector.try_accept(candidate(condition_name, bucket, index))
                if not accepted:
                    raise AssertionError(reason)
    return selector


class AcquisitionSelectorTests(unittest.TestCase):
    def test_manual_pre_inference_exclusions_require_unique_pageids_and_reasons(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manual_pre_inference_exclusions.json"
            path.write_text(
                canonical_json(
                    {
                        "review_scope": "source_rgb_before_model_inference",
                        "records": [
                            {"pageid": 10, "reason": "grayscale_only_source"},
                            {"pageid": 20, "reason": "non_photographic_painting"},
                        ],
                    }
                ),
                encoding="utf-8",
            )
            self.assertEqual(load_pre_inference_exclusions(path), {10, 20})

            path.write_text(
                canonical_json({"records": [{"pageid": 10, "reason": ""}]}),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "non-empty reason"):
                load_pre_inference_exclusions(path)

    def test_existing_api_snapshot_is_reused_without_fetching(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "search_00_00.json"
            expected = {"query": {"search": [{"pageid": 10, "title": "File:A.jpg"}]}}
            path.write_text(canonical_json(expected), encoding="utf-8")
            fetch_calls = []

            payload, digest, cache_hit = load_or_fetch_snapshot(
                path, lambda: fetch_calls.append(True)
            )

            self.assertEqual(payload, expected)
            self.assertEqual(digest, hashlib.sha256(path.read_bytes()).hexdigest())
            self.assertTrue(cache_hit)
            self.assertEqual(fetch_calls, [])

    def test_missing_api_snapshot_is_fetched_once_and_then_cached(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "search_00_10.json"
            expected = {"query": {"search": []}}
            fetch_calls = []

            first = load_or_fetch_snapshot(
                path, lambda: fetch_calls.append(True) or expected
            )
            second = load_or_fetch_snapshot(
                path, lambda: fetch_calls.append(True) or {"unexpected": True}
            )

            self.assertFalse(first[2])
            self.assertTrue(second[2])
            self.assertEqual(first[:2], second[:2])
            self.assertEqual(fetch_calls, [True])
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), expected)

    def test_pilot_uses_five_spread_buckets_per_condition(self):
        selector = AcquisitionSelector(PROTOCOL, "pilot")

        for condition_name, condition in PROTOCOL["conditions"].items():
            quotas = [selector.bucket_quota(condition_name, row["bucket"]) for row in condition["queries"]]
            self.assertEqual(sum(quotas), 5)
            self.assertEqual(sum(value == 1 for value in quotas), 5)

    def test_full_bucket_quotas_match_frozen_query_targets(self):
        selector = AcquisitionSelector(PROTOCOL, "full")

        for condition_name, condition in PROTOCOL["conditions"].items():
            actual = [selector.bucket_quota(condition_name, row["bucket"]) for row in condition["queries"]]
            expected = [row["target"] for row in condition["queries"]]
            self.assertEqual(actual, expected)

    def test_author_cap_and_duplicate_fields_fail_closed(self):
        selector = AcquisitionSelector(PROTOCOL, "full")
        first_bucket = PROTOCOL["conditions"]["day"]["queries"][0]["bucket"]
        records = [candidate("day", first_bucket, i, author="Same Author") for i in range(4)]
        for record in records[:3]:
            self.assertEqual(selector.try_accept(record), (True, None))

        accepted, reason = selector.try_accept(records[3])
        self.assertFalse(accepted)
        self.assertEqual(reason, "author_cap_reached")

        duplicate = candidate("day", first_bucket, 99)
        duplicate["file_sha256"] = records[0]["file_sha256"]
        accepted, reason = selector.try_accept(duplicate)
        self.assertFalse(accepted)
        self.assertEqual(reason, "duplicate:sha256")

    def test_within_condition_redistribution_never_crosses_conditions(self):
        selector = AcquisitionSelector(PROTOCOL, "full")
        day_queries = PROTOCOL["conditions"]["day"]["queries"]
        first_bucket = day_queries[0]["bucket"]
        for index in range(selector.bucket_quota("day", first_bucket)):
            self.assertTrue(selector.try_accept(candidate("day", first_bucket, index))[0])

        extra = candidate("day", first_bucket, 50)
        self.assertEqual(selector.try_accept(extra), (False, "bucket_quota_filled"))
        selector.enable_redistribution("day")
        self.assertTrue(selector.try_accept(extra)[0])

        self.assertEqual(selector.condition_counts["night"], 0)

    def test_manifest_has_exact_counts_indices_seeds_and_stable_bytes(self):
        selector = fill_selector("pilot")
        manifest = build_manifest(
            selector.selected,
            PROTOCOL,
            stage="pilot",
            created_at_utc="2026-09-26T00:00:00Z",
            code_version="test-version",
        )

        validate_manifest(manifest, PROTOCOL, "pilot")
        self.assertEqual(manifest["total_samples"], 25)
        self.assertEqual(manifest["condition_counts"], {name: 5 for name in PROTOCOL["conditions"]})
        self.assertEqual([row["global_sample_index"] for row in manifest["samples"]], list(range(25)))
        self.assertEqual([row["seed"] for row in manifest["samples"]], list(range(42, 67)))
        self.assertEqual(manifest["samples"][0]["sample_id"], "P2A_000001")

        with tempfile.TemporaryDirectory() as directory:
            first_path = Path(directory) / "first.json"
            second_path = Path(directory) / "second.json"
            first_hash = write_manifest(first_path, manifest)
            second_hash = write_manifest(second_path, copy.deepcopy(manifest))
            self.assertEqual(first_path.read_bytes(), second_path.read_bytes())
            self.assertEqual(first_hash, second_hash)
            self.assertEqual(first_path.read_text(encoding="utf-8"), canonical_json(manifest))

    def test_manifest_validation_rejects_incomplete_condition(self):
        selector = fill_selector("pilot")
        incomplete = selector.selected[:-1]
        manifest = build_manifest(
            incomplete,
            PROTOCOL,
            stage="pilot",
            created_at_utc="2026-09-26T00:00:00Z",
            code_version="test-version",
        )
        with self.assertRaisesRegex(ValueError, "condition counts"):
            validate_manifest(manifest, PROTOCOL, "pilot")

    def test_reference_manifest_selects_ten_per_condition_and_preserves_seed_identity(self):
        full_selector = fill_selector("full")
        full = build_manifest(
            full_selector.selected,
            PROTOCOL,
            stage="full",
            created_at_utc="2026-09-26T00:00:00Z",
            code_version="test-version",
        )
        reference = build_reference_manifest(full, PROTOCOL)

        validate_reference_manifest(reference, PROTOCOL)
        self.assertEqual(reference["total_samples"], 50)
        for condition in PROTOCOL["conditions"]:
            source_rows = [row for row in full["samples"] if row["condition"] == condition]
            reference_rows = [row for row in reference["samples"] if row["condition"] == condition]
            self.assertEqual(len(reference_rows), 10)
            self.assertEqual(
                [row["condition_sample_index"] for row in reference_rows],
                [0, 3, 7, 11, 15, 18, 22, 26, 30, 34],
            )
            for row in reference_rows:
                original = next(item for item in source_rows if item["sample_id"] == row["sample_id"])
                self.assertEqual(row["seed"], original["seed"])
                self.assertEqual(row["global_sample_index"], original["global_sample_index"])

    def test_create_reference_manifest_writes_manifest_and_checksum(self):
        full_selector = fill_selector("full")
        full = build_manifest(
            full_selector.selected,
            PROTOCOL,
            stage="full",
            created_at_utc="2026-09-26T00:00:00Z",
            code_version="test-version",
        )
        with tempfile.TemporaryDirectory() as temporary:
            temporary_path = Path(temporary)
            source_path = temporary_path / "full.json"
            source_path.write_text(json.dumps(full), encoding="utf-8")
            output_path = create_reference_manifest(source_path, PROTOCOL, temporary_path)

            self.assertEqual(output_path, temporary_path / "manifests" / "phase2_reference_manifest.json")
            self.assertTrue(output_path.is_file())
            self.assertTrue(output_path.with_suffix(".json.sha256").is_file())
            reference = json.loads(output_path.read_text(encoding="utf-8"))
            validate_reference_manifest(reference, PROTOCOL)
            self.assertEqual(reference["total_samples"], 50)


if __name__ == "__main__":
    unittest.main()
