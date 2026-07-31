#!/usr/bin/env python3
"""Initialize or validate a private electoral-roll search case without echoing PII."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any


SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = SKILL_ROOT / "assets" / "case-template.json"
PURPOSES = {"self", "family", "authorized_historical_research"}
KINDS = {"search_target", "clue_only_person"}


def _is_nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _is_string_list(value: Any) -> bool:
    return isinstance(value, list) and all(isinstance(item, str) for item in value)


def initialize_case(destination: Path) -> None:
    destination = destination.expanduser().resolve()
    parent_existed = destination.parent.exists()
    destination.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if not parent_existed:
        destination.parent.chmod(0o700)

    payload = TEMPLATE_PATH.read_bytes()
    descriptor = os.open(destination, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(descriptor, "wb") as output:
            output.write(payload)
    except BaseException:
        destination.unlink(missing_ok=True)
        raise
    print("Initialized private case template with owner-only file permissions.")


def _require_mapping(parent: dict[str, Any], key: str, errors: list[str]) -> dict[str, Any]:
    value = parent.get(key)
    if not isinstance(value, dict):
        errors.append(f"{key} must be an object")
        return {}
    return value


def validate_case(path: Path) -> None:
    try:
        case = json.loads(path.expanduser().read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Case file could not be read as UTF-8 JSON: {exc.__class__.__name__}") from None

    if not isinstance(case, dict):
        raise SystemExit("Case file must contain one JSON object.")

    errors: list[str] = []
    if case.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if not _is_nonempty_string(case.get("case_id")):
        errors.append("case_id is required")
    if case.get("purpose") not in PURPOSES:
        errors.append("purpose must be self, family, or authorized_historical_research")

    roll = _require_mapping(case, "roll", errors)
    year = roll.get("year")
    if not isinstance(year, int) or isinstance(year, bool) or not 1800 <= year <= 2200:
        errors.append("roll.year must be an integer from 1800 through 2200")
    languages = roll.get("languages")
    if not _is_string_list(languages) or not any(item.strip() for item in languages):
        errors.append("roll.languages must contain at least one language code")

    scope = _require_mapping(case, "scope", errors)
    scope_lists = (
        "part_numbers",
        "polling_station_names",
        "localities",
        "house_numbers",
        "source_urls",
        "local_pdf_paths",
    )
    for field in scope_lists:
        if field in scope and not isinstance(scope[field], list):
            errors.append(f"scope.{field} must be a list")

    constituency = roll.get("assembly_constituency")
    has_constituency = isinstance(constituency, dict) and any(
        _is_nonempty_string(constituency.get(field)) for field in ("name", "code")
    )
    has_scope_list = any(isinstance(scope.get(field), list) and scope[field] for field in scope_lists)
    has_scope_source = any(
        _is_nonempty_string(scope.get(field))
        for field in ("source_url_template", "manifest_path")
    )
    if not (has_constituency or has_scope_list or has_scope_source):
        errors.append("scope must include a constituency, part/locality boundary, manifest, URL, or local PDF")

    targets = case.get("targets")
    if not isinstance(targets, list) or not targets:
        errors.append("targets must contain at least one person")
        targets = []

    ids: set[str] = set()
    search_target_count = 0
    clue_count = 0
    for index, target in enumerate(targets):
        prefix = f"targets[{index}]"
        if not isinstance(target, dict):
            errors.append(f"{prefix} must be an object")
            continue
        target_id = target.get("id")
        if not _is_nonempty_string(target_id):
            errors.append(f"{prefix}.id is required")
        elif target_id in ids:
            errors.append(f"{prefix}.id must be unique")
        else:
            ids.add(target_id)

        kind = target.get("kind")
        if kind not in KINDS:
            errors.append(f"{prefix}.kind must be search_target or clue_only_person")
        elif kind == "search_target":
            search_target_count += 1
        else:
            clue_count += 1

        names = target.get("names")
        if not isinstance(names, dict):
            errors.append(f"{prefix}.names must be an object")
            continue
        aliases = names.get("latin_aliases", [])
        script_aliases = names.get("source_script_aliases", [])
        if not _is_string_list(aliases):
            errors.append(f"{prefix}.names.latin_aliases must be a string list")
            aliases = []
        if not _is_string_list(script_aliases):
            errors.append(f"{prefix}.names.source_script_aliases must be a string list")
            script_aliases = []
        has_name = _is_nonempty_string(names.get("primary")) or any(
            _is_nonempty_string(value) for value in [*aliases, *script_aliases]
        )
        identifiers = target.get("identifiers", {})
        has_identifier = isinstance(identifiers, dict) and any(
            _is_nonempty_string(value) for value in identifiers.values()
        )
        if kind == "search_target" and not (has_name or has_identifier):
            errors.append(f"{prefix} needs a name alias or exact identifier")

        tolerance = target.get("age_tolerance")
        if not isinstance(tolerance, int) or isinstance(tolerance, bool) or not 0 <= tolerance <= 20:
            errors.append(f"{prefix}.age_tolerance must be an integer from 0 through 20")
        for field in ("birth_year", "age_at_roll"):
            value = target.get(field)
            if value is not None and (not isinstance(value, int) or isinstance(value, bool)):
                errors.append(f"{prefix}.{field} must be an integer or null")

    if search_target_count == 0:
        errors.append("at least one person must have kind search_target")

    retention = _require_mapping(case, "retention", errors)
    for field in (
        "delete_downloads_after_verified_export",
        "delete_index_after_verified_export",
        "preserve_user_supplied_originals",
    ):
        if not isinstance(retention.get(field), bool):
            errors.append(f"retention.{field} must be true or false")
    if retention.get("preserve_user_supplied_originals") is not True:
        errors.append("retention.preserve_user_supplied_originals must remain true")

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        raise SystemExit(1)

    print(
        "Valid private case file: "
        f"{search_target_count} search target(s), {clue_count} clue-only person(s), "
        f"{len(languages)} OCR language(s)."
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Initialize or validate a private historical electoral-roll search case."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    init_parser = commands.add_parser("init", help="Create a private case template.")
    init_parser.add_argument("destination", type=Path)
    validate_parser = commands.add_parser("validate", help="Validate a filled case file.")
    validate_parser.add_argument("case_file", type=Path)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "init":
        initialize_case(args.destination)
    else:
        validate_case(args.case_file)


if __name__ == "__main__":
    main()
