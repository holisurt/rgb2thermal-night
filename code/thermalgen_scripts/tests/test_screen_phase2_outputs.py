import tempfile
import unittest
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image

from screen_phase2_outputs import (
    compute_diagnostics,
    score_diagnostics,
    select_human_review_subset,
    select_pilot_review_subset,
)


class Phase2ScreeningTests(unittest.TestCase):
    def test_pilot_review_subset_includes_every_record_without_changing_full_allocation(self):
        records = [
            {"sample_id": f"{condition}-{index}", "condition": condition}
            for condition in ["day", "night", "indoor", "low_light", "fog_rain"]
            for index in range(5)
        ]
        selected = select_pilot_review_subset(list(reversed(records)))

        self.assertEqual(len(selected), 25)
        self.assertEqual([row["sample_id"] for row in selected[:5]], [f"day-{i}" for i in range(5)])
        self.assertTrue(all(row["selection_stratum"] == "pilot_all" for row in selected))

    def save(self, directory, name, array, mode="RGB"):
        path = Path(directory) / name
        Image.fromarray(array.astype(np.uint8), mode=mode).save(path)
        return path

    def test_identical_luminance_is_flagged_as_grayscale_copy_signal(self):
        with tempfile.TemporaryDirectory() as directory:
            gradient = np.tile(np.arange(256, dtype=np.uint8), (256, 1))
            rgb = np.stack([gradient, gradient, gradient], axis=2)
            rgb[:, :, 1] = np.clip(rgb[:, :, 1].astype(np.int16) + 2, 0, 255)
            rgb_path = self.save(directory, "rgb.png", rgb)
            thermal_path = self.save(directory, "thermal.png", gradient, mode="L")

            diagnostics = compute_diagnostics(rgb_path, thermal_path)

            self.assertGreater(diagnostics["grayscale_pearson"], 0.99)
            self.assertLess(diagnostics["grayscale_normalized_rmse"], 0.02)
            self.assertEqual(diagnostics["thermal_plausibility_assessment"], "not_semantically_assessed")
            self.assertEqual(diagnostics["hallucination_assessment"], "not_semantically_assessed")

    def test_shifted_structure_reduces_edge_overlap_and_moves_centroid(self):
        with tempfile.TemporaryDirectory() as directory:
            rgb = np.zeros((256, 256, 3), dtype=np.uint8)
            rgb[:, 40:44] = 255
            thermal = np.zeros((256, 256), dtype=np.uint8)
            thermal[:, 180:184] = 255
            rgb_path = self.save(directory, "rgb.png", rgb)
            thermal_path = self.save(directory, "thermal.png", thermal, mode="L")

            diagnostics = compute_diagnostics(rgb_path, thermal_path)

            self.assertLess(diagnostics["edge_f1"], 0.1)
            self.assertGreater(diagnostics["edge_centroid_displacement"], 0.4)

    def test_flat_and_clipped_outputs_emit_artifact_warning_signals(self):
        with tempfile.TemporaryDirectory() as directory:
            rgb = np.full((256, 256, 3), 128, dtype=np.uint8)
            rgb[:, :, 0] = 130
            flat = np.zeros((256, 256), dtype=np.uint8)
            rgb_path = self.save(directory, "rgb.png", rgb)
            thermal_path = self.save(directory, "thermal.png", flat, mode="L")

            diagnostics = compute_diagnostics(rgb_path, thermal_path)

            self.assertLess(diagnostics["output_global_contrast"], 0.001)
            self.assertGreater(diagnostics["flat_region_fraction"], 0.99)
            self.assertGreater(diagnostics["clipped_pixel_fraction"], 0.99)

    def test_scoring_is_condition_local_and_uses_nonsemantic_names(self):
        records = []
        for condition in ["day", "night"]:
            for index in range(5):
                records.append(
                    {
                        "sample_id": f"{condition}-{index}",
                        "condition": condition,
                        "grayscale_pearson": index / 4,
                        "grayscale_normalized_rmse": 1 - index / 5,
                        "edge_f1": 1 - index / 5,
                        "edge_centroid_displacement": index / 10,
                        "output_global_contrast": 0.5 - index / 20,
                        "output_local_rms_contrast": 0.4 - index / 20,
                        "output_entropy": 7 - index / 4,
                        "clipped_pixel_fraction": index / 20,
                        "flat_region_fraction": index / 20,
                        "high_frequency_ratio": index / 20,
                        "block_boundary_excess": index / 20,
                        "input_mean_luminance": 0.5 - index / 20,
                        "input_rms_contrast": 0.4 - index / 20,
                        "input_laplacian_variance": 100 - index,
                    }
                )

        scored = score_diagnostics(records)

        self.assertEqual(len(scored), 10)
        for row in scored:
            self.assertIn("review_priority", row)
            self.assertNotIn("thermal_realism_score", row)
            self.assertNotIn("hallucination_score", row)
            self.assertNotIn("object_position_score", row)
            self.assertEqual(row["diagnostic_scope"], "heuristic_nonsemantic")

    def test_human_subset_is_deterministic_5_suspicious_4_representative_3_difficult(self):
        conditions = ["day", "night", "indoor", "low_light", "fog_rain"]
        records = []
        for condition in conditions:
            for index in range(35):
                records.append(
                    {
                        "sample_id": f"{condition}-{index:02d}",
                        "condition": condition,
                        "review_priority": float(index),
                        "diagnostic_distance_to_condition_median": abs(index - 17),
                        "input_difficulty": float(34 - index),
                    }
                )

        first = select_human_review_subset(records, per_condition=12)
        second = select_human_review_subset(list(reversed(records)), per_condition=12)

        self.assertEqual(first, second)
        self.assertEqual(len(first), 60)
        for condition in conditions:
            selected = [row for row in first if row["condition"] == condition]
            self.assertEqual(len(selected), 12)
            self.assertEqual(
                Counter(row["selection_stratum"] for row in selected),
                Counter({"suspicious": 5, "representative": 4, "difficult_input": 3}),
            )


if __name__ == "__main__":
    unittest.main()
