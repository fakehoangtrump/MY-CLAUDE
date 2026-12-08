from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import math
import subprocess
import sys
import wave
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx
import numpy as np
from scipy import signal


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Download, validate, trim, and assemble MiniMax H3 MV segments."
    )
    parser.add_argument("--job-root", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--submission", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--raw-dir", type=Path)
    parser.add_argument("--final-name", default="final.mp4")
    parser.add_argument("--max-downloads", type=int, default=5)
    parser.add_argument("--decode-rate", type=int, default=16000)
    return parser.parse_args()


def run(command: list[str], *, binary: bool = False) -> str | bytes:
    completed = subprocess.run(
        command,
        check=True,
        capture_output=True,
        text=not binary,
        encoding=None if binary else "utf-8",
    )
    return completed.stdout


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def resolve_inside(root: Path, relative: str) -> Path:
    value = Path(relative)
    if value.is_absolute():
        raise ValueError(f"manifest path must be relative: {relative}")
    resolved = (root / value).resolve()
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise ValueError(f"manifest path escapes job root: {relative}") from exc
    if not resolved.is_file():
        raise FileNotFoundError(resolved)
    return resolved


def probe(path: Path) -> dict[str, Any]:
    payload = json.loads(
        run([
            "ffprobe", "-v", "error",
            "-show_entries",
            "format=duration,size:stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,sample_rate,channels,nb_frames,time_base",
            "-of", "json", str(path),
        ])
    )
    streams = payload.get("streams", [])
    return {
        "duration_seconds": round(float(payload["format"]["duration"]), 6),
        "size_bytes": int(payload["format"]["size"]),
        "video": next((item for item in streams if item.get("codec_type") == "video"), None),
        "audio": next((item for item in streams if item.get("codec_type") == "audio"), None),
    }


def decode_audio(path: Path, rate: int) -> np.ndarray:
    raw = run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(path),
        "-vn", "-ac", "1", "-ar", str(rate), "-f", "f32le", "pipe:1",
    ], binary=True)
    return np.frombuffer(raw, dtype=np.float32).copy()


def rms_envelope(samples: np.ndarray, frame: int = 320) -> np.ndarray:
    usable = len(samples) // frame * frame
    if usable == 0:
        return np.empty(0, dtype=np.float32)
    frames = samples[:usable].reshape(-1, frame)
    return np.sqrt(np.mean(frames * frames, axis=1) + 1e-12)


def normalized_dot(left: np.ndarray, right: np.ndarray) -> float:
    count = min(len(left), len(right))
    if count == 0:
        return 0.0
    left = left[:count].astype(np.float64)
    right = right[:count].astype(np.float64)
    left -= np.mean(left)
    right -= np.mean(right)
    denominator = float(np.linalg.norm(left) * np.linalg.norm(right))
    return float(np.dot(left, right) / denominator) if denominator > 1e-12 else 0.0


def align_audio(
    reference: np.ndarray,
    candidate: np.ndarray,
    rate: int,
) -> tuple[np.ndarray, np.ndarray, float, float]:
    frame = 320
    ref_env = rms_envelope(reference, frame)
    can_env = rms_envelope(candidate, frame)
    ref_norm = (ref_env - np.mean(ref_env)) / (np.std(ref_env) + 1e-8)
    can_norm = (can_env - np.mean(can_env)) / (np.std(can_env) + 1e-8)
    correlation = signal.correlate(can_norm, ref_norm, mode="full", method="fft")
    lags = signal.correlation_lags(len(can_norm), len(ref_norm), mode="full")
    max_lag_frames = math.ceil(0.75 * rate / frame)
    mask = np.abs(lags) <= max_lag_frames
    best = int(np.argmax(correlation[mask]))
    lag_samples = int(lags[mask][best]) * frame
    can_start, ref_start = (lag_samples, 0) if lag_samples >= 0 else (0, -lag_samples)
    count = min(len(reference) - ref_start, len(candidate) - can_start)
    if count <= rate:
        raise RuntimeError("audio overlap is too short after alignment")
    left = reference[ref_start : ref_start + count]
    right = candidate[can_start : can_start + count]
    return left, right, lag_samples / rate, normalized_dot(
        rms_envelope(left), rms_envelope(right)
    )


def spectral_similarity(left: np.ndarray, right: np.ndarray, rate: int) -> float:
    count = min(len(left), len(right))
    _, _, left_stft = signal.stft(
        left[:count], fs=rate, nperseg=1024, noverlap=768, boundary=None
    )
    _, _, right_stft = signal.stft(
        right[:count], fs=rate, nperseg=1024, noverlap=768, boundary=None
    )
    frames = min(left_stft.shape[1], right_stft.shape[1])
    left_mag = np.log1p(np.abs(left_stft[:, :frames])).astype(np.float64)
    right_mag = np.log1p(np.abs(right_stft[:, :frames])).astype(np.float64)
    denominator = float(np.linalg.norm(left_mag) * np.linalg.norm(right_mag))
    return float(np.sum(left_mag * right_mag) / denominator) if denominator > 1e-12 else 0.0


def compare_audio(reference: np.ndarray, candidate: np.ndarray, rate: int) -> dict[str, Any]:
    left, right, offset, envelope = align_audio(reference, candidate, rate)
    waveform = normalized_dot(left, right)
    spectrum = spectral_similarity(left, right, rate)
    return {
        "offset_seconds": round(offset, 6),
        "overlap_seconds": round(len(left) / rate, 6),
        "waveform_correlation": round(waveform, 6),
        "envelope_correlation": round(envelope, 6),
        "spectral_cosine": round(spectrum, 6),
        "passed": waveform >= 0.55 and envelope >= 0.35 and spectrum >= 0.70,
    }


def quick_envelope_similarity(reference: np.ndarray, candidate: np.ndarray, rate: int) -> float:
    try:
        left, right, _, _ = align_audio(reference, candidate, rate)
    except RuntimeError:
        return 0.0
    return normalized_dot(rms_envelope(left), rms_envelope(right))


def create_master_audio(
    job_root: Path,
    manifest: dict[str, Any],
    output: Path,
) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(".wav.tmp")
    if temporary.exists():
        temporary.unlink()
    expected_frames = 0
    with wave.open(str(temporary), "wb") as target:
        target.setnchannels(2)
        target.setsampwidth(2)
        target.setframerate(48000)
        for task in manifest["tasks"]:
            source_path = resolve_inside(job_root, task["audio"])
            with wave.open(str(source_path), "rb") as source:
                properties = (source.getnchannels(), source.getsampwidth(), source.getframerate())
                if properties != (2, 2, 48000):
                    raise RuntimeError(f"{task['id']} invalid WAV properties: {properties}")
                expected = int(task["duration_seconds"]) * 48000
                if source.getnframes() != expected:
                    raise RuntimeError(
                        f"{task['id']} has {source.getnframes()} frames, expected {expected}"
                    )
                target.writeframes(source.readframes(expected))
                expected_frames += expected
    timeline = int(manifest["production_timeline_seconds"])
    if expected_frames != timeline * 48000:
        raise RuntimeError("master WAV frame count does not match production timeline")
    temporary.replace(output)


async def download_one(
    client: httpx.AsyncClient,
    semaphore: asyncio.Semaphore,
    record: dict[str, Any],
    raw_dir: Path,
) -> Path:
    async with semaphore:
        candidates = [
            item for item in (record.get("results") or [])
            if str(item.get("fileType", "")).lower() == "mp4" and item.get("fileUrl")
        ]
        if not candidates:
            raise RuntimeError(f"{record['id']} has no MP4 output")
        output = raw_dir / f"{record['id']}.mp4"
        if output.is_file() and output.stat().st_size > 1024:
            return output
        temporary = output.with_suffix(".mp4.part")
        if temporary.exists():
            temporary.unlink()
        async with client.stream("GET", candidates[0]["fileUrl"], follow_redirects=True) as response:
            response.raise_for_status()
            with temporary.open("wb") as handle:
                async for chunk in response.aiter_bytes(1024 * 1024):
                    handle.write(chunk)
        temporary.replace(output)
        return output


async def download_all(
    records: list[dict[str, Any]],
    raw_dir: Path,
    maximum: int,
) -> None:
    raw_dir.mkdir(parents=True, exist_ok=True)
    timeout = httpx.Timeout(connect=30, read=900, write=60, pool=900)
    semaphore = asyncio.Semaphore(maximum)
    async with httpx.AsyncClient(
        timeout=timeout,
        limits=httpx.Limits(max_connections=maximum, max_keepalive_connections=maximum),
    ) as client:
        jobs = [download_one(client, semaphore, record, raw_dir) for record in records]
        done = 0
        for completed in asyncio.as_completed(jobs):
            path = await completed
            done += 1
            print(json.dumps({"phase": "download", "file": path.name, "done": done, "total": len(jobs)}), flush=True)


def trim_video(raw: Path, output: Path, duration: int) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(".mp4.tmp")
    if temporary.exists():
        temporary.unlink()
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(raw),
        "-map", "0:v:0", "-vf", f"trim=start=0:end={duration},setpts=PTS-STARTPTS,fps=24",
        "-frames:v", str(duration * 24), "-an", "-c:v", "libx264", "-preset", "fast",
        "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        "-video_track_timescale", "24000", "-f", "mp4", str(temporary),
    ])
    temporary.replace(output)


def assemble(
    manifest: dict[str, Any],
    trimmed_dir: Path,
    master_audio: Path,
    output_dir: Path,
    final_name: str,
    rate: int,
) -> dict[str, Any]:
    concat_path = output_dir / "concat-trimmed.txt"
    video_only = output_dir / "video-only.mp4"
    final_path = output_dir / final_name
    concat_path.write_text(
        "\n".join(f"file '{(trimmed_dir / (task['id'] + '.mp4')).as_posix()}'" for task in manifest["tasks"]) + "\n",
        encoding="utf-8", newline="\n",
    )
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat",
        "-safe", "0", "-i", str(concat_path), "-map", "0:v:0", "-an", "-c", "copy",
        "-movflags", "+faststart", str(video_only),
    ])
    timeline = int(manifest["production_timeline_seconds"])
    run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(video_only),
        "-i", str(master_audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
        "-c:a", "aac", "-b:a", "320k", "-af",
        f"atrim=start=0:end={timeline},asetpts=PTS-STARTPTS", "-t", str(timeline),
        "-movflags", "+faststart", str(final_path),
    ])
    media = probe(final_path)
    if media["video"] is None or media["audio"] is None:
        raise RuntimeError("final master is missing video or audio")
    if abs(media["duration_seconds"] - timeline) > 1 / 24 + 0.005:
        raise RuntimeError(f"final duration {media['duration_seconds']} != {timeline}")
    audio_check = compare_audio(
        decode_audio(master_audio, rate), decode_audio(final_path, rate), rate
    )
    if not audio_check["passed"]:
        raise RuntimeError(f"final master audio mismatch: {audio_check}")
    return {
        "output": str(final_path),
        "video_only": str(video_only),
        "master_audio": str(master_audio),
        "media": media,
        "audio_validation": audio_check,
    }


async def main() -> int:
    args = parse_args()
    job_root = args.job_root.resolve()
    manifest_path = args.manifest.resolve()
    submission_path = args.submission.resolve()
    output_dir = args.output_dir.resolve()
    raw_dir = args.raw_dir.resolve() if args.raw_dir else output_dir / "raw"
    if not job_root.is_dir() or not manifest_path.is_file() or not submission_path.is_file():
        raise FileNotFoundError("job root, manifest, and submission state must exist")
    if output_dir == job_root:
        raise ValueError("output-dir must not equal job-root")
    if args.max_downloads < 1 or args.decode_rate < 8000:
        raise ValueError("invalid max-downloads or decode-rate")
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    submission = json.loads(submission_path.read_text(encoding="utf-8"))
    tasks = manifest.get("tasks")
    if not isinstance(tasks, list) or not tasks:
        raise ValueError("manifest.tasks must be a non-empty array")
    if not isinstance(manifest.get("production_timeline_seconds"), int):
        raise ValueError("manifest.production_timeline_seconds must be an integer")
    records = {item["id"]: item for item in submission.get("tasks", [])}
    if set(records) != {task["id"] for task in tasks}:
        raise RuntimeError("submission state does not match manifest task IDs")
    if any(records[task["id"]].get("status") != "SUCCESS" for task in tasks):
        raise RuntimeError("all manifest tasks must be SUCCESS before assembly")
    task_ids = [records[task["id"]].get("runninghub_task_id") for task in tasks]
    if None in task_ids or len(set(task_ids)) != len(task_ids):
        raise RuntimeError("missing or duplicate RunningHub task IDs")

    ordered_records = [records[task["id"]] for task in tasks]
    await download_all(ordered_records, raw_dir, args.max_downloads)
    master_audio = output_dir / "master.wav"
    create_master_audio(job_root, manifest, master_audio)
    source_audio = {
        task["id"]: decode_audio(resolve_inside(job_root, task["audio"]), args.decode_rate)
        for task in tasks
    }
    raw_audio = {
        task["id"]: decode_audio(raw_dir / f"{task['id']}.mp4", args.decode_rate)
        for task in tasks
    }
    trimmed_dir = output_dir / "trimmed"
    results: list[dict[str, Any]] = []
    raw_hashes: set[str] = set()
    expected_dimensions: tuple[int, int] | None = None

    for task in tasks:
        segment_id = task["id"]
        raw_path = raw_dir / f"{segment_id}.mp4"
        media = probe(raw_path)
        if media["video"] is None or media["audio"] is None:
            raise RuntimeError(f"{segment_id} raw output is missing video or audio")
        duration = int(task["duration_seconds"])
        if media["duration_seconds"] + 1e-3 < duration:
            raise RuntimeError(f"{segment_id} raw output is shorter than {duration}s")
        video = media["video"]
        dimensions = (int(video.get("width") or 0), int(video.get("height") or 0))
        if dimensions[0] <= 0 or dimensions[1] <= 0 or abs(dimensions[0] / dimensions[1] - 16 / 9) > 0.06:
            raise RuntimeError(f"{segment_id} invalid dimensions: {dimensions}")
        expected_dimensions = expected_dimensions or dimensions
        if dimensions != expected_dimensions:
            raise RuntimeError(f"{segment_id} dimensions {dimensions} != {expected_dimensions}")
        raw_hash = sha256(raw_path)
        if raw_hash in raw_hashes:
            raise RuntimeError(f"{segment_id} duplicates another raw MP4")
        raw_hashes.add(raw_hash)
        direct = compare_audio(source_audio[segment_id], raw_audio[segment_id], args.decode_rate)
        cross = {
            other["id"]: round(quick_envelope_similarity(
                source_audio[other["id"]], raw_audio[segment_id], args.decode_rate
            ), 6)
            for other in tasks
        }
        best = max(cross, key=cross.get)
        intended = cross[segment_id]
        best_other = max((value for key, value in cross.items() if key != segment_id), default=-1.0)
        identity_passed = best == segment_id or intended >= best_other - 0.01
        fingerprint_passed = best == segment_id and intended >= 0.30 and direct["spectral_cosine"] >= 0.50
        content_passed = direct["passed"] or fingerprint_passed
        if not identity_passed or not content_passed:
            raise RuntimeError(
                f"{segment_id} audio mismatch: direct={direct}, best={best}, scores={cross}"
            )
        trimmed = trimmed_dir / f"{segment_id}.mp4"
        trim_video(raw_path, trimmed, duration)
        trimmed_media = probe(trimmed)
        if trimmed_media["audio"] is not None:
            raise RuntimeError(f"{segment_id} trimmed video still has audio")
        if abs(trimmed_media["duration_seconds"] - duration) > 1 / 24 + 0.005:
            raise RuntimeError(f"{segment_id} trimmed duration mismatch")
        results.append({
            "id": segment_id,
            "status": "validated",
            "runninghub_task_id": records[segment_id]["runninghub_task_id"],
            "requested_duration_seconds": duration,
            "raw_output": str(raw_path),
            "raw_sha256": raw_hash,
            "raw_media": media,
            "audio_validation": {
                **direct,
                "best_matching_source_segment": best,
                "intended_envelope_score": intended,
                "best_other_envelope_score": round(best_other, 6),
                "identity_passed": identity_passed,
                "fingerprint_passed": fingerprint_passed,
                "content_passed": content_passed,
            },
            "trimmed_output": str(trimmed),
            "trimmed_media": trimmed_media,
        })
        print(json.dumps({
            "phase": "validated", "id": segment_id,
            "raw_duration": media["duration_seconds"],
            "trimmed_duration": trimmed_media["duration_seconds"],
            "waveform": direct["waveform_correlation"],
            "spectral": direct["spectral_cosine"],
        }, ensure_ascii=False), flush=True)

    final = assemble(
        manifest, trimmed_dir, master_audio, output_dir, args.final_name, args.decode_rate
    )
    report = {
        "project": manifest.get("project"),
        "revision": manifest.get("revision"),
        "created_at": now(),
        "policy": "Trim requested-duration video, remove segment audio, concatenate video-only segments, attach canonical PCM master once.",
        "expected_timeline_seconds": manifest["production_timeline_seconds"],
        "segments": results,
        "final": final,
        "all_validated": True,
        "assembled": True,
    }
    report_path = output_dir / "download-validation-assembly.json"
    temporary = report_path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(report_path)
    print(json.dumps({
        "phase": "complete", "segments": len(results), "final": final["output"],
        "duration": final["media"]["duration_seconds"], "report": str(report_path),
    }, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
