#!/usr/bin/env python3
"""Initialize or validate a private Karnataka 2002 SIR search case."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
from typing import Any
from urllib.parse import unquote, urlsplit


SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = SKILL_ROOT / "assets" / "case-template.json"
SCHEMA_VERSION = 2
CEO_HOST = "ceo.karnataka.gov.in"
PARENT_PAGE = "https://ceo.karnataka.gov.in/voter_list.html"
UPLOADS_BASE = "https://ceo.karnataka.gov.in/uploads"
PURPOSES = {"self", "family", "authorized_historical_research"}
PERSON_KINDS = {"search_target", "clue_only_person"}
SCOPE_MODES = {"selected_parts", "full_ac"}
SUPPORT_EXPECTATIONS = {
    "a089_tested_profile",
    "needs_layout_qualification",
    "limited_raw_review",
}
AC_CODE_RE = re.compile(r"A(\d{3})")
PART_RANGE_RE = re.compile(r"(\d+)-(\d+)")


def _is_nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _is_plain_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_string_list(value: Any) -> bool:
    return isinstance(value, list) and all(isinstance(item, str) for item in value)


def _require_mapping(parent: dict[str, Any], key: str, errors: list[str]) -> dict[str, Any]:
    value = parent.get(key)
    if not isinstance(value, dict):
        errors.append(f"{key} must be an object")
        return {}
    return value


def _validate_string_list(
    parent: dict[str, Any], key: str, prefix: str, errors: list[str]
) -> list[str]:
    value = parent.get(key, [])
    if not _is_string_list(value):
        errors.append(f"{prefix}.{key} must be a string list")
        return []
    if any(not item.strip() for item in value):
        errors.append(f"{prefix}.{key} cannot contain blank strings")
    return value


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
    print("Initialized private Karnataka 2002 case template with owner-only permissions.")


def _parse_ceo_url(raw: Any, label: str, errors: list[str]):
    if not _is_nonempty_string(raw):
        errors.append(f"{label} must be a non-empty URL")
        return None
    parsed = urlsplit(raw.strip())
    if (
        parsed.scheme != "https"
        or parsed.hostname != CEO_HOST
        or parsed.username is not None
        or parsed.password is not None
        or parsed.port not in (None, 443)
        or parsed.query
        or parsed.fragment
    ):
        errors.append(f"{label} must be a plain HTTPS URL on {CEO_HOST}")
        return None
    return parsed


def _expected_upload_prefix(district: str, ac_number: int) -> str:
    return f"/uploads/{district}/AC {ac_number}/"


def _validate_upload_template(
    raw: Any,
    *,
    district: str,
    ac_number: int,
    ac_code: str,
    errors: list[str],
) -> None:
    if raw in (None, ""):
        return
    parsed = _parse_ceo_url(raw, "source.source_url_template", errors)
    if parsed is None:
        return
    decoded_path = unquote(parsed.path)
    expected_prefix = _expected_upload_prefix(district, ac_number)
    if not decoded_path.startswith(expected_prefix):
        errors.append(
            "source.source_url_template must use the exact district label and AC-number folder"
        )
        return
    filename = decoded_path[len(expected_prefix) :]
    uses_filename_placeholder = filename == "{filename}"
    uses_part_placeholder = (
        filename.startswith(ac_code)
        and "{part" in filename
        and filename.casefold().endswith(".pdf")
    )
    if not (uses_filename_placeholder or uses_part_placeholder):
        errors.append(
            "source.source_url_template must end in {filename} or ACODE{part:04d}.pdf"
        )


def _part_from_pdf_path(
    path: str,
    *,
    ac_code: str,
    label: str,
    errors: list[str],
) -> int | None:
    filename = Path(path).name
    match = re.fullmatch(rf"{re.escape(ac_code)}(\d{{4}})\.(?:pdf|PDF)", filename)
    if match is None:
        errors.append(f"{label} filename must match {ac_code}####.pdf")
        return None
    part = int(match.group(1))
    if part < 1:
        errors.append(f"{label} part must be positive")
        return None
    return part


def _validate_source_url(
    raw: Any,
    *,
    district: str,
    ac_number: int,
    ac_code: str,
    label: str,
    errors: list[str],
) -> int | None:
    parsed = _parse_ceo_url(raw, label, errors)
    if parsed is None:
        return None
    decoded_path = unquote(parsed.path)
    expected_prefix = _expected_upload_prefix(district, ac_number)
    if not decoded_path.startswith(expected_prefix):
        errors.append(f"{label} must use the exact district label and AC-number folder")
        return None
    return _part_from_pdf_path(
        decoded_path[len(expected_prefix) :],
        ac_code=ac_code,
        label=label,
        errors=errors,
    )


def _parse_part_scope(scope: dict[str, Any], errors: list[str]) -> set[int]:
    parts: set[int] = set()
    raw_numbers = scope.get("part_numbers", [])
    if not isinstance(raw_numbers, list):
        errors.append("scope.part_numbers must be a list")
        raw_numbers = []
    for index, value in enumerate(raw_numbers):
        if not _is_plain_int(value) or value < 1:
            errors.append(f"scope.part_numbers[{index}] must be a positive integer")
        else:
            parts.add(value)

    raw_ranges = scope.get("part_ranges", [])
    if not _is_string_list(raw_ranges):
        errors.append("scope.part_ranges must be a string list")
        raw_ranges = []
    for index, value in enumerate(raw_ranges):
        match = PART_RANGE_RE.fullmatch(value.strip()) if isinstance(value, str) else None
        if match is None:
            errors.append(f"scope.part_ranges[{index}] must look like 1-1104")
            continue
        first, last = map(int, match.groups())
        if first < 1 or last < first or last > 9999:
            errors.append(f"scope.part_ranges[{index}] is outside the supported part range")
            continue
        parts.update(range(first, last + 1))
    return parts


def validate_case(path: Path) -> None:
    try:
        case = json.loads(path.expanduser().read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise SystemExit(
            f"Case file could not be read as UTF-8 JSON: {exc.__class__.__name__}"
        ) from None
    if not isinstance(case, dict):
        raise SystemExit("Case file must contain one JSON object.")

    errors: list[str] = []
    if case.get("schema_version") != SCHEMA_VERSION:
        errors.append(f"schema_version must be {SCHEMA_VERSION}")
    if not _is_nonempty_string(case.get("case_id")):
        errors.append("case_id is required")
    if case.get("purpose") not in PURPOSES:
        errors.append("purpose must be self, family, or authorized_historical_research")

    jurisdiction = _require_mapping(case, "jurisdiction", errors)
    required_jurisdiction = {
        "country": "India",
        "state": "Karnataka",
        "roll_year": 2002,
        "authority": "Chief Electoral Officer, Karnataka",
        "official_parent_page": PARENT_PAGE,
    }
    for key, expected in required_jurisdiction.items():
        if jurisdiction.get(key) != expected:
            errors.append(f"jurisdiction.{key} must be {expected!r}")

    source = _require_mapping(case, "source", errors)
    district = source.get("district_label")
    if not _is_nonempty_string(district):
        errors.append("source.district_label is required")
        district = ""
    else:
        district = district.strip()
        if district != district.upper():
            errors.append("source.district_label must use the official uppercase page label")

    ac = source.get("assembly_constituency")
    if not isinstance(ac, dict):
        errors.append("source.assembly_constituency must be an object")
        ac = {}
    ac_name = ac.get("name")
    if not _is_nonempty_string(ac_name):
        errors.append("source.assembly_constituency.name is required")
        ac_name = ""
    else:
        ac_name = ac_name.strip()
    ac_number = ac.get("number")
    if not _is_plain_int(ac_number) or not 1 <= ac_number <= 999:
        errors.append("source.assembly_constituency.number must be an integer from 1 through 999")
        ac_number = 0
    ac_code = ac.get("code")
    match = AC_CODE_RE.fullmatch(ac_code) if isinstance(ac_code, str) else None
    if match is None:
        errors.append("source.assembly_constituency.code must look like A089")
        ac_code = ""
    elif int(match.group(1)) != ac_number:
        errors.append("source assembly-constituency number and code do not match")

    uploads = source.get("official_uploads_base")
    if uploads != UPLOADS_BASE:
        errors.append(f"source.official_uploads_base must be {UPLOADS_BASE!r}")

    _validate_upload_template(
        source.get("source_url_template"),
        district=district,
        ac_number=ac_number,
        ac_code=ac_code,
        errors=errors,
    )

    languages = source.get("ocr_languages")
    if not _is_string_list(languages) or set(languages) != {"kan", "eng"}:
        errors.append("source.ocr_languages must contain exactly kan and eng")
        languages = []

    support_expectation = source.get("support_expectation")
    if support_expectation not in SUPPORT_EXPECTATIONS:
        errors.append(
            "source.support_expectation must be a089_tested_profile, "
            "needs_layout_qualification, or limited_raw_review"
        )

    scope = _require_mapping(case, "scope", errors)
    mode = scope.get("mode")
    if mode not in SCOPE_MODES:
        errors.append("scope.mode must be selected_parts or full_ac")
    expected_total = scope.get("expected_total_parts")
    if not _is_plain_int(expected_total) or not 1 <= expected_total <= 9999:
        errors.append("scope.expected_total_parts must be a positive official denominator")
        expected_total = 0

    selected_parts = _parse_part_scope(scope, errors)
    for field in ("polling_station_names", "localities", "house_numbers"):
        _validate_string_list(scope, field, "scope", errors)

    source_url_parts: set[int] = set()
    source_urls = source.get("source_urls", [])
    if not _is_string_list(source_urls):
        errors.append("source.source_urls must be a string list")
        source_urls = []
    for index, value in enumerate(source_urls):
        part = _validate_source_url(
            value,
            district=district,
            ac_number=ac_number,
            ac_code=ac_code,
            label=f"source.source_urls[{index}]",
            errors=errors,
        )
        if part is not None:
            source_url_parts.add(part)

    local_parts: set[int] = set()
    local_paths = source.get("local_pdf_paths", [])
    if not _is_string_list(local_paths):
        errors.append("source.local_pdf_paths must be a string list")
        local_paths = []
    for index, value in enumerate(local_paths):
        if not value.strip():
            errors.append(f"source.local_pdf_paths[{index}] cannot be blank")
            continue
        part = _part_from_pdf_path(
            value,
            ac_code=ac_code,
            label=f"source.local_pdf_paths[{index}]",
            errors=errors,
        )
        if part is not None:
            local_parts.add(part)

    declared_parts = selected_parts | source_url_parts | local_parts
    if expected_total:
        out_of_range = sorted(part for part in declared_parts if part > expected_total)
        if out_of_range:
            errors.append("declared parts cannot exceed scope.expected_total_parts")
    if mode == "selected_parts" and not declared_parts:
        errors.append("selected_parts mode requires an explicit part, source URL, or local PDF")
    if mode == "full_ac" and expected_total:
        expected_parts = set(range(1, expected_total + 1))
        if selected_parts != expected_parts:
            errors.append(
                "full_ac mode must enumerate every part from 1 through expected_total_parts"
            )

    has_source_plan = any(
        (
            _is_nonempty_string(source.get("source_url_template")),
            bool(source_urls),
            bool(local_paths),
        )
    )
    if not has_source_plan:
        errors.append("source needs an official URL template/list or local PDF paths")

    is_a089_profile = (
        district == "BANGALORE URBAN"
        and ac_number == 89
        and ac_code == "A089"
        and ac_name.casefold() == "uttarahalli"
        and expected_total == 1104
    )
    if support_expectation == "a089_tested_profile" and not is_a089_profile:
        errors.append(
            "a089_tested_profile requires the exact BANGALORE URBAN / Uttarahalli / A089 / 1104 profile"
        )

    targets = case.get("targets")
    if not isinstance(targets, list) or not targets:
        errors.append("targets must contain at least one person")
        targets = []
    ids: set[str] = set()
    relative_references: list[tuple[str, str]] = []
    search_target_count = 0
    clue_count = 0
    scope_has_independent_clue = bool(
        (mode == "selected_parts" and declared_parts)
        or scope.get("polling_station_names")
        or scope.get("localities")
        or scope.get("house_numbers")
    )

    for index, target in enumerate(targets):
        prefix = f"targets[{index}]"
        if not isinstance(target, dict):
            errors.append(f"{prefix} must be an object")
            continue
        target_id = target.get("id")
        if not _is_nonempty_string(target_id):
            errors.append(f"{prefix}.id is required")
            target_id = prefix
        elif target_id in ids:
            errors.append(f"{prefix}.id must be unique")
        else:
            ids.add(target_id)

        kind = target.get("kind")
        if kind not in PERSON_KINDS:
            errors.append(f"{prefix}.kind must be search_target or clue_only_person")
        elif kind == "search_target":
            search_target_count += 1
        else:
            clue_count += 1

        names = target.get("names")
        if not isinstance(names, dict):
            errors.append(f"{prefix}.names must be an object")
            names = {}
        latin_aliases = _validate_string_list(names, "latin_aliases", f"{prefix}.names", errors)
        kannada_aliases = _validate_string_list(
            names, "kannada_aliases", f"{prefix}.names", errors
        )
        has_name = _is_nonempty_string(names.get("primary")) or any(
            item.strip() for item in [*latin_aliases, *kannada_aliases]
        )

        identifiers = target.get("identifiers", {})
        if not isinstance(identifiers, dict):
            errors.append(f"{prefix}.identifiers must be an object")
            identifiers = {}
        has_identifier = any(_is_nonempty_string(value) for value in identifiers.values())
        if not (has_name or has_identifier):
            errors.append(f"{prefix} needs a name or exact identifier")

        birth_year = target.get("birth_year")
        if birth_year is not None and (
            not _is_plain_int(birth_year) or not 1800 <= birth_year <= 2002
        ):
            errors.append(f"{prefix}.birth_year must be null or an integer through 2002")
        age_at_roll = target.get("age_at_roll")
        if age_at_roll is not None and (
            not _is_plain_int(age_at_roll) or not 0 <= age_at_roll <= 130
        ):
            errors.append(f"{prefix}.age_at_roll must be null or an integer from 0 through 130")
        derived = target.get("age_at_roll_derived")
        if not isinstance(derived, bool):
            errors.append(f"{prefix}.age_at_roll_derived must be true or false")
        elif (
            derived
            and _is_plain_int(birth_year)
            and _is_plain_int(age_at_roll)
            and age_at_roll != 2002 - birth_year
        ):
            errors.append(f"{prefix}.age_at_roll does not match the labelled birth-year derivation")
        tolerance = target.get("age_tolerance")
        if not _is_plain_int(tolerance) or not 0 <= tolerance <= 20:
            errors.append(f"{prefix}.age_tolerance must be an integer from 0 through 20")

        relatives = target.get("relatives", [])
        if not isinstance(relatives, list):
            errors.append(f"{prefix}.relatives must be a list")
            relatives = []
        for relative_index, relative in enumerate(relatives):
            relative_prefix = f"{prefix}.relatives[{relative_index}]"
            if not isinstance(relative, dict):
                errors.append(f"{relative_prefix} must be an object")
                continue
            for field in ("relationship", "person_id", "direction", "provenance"):
                if not _is_nonempty_string(relative.get(field)):
                    errors.append(f"{relative_prefix}.{field} is required")
            if _is_nonempty_string(relative.get("person_id")):
                relative_references.append((relative_prefix, relative["person_id"]))

        address_clues = _validate_string_list(
            target, "address_clues", prefix, errors
        )
        independent_clue = bool(
            has_identifier
            or _is_plain_int(birth_year)
            or _is_plain_int(age_at_roll)
            or relatives
            or address_clues
            or scope_has_independent_clue
        )
        if kind == "search_target" and has_name and not independent_clue:
            errors.append(f"{prefix} needs an independent age, relative, identifier, address, or exact-part clue")

    if search_target_count == 0:
        errors.append("at least one person must have kind search_target")
    for relative_prefix, person_id in relative_references:
        if person_id not in ids:
            errors.append(f"{relative_prefix}.person_id must reference another target ID")

    output = _require_mapping(case, "output", errors)
    for field in (
        "private_html",
        "redacted_share_copy",
        "include_selected_source_crops",
        "include_source_pdfs",
    ):
        if not isinstance(output.get(field), bool):
            errors.append(f"output.{field} must be true or false")

    retention = _require_mapping(case, "retention", errors)
    for field in (
        "delete_downloads_after_verified_export",
        "delete_ocr_after_verified_export",
        "delete_index_after_verified_export",
        "preserve_user_supplied_originals",
    ):
        if not isinstance(retention.get(field), bool):
            errors.append(f"retention.{field} must be true or false")
    if retention.get("preserve_user_supplied_originals") is not True:
        errors.append("retention.preserve_user_supplied_originals must remain true")
    expiry = retention.get("expiry_hours")
    if expiry is not None and (not _is_plain_int(expiry) or not 1 <= expiry <= 8760):
        errors.append("retention.expiry_hours must be null or an integer from 1 through 8760")

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        raise SystemExit(1)

    if support_expectation == "a089_tested_profile":
        support_label = (
            "A089 certification candidate; processing audit still required"
            if mode == "full_ac" and len(declared_parts) == expected_total
            else "A089 tested profile; selected subset only"
        )
    elif support_expectation == "needs_layout_qualification":
        support_label = "layout qualification required"
    else:
        support_label = "limited raw-review only"
    print(
        "Valid Karnataka 2002 case: "
        f"{ac_code}, {len(declared_parts)} declared part(s), "
        f"{search_target_count} search target(s), {clue_count} clue-only person(s), "
        f"{support_label}."
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Initialize or validate a private Karnataka 2002 SIR search case."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    init_parser = commands.add_parser("init", help="Create a private Karnataka case template.")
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
