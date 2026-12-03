"""Wikimedia Commons API and fail-closed metadata validation for Phase 2."""

from __future__ import annotations

import html
import json
import re
import time
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from typing import Any, Callable, Iterable
from urllib.error import HTTPError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen


class _TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        self.parts.append(data)


def clean_html(value: Any) -> str:
    parser = _TextExtractor()
    parser.feed(html.unescape(str(value or "")))
    return " ".join("".join(parser.parts).split())


def _metadata_value(metadata: dict[str, Any], key: str) -> str:
    raw = metadata.get(key, "")
    if isinstance(raw, dict):
        raw = raw.get("value", "")
    return clean_html(raw)


def _contains_term(text: str, term: str) -> bool:
    normalized_text = " ".join(text.casefold().replace("_", " ").split())
    normalized_term = " ".join(term.casefold().replace("_", " ").split())
    pattern = rf"(?<![\w]){re.escape(normalized_term)}(?![\w])"
    return re.search(pattern, normalized_text) is not None


class CommonsClient:
    def __init__(
        self,
        endpoint: str,
        user_agent: str,
        timeout_seconds: float = 60.0,
        *,
        min_interval_seconds: float = 3.0,
        max_retries: int = 6,
        backoff_initial_seconds: float = 5.0,
        backoff_max_seconds: float = 120.0,
        opener: Callable[..., Any] = urlopen,
        sleep: Callable[[float], None] = time.sleep,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self.endpoint = endpoint
        self.user_agent = user_agent
        self.timeout_seconds = timeout_seconds
        self.min_interval_seconds = float(min_interval_seconds)
        self.max_retries = int(max_retries)
        self.backoff_initial_seconds = float(backoff_initial_seconds)
        self.backoff_max_seconds = float(backoff_max_seconds)
        self._opener = opener
        self._sleep = sleep
        self._clock = clock
        self._last_request_started: float | None = None

    def _pace_request(self) -> None:
        now = self._clock()
        if self._last_request_started is not None:
            remaining = self.min_interval_seconds - (now - self._last_request_started)
            if remaining > 0:
                self._sleep(remaining)
                now = self._clock()
        self._last_request_started = now

    @staticmethod
    def _retry_after_seconds(error: HTTPError) -> float | None:
        value = error.headers.get("Retry-After") if error.headers else None
        if not value:
            return None
        try:
            return max(0.0, float(value))
        except ValueError:
            try:
                retry_at = parsedate_to_datetime(value)
                if retry_at.tzinfo is None:
                    retry_at = retry_at.replace(tzinfo=timezone.utc)
                return max(0.0, (retry_at - datetime.now(timezone.utc)).total_seconds())
            except (TypeError, ValueError, OverflowError):
                return None

    def _backoff_seconds(self, retry_index: int) -> float:
        return min(
            self.backoff_initial_seconds * (2**retry_index),
            self.backoff_max_seconds,
        )

    def _open_response(self, request: Request) -> Any:
        retry_index = 0
        while True:
            self._pace_request()
            try:
                return self._opener(request, timeout=self.timeout_seconds)
            except HTTPError as error:
                if error.code not in {429, 503} or retry_index >= self.max_retries:
                    raise
                retry_after = self._retry_after_seconds(error)
                delay = retry_after if retry_after is not None else self._backoff_seconds(retry_index)
                self._sleep(delay)
                retry_index += 1

    def _request(self, parameters: dict[str, Any]) -> dict[str, Any]:
        query = urlencode({**parameters, "format": "json", "formatversion": 2, "maxlag": 5})
        request = Request(
            f"{self.endpoint}?{query}",
            headers={
                "User-Agent": self.user_agent,
                "Api-User-Agent": self.user_agent,
                "Accept": "application/json",
            },
        )
        with self._open_response(request) as response:
            return json.loads(response.read().decode("utf-8"))

    def open_download(self, url: str) -> Any:
        request = Request(
            url,
            headers={
                "User-Agent": self.user_agent,
                "Api-User-Agent": self.user_agent,
                "Accept": "image/jpeg,image/*;q=0.8",
            },
        )
        return self._open_response(request)

    def search(self, query: str, limit: int) -> dict[str, Any]:
        search_query = query if "filetype:" in query.casefold() else f"{query} filetype:bitmap"
        return self._request(
            {
                "action": "query",
                "list": "search",
                "srsearch": search_query,
                "srnamespace": 6,
                "srlimit": min(int(limit), 500),
                "srprop": "size|wordcount|timestamp",
            }
        )

    def image_info(self, titles: Iterable[str], thumb_width: int = 1600) -> dict[str, Any]:
        title_list = list(dict.fromkeys(titles))
        if not title_list or len(title_list) > 50:
            raise ValueError("image_info requires between 1 and 50 titles")
        return self._request(
            {
                "action": "query",
                "prop": "imageinfo",
                "titles": "|".join(title_list),
                "iiprop": "url|size|mime|mediatype|sha1|timestamp|extmetadata|user",
                "iiurlwidth": int(thumb_width),
                "iiextmetadatalanguage": "en",
            }
        )


def normalize_commons_record(page: dict[str, Any], context: dict[str, Any]) -> dict[str, Any]:
    image_info = (page.get("imageinfo") or [{}])[0]
    metadata = image_info.get("extmetadata") or {}
    title = str(page.get("title", ""))
    original_filename = title.removeprefix("File:")
    page_path = quote(title.replace(" ", "_"), safe=":()_,-.")
    author = _metadata_value(metadata, "Artist")

    normalized_context = dict(context)
    if "search_query" not in normalized_context and "query" in normalized_context:
        normalized_context["search_query"] = normalized_context.pop("query")

    record = {
        **normalized_context,
        "pageid": int(page.get("pageid", 0)),
        "title": title,
        "original_filename": original_filename,
        "commons_page_url": image_info.get("descriptionurl")
        or f"https://commons.wikimedia.org/wiki/{page_path}",
        "direct_url": image_info.get("url"),
        "download_url": image_info.get("thumburl") or image_info.get("url"),
        "author": author,
        "license": _metadata_value(metadata, "LicenseShortName"),
        "license_url": _metadata_value(metadata, "LicenseUrl") or None,
        "usage_terms": _metadata_value(metadata, "UsageTerms") or None,
        "attribution_required": _metadata_value(metadata, "AttributionRequired").casefold()
        in {"true", "yes", "1"},
        "description": _metadata_value(metadata, "ImageDescription"),
        "categories": _metadata_value(metadata, "Categories"),
        "original_width": int(image_info.get("width", 0)),
        "original_height": int(image_info.get("height", 0)),
        "download_width": int(image_info.get("thumbwidth", image_info.get("width", 0))),
        "download_height": int(image_info.get("thumbheight", image_info.get("height", 0))),
        "mime": image_info.get("mime"),
        "media_type": image_info.get("mediatype"),
        "commons_sha1": image_info.get("sha1"),
        "commons_timestamp": image_info.get("timestamp"),
        "raw_extmetadata": metadata,
    }
    return record


def metadata_eligibility(record: dict[str, Any], protocol: dict[str, Any]) -> dict[str, Any]:
    reasons: list[str] = []
    evidence = " ".join(
        str(record.get(key) or "")
        for key in ("title", "description", "categories", "search_query")
    )

    if not str(record.get("author") or "").strip():
        reasons.append("missing_author")
    if record.get("license") not in set(protocol["license_whitelist"]):
        reasons.append("license_not_whitelisted")

    width = int(record.get("original_width") or 0)
    height = int(record.get("original_height") or 0)
    if min(width, height) < int(protocol["minimum_short_side"]) or max(width, height) < int(
        protocol["minimum_long_side"]
    ):
        reasons.append("resolution_below_minimum")
    if record.get("mime") != "image/jpeg" or record.get("media_type") != "BITMAP":
        reasons.append("not_jpeg_photo")

    for term in protocol.get("metadata_exclusion_terms", []):
        if _contains_term(evidence, str(term)):
            reasons.append(f"excluded_metadata:{term}")

    condition_name = str(record.get("condition"))
    condition = protocol["conditions"][condition_name]
    positive_terms = [
        str(term) for term in condition.get("positive_terms", []) if _contains_term(evidence, str(term))
    ]
    if not positive_terms:
        reasons.append("missing_condition_evidence")
    for term in condition.get("negative_terms", []):
        if _contains_term(evidence, str(term)):
            reasons.append(f"condition_conflict:{term}")

    return {
        "eligible": not reasons,
        "reasons": list(dict.fromkeys(reasons)),
        "condition_evidence_terms": positive_terms,
    }


def ordered_unique_candidates(records: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    first_by_identity: dict[tuple[int, str], dict[str, Any]] = {}
    for record in records:
        identity = (int(record["pageid"]), str(record["title"]))
        first_by_identity.setdefault(identity, record)
    return sorted(
        first_by_identity.values(),
        key=lambda record: (
            int(record["condition_order"]),
            int(record["query_order"]),
            int(record["pageid"]),
            str(record["title"]).casefold(),
        ),
    )
