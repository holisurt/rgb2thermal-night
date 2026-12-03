"""Deterministic pixel validation, duplicate detection, and preprocessing."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import cv2
import numpy as np
from PIL import Image, ImageOps, UnidentifiedImageError


def perceptual_hash(image: Image.Image) -> str:
    gray = np.asarray(image.convert("L").resize((32, 32), Image.Resampling.LANCZOS), dtype=np.float32)
    coefficients = cv2.dct(gray)[:8, :8]
    threshold = float(np.median(coefficients.flatten()[1:]))
    bits = coefficients.flatten() > threshold
    value = 0
    for bit in bits:
        value = (value << 1) | int(bit)
    return f"{value:016x}"


def hamming_distance(first: str, second: str) -> int:
    return (int(first, 16) ^ int(second, 16)).bit_count()


def validate_rgb_photo(
    path: str | Path,
    min_short_side: int = 720,
    min_long_side: int = 960,
) -> dict[str, Any]:
    reasons: list[str] = []
    try:
        with Image.open(path) as opened:
            image = ImageOps.exif_transpose(opened)
            original_mode = image.mode
            rgb = image.convert("RGB")
            rgb.load()
    except (OSError, UnidentifiedImageError, ValueError):
        return {
            "eligible": False,
            "reasons": ["decode_failed"],
            "width": None,
            "height": None,
            "original_mode": None,
            "perceptual_hash": None,
        }

    width, height = rgb.size
    if min(width, height) < int(min_short_side) or max(width, height) < int(min_long_side):
        reasons.append("resolution_below_minimum")

    pixels = np.asarray(rgb, dtype=np.int16)
    channel_range = pixels.max(axis=2) - pixels.min(axis=2)
    if float(np.percentile(channel_range, 99.9)) <= 1.0:
        reasons.append("grayscale_source")

    return {
        "eligible": not reasons,
        "reasons": reasons,
        "width": width,
        "height": height,
        "original_mode": original_mode,
        "perceptual_hash": perceptual_hash(rgb),
    }


def preprocess_rgb(
    source_path: str | Path,
    output_path: str | Path | None = None,
) -> tuple[Image.Image, dict[str, Any]]:
    with Image.open(source_path) as opened:
        original = ImageOps.exif_transpose(opened).convert("RGB")
        original.load()

    original_width, original_height = original.size
    scale = 256.0 / min(original_width, original_height)
    resized_width = max(256, int(round(original_width * scale)))
    resized_height = max(256, int(round(original_height * scale)))
    resized = original.resize((resized_width, resized_height), Image.Resampling.BILINEAR)
    left = (resized_width - 256) // 2
    top = (resized_height - 256) // 2
    cropped = resized.crop((left, top, left + 256, top + 256))

    metadata = {
        "policy_id": "rgb_srgb_shorter256_bilinear_antialias_centercrop256_norm0.5_v1",
        "original_size": [original_width, original_height],
        "resized_size": [resized_width, resized_height],
        "crop_xywh": [left, top, 256, 256],
        "interpolation": "bilinear",
        "antialias": True,
        "output_size": [256, 256],
        "rgb_mean": [0.5, 0.5, 0.5],
        "rgb_std": [0.5, 0.5, 0.5],
    }

    if output_path is not None:
        destination = Path(output_path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        temporary = destination.with_suffix(destination.suffix + ".tmp")
        cropped.save(temporary, format="PNG", optimize=False)
        os.replace(temporary, destination)
    return cropped, metadata


class DuplicateIndex:
    def __init__(self, max_phash_distance: int = 6) -> None:
        self.max_phash_distance = int(max_phash_distance)
        self._sha256: dict[str, str] = {}
        self._commons_sha1: dict[str, str] = {}
        self._phashes: list[tuple[str, str]] = []

    def check_and_add(
        self,
        file_sha256: str,
        commons_sha1: str | None,
        phash: str,
        sample_id: str,
    ) -> dict[str, Any] | None:
        if file_sha256 in self._sha256:
            return {
                "kind": "sha256",
                "matched_sample_id": self._sha256[file_sha256],
                "distance": 0,
            }
        if commons_sha1 and commons_sha1 in self._commons_sha1:
            return {
                "kind": "commons_sha1",
                "matched_sample_id": self._commons_sha1[commons_sha1],
                "distance": 0,
            }
        for existing_hash, existing_sample_id in self._phashes:
            distance = hamming_distance(phash, existing_hash)
            if distance <= self.max_phash_distance:
                return {
                    "kind": "perceptual_hash",
                    "matched_sample_id": existing_sample_id,
                    "distance": distance,
                }

        self._sha256[file_sha256] = sample_id
        if commons_sha1:
            self._commons_sha1[commons_sha1] = sample_id
        self._phashes.append((phash, sample_id))
        return None

