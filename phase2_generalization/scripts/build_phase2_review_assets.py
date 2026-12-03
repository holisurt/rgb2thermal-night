"""Build condition-organized Phase 2 human visual-review assets."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
from pathlib import Path
from typing import Any, Iterable

from PIL import Image, ImageDraw, ImageFont

from phase2_common import atomic_write_text, canonical_json


PROJECT_ROOT = Path(__file__).resolve().parent
CONDITION_ORDER = ["day", "night", "indoor", "low_light", "fog_rain"]
MANUAL_FIELDS = [
    "geometry_score_1_5",
    "object_position_score_1_5",
    "thermal_plausibility_score_1_5",
    "contrast_score_1_5",
    "artifact_freedom_score_1_5",
    "hallucination_freedom_score_1_5",
    "non_grayscale_transformation_score_1_5",
    "overall_quality_score_1_5",
    "comments",
]


def _resolve(path: str | Path) -> Path:
    candidate = Path(path)
    return candidate if candidate.is_absolute() else PROJECT_ROOT / candidate


def make_review_pair(
    rgb_path: str | Path,
    thermal_path: str | Path,
    output_path: str | Path,
    sample_label: str,
) -> None:
    with Image.open(rgb_path) as rgb_opened:
        rgb = rgb_opened.convert("RGB").resize((256, 256), Image.Resampling.BILINEAR)
    with Image.open(thermal_path) as thermal_opened:
        thermal = thermal_opened.convert("L").resize((256, 256), Image.Resampling.BILINEAR).convert("RGB")
    canvas = Image.new("RGB", (512, 288), "white")
    canvas.paste(rgb, (0, 32))
    canvas.paste(thermal, (256, 32))
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.load_default()
    draw.text((8, 9), f"{sample_label} | RGB", fill="black", font=font)
    draw.text((264, 9), "Generated TIR", fill="black", font=font)
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(destination, format="PNG", optimize=False)


def create_contact_sheet(
    pair_paths: Iterable[str | Path],
    output_path: str | Path,
    columns: int = 3,
    thumbnail_size: tuple[int, int] = (384, 216),
) -> None:
    paths = [Path(path) for path in pair_paths]
    if not paths:
        raise ValueError("contact sheet requires at least one image")
    rows = (len(paths) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * thumbnail_size[0], rows * thumbnail_size[1]), (235, 235, 235))
    for index, path in enumerate(paths):
        with Image.open(path) as opened:
            thumbnail = opened.convert("RGB").resize(thumbnail_size, Image.Resampling.LANCZOS)
        left = (index % columns) * thumbnail_size[0]
        top = (index // columns) * thumbnail_size[1]
        sheet.paste(thumbnail, (left, top))
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(destination, format="PNG", optimize=False)


def build_review_package(
    manifest_path: str | Path,
    selection_path: str | Path,
    predictions_root: str | Path,
    output_root: str | Path,
) -> dict[str, Path]:
    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    selection = json.loads(Path(selection_path).read_text(encoding="utf-8"))
    predictions = Path(predictions_root)
    output = Path(output_root)
    source_by_id = {row["sample_id"]: row for row in manifest["samples"]}
    records: list[dict[str, Any]] = []
    pair_paths_by_condition: dict[str, list[Path]] = {}

    for selected in selection["records"]:
        sample_id = selected["sample_id"]
        if sample_id not in source_by_id:
            raise ValueError(f"selection sample missing from manifest: {sample_id}")
        source = source_by_id[sample_id]
        condition = source["condition"]
        rgb_source = _resolve(source["preprocessed_relative_path"])
        thermal_source = predictions / condition / f"{sample_id}.png"
        if not thermal_source.is_file():
            raise FileNotFoundError(f"missing prediction: {thermal_source}")
        if not rgb_source.is_file():
            raise FileNotFoundError(f"missing preprocessed RGB: {rgb_source}")

        sample_dir = output / "review_pairs" / condition / sample_id
        sample_dir.mkdir(parents=True, exist_ok=True)
        rgb_destination = sample_dir / "rgb.png"
        thermal_destination = sample_dir / "generated_tir.png"
        pair_destination = sample_dir / "rgb_generated_pair.png"
        shutil.copy2(rgb_source, rgb_destination)
        shutil.copy2(thermal_source, thermal_destination)
        make_review_pair(rgb_destination, thermal_destination, pair_destination, sample_id)
        pair_paths_by_condition.setdefault(condition, []).append(pair_destination)
        records.append(
            {
                **source,
                **selected,
                "review_rgb_path": rgb_destination.as_posix(),
                "review_thermal_path": thermal_destination.as_posix(),
                "review_pair_path": pair_destination.as_posix(),
            }
        )

    contact_dir = output / "contact_sheets"
    all_pairs: list[Path] = []
    for condition in CONDITION_ORDER:
        condition_pairs = sorted(pair_paths_by_condition.get(condition, []))
        if condition_pairs:
            create_contact_sheet(condition_pairs, contact_dir / f"{condition}.png")
            all_pairs.extend(condition_pairs)
    if all_pairs:
        create_contact_sheet(all_pairs, contact_dir / "all_conditions.png")

    review_manifest_path = output / "phase2_human_review_manifest.json"
    review_csv_path = output / "phase2_human_review_template.csv"
    attribution_path = output / "ATTRIBUTION.csv"
    atomic_write_text(
        review_manifest_path,
        canonical_json(
            {
                "track": "phase2a_unpaired_human_verification",
                "diagnostic_scope": "heuristic_nonsemantic",
                "total_samples": len(records),
                "records": records,
            }
        ),
    )

    csv_fields = [
        "sample_id",
        "condition",
        "selection_stratum",
        "selection_reason",
        "review_pair_path",
        *MANUAL_FIELDS,
    ]
    with review_csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=csv_fields, extrasaction="ignore")
        writer.writeheader()
        for record in records:
            writer.writerow({**record, **{field: "" for field in MANUAL_FIELDS}})

    attribution_fields = [
        "sample_id",
        "condition",
        "author",
        "license",
        "license_url",
        "commons_page_url",
        "direct_url",
        "original_filename",
    ]
    with attribution_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=attribution_fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(records)

    blinded_root = output / "blinded_pass1"
    blinded_pairs = blinded_root / "pairs"
    blinded_records: list[dict[str, Any]] = []
    for index, record in enumerate(sorted(records, key=lambda row: str(row["sample_id"])), start=1):
        presentation_id = f"P2R_{index:04d}"
        pair_path = blinded_pairs / f"{presentation_id}.png"
        make_review_pair(
            record["review_rgb_path"],
            record["review_thermal_path"],
            pair_path,
            presentation_id,
        )
        order_key = hashlib.sha256(
            f"20260926{record['sample_id']}{presentation_id}".encode("utf-8")
        ).hexdigest()
        blinded_records.append(
            {
                "presentation_id": presentation_id,
                "sample_id": record["sample_id"],
                "condition": record["condition"],
                "presentation_order_key": order_key,
                "blinded_pair_path": pair_path.as_posix(),
            }
        )
    blinded_records.sort(key=lambda row: row["presentation_order_key"])
    blinded_sheet = blinded_root / "randomized_contact_sheet.png"
    if blinded_records:
        create_contact_sheet(
            [row["blinded_pair_path"] for row in blinded_records],
            blinded_sheet,
        )
    blinding_key_path = blinded_root / "phase2_human_review_blinding_key.json"
    atomic_write_text(
        blinding_key_path,
        canonical_json(
            {
                "blinding_seed": "20260926",
                "warning": "Operator key: do not provide to a rater before Pass 1 is locked.",
                "records": blinded_records,
            }
        ),
    )
    blinded_csv_path = blinded_root / "phase2_human_review_blinded_template.csv"
    blinded_fields = [
        "rater_id",
        "presentation_id",
        "rating_timestamp_utc",
        *MANUAL_FIELDS[:-1],
        "failure_tags",
        "comments",
    ]
    with blinded_csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=blinded_fields)
        writer.writeheader()
        for record in blinded_records:
            writer.writerow(
                {
                    "rater_id": "",
                    "presentation_id": record["presentation_id"],
                    "rating_timestamp_utc": "",
                    **{field: "" for field in MANUAL_FIELDS},
                    "failure_tags": "",
                }
            )

    condition_csv_path = output / "phase2_condition_consistency_template.csv"
    with condition_csv_path.open("w", encoding="utf-8", newline="") as handle:
        fields = [
            "rater_id",
            "condition",
            "cross_condition_consistency_score_1_5",
            "comments",
        ]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for condition in CONDITION_ORDER:
            writer.writerow(
                {
                    "rater_id": "",
                    "condition": condition,
                    "cross_condition_consistency_score_1_5": "",
                    "comments": "",
                }
            )
    return {
        "manifest": review_manifest_path,
        "csv": review_csv_path,
        "attribution": attribution_path,
        "review_pairs": output / "review_pairs",
        "contact_sheets": contact_dir,
        "blinded_csv": blinded_csv_path,
        "blinding_key": blinding_key_path,
        "blinded_contact_sheet": blinded_sheet,
        "condition_csv": condition_csv_path,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--selection", required=True)
    parser.add_argument("--predictions-dir", required=True)
    parser.add_argument("--output-root", required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    outputs = build_review_package(
        args.manifest,
        args.selection,
        args.predictions_dir,
        args.output_root,
    )
    for name, path in outputs.items():
        print(f"{name}: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
