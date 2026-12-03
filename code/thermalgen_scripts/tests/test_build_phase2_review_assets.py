import csv
import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

from build_phase2_review_assets import build_review_package, make_review_pair


class Phase2ReviewAssetTests(unittest.TestCase):
    def test_pair_has_fixed_canvas_labels_and_both_images(self):
        with tempfile.TemporaryDirectory() as directory:
            rgb = Path(directory) / "rgb.png"
            thermal = Path(directory) / "thermal.png"
            pair = Path(directory) / "pair.png"
            Image.new("RGB", (256, 256), (255, 0, 0)).save(rgb)
            Image.new("L", (256, 256), 128).save(thermal)

            make_review_pair(rgb, thermal, pair, "SAMPLE")

            with Image.open(pair) as image:
                self.assertEqual(image.size, (512, 288))
                array = np.asarray(image.convert("RGB"))
            self.assertGreater(array[100, 100, 0], 200)
            self.assertTrue(np.allclose(array[100, 400], [128, 128, 128], atol=2))

    def test_review_package_contains_condition_assets_blank_template_and_attribution(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            rgb = root / "input.png"
            prediction_root = root / "predictions"
            thermal = prediction_root / "day" / "P2A_000001.png"
            thermal.parent.mkdir(parents=True)
            Image.new("RGB", (256, 256), (10, 20, 30)).save(rgb)
            Image.new("L", (256, 256), 100).save(thermal)
            manifest = {
                "samples": [
                    {
                        "sample_id": "P2A_000001",
                        "condition": "day",
                        "preprocessed_relative_path": rgb.as_posix(),
                        "commons_page_url": "https://commons.wikimedia.org/wiki/File:Example.jpg",
                        "direct_url": "https://upload.wikimedia.org/example.jpg",
                        "author": "Example Author",
                        "license": "CC BY 4.0",
                        "license_url": "https://creativecommons.org/licenses/by/4.0/"
                    }
                ]
            }
            selection = {
                "records": [
                    {
                        "sample_id": "P2A_000001",
                        "condition": "day",
                        "selection_stratum": "suspicious",
                        "selection_reason": "heuristic priority",
                        "review_priority": 2.0,
                        "diagnostic_scope": "heuristic_nonsemantic"
                    }
                ]
            }
            manifest_path = root / "manifest.json"
            selection_path = root / "selection.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            selection_path.write_text(json.dumps(selection), encoding="utf-8")
            output_root = root / "review"

            outputs = build_review_package(manifest_path, selection_path, prediction_root, output_root)

            sample_dir = output_root / "review_pairs" / "day" / "P2A_000001"
            self.assertTrue((sample_dir / "rgb.png").is_file())
            self.assertTrue((sample_dir / "generated_tir.png").is_file())
            self.assertTrue((sample_dir / "rgb_generated_pair.png").is_file())
            review_manifest = json.loads(outputs["manifest"].read_text(encoding="utf-8"))
            self.assertEqual(review_manifest["records"][0]["author"], "Example Author")
            self.assertEqual(review_manifest["records"][0]["license"], "CC BY 4.0")
            with outputs["csv"].open("r", encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(rows[0]["geometry_score_1_5"], "")
            self.assertEqual(rows[0]["thermal_plausibility_score_1_5"], "")
            self.assertEqual(rows[0]["comments"], "")
            self.assertTrue((output_root / "contact_sheets" / "day.png").is_file())
            self.assertTrue(outputs["attribution"].is_file())
            self.assertTrue(outputs["blinded_contact_sheet"].is_file())
            with outputs["blinded_csv"].open("r", encoding="utf-8", newline="") as handle:
                blinded_rows = list(csv.DictReader(handle))
            self.assertEqual(blinded_rows[0]["presentation_id"], "P2R_0001")
            self.assertNotIn("sample_id", blinded_rows[0])
            self.assertNotIn("condition", blinded_rows[0])
            self.assertEqual(blinded_rows[0]["overall_quality_score_1_5"], "")
            blinding_key = json.loads(outputs["blinding_key"].read_text(encoding="utf-8"))
            self.assertEqual(blinding_key["records"][0]["sample_id"], "P2A_000001")
            with outputs["condition_csv"].open("r", encoding="utf-8", newline="") as handle:
                condition_rows = list(csv.DictReader(handle))
            self.assertEqual(condition_rows[0]["cross_condition_consistency_score_1_5"], "")

    def test_review_package_fails_when_prediction_is_missing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            rgb = root / "input.png"
            Image.new("RGB", (256, 256), (10, 20, 30)).save(rgb)
            manifest_path = root / "manifest.json"
            selection_path = root / "selection.json"
            manifest_path.write_text(
                json.dumps({"samples": [{"sample_id": "P2A_000001", "condition": "day", "preprocessed_relative_path": rgb.as_posix()}]}),
                encoding="utf-8",
            )
            selection_path.write_text(
                json.dumps({"records": [{"sample_id": "P2A_000001", "condition": "day"}]}),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(FileNotFoundError, "missing prediction"):
                build_review_package(manifest_path, selection_path, root / "predictions", root / "review")


if __name__ == "__main__":
    unittest.main()
