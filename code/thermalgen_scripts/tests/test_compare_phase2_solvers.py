import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

from compare_phase2_solvers import compare_solver_outputs, output_agreement


class ComparePhase2SolversTests(unittest.TestCase):
    def test_output_agreement_is_exact_for_identical_images(self):
        image = np.arange(64, dtype=np.uint8).reshape(8, 8)
        agreement = output_agreement(image, image)
        self.assertEqual(agreement["mean_absolute_difference"], 0.0)
        self.assertEqual(agreement["root_mean_squared_difference"], 0.0)
        self.assertAlmostEqual(agreement["pearson"], 1.0)

    def test_comparison_pairs_by_manifest_sample_id_and_summarizes_condition(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            manifest = {
                "samples": [
                    {"sample_id": "A", "condition": "day", "seed": 42},
                    {"sample_id": "B", "condition": "night", "seed": 43},
                ]
            }
            manifest_path = root / "manifest.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            for solver, offset in (("euler", 0), ("dopri", 10)):
                for sample in manifest["samples"]:
                    destination = root / solver / sample["condition"] / f"{sample['sample_id']}.png"
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    Image.fromarray(np.full((8, 8), 50 + offset, dtype=np.uint8)).save(destination)

            outputs = compare_solver_outputs(
                manifest_path,
                root / "euler",
                root / "dopri",
                root / "out",
            )
            report = json.loads(outputs["json"].read_text(encoding="utf-8"))
            self.assertEqual(report["total_samples"], 2)
            self.assertEqual([row["sample_id"] for row in report["records"]], ["A", "B"])
            self.assertEqual(report["conditions"]["day"]["n"], 1)
            self.assertIn("paired_output_agreement_not_quality", report["interpretation"])


if __name__ == "__main__":
    unittest.main()
