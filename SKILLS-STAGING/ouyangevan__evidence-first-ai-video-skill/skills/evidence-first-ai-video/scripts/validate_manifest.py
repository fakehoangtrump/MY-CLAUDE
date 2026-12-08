#!/usr/bin/env python3
"""Validate evidence-first video asset manifests using only the standard library."""

from __future__ import annotations

import argparse
import csv
import io
import sys
from pathlib import Path


REQUIRED_COLUMNS = {
    "scene_id",
    "start_s",
    "end_s",
    "script_line",
    "claim",
    "evidence_level",
    "source_url",
    "source_owner",
    "rights_status",
    "asset_type",
    "source_label",
    "crop_notes",
}
EVIDENCE_LEVELS = {"A", "B", "C", "D", "E"}
RIGHTS = {
    "official-public",
    "permission",
    "licensed",
    "self-created",
    "fair-use-review",
    "unknown",
}
ASSET_TYPES = {"video", "image", "screenshot", "screen-recording", "diagram", "text-card"}
STOCK_DOMAINS = {"pexels.com", "pixabay.com", "unsplash.com"}


def validate_text(text: str) -> list[str]:
    errors: list[str] = []
    reader = csv.DictReader(io.StringIO(text))
    fields = set(reader.fieldnames or [])
    missing = sorted(REQUIRED_COLUMNS - fields)
    if missing:
        return [f"missing required columns: {', '.join(missing)}"]

    row_count = 0
    for line_number, row in enumerate(reader, start=2):
        row_count += 1
        prefix = f"line {line_number}"
        try:
            start = float(row["start_s"])
            end = float(row["end_s"])
            if start < 0 or end <= start:
                errors.append(f"{prefix}: end_s must be greater than start_s and start_s must be non-negative")
        except (TypeError, ValueError):
            errors.append(f"{prefix}: start_s and end_s must be numbers")

        level = (row["evidence_level"] or "").strip().upper()
        if level not in EVIDENCE_LEVELS:
            errors.append(f"{prefix}: evidence_level must be A, B, C, D, or E")

        rights = (row["rights_status"] or "").strip()
        if rights not in RIGHTS:
            errors.append(f"{prefix}: unsupported rights_status '{rights}'")
        elif rights == "unknown":
            errors.append(f"{prefix}: rights_status is unresolved")

        asset_type = (row["asset_type"] or "").strip()
        if asset_type not in ASSET_TYPES:
            errors.append(f"{prefix}: unsupported asset_type '{asset_type}'")

        claim = (row["claim"] or "").strip()
        source_url = (row["source_url"] or "").strip().lower()
        if claim and not source_url.startswith(("https://", "http://")):
            errors.append(f"{prefix}: every factual claim needs an http(s) source_url")
        if level == "E" and claim:
            errors.append(f"{prefix}: level E stock media cannot support a factual claim")
        if any(domain in source_url for domain in STOCK_DOMAINS) and level != "E":
            errors.append(f"{prefix}: stock-library media must be level E")

        if not (row["script_line"] or "").strip():
            errors.append(f"{prefix}: script_line is empty")
        if not (row["crop_notes"] or "").strip():
            errors.append(f"{prefix}: crop_notes must define the 9:16 treatment or state 'none'")

    if row_count == 0:
        errors.append("manifest has no asset rows")
    return errors


def self_test() -> int:
    header = ",".join([
        "scene_id", "start_s", "end_s", "script_line", "claim", "evidence_level",
        "source_url", "source_owner", "rights_status", "asset_type", "source_label", "crop_notes"
    ])
    valid = header + "\n1,0,2,展示功能,官方已发布该功能,A,https://example.com,Example,official-public,video,来源：Example,keep control centered\n"
    invalid = header + "\n1,2,1,展示功能,它全面碾压,E,https://pexels.com/x,Pexels,unknown,video,,\n"
    if validate_text(valid):
        print("self-test failed: valid manifest was rejected", file=sys.stderr)
        return 1
    if not validate_text(invalid):
        print("self-test failed: invalid manifest was accepted", file=sys.stderr)
        return 1
    print("self-test passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if args.manifest is None:
        parser.error("manifest is required unless --self-test is used")
    errors = validate_text(args.manifest.read_text(encoding="utf-8-sig"))
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("manifest valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
