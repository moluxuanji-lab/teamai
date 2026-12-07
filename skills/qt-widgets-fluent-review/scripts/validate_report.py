#!/usr/bin/env python3
"""Validate report structure and evidence files for a Fluent review."""

import argparse
import json
from pathlib import Path, PureWindowsPath
import re
from urllib.parse import urlsplit

SCHEMA_VERSION = 2
SKILL_VERSION = "0.2.1"
STACK_PREFIX = "W"

STACK_IDS = {f"{STACK_PREFIX}{number:02}" for number in range(1, 11)}
LEGACY_IDS = STACK_IDS | {f"D{number:02}" for number in range(1, 20)}
REQUIRED_PASS = {f"{STACK_PREFIX}01", "D20", "D21"}
CURRENT_IDS = LEGACY_IDS | REQUIRED_PASS
REPORT_FIELDS = ("project", "build_id", "qt_version", "environment", "scope", "matrix_summary")
TOUCH_FIELDS = ("device_model", "windows_build", "display_setup")
INCOMPLETE = ("FAIL", "BLOCKED", "NOT_RUN")


def has_text(value):
    return isinstance(value, str) and bool(value.strip())


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def evidence_errors(root, value, label):
    if not has_text(value) or Path(value).is_absolute() or PureWindowsPath(value).anchor:
        return [f"{label}: evidence path must be relative to the report"]
    try:
        target = (root / value).resolve()
        if target.is_relative_to(root) and target.is_file() and target.stat().st_size > 0:
            return []
    except (OSError, RuntimeError, ValueError):
        pass
    return [f"{label}: evidence missing/empty/outside report: {value}"]


def validate_check(item, root, required_pass):
    check_id = item["id"]
    status = item.get("status")
    if status == "NOT_APPLICABLE":
        if check_id in required_pass:
            return [f"{check_id}: required check must pass"]
        if not has_text(item.get("reason")):
            return [f"{check_id}: missing N/A reason"]
        return []
    if status in INCOMPLETE:
        return [f"{check_id}: gate blocked ({status})"]
    if status != "PASS":
        return [f"{check_id}: invalid status ({status})"]

    errors = []
    evidence = item.get("evidence")
    if not isinstance(evidence, list) or not evidence:
        errors.append(f"{check_id}: no evidence")
    else:
        for value in evidence:
            errors.extend(evidence_errors(root, value, check_id))

    if check_id == "D19":
        touch = item.get("touch_evidence")
        mode = touch.get("input") if isinstance(touch, dict) else None
        if mode not in ("physical_touch", "windows_system_simulation"):
            errors.append("D19: physical or Windows system-level touch evidence required")
        else:
            if not all(has_text(touch.get(field)) for field in TOUCH_FIELDS):
                errors.append("D19: missing touch device or display metadata")
            if mode == "windows_system_simulation":
                if not has_text(touch.get("simulation_method")):
                    errors.append("D19: missing Windows simulation method")
                errors.extend(evidence_errors(root, touch.get("keyboard_evidence"),
                                              "D19: Windows touch keyboard evidence"))
    return errors


def validate_checks(items, root, expected, required_pass=frozenset()):
    extra = expected is None
    if not isinstance(items, list):
        return ["additional_checks must be a list" if extra else "checks must be a list"]

    errors = []
    seen = set()
    for item in items:
        check_id = item.get("id") if isinstance(item, dict) else None
        valid_id = isinstance(check_id, str) and (
            re.fullmatch(r"EXT-[A-Z0-9]+(?:-[A-Z0-9]+)*", check_id) if extra else check_id in expected
        )
        if not valid_id or check_id in seen:
            errors.append(f"unexpected/duplicate ID: {check_id}")
            continue
        seen.add(check_id)
        if extra:
            if not has_text(item.get("title")):
                errors.append(f"{check_id}: missing title")
            source = item.get("source")
            url = urlsplit(source) if has_text(source) else None
            if not url or url.scheme != "https" or not url.hostname or url.username is not None:
                errors.append(f"{check_id}: source must be an HTTPS URL")
        errors.extend(validate_check(item, root, required_pass))

    if not extra:
        errors.extend(f"missing check {check_id}" for check_id in sorted(expected - seen))
        if not any(isinstance(item, dict) and item.get("status") == "PASS" for item in items):
            errors.append("no passing checks")
    return errors


def validate(path, legacy=False):
    report = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    if not isinstance(report, dict):
        return ["report must be an object"]
    if legacy and "schema_version" in report:
        return ["--legacy requires an unversioned report"]
    if not legacy and (
        type(report.get("schema_version")) is not int or report["schema_version"] != SCHEMA_VERSION
    ):
        return [f"schema_version must be {SCHEMA_VERSION}; use --legacy for an unversioned report"]

    root = path.parent.resolve()
    fields = REPORT_FIELDS if legacy else REPORT_FIELDS + ("reviewer",)
    errors = [f"missing {field}" for field in fields if not has_text(report.get(field))]
    if legacy:
        errors.extend(validate_checks(report.get("checks"), root, LEGACY_IDS))
    else:
        if report.get("skill_version") != SKILL_VERSION:
            errors.append(f"skill_version must be {SKILL_VERSION}")
        if type(report.get("build_exit_code")) is not int or report["build_exit_code"] != 0:
            errors.append("build_exit_code must be 0")
        if report.get("evidence_reviewed") is not True:
            errors.append("evidence_reviewed must be true")
        for field in ("build_log", "matrix_results"):
            errors.extend(evidence_errors(root, report.get(field), field))
        errors.extend(validate_checks(report.get("checks"), root, CURRENT_IDS, REQUIRED_PASS))
        errors.extend(validate_checks(report.get("additional_checks"), root, expected=None))

    if report.get("open_issues") != []:
        errors.append("open_issues must be an empty list for pass")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--legacy", action="store_true", help="check an unversioned 0.1.x report")
    args = parser.parse_args()
    try:
        errors = validate(args.report, legacy=args.legacy)
    except (OSError, ValueError) as error:
        errors = [str(error)]

    if errors:
        print("BLOCKED")
        print("\n".join(errors))
        return 1
    if args.legacy:
        print("LEGACY FORMAT VALID — applies to the 0.1.x report format.")
    else:
        print("REPORT STRUCTURE PASS — a reviewer still needs to assess the UI and evidence.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
