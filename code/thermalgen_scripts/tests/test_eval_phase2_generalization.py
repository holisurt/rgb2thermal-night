import json
import tempfile
import unittest
from pathlib import Path

import torch
from PIL import Image

from eval_phase2_generalization import (
    build_config_signature,
    run_single_sample,
    sampling_request,
    save_inference_artifacts,
    should_resume,
)


class FakeModel:
    def __init__(self, nfe=20):
        self.nfe = nfe
        self.configured = None
        self.last_sampling_stats = None
        self.last_dataset_index = None

    def configure_sampling(self, **kwargs):
        self.configured = kwargs

    def __call__(self, rgb, dataset_index):
        self.last_dataset_index = dataset_index.detach().cpu().tolist()
        self.last_sampling_stats = {
            "nfe_model_calls": self.nfe,
            "effective_condition_paths": self.nfe * 2,
        }
        return torch.rand((1, 1, 256, 256), device=rgb.device) * 2 - 1


class Phase2InferenceTests(unittest.TestCase):
    def test_sampling_semantics_keep_euler_intervals_distinct_from_dopri5_points(self):
        self.assertEqual(
            sampling_request("euler", 20),
            {
                "solver": "euler",
                "count_semantics": "fixed_integration_intervals",
                "requested_count": 20,
                "num_steps_passed_to_sampler": 21,
                "expected_nfe": 20,
            },
        )
        self.assertEqual(sampling_request("dopri5", 50)["num_steps_passed_to_sampler"], 50)
        self.assertIsNone(sampling_request("dopri5", 50)["expected_nfe"])

    def test_run_single_sample_uses_manifest_seed_dataset_index_and_exact_euler_nfe(self):
        model = FakeModel(nfe=20)
        sample = {"sample_id": "P2A_000001", "seed": 123}
        rgb = torch.zeros((1, 3, 256, 256))

        first_prediction, first = run_single_sample(
            model, rgb, sample, dataset_index=10, solver="euler", requested_count=20, device="cpu"
        )
        second_prediction, second = run_single_sample(
            model, rgb, sample, dataset_index=10, solver="euler", requested_count=20, device="cpu"
        )

        self.assertEqual(model.configured["num_steps"], 21)
        self.assertEqual(model.last_dataset_index, [10])
        self.assertEqual(first["sample_seed"], 123)
        self.assertEqual(first["actual_nfe_model_calls"], 20)
        self.assertTrue(torch.equal(first_prediction, second_prediction))
        self.assertEqual(first["prediction_tensor_sha256"], second["prediction_tensor_sha256"])

    def test_run_single_sample_rejects_wrong_fixed_solver_nfe(self):
        model = FakeModel(nfe=19)
        with self.assertRaisesRegex(RuntimeError, "expected exact NFE 20"):
            run_single_sample(
                model,
                torch.zeros((1, 3, 256, 256)),
                {"sample_id": "P2A_000001", "seed": 42},
                dataset_index=10,
                solver="euler",
                requested_count=20,
                device="cpu",
            )

    def test_resume_requires_matching_signature_hash_and_dimensions(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "prediction.png"
            metadata = Path(directory) / "prediction.json"
            signature = build_config_signature(
                manifest_sha256="a" * 64,
                model_name="model",
                dataset_index=10,
                cfg_scale=2.0,
                solver="euler",
                requested_count=20,
                sample_id="P2A_000001",
                seed=42,
            )
            prediction = torch.zeros((1, 1, 256, 256))
            save_inference_artifacts(output, metadata, prediction, {"config_signature": signature})

            self.assertTrue(should_resume(output, metadata, signature))
            self.assertFalse(should_resume(output, metadata, "stale"))

            payload = json.loads(metadata.read_text(encoding="utf-8"))
            payload["prediction_file_sha256"] = "0" * 64
            metadata.write_text(json.dumps(payload), encoding="utf-8")
            self.assertFalse(should_resume(output, metadata, signature))

            Image.new("L", (128, 128)).save(output)
            self.assertFalse(should_resume(output, metadata, signature))


if __name__ == "__main__":
    unittest.main()
