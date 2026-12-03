import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

from phase2_common import sha256_file
from phase2_images import (
    DuplicateIndex,
    hamming_distance,
    perceptual_hash,
    preprocess_rgb,
    validate_rgb_photo,
)


class Phase2ImageTests(unittest.TestCase):
    def save_array(self, directory: str, name: str, array: np.ndarray) -> Path:
        path = Path(directory) / name
        Image.fromarray(array.astype(np.uint8), mode="RGB").save(path, quality=95)
        return path

    def test_true_grayscale_rgb_is_rejected_but_low_saturation_color_is_allowed(self):
        with tempfile.TemporaryDirectory() as directory:
            gray = np.full((48, 64, 3), 120, dtype=np.uint8)
            muted_color = gray.copy()
            muted_color[:, :, 1] = 122
            gray_path = self.save_array(directory, "gray.jpg", gray)
            color_path = self.save_array(directory, "muted.jpg", muted_color)

            gray_result = validate_rgb_photo(gray_path, min_short_side=32, min_long_side=48)
            color_result = validate_rgb_photo(color_path, min_short_side=32, min_long_side=48)

            self.assertFalse(gray_result["eligible"])
            self.assertIn("grayscale_source", gray_result["reasons"])
            self.assertTrue(color_result["eligible"])

    def test_corrupt_and_small_images_fail_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            corrupt = Path(directory) / "corrupt.jpg"
            corrupt.write_bytes(b"not an image")
            small = self.save_array(directory, "small.jpg", np.zeros((20, 30, 3), dtype=np.uint8))

            corrupt_result = validate_rgb_photo(corrupt, min_short_side=10, min_long_side=20)
            small_result = validate_rgb_photo(small, min_short_side=32, min_long_side=48)

            self.assertFalse(corrupt_result["eligible"])
            self.assertIn("decode_failed", corrupt_result["reasons"])
            self.assertFalse(small_result["eligible"])
            self.assertIn("resolution_below_minimum", small_result["reasons"])

    def test_preprocessing_is_256_square_center_crop_and_byte_deterministic(self):
        with tempfile.TemporaryDirectory() as directory:
            array = np.zeros((200, 400, 3), dtype=np.uint8)
            array[:, :200] = (255, 0, 0)
            array[:, 200:] = (0, 0, 255)
            source = self.save_array(directory, "wide.jpg", array)
            first = Path(directory) / "first.png"
            second = Path(directory) / "second.png"

            _, first_meta = preprocess_rgb(source, first)
            _, second_meta = preprocess_rgb(source, second)

            with Image.open(first) as result_image:
                self.assertEqual(result_image.size, (256, 256))
            self.assertEqual(first_meta["resized_size"], [512, 256])
            self.assertEqual(first_meta["crop_xywh"], [128, 0, 256, 256])
            self.assertEqual(first_meta, second_meta)
            self.assertEqual(sha256_file(first), sha256_file(second))

    def test_perceptual_hash_matches_brightness_variant_not_unrelated_pattern(self):
        base = np.zeros((64, 64, 3), dtype=np.uint8)
        base[16:48, 16:48] = 180
        brighter = np.clip(base.astype(np.int16) + 20, 0, 255).astype(np.uint8)
        checker = np.indices((64, 64)).sum(axis=0) % 2
        checker = np.repeat((checker * 255)[:, :, None], 3, axis=2).astype(np.uint8)

        base_hash = perceptual_hash(Image.fromarray(base))
        bright_hash = perceptual_hash(Image.fromarray(brighter))
        checker_hash = perceptual_hash(Image.fromarray(checker))

        self.assertLessEqual(hamming_distance(base_hash, bright_hash), 6)
        self.assertGreater(hamming_distance(base_hash, checker_hash), 6)

    def test_duplicate_index_reports_exact_commons_and_near_duplicate_sources(self):
        index = DuplicateIndex(max_phash_distance=6)
        self.assertIsNone(index.check_and_add("a" * 64, "b" * 40, "0" * 16, "P2A_000001"))

        sha_match = index.check_and_add("a" * 64, "c" * 40, "f" * 16, "candidate")
        commons_match = index.check_and_add("d" * 64, "b" * 40, "f" * 16, "candidate")
        near_match = index.check_and_add("e" * 64, "f" * 40, "0" * 15 + "1", "candidate")

        self.assertEqual(sha_match["kind"], "sha256")
        self.assertEqual(commons_match["kind"], "commons_sha1")
        self.assertEqual(near_match["kind"], "perceptual_hash")
        self.assertEqual(near_match["matched_sample_id"], "P2A_000001")


if __name__ == "__main__":
    unittest.main()
