#!/usr/bin/env python3
"""Audit an evidence-led video edit map for continuity and presenter mistakes."""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path


VALID_MODES = {"full-frame", "pip", "hidden"}
VALID_ANCHORS = {"top-left", "top-right", "bottom-left", "bottom-right"}
COMPLETE_VALUES = {"yes", "na"}


def number(row: dict[str, str], field: str, line: int) -> float:
    try:
        return float(row.get(field, "").strip())
    except ValueError as exc:
        raise ValueError(f"line {line}: {field} must be a number") from exc


def audit_rows(
    rows: list[dict[str, str]],
    gap_tolerance: float = 0.04,
    min_full_presenter: float = 1.2,
    overlay_clearance: float = 0.04,
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    previous_end: float | None = None
    previous_anchor: str | None = None
    anchor_run = 0
    used_source_ranges: dict[tuple[str, str, str], str] = {}

    for index, row in enumerate(rows, start=2):
        try:
            start = number(row, "start", index)
            end = number(row, "end", index)
        except ValueError as exc:
            errors.append(str(exc))
            continue

        scene = row.get("scene", "").strip() or f"line-{index}"
        mode = row.get("presenter_mode", "").strip()
        anchor = row.get("pip_anchor", "").strip()
        coverage = row.get("coverage", "").strip()
        protected = row.get("protected_regions", "").strip()
        transition = row.get("transition_note", "").strip()
        pip_motion = row.get("pip_motion", "").strip().lower()
        action_complete = row.get("action_complete", "").strip().lower()
        source_key = row.get("source_key", "").strip()
        source_in = row.get("source_in", "").strip()
        source_out = row.get("source_out", "").strip()
        reuse_reason = row.get("reuse_reason", "").strip()
        overlay_end = row.get("overlay_end", "").strip().lower()

        if end <= start:
            errors.append(f"{scene}: end must be greater than start")
        if not coverage:
            errors.append(f"{scene}: coverage is empty")
        if mode not in VALID_MODES:
            errors.append(f"{scene}: presenter_mode must be one of {sorted(VALID_MODES)}")
        if mode == "full-frame" and end - start < min_full_presenter:
            errors.append(
                f"{scene}: full presenter appears for only {end - start:.2f}s "
                f"(< {min_full_presenter:.2f}s)"
            )
        if mode == "pip":
            if anchor not in VALID_ANCHORS:
                errors.append(f"{scene}: PIP requires a valid corner anchor")
            if not row.get("pip_x", "").strip() or not row.get("pip_y", "").strip():
                errors.append(f"{scene}: PIP requires audited x/y coordinates")
            if pip_motion in {"", "frozen", "still", "image"}:
                errors.append(f"{scene}: speaking PIP cannot be a frozen portrait")
            if anchor == previous_anchor:
                anchor_run += 1
            else:
                anchor_run = 1
            if anchor_run >= 4:
                warnings.append(f"{scene}: PIP has stayed at {anchor} for {anchor_run} evidence scenes")
            previous_anchor = anchor
        elif anchor:
            errors.append(f"{scene}: pip_anchor must be empty when presenter_mode is {mode}")

        if not protected:
            warnings.append(f"{scene}: protected_regions is empty")
        if not transition:
            warnings.append(f"{scene}: transition_note is empty")

        if action_complete not in COMPLETE_VALUES:
            errors.append(
                f"{scene}: action_complete must be 'yes' after the visible result settles, "
                "or 'na' for presenter-only beats"
            )

        if source_key and source_in and source_out:
            source_range = (source_key, source_in, source_out)
            prior_scene = used_source_ranges.get(source_range)
            if prior_scene and not reuse_reason:
                errors.append(
                    f"{scene}: source range duplicates {prior_scene} without a reuse_reason"
                )
            else:
                used_source_ranges[source_range] = scene
        elif action_complete == "yes":
            warnings.append(f"{scene}: source_key/source_in/source_out is incomplete")

        if overlay_end not in {"", "none", "na"}:
            try:
                overlay_end_value = float(overlay_end)
                latest_safe_end = end - overlay_clearance
                if overlay_end_value > latest_safe_end + 1e-9:
                    errors.append(
                        f"{scene}: overlay ends at {overlay_end_value:.2f}s; clear it at least "
                        f"{overlay_clearance:.2f}s before the {end:.2f}s media boundary"
                    )
            except ValueError:
                errors.append(f"{scene}: overlay_end must be a number, 'none', or 'na'")

        if previous_end is not None:
            delta = start - previous_end
            if delta > gap_tolerance:
                errors.append(f"{scene}: uncovered timeline gap of {delta:.3f}s before scene")
            elif delta < -gap_tolerance:
                errors.append(f"{scene}: unintended overlap of {-delta:.3f}s with previous scene")
        previous_end = end

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--gap-tolerance", type=float, default=0.04)
    parser.add_argument("--min-full-presenter", type=float, default=1.2)
    parser.add_argument("--overlay-clearance", type=float, default=0.04)
    args = parser.parse_args()

    with args.csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    errors, warnings = audit_rows(
        rows,
        gap_tolerance=args.gap_tolerance,
        min_full_presenter=args.min_full_presenter,
        overlay_clearance=args.overlay_clearance,
    )

    for issue in errors:
        print(f"ERROR: {issue}")
    for issue in warnings:
        print(f"WARN: {issue}")
    print(f"Audited {len(rows)} scenes: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
