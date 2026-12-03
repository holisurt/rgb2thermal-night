import copy
import json
import tempfile
import unittest
from pathlib import Path

from phase2_common import (
    atomic_write_text,
    canonical_json,
    load_protocol,
    uniform_positions,
    validate_protocol,
)


ROOT = Path(__file__).resolve().parents[1]
PROTOCOL_PATH = ROOT / "configs" / "phase2_wikimedia.yml"


class Phase2CommonTests(unittest.TestCase):
    def test_frozen_protocol_has_exact_condition_and_query_counts(self):
        protocol = load_protocol(PROTOCOL_PATH)

        self.assertEqual(
            list(protocol["conditions"]),
            ["day", "night", "indoor", "low_light", "fog_rain"],
        )
        self.assertEqual(protocol["total_samples"], 175)
        self.assertEqual(protocol["pilot_samples_per_condition"], 5)
        for condition in protocol["conditions"].values():
            self.assertEqual(condition["target"], 35)
            self.assertEqual(sum(query["target"] for query in condition["queries"]), 35)

    def test_protocol_whitelists_only_explicit_reusable_license_families(self):
        protocol = load_protocol(PROTOCOL_PATH)

        licenses = set(protocol["license_whitelist"])
        self.assertIn("CC BY 4.0", licenses)
        self.assertIn("CC BY-SA 4.0", licenses)
        self.assertIn("CC0", licenses)
        self.assertIn("Public domain", licenses)
        self.assertNotIn("CC BY-NC 4.0", licenses)
        self.assertNotIn("unknown", {value.casefold() for value in licenses})

    def test_uniform_reference_positions_include_both_ends(self):
        self.assertEqual(
            uniform_positions(35, 10),
            [0, 3, 7, 11, 15, 18, 22, 26, 30, 34],
        )
        self.assertEqual(uniform_positions(5, 5), [0, 1, 2, 3, 4])
        with self.assertRaises(ValueError):
            uniform_positions(4, 5)

    def test_canonical_json_is_stable_and_has_one_final_newline(self):
        first = canonical_json({"z": 1, "a": {"y": 2, "b": 3}})
        second = canonical_json({"a": {"b": 3, "y": 2}, "z": 1})

        self.assertEqual(first, second)
        self.assertTrue(first.endswith("\n"))
        self.assertFalse(first.endswith("\n\n"))
        self.assertEqual(json.loads(first), {"a": {"b": 3, "y": 2}, "z": 1})

    def test_validation_rejects_changed_total_or_query_sum(self):
        protocol = load_protocol(PROTOCOL_PATH)
        wrong_total = copy.deepcopy(protocol)
        wrong_total["total_samples"] = 174
        with self.assertRaisesRegex(ValueError, "total_samples"):
            validate_protocol(wrong_total)

        wrong_queries = copy.deepcopy(protocol)
        wrong_queries["conditions"]["day"]["queries"][0]["target"] = 4
        with self.assertRaisesRegex(ValueError, "query targets"):
            validate_protocol(wrong_queries)

    def test_atomic_write_replaces_complete_text(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "nested" / "value.json"
            atomic_write_text(path, "first\n")
            atomic_write_text(path, "second\n")

            self.assertEqual(path.read_text(encoding="utf-8"), "second\n")
            self.assertFalse(path.with_suffix(path.suffix + ".tmp").exists())


if __name__ == "__main__":
    unittest.main()
