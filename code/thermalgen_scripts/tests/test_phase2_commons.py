import copy
import io
import json
import unittest
from email.message import Message
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlparse

from phase2_common import load_protocol
from phase2_commons import (
    CommonsClient,
    metadata_eligibility,
    normalize_commons_record,
    ordered_unique_candidates,
)


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = Path(__file__).resolve().parent / "fixtures"
PROTOCOL = load_protocol(ROOT / "configs" / "phase2_wikimedia.yml")


def load_page():
    payload = json.loads((FIXTURES / "commons_imageinfo.json").read_text(encoding="utf-8"))
    return payload["query"]["pages"][0]


def day_context():
    return {
        "condition": "day",
        "condition_order": 0,
        "query": "daytime urban street",
        "query_order": 0,
        "scene_bucket": "urban_street",
        "search_rank": 0,
        "snapshot_sha256": "a" * 64,
    }


class FakeResponse:
    def __init__(self, payload):
        self.payload = json.dumps(payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def read(self):
        return self.payload


def retryable_error(code, retry_after=None):
    headers = Message()
    if retry_after is not None:
        headers["Retry-After"] = str(retry_after)
    return HTTPError("https://commons.wikimedia.org/w/api.php", code, "retry", headers, io.BytesIO())


class CommonsTransportTests(unittest.TestCase):
    def test_retry_after_is_honored_before_retrying_429(self):
        calls = []
        sleeps = []

        def opener(request, timeout):
            calls.append(request)
            if len(calls) == 1:
                raise retryable_error(429, retry_after=7)
            return FakeResponse({"query": {"search": []}})

        client = CommonsClient(
            "https://commons.wikimedia.org/w/api.php",
            "RGB2Thermal/2.0 (mailto:research@example.org)",
            opener=opener,
            sleep=sleeps.append,
            min_interval_seconds=0,
        )
        payload = client.search("daylight road", 10)

        self.assertEqual(payload, {"query": {"search": []}})
        self.assertEqual(sleeps, [7.0])
        self.assertEqual(len(calls), 2)

    def test_exponential_backoff_is_used_when_retry_after_is_absent(self):
        attempts = 0
        sleeps = []

        def opener(request, timeout):
            nonlocal attempts
            attempts += 1
            if attempts < 3:
                raise retryable_error(503)
            return FakeResponse({"query": {"search": []}})

        client = CommonsClient(
            "https://commons.wikimedia.org/w/api.php",
            "RGB2Thermal/2.0 (mailto:research@example.org)",
            opener=opener,
            sleep=sleeps.append,
            min_interval_seconds=0,
            backoff_initial_seconds=2,
            max_retries=3,
        )
        client.search("daylight road", 10)

        self.assertEqual(sleeps, [2.0, 4.0])
        self.assertEqual(attempts, 3)

    def test_requests_are_paced_and_send_both_user_agent_headers(self):
        requests = []
        now = [100.0]

        def sleep(seconds):
            now[0] += seconds

        def opener(request, timeout):
            requests.append(request)
            return FakeResponse({"query": {"search": []}})

        user_agent = "RGB2Thermal/2.0 (mailto:research@example.org)"
        client = CommonsClient(
            "https://commons.wikimedia.org/w/api.php",
            user_agent,
            opener=opener,
            sleep=sleep,
            clock=lambda: now[0],
            min_interval_seconds=3,
        )
        client.search("one", 10)
        client.search("two", 10)

        self.assertEqual(now[0], 103.0)
        self.assertEqual(requests[0].get_header("User-agent"), user_agent)
        self.assertEqual(requests[0].get_header("Api-user-agent"), user_agent)

    def test_image_info_deduplicates_titles_before_metadata_request(self):
        captured = []

        def opener(request, timeout):
            captured.append(parse_qs(urlparse(request.full_url).query))
            return FakeResponse({"query": {"pages": []}})

        client = CommonsClient(
            "https://commons.wikimedia.org/w/api.php",
            "RGB2Thermal/2.0 (mailto:research@example.org)",
            opener=opener,
            min_interval_seconds=0,
        )
        client.image_info(["File:A.jpg", "File:A.jpg", "File:B.jpg"])

        self.assertEqual(captured[0]["titles"], ["File:A.jpg|File:B.jpg"])


class CommonsMetadataTests(unittest.TestCase):
    def test_normalization_preserves_urls_author_license_and_resolution(self):
        record = normalize_commons_record(load_page(), day_context())

        self.assertEqual(record["pageid"], 101)
        self.assertEqual(record["author"], "Jane Doe")
        self.assertEqual(record["license"], "CC BY-SA 4.0")
        self.assertEqual(record["license_url"], "https://creativecommons.org/licenses/by-sa/4.0/")
        self.assertEqual(record["original_width"], 2400)
        self.assertEqual(record["original_height"], 1600)
        self.assertEqual(record["original_filename"], "Daylight street.jpg")
        self.assertEqual(record["direct_url"], "https://upload.wikimedia.org/original/daylight.jpg")
        self.assertEqual(record["download_url"], "https://upload.wikimedia.org/thumb/daylight-1600.jpg")
        self.assertEqual(record["commons_page_url"], "https://commons.wikimedia.org/wiki/File:Daylight_street.jpg")
        self.assertEqual(record["search_query"], "daytime urban street")

    def test_eligible_record_passes_explicit_license_photo_and_condition_gates(self):
        record = normalize_commons_record(load_page(), day_context())
        result = metadata_eligibility(record, PROTOCOL)

        self.assertTrue(result["eligible"])
        self.assertEqual(result["reasons"], [])
        self.assertIn("daytime", result["condition_evidence_terms"])

    def test_missing_author_or_license_fails_closed(self):
        page = load_page()
        del page["imageinfo"][0]["extmetadata"]["Artist"]
        del page["imageinfo"][0]["extmetadata"]["LicenseShortName"]
        record = normalize_commons_record(page, day_context())

        result = metadata_eligibility(record, PROTOCOL)

        self.assertFalse(result["eligible"])
        self.assertIn("missing_author", result["reasons"])
        self.assertIn("license_not_whitelisted", result["reasons"])

    def test_thermal_or_non_photographic_metadata_is_rejected(self):
        for description, expected in [
            ("Infrared thermal image of a street", "excluded_metadata:infrared"),
            ("Computer rendered illustration of a street", "excluded_metadata:illustration"),
        ]:
            with self.subTest(description=description):
                page = load_page()
                page["imageinfo"][0]["extmetadata"]["ImageDescription"]["value"] = description
                record = normalize_commons_record(page, day_context())
                result = metadata_eligibility(record, PROTOCOL)
                self.assertFalse(result["eligible"])
                self.assertIn(expected, result["reasons"])

    def test_resolution_mime_and_condition_conflicts_are_rejected(self):
        page = load_page()
        info = page["imageinfo"][0]
        info["width"] = 800
        info["height"] = 600
        info["mime"] = "image/png"
        info["extmetadata"]["ImageDescription"]["value"] = "An indoor room at night"
        record = normalize_commons_record(page, day_context())

        result = metadata_eligibility(record, PROTOCOL)

        self.assertFalse(result["eligible"])
        self.assertIn("resolution_below_minimum", result["reasons"])
        self.assertIn("not_jpeg_photo", result["reasons"])
        self.assertIn("condition_conflict:night", result["reasons"])

    def test_candidates_keep_first_query_and_use_stable_page_order(self):
        records = [
            {"pageid": 9, "title": "File:Z.jpg", "condition_order": 0, "query_order": 1, "search_rank": 0},
            {"pageid": 2, "title": "File:B.jpg", "condition_order": 0, "query_order": 0, "search_rank": 5},
            {"pageid": 9, "title": "File:Z.jpg", "condition_order": 0, "query_order": 2, "search_rank": 0},
            {"pageid": 1, "title": "File:A.jpg", "condition_order": 1, "query_order": 0, "search_rank": 0},
        ]

        ordered = ordered_unique_candidates(records)

        self.assertEqual([(row["pageid"], row["query_order"]) for row in ordered], [(2, 0), (9, 1), (1, 0)])


if __name__ == "__main__":
    unittest.main()
