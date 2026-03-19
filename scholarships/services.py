import hashlib
import json
import xml.etree.ElementTree as ElementTree
from datetime import date
from pathlib import Path
from typing import Any, Dict, Iterable, List

from django.conf import settings
from django.utils import timezone

try:
    import requests
except ImportError:  # pragma: no cover - optional dependency
    requests = None

from .models import Scholarship, Source, SourceSnapshot

DATA_PATH = Path(__file__).resolve().parent / "data" / "scholarships.json"
NORMALIZED_FIELDS = [
    "external_id",
    "title",
    "provider",
    "country",
    "level",
    "field_of_study",
    "amount",
    "deadline",
    "url",
    "description",
]


def _parse_date(value: str | None) -> date | None:
    if not value:
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def _normalize(value: str | None) -> str:
    return (value or "").strip().lower()


def _load_fallback_data() -> List[Dict[str, Any]]:
    source_url = getattr(settings, "SCHOLARSHIP_SOURCE_URL", "").strip()
    if source_url and requests:
        response = requests.get(source_url, timeout=10)
        response.raise_for_status()
        return response.json()

    with DATA_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _matches_criteria(entry: Dict[str, Any], criteria: Dict[str, str]) -> bool:
    country = _normalize(criteria.get("country"))
    level = _normalize(criteria.get("level"))
    field_of_study = _normalize(criteria.get("field_of_study"))

    if country and _normalize(entry.get("country")) != country:
        return False
    if level and _normalize(entry.get("level")) != level:
        return False
    if field_of_study and _normalize(entry.get("field_of_study")) != field_of_study:
        return False
    return True


def _source_id(entry: Dict[str, Any], source: Source | None) -> str:
    raw_id = entry.get("external_id") or entry.get("source_id") or entry.get("id")
    if raw_id:
        if source:
            return f"{source.id}:{raw_id}"
        return str(raw_id)
    fingerprint = "|".join(
        [
            _normalize(entry.get("title")),
            _normalize(entry.get("provider")),
            _normalize(entry.get("country")),
            _normalize(entry.get("level")),
            _normalize(entry.get("field_of_study")),
            str(entry.get("deadline") or ""),
        ]
    )
    if source:
        fingerprint = f"{source.id}|{fingerprint}"
    return hashlib.sha256(fingerprint.encode("utf-8")).hexdigest()[:24]


def _normalize_entry(entry: Dict[str, Any], field_map: Dict[str, str]) -> Dict[str, Any]:
    normalized: Dict[str, Any] = {}
    for key in NORMALIZED_FIELDS:
        source_key = field_map.get(key, key)
        normalized[key] = entry.get(source_key, "")
    return normalized


def _parse_json_list(raw_body: str) -> List[Dict[str, Any]]:
    payload = json.loads(raw_body)
    if not isinstance(payload, list):
        raise ValueError("Expected JSON list")
    return payload


def _strip_tags(value: str) -> str:
    if "<" not in value:
        return value
    text = []
    in_tag = False
    for char in value:
        if char == "<":
            in_tag = True
            continue
        if char == ">":
            in_tag = False
            continue
        if not in_tag:
            text.append(char)
    return "".join(text).strip()


def _text(node: ElementTree.Element | None) -> str:
    if node is None or node.text is None:
        return ""
    return node.text.strip()


def _first_child_text(parent: ElementTree.Element, names: List[str]) -> str:
    for name in names:
        node = parent.find(name)
        if node is not None and node.text:
            return node.text.strip()
    return ""


def _parse_rss_entries(raw_body: str, source: Source) -> List[Dict[str, Any]]:
    root = ElementTree.fromstring(raw_body)
    entries: List[Dict[str, Any]] = []

    channel = root.find("channel")
    if channel is None and root.tag.endswith("feed"):
        feed_title = _first_child_text(root, ["{http://www.w3.org/2005/Atom}title", "title"])
        for entry in root.findall("{http://www.w3.org/2005/Atom}entry"):
            title = _first_child_text(entry, ["{http://www.w3.org/2005/Atom}title", "title"])
            link_node = entry.find("{http://www.w3.org/2005/Atom}link")
            link = link_node.get("href", "").strip() if link_node is not None else ""
            summary = _first_child_text(
                entry,
                ["{http://www.w3.org/2005/Atom}summary", "{http://www.w3.org/2005/Atom}content", "summary"],
            )
            updated = _first_child_text(entry, ["{http://www.w3.org/2005/Atom}updated", "updated"])
            external_id = _first_child_text(entry, ["{http://www.w3.org/2005/Atom}id", "id"]) or link
            entries.append(
                {
                    "external_id": external_id,
                    "title": title,
                    "provider": feed_title or source.name,
                    "country": "",
                    "level": "",
                    "field_of_study": "",
                    "amount": "",
                    "deadline": "",
                    "url": link,
                    "description": _strip_tags(summary),
                    "published_at": updated,
                }
            )
        return entries

    if channel is None:
        raise ValueError("Unsupported RSS format")

    feed_title = _first_child_text(channel, ["title"])
    for item in channel.findall("item"):
        title = _first_child_text(item, ["title"])
        link = _first_child_text(item, ["link"])
        description = _first_child_text(item, ["description"])
        guid = _first_child_text(item, ["guid"])
        pub_date = _first_child_text(item, ["pubDate"])
        entries.append(
            {
                "external_id": guid or link,
                "title": title,
                "provider": feed_title or source.name,
                "country": "",
                "level": "",
                "field_of_study": "",
                "amount": "",
                "deadline": "",
                "url": link,
                "description": _strip_tags(description),
                "published_at": pub_date,
            }
        )
    return entries


def _fetch_source_payload(source: Source) -> tuple[str, str]:
    if source.source_type in {"json_url", "rss"}:
        if not requests:
            raise RuntimeError("requests is not installed")
        response = requests.get(source.location, timeout=15)
        response.raise_for_status()
        return response.text, response.headers.get("Content-Type", "")

    if source.source_type == "local_file":
        path = Path(source.location)
        if not path.is_absolute():
            path = settings.BASE_DIR / path
        return path.read_text(encoding="utf-8"), "application/json"

    raise ValueError(f"Unsupported source type: {source.source_type}")


def _parse_payload(source: Source, raw_body: str) -> List[Dict[str, Any]]:
    if source.parser_name == "rss_v1":
        return _parse_rss_entries(raw_body, source)
    if source.parser_name == "json_list_v1":
        return _parse_json_list(raw_body)
    raise ValueError(f"Unsupported parser: {source.parser_name}")


def fetch_entries_for_source(source: Source) -> List[Dict[str, Any]]:
    fetched_at = timezone.now()
    try:
        raw_body, content_type = _fetch_source_payload(source)
        payload = _parse_payload(source, raw_body)
        SourceSnapshot.objects.create(
            source=source,
            fetched_at=fetched_at,
            status="success",
            content_type=content_type,
            raw_body=raw_body,
        )
        source.last_fetched_at = fetched_at
        source.last_success_at = fetched_at
        source.last_error = ""
        source.save(update_fields=["last_fetched_at", "last_success_at", "last_error"])
        return [_normalize_entry(entry, source.field_map or {}) for entry in payload]
    except Exception as exc:  # pragma: no cover - best effort logging
        SourceSnapshot.objects.create(
            source=source,
            fetched_at=fetched_at,
            status="error",
            error_message=str(exc),
        )
        source.last_fetched_at = fetched_at
        source.last_error = str(exc)
        source.save(update_fields=["last_fetched_at", "last_error"])
        return []


def _sync_entries(entries: List[Dict[str, Any]], criteria: Dict[str, str], source: Source | None) -> List[Scholarship]:
    updated: List[Scholarship] = []
    for entry in entries:
        if not _matches_criteria(entry, criteria):
            continue
        source_id = _source_id(entry, source)
        defaults = {
            "source": source,
            "title": entry.get("title", ""),
            "provider": entry.get("provider", ""),
            "country": entry.get("country", ""),
            "level": entry.get("level", ""),
            "field_of_study": entry.get("field_of_study", ""),
            "amount": entry.get("amount", ""),
            "deadline": _parse_date(entry.get("deadline")),
            "url": entry.get("url", ""),
            "description": entry.get("description", ""),
            "last_seen_at": timezone.now(),
        }
        scholarship, _created = Scholarship.objects.update_or_create(
            external_id=source_id,
            defaults=defaults,
        )
        updated.append(scholarship)
    return updated


def sync_normalized_entries(
    entries: List[Dict[str, Any]],
    source: Source | None = None,
    criteria: Dict[str, str] | None = None,
) -> List[Scholarship]:
    criteria = criteria or {}
    return _sync_entries(entries, criteria, source)


def fetch_scholarships(criteria: Dict[str, str]) -> List[Dict[str, Any]]:
    data = _load_fallback_data()
    return [entry for entry in data if _matches_criteria(entry, criteria)]


def sync_scholarships(criteria: Dict[str, str]) -> Iterable[Scholarship]:
    sources = list(Source.objects.filter(active=True))
    if not sources:
        fallback = [_normalize_entry(entry, {}) for entry in _load_fallback_data()]
        return _sync_entries(fallback, criteria, None)

    updated: List[Scholarship] = []
    for source in sources:
        entries = fetch_entries_for_source(source)
        updated.extend(_sync_entries(entries, criteria, source))
    return updated
