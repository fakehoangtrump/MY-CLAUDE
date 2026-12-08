from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate an integer MiniMax H3 MV production manifest."
    )
    parser.add_argument("--job-root", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    return parser.parse_args()


def resolve_inside(root: Path, relative: str, label: str, errors: list[str]) -> Path:
    candidate = Path(relative)
    if candidate.is_absolute():
        errors.append(f"{label}: path must be relative: {relative}")
        return candidate
    resolved = (root / candidate).resolve()
    try:
        resolved.relative_to(root)
    except ValueError:
        errors.append(f"{label}: path escapes job root: {relative}")
    return resolved


def probe_duration(path: Path) -> float:
    result = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return float(result.stdout.strip())


def require_file(path: Path, label: str, errors: list[str]) -> None:
    if not path.is_file():
        errors.append(f"{label}: missing file: {path}")


def main() -> int:
    args = parse_args()
    job_root = args.job_root.resolve()
    manifest_path = args.manifest.resolve()
    errors: list[str] = []
    warnings: list[str] = []

    if not job_root.is_dir():
        print(json.dumps({"ok": False, "errors": [f"missing job root: {job_root}"]}))
        return 1
    if not manifest_path.is_file():
        print(json.dumps({"ok": False, "errors": [f"missing manifest: {manifest_path}"]}))
        return 1

    payload: dict[str, Any] = json.loads(manifest_path.read_text(encoding="utf-8"))
    tasks = payload.get("tasks")
    if not isinstance(tasks, list) or not tasks:
        print(json.dumps({"ok": False, "errors": ["manifest.tasks must be non-empty"]}))
        return 1

    previous_end = 0
    seen: set[str] = set()
    checked: list[dict[str, Any]] = []

    for index, task in enumerate(tasks, start=1):
        label = f"tasks[{index - 1}]"
        segment_id = str(task.get("id", "")).strip()
        if not segment_id:
            errors.append(f"{label}: missing id")
            segment_id = f"<missing-{index}>"
        elif segment_id in seen:
            errors.append(f"{label}: duplicate id: {segment_id}")
        seen.add(segment_id)

        start = task.get("start_seconds")
        end = task.get("end_seconds")
        duration = task.get("duration_seconds")
        if not all(
            isinstance(value, int) and not isinstance(value, bool)
            for value in (start, end, duration)
        ):
            errors.append(f"{segment_id}: start/end/duration must be integers")
        else:
            if start != previous_end:
                errors.append(f"{segment_id}: start {start} != previous end {previous_end}")
            if end - start != duration:
                errors.append(f"{segment_id}: end-start {end - start} != duration {duration}")
            if not 10 <= duration <= 15:
                errors.append(f"{segment_id}: duration {duration} outside 10-15")
            previous_end = end

        images = task.get("images_in_order") or []
        if not isinstance(images, list) or not images:
            errors.append(f"{segment_id}: images_in_order must be non-empty")
        else:
            for picture_index, relative in enumerate(images, start=1):
                image_path = resolve_inside(
                    job_root,
                    str(relative),
                    f"{segment_id} Picture{picture_index}",
                    errors,
                )
                require_file(image_path, f"{segment_id} Picture{picture_index}", errors)

        audio_relative = task.get("audio")
        if not isinstance(audio_relative, str) or not audio_relative:
            errors.append(f"{segment_id}: missing audio")
            audio_path = None
        else:
            audio_path = resolve_inside(job_root, audio_relative, f"{segment_id} Audio1", errors)
            require_file(audio_path, f"{segment_id} Audio1", errors)

        prompt_value = task.get("prompt")
        if not isinstance(prompt_value, str) or not prompt_value:
            errors.append(f"{segment_id}: missing prompt")
        else:
            prompt_path = resolve_inside(job_root, prompt_value, f"{segment_id} prompt", errors)
            require_file(prompt_path, f"{segment_id} prompt", errors)
            if prompt_path.is_file() and not prompt_path.read_text(encoding="utf-8").strip():
                errors.append(f"{segment_id}: prompt file is empty")

        actual_audio_duration = None
        if audio_path and audio_path.is_file() and isinstance(duration, int):
            try:
                actual_audio_duration = probe_duration(audio_path)
                if abs(actual_audio_duration - duration) > 0.001:
                    errors.append(
                        f"{segment_id}: audio duration {actual_audio_duration:.6f} != {duration}"
                    )
            except (OSError, subprocess.CalledProcessError, ValueError) as exc:
                errors.append(f"{segment_id}: ffprobe failed: {exc}")

        checked.append(
            {
                "id": segment_id,
                "start": start,
                "end": end,
                "duration": duration,
                "audio_duration": actual_audio_duration,
                "pictures": len(images) if isinstance(images, list) else 0,
            }
        )

    expected_total = payload.get("production_timeline_seconds")
    if isinstance(expected_total, int) and previous_end != expected_total:
        errors.append(
            f"final end {previous_end} != production_timeline_seconds {expected_total}"
        )
    elif expected_total is None:
        warnings.append("production_timeline_seconds is absent")

    result = {
        "ok": not errors,
        "manifest": str(manifest_path),
        "job_root": str(job_root),
        "segment_count": len(tasks),
        "timeline_end": previous_end,
        "errors": errors,
        "warnings": warnings,
        "segments": checked,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
