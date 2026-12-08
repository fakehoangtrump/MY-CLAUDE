from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


WINDOWS_RESERVED = {
    "CON",
    "PRN",
    "AUX",
    "NUL",
    *(f"COM{index}" for index in range(1, 10)),
    *(f"LPT{index}" for index in range(1, 10)),
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build a self-contained manual RunningHub upload package per MV segment."
    )
    parser.add_argument("--job-root", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--no-zip", action="store_true")
    return parser.parse_args()


def safe_component(value: str, fallback: str) -> str:
    cleaned = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', "-", value).strip(" .-")
    cleaned = re.sub(r"\s+", "-", cleaned)
    if not cleaned:
        cleaned = fallback
    if cleaned.upper() in WINDOWS_RESERVED:
        cleaned = f"_{cleaned}"
    return cleaned[:80]


def resolve_inside(root: Path, relative: str) -> Path:
    candidate = Path(relative)
    if candidate.is_absolute():
        raise ValueError(f"manifest path must be relative: {relative}")
    resolved = (root / candidate).resolve()
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise ValueError(f"manifest path escapes job root: {relative}") from exc
    if not resolved.is_file():
        raise FileNotFoundError(resolved)
    return resolved


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def copy_media(
    source: Path,
    target_dir: Path,
    filename: str,
    role: str,
    slot: int,
    source_relative: str,
) -> dict[str, Any]:
    target = target_dir / filename
    shutil.copy2(source, target)
    return {
        "role": role,
        "slot": slot,
        "file": filename,
        "source": source_relative,
        "sha256": sha256(target),
        "bytes": target.stat().st_size,
    }


def prompt_text(job_root: Path, task: dict[str, Any]) -> tuple[str, str]:
    inline = task.get("prompt_text")
    if isinstance(inline, str) and inline.strip():
        return inline.strip() + "\n", "<inline>"
    value = task.get("prompt")
    if not isinstance(value, str) or not value:
        raise ValueError(f"{task.get('id')}: missing prompt or prompt_text")
    source = resolve_inside(job_root, value)
    text = source.read_text(encoding="utf-8").strip()
    if not text:
        raise ValueError(f"{task.get('id')}: empty prompt file")
    return text + "\n", value


def parameter_text(
    segment_id: str,
    task: dict[str, Any],
    pictures: list[dict[str, Any]],
    videos: list[dict[str, Any]],
    audios: list[dict[str, Any]],
) -> str:
    request = task.get("request") if isinstance(task.get("request"), dict) else {}
    duration = task.get("duration_seconds", request.get("duration", ""))
    ratio = request.get("aspect_ratio", "16:9")
    resolution = request.get("resolution_label", request.get("resolution", ""))
    megapixels = request.get("megapixels", "")
    instance = request.get("instance_label", request.get("instance_type", ""))
    mode = request.get("mode", "multi-reference")

    lines = [
        f"Segment: {segment_id}",
        f"Mode: {mode}",
        f"Duration: {duration}s",
        f"Aspect ratio: {ratio}",
        f"Resolution: {resolution}",
        f"Megapixels: {megapixels}",
        f"Instance: {instance}",
        "",
        "Upload order:",
    ]
    for item in pictures:
        lines.append(f"Picture {item['slot']}: {item['file']}")
    for item in videos:
        lines.append(f"Video {item['slot']}: {item['file']}")
    for item in audios:
        lines.append(f"Audio {item['slot']}: {item['file']}")
    lines.append("Prompt: Prompt.txt")
    return "\n".join(lines) + "\n"


def main() -> int:
    args = parse_args()
    job_root = args.job_root.resolve()
    manifest_path = args.manifest.resolve()
    output = args.output.resolve()
    zip_path = output.with_suffix(".zip")

    if not job_root.is_dir():
        raise FileNotFoundError(job_root)
    if not manifest_path.is_file():
        raise FileNotFoundError(manifest_path)
    if output == job_root:
        raise ValueError("output must not equal job root")
    if output.exists():
        raise FileExistsError(f"refusing to overwrite existing package: {output}")
    if not args.no_zip and zip_path.exists():
        raise FileExistsError(f"refusing to overwrite existing zip: {zip_path}")

    manifest: dict[str, Any] = json.loads(manifest_path.read_text(encoding="utf-8"))
    tasks = manifest.get("tasks")
    if not isinstance(tasks, list) or not tasks:
        raise ValueError("manifest.tasks must be a non-empty array")

    output.mkdir(parents=True)
    package_segments: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    try:
        for index, task in enumerate(tasks, start=1):
            segment_id = safe_component(str(task.get("id", "")), f"segment-{index:03d}")
            if segment_id in seen_ids:
                raise ValueError(f"duplicate segment id: {segment_id}")
            seen_ids.add(segment_id)
            segment_dir = output / segment_id
            segment_dir.mkdir()

            pictures: list[dict[str, Any]] = []
            image_values = task.get("images_in_order")
            if not isinstance(image_values, list) or not image_values:
                raise ValueError(f"{segment_id}: images_in_order must be non-empty")
            for slot, relative in enumerate(image_values, start=1):
                source = resolve_inside(job_root, str(relative))
                role = "storyboard" if slot == 1 else "reference"
                suffix = source.suffix.lower() or ".bin"
                filename = f"{slot:02d}_Picture{slot}_{role}{suffix}"
                pictures.append(
                    copy_media(source, segment_dir, filename, role, slot, str(relative))
                )

            videos: list[dict[str, Any]] = []
            video_values = task.get("videos_in_order") or []
            if not isinstance(video_values, list):
                raise ValueError(f"{segment_id}: videos_in_order must be an array")
            for slot, relative in enumerate(video_values, start=1):
                source = resolve_inside(job_root, str(relative))
                filename = f"Video{slot}_reference{source.suffix.lower()}"
                videos.append(
                    copy_media(
                        source,
                        segment_dir,
                        filename,
                        "video-reference",
                        slot,
                        str(relative),
                    )
                )

            audio_values = task.get("audios_in_order")
            if audio_values is None:
                audio_value = task.get("audio")
                audio_values = [audio_value] if audio_value else []
            if not isinstance(audio_values, list) or not audio_values:
                raise ValueError(f"{segment_id}: audio or audios_in_order is required")
            audios: list[dict[str, Any]] = []
            for slot, relative in enumerate(audio_values, start=1):
                source = resolve_inside(job_root, str(relative))
                label = "segment" if slot == 1 else "reference"
                filename = f"Audio{slot}_{label}{source.suffix.lower()}"
                audios.append(
                    copy_media(source, segment_dir, filename, "audio", slot, str(relative))
                )

            prompt, prompt_source = prompt_text(job_root, task)
            prompt_path = segment_dir / "Prompt.txt"
            prompt_path.write_text(prompt, encoding="utf-8")
            prompt_entry = {
                "file": prompt_path.name,
                "source": prompt_source,
                "sha256": sha256(prompt_path),
                "characters": len(prompt.rstrip("\n")),
            }

            parameters = parameter_text(segment_id, task, pictures, videos, audios)
            parameters_path = segment_dir / "Upload-Parameters.txt"
            parameters_path.write_text(parameters, encoding="utf-8")

            segment_record = {
                "id": segment_id,
                "title": task.get("title"),
                "start_seconds": task.get("start_seconds"),
                "end_seconds": task.get("end_seconds"),
                "duration_seconds": task.get("duration_seconds"),
                "pictures": pictures,
                "videos": videos,
                "audios": audios,
                "prompt": prompt_entry,
                "parameters_file": parameters_path.name,
            }
            (segment_dir / "package-manifest.json").write_text(
                json.dumps(segment_record, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            package_segments.append(segment_record)

        package_index = {
            "project": manifest.get("project"),
            "revision": manifest.get("revision"),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "source_manifest": str(manifest_path),
            "segment_count": len(package_segments),
            "segments": package_segments,
        }
        (output / "package-index.json").write_text(
            json.dumps(package_index, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

        if not args.no_zip:
            shutil.make_archive(
                str(output),
                "zip",
                root_dir=str(output.parent),
                base_dir=output.name,
            )
    except Exception:
        shutil.rmtree(output, ignore_errors=True)
        raise

    result = {
        "ok": True,
        "output": str(output),
        "zip": None if args.no_zip else str(zip_path),
        "segments": len(package_segments),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
