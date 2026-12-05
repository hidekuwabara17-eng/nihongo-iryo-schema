#!/usr/bin/env python3
"""Validate Nihongo Iryo Map listing JSON (stdlib only).

Usage:
  python3 scripts/validate_listings.py samples/listings.sample.json
  python3 scripts/validate_listings.py path/to/listings.json
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path

TYPES = {
    "doctor",
    "other_clinician",
    "dental",
    "hospital",
    "japan_desk",
    "pharmacy",
    "psychology",
    "physio",
    "acupuncture",
    "massage",
    "chiropractic",
    "midwife",
    "naturopathy",
}
PROFESSIONS = {
    "doctor",
    "dentist",
    "interpreter",
    "other",
    "acupuncturist",
    "psychologist",
    "physiotherapist",
    "pharmacist",
}
SUPPORT = {
    "staff",
    "interpreter",
    "both",
    "japanese_national",
    "welcome_stated",
    "",
}
GEO = {"building", "address", "street", "city", "none"}
REQUIRED = (
    "id",
    "name_ja",
    "name_en",
    "types",
    "country",
    "country_ja",
    "region",
    "region_ja",
    "city",
    "city_ja",
    "address",
    "website",
    "languages",
    "language_support",
    "notes_ja",
    "notes_en",
    "source_name",
    "source_url",
    "last_checked",
    "lat",
    "lng",
    "geo_precision",
)
OPTIONAL = {
    "professions",
    "phone",
    "instagram",
    "whatsapp",
    "line",
}
ID_RE = re.compile(r"^[a-z]{2}(-[a-z0-9]+)+$")
CC_RE = re.compile(r"^[A-Z]{2}$")
LANG_RE = re.compile(r"^[a-z]{2}$")
DATE_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
URL_RE = re.compile(r"^https?://\S+$", re.I)
# Editorial wording that must not appear in listing notes (live site rule).
BANNED_NOTE = ("監修",)


def err(path: str, msg: str, errors: list[str]) -> None:
    errors.append(f"{path}: {msg}")


def check_date(value: str, path: str, errors: list[str]) -> None:
    m = DATE_RE.match(value or "")
    if not m:
        err(path, f"last_checked must be YYYY-MM-DD, got {value!r}", errors)
        return
    try:
        date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        err(path, f"last_checked is not a real date: {value!r}", errors)


def check_listing(item: object, idx: int, errors: list[str]) -> str | None:
    path = f"[{idx}]"
    if not isinstance(item, dict):
        err(path, "listing must be an object", errors)
        return None
    ident = item.get("id") or path
    path = str(ident)

    unknown = set(item) - set(REQUIRED) - OPTIONAL
    if unknown:
        err(path, f"unknown or non-public field(s): {sorted(unknown)}", errors)

    for key in REQUIRED:
        if key not in item:
            err(path, f"missing required field {key}", errors)

    if "id" in item and not (isinstance(item["id"], str) and ID_RE.match(item["id"])):
        err(path, f"id is not a lowercase slug: {item.get('id')!r}", errors)

    if "country" in item and not (isinstance(item["country"], str) and CC_RE.match(item["country"])):
        err(path, f"country must be ISO 3166-1 alpha-2: {item.get('country')!r}", errors)

    types = item.get("types")
    if not isinstance(types, list) or not types:
        err(path, "types must be a non-empty array", errors)
    else:
        if len(types) != len(set(types)):
            err(path, "types must not contain duplicates", errors)
        for t in types:
            if t not in TYPES:
                err(path, f"unknown type {t!r}", errors)

    if "professions" in item:
        profs = item["professions"]
        if not isinstance(profs, list):
            err(path, "professions must be an array", errors)
        else:
            if len(profs) != len(set(profs)):
                err(path, "professions must not contain duplicates", errors)
            for p in profs:
                if p not in PROFESSIONS:
                    err(path, f"unknown profession {p!r}", errors)

    langs = item.get("languages")
    if langs is not None:
        if not isinstance(langs, list) or any(
            not isinstance(x, str) or not LANG_RE.match(x) for x in langs
        ):
            err(path, "languages must be an array of ISO 639-1 codes", errors)

    if "language_support" in item and item["language_support"] not in SUPPORT:
        err(path, f"invalid language_support {item['language_support']!r}", errors)

    if "geo_precision" in item and item["geo_precision"] not in GEO:
        err(path, f"invalid geo_precision {item['geo_precision']!r}", errors)

    for url_key in ("website", "source_url", "instagram", "whatsapp", "line"):
        if url_key in item and item[url_key]:
            if not (isinstance(item[url_key], str) and URL_RE.match(item[url_key])):
                err(path, f"{url_key} must be an http(s) URL", errors)

    if "last_checked" in item and isinstance(item["last_checked"], str):
        check_date(item["last_checked"], path, errors)

    for coord, lo, hi in (("lat", -90, 90), ("lng", -180, 180)):
        if coord in item:
            val = item[coord]
            if not isinstance(val, (int, float)) or isinstance(val, bool):
                err(path, f"{coord} must be a number", errors)
            elif not (lo <= float(val) <= hi):
                err(path, f"{coord} out of range: {val}", errors)

    for text_key in ("notes_ja", "notes_en", "name_ja", "name_en"):
        text = item.get(text_key) or ""
        if not isinstance(text, str):
            err(path, f"{text_key} must be a string", errors)
            continue
        for needle in BANNED_NOTE:
            if needle in text:
                err(path, f"{text_key} contains banned wording {needle!r}", errors)

    for needed in ("name_ja", "name_en", "source_name", "source_url"):
        if needed in item and isinstance(item[needed], str) and not item[needed].strip():
            err(path, f"{needed} must not be empty", errors)

    return item.get("id") if isinstance(item.get("id"), str) else None


def validate(path: Path) -> int:
    errors: list[str] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"{path}: cannot read JSON ({exc})", file=sys.stderr)
        return 1
    if not isinstance(data, list):
        print(f"{path}: top level must be an array of listings", file=sys.stderr)
        return 1
    if not data:
        print(f"{path}: no listings", file=sys.stderr)
        return 1

    seen: set[str] = set()
    for i, item in enumerate(data):
        ident = check_listing(item, i, errors)
        if ident:
            if ident in seen:
                errors.append(f"{ident}: duplicate id")
            seen.add(ident)

    if errors:
        print(f"{path}: {len(data)} listing(s), {len(errors)} error(s)")
        for line in errors:
            print(f"  - {line}", file=sys.stderr)
        return 1
    print(f"{path}: {len(data)} listing(s) ok")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] in {"-h", "--help"}:
        print(__doc__.strip(), file=sys.stderr if len(argv) != 2 else sys.stdout)
        return 0 if len(argv) == 2 else 2
    target = Path(argv[1])
    if not target.is_file():
        print(f"{target}: file not found", file=sys.stderr)
        return 1
    return validate(target)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
