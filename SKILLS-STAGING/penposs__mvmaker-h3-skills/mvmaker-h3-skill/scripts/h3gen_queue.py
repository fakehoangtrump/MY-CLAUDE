from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import mimetypes
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx


TERMINAL = {"SUCCESS", "FAILED"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Submit and resume an idempotent shared-queue H3-GEN manifest."
    )
    parser.add_argument("--job-root", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--state", required=True, type=Path)
    parser.add_argument("--base-url", default="http://127.0.0.1:17940")
    parser.add_argument("--max-active", type=int, default=5)
    parser.add_argument("--poll-seconds", type=float, default=15)
    parser.add_argument("--max-retries", type=int, default=0)
    parser.add_argument("--id-prefix", default="mvmaker-h3")
    parser.add_argument("--confirm-paid", action="store_true")
    parser.add_argument("--resume-only", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args()


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def safe_prefix(value: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "-", value).strip("-")
    return cleaned[:48] or "mvmaker-h3"


def write_state(path: Path, state: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(path)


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


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def prompt_text(job_root: Path, task: dict[str, Any]) -> str:
    inline = task.get("prompt_text")
    if isinstance(inline, str) and inline.strip():
        return inline.strip()
    relative = task.get("prompt")
    if not isinstance(relative, str) or not relative:
        raise ValueError(f"{task.get('id')}: missing prompt or prompt_text")
    text = resolve_inside(job_root, relative).read_text(encoding="utf-8").strip()
    if not text:
        raise ValueError(f"{task.get('id')}: empty prompt")
    return text


def media_paths(task: dict[str, Any]) -> tuple[list[str], list[str], list[str]]:
    images = task.get("images_in_order")
    videos = task.get("videos_in_order") or []
    audios = task.get("audios_in_order")
    if audios is None:
        audio = task.get("audio")
        audios = [audio] if audio else []
    if not isinstance(images, list) or not images:
        raise ValueError(f"{task.get('id')}: images_in_order must be non-empty")
    if not isinstance(videos, list) or not isinstance(audios, list) or not audios:
        raise ValueError(f"{task.get('id')}: invalid videos or audios")
    return [str(value) for value in images], [str(value) for value in videos], [str(value) for value in audios]


def request_settings(manifest: dict[str, Any], task: dict[str, Any]) -> dict[str, Any]:
    global_values = manifest.get("parameters") if isinstance(manifest.get("parameters"), dict) else {}
    task_values = task.get("request") if isinstance(task.get("request"), dict) else {}
    return {
        "duration": int(task.get("duration_seconds", task_values.get("duration"))),
        "aspect_ratio": task_values.get("aspect_ratio", global_values.get("aspect_ratio", "16:9")),
        "megapixels": float(task_values.get("megapixels", global_values.get("megapixels", 0.9))),
        "seed": task_values.get("seed"),
        "instance_type": task_values.get("instance_type", global_values.get("instance_type", "plus")),
        "use_personal_queue": bool(task_values.get("use_personal_queue", False)),
        "add_metadata": bool(task_values.get("add_metadata", True)),
    }


def payload_signature(
    job_root: Path,
    manifest: dict[str, Any],
    task: dict[str, Any],
) -> tuple[str, dict[str, Any]]:
    images, videos, audios = media_paths(task)
    prompt = prompt_text(job_root, task)
    settings = request_settings(manifest, task)
    hashes = {
        relative: file_sha256(resolve_inside(job_root, relative))
        for relative in [*images, *videos, *audios]
    }
    canonical = {
        "revision": manifest.get("revision"),
        "id": task["id"],
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "images": [(value, hashes[value]) for value in images],
        "videos": [(value, hashes[value]) for value in videos],
        "audios": [(value, hashes[value]) for value in audios],
        **settings,
    }
    digest = hashlib.sha256(
        json.dumps(canonical, ensure_ascii=False, sort_keys=True).encode("utf-8")
    ).hexdigest()
    return digest, {
        "prompt": prompt,
        "images": images,
        "videos": videos,
        "audios": audios,
        "settings": settings,
        "hashes": hashes,
    }


async def upload(client: httpx.AsyncClient, base_url: str, path: Path) -> str:
    content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    response = await client.post(
        f"{base_url}/api/assets",
        files={"file": (path.name, path.read_bytes(), content_type)},
    )
    response.raise_for_status()
    return str(response.json()["asset_id"])


async def query_task(
    client: httpx.AsyncClient,
    base_url: str,
    record: dict[str, Any],
) -> tuple[str, dict[str, Any] | Exception]:
    try:
        response = await client.get(f"{base_url}/api/tasks/{record['local_task_id']}")
        if response.status_code >= 400:
            raise RuntimeError(f"query HTTP {response.status_code}: {response.text}")
        return record["id"], response.json()
    except Exception as exc:
        return record["id"], exc


async def submit_task(
    client: httpx.AsyncClient,
    base_url: str,
    task: dict[str, Any],
    prepared: dict[str, Any],
    assets: dict[str, str],
    idempotency_key: str,
    attempt: int,
) -> dict[str, Any]:
    settings = prepared["settings"]
    request = {
        "mode": "multi-reference",
        "prompt": prepared["prompt"],
        "asset_ids": [assets[value] for value in prepared["images"]],
        "video_asset_ids": [assets[value] for value in prepared["videos"]],
        "audio_asset_ids": [assets[value] for value in prepared["audios"]],
        **settings,
        "confirm_paid": True,
    }
    response = await client.post(
        f"{base_url}/api/tasks",
        headers={"Idempotency-Key": idempotency_key},
        json=request,
    )
    if response.status_code >= 400:
        detail = response.text
        if "TASK_QUEUE_MAXED" in detail:
            return {"queue_maxed": True, "id": task["id"], "detail": detail}
        raise RuntimeError(f"{task['id']} submit HTTP {response.status_code}: {detail}")
    value = response.json()
    if not value.get("local_task_id") or not value.get("runninghub_task_id"):
        raise RuntimeError(f"{task['id']} accepted response lacks task IDs")
    return {
        "id": task["id"],
        "local_task_id": value["local_task_id"],
        "runninghub_task_id": value["runninghub_task_id"],
        "status": value["status"],
        "reused": bool(value.get("reused", False)),
        "idempotency_key": idempotency_key,
        "duration_seconds": settings["duration"],
        "image_count": len(prepared["images"]),
        "video_count": len(prepared["videos"]),
        "audio_count": len(prepared["audios"]),
        "submitted_at": now(),
        "updated_at": now(),
        "retry_count": attempt,
    }


def summarize(state: dict[str, Any], total: int) -> dict[str, int]:
    records = state.get("tasks", [])
    return {
        "submitted": len(records),
        "success": sum(item.get("status") == "SUCCESS" for item in records),
        "failed": sum(item.get("status") == "FAILED" for item in records),
        "active": sum(item.get("status") not in TERMINAL for item in records),
        "pending": total - len(records),
    }


async def main() -> int:
    args = parse_args()
    job_root = args.job_root.resolve()
    manifest_path = args.manifest.resolve()
    state_path = args.state.resolve()
    if not job_root.is_dir() or not manifest_path.is_file():
        raise FileNotFoundError("job-root and manifest must exist")
    if args.max_active < 1 or args.poll_seconds < 1 or args.max_retries < 0:
        raise ValueError("invalid queue settings")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    tasks = manifest.get("tasks")
    if not isinstance(tasks, list) or not tasks:
        raise ValueError("manifest.tasks must be a non-empty array")
    ids = [str(task.get("id", "")) for task in tasks]
    if any(not value for value in ids) or len(set(ids)) != len(ids):
        raise ValueError("manifest task IDs must be present and unique")
    task_by_id = {task["id"]: task for task in tasks}
    prepared: dict[str, dict[str, Any]] = {}
    digests: dict[str, str] = {}
    for task in tasks:
        digests[task["id"]], prepared[task["id"]] = payload_signature(job_root, manifest, task)
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    state.setdefault("project", manifest.get("project"))
    state.setdefault("revision", manifest.get("revision"))
    state.setdefault("started_at", now())
    state.setdefault("tasks", [])
    if any(item.get("id") not in task_by_id for item in state["tasks"]):
        raise RuntimeError("state contains task IDs absent from manifest")
    if args.dry_run:
        summary = summarize(state, len(tasks))
        print(json.dumps({
            "ok": True,
            "dry_run": True,
            "authorized": args.confirm_paid,
            "resume_only": args.resume_only,
            **summary,
            "payload_hashes": digests,
        }, ensure_ascii=False, indent=2))
        return 0
    if not args.resume_only and not args.confirm_paid:
        raise RuntimeError("paid submission is disabled; pass --confirm-paid only after authorization")

    state["max_concurrency"] = args.max_active
    state["orchestrator_started_at"] = now()
    state.setdefault("transient_submit_errors", [])
    write_state(state_path, state)
    base_url = args.base_url.rstrip("/")
    timeout = httpx.Timeout(connect=30, read=1200, write=300, pool=1200)
    uploaded: dict[str, str] = {}
    async with httpx.AsyncClient(
        timeout=timeout,
        limits=httpx.Limits(max_connections=24, max_keepalive_connections=16),
    ) as client:
        health = await client.get(f"{base_url}/api/health")
        health.raise_for_status()
        try:
            while True:
                records = {item["id"]: item for item in state["tasks"]}
                active = [item for item in records.values() if item.get("status") not in TERMINAL]
                if active:
                    for segment_id, result in await asyncio.gather(
                        *(query_task(client, base_url, item) for item in active)
                    ):
                        if isinstance(result, Exception):
                            records[segment_id]["last_query_error"] = str(result)
                            continue
                        record = records[segment_id]
                        record["status"] = result.get("status", record.get("status"))
                        record["updated_at"] = result.get("updated_at", now())
                        record["results"] = result.get("results")
                        record["usage"] = result.get("usage")
                        record["error"] = result.get("error")
                        record.pop("last_query_error", None)

                retry_ids = [
                    segment_id for segment_id, item in records.items()
                    if item.get("status") == "FAILED"
                    and int(item.get("retry_count", 0)) < args.max_retries
                ]
                pending_ids = [task["id"] for task in tasks if task["id"] not in records]
                active_count = sum(item.get("status") not in TERMINAL for item in records.values())
                slots = max(0, args.max_active - active_count)
                attempted = [] if args.resume_only else [
                    *retry_ids[:slots],
                    *pending_ids[: max(0, slots - len(retry_ids))],
                ]
                queue_maxed = False
                if attempted:
                    needed = sorted({
                        relative for segment_id in attempted
                        for relative in [
                            *prepared[segment_id]["images"],
                            *prepared[segment_id]["videos"],
                            *prepared[segment_id]["audios"],
                        ]
                    })
                    missing = [relative for relative in needed if relative not in uploaded]
                    if missing:
                        new_assets = await asyncio.gather(*(
                            upload(client, base_url, resolve_inside(job_root, relative))
                            for relative in missing
                        ))
                        uploaded.update(zip(missing, new_assets, strict=True))
                    jobs = []
                    for segment_id in attempted:
                        attempt = (
                            int(records[segment_id].get("retry_count", -1)) + 1
                            if segment_id in retry_ids else 0
                        )
                        suffix = "" if attempt == 0 else f"-retry-{attempt}"
                        key = f"{safe_prefix(args.id_prefix)}-{segment_id}-{digests[segment_id][:20]}{suffix}"
                        jobs.append(submit_task(
                            client, base_url, task_by_id[segment_id], prepared[segment_id],
                            uploaded, key, attempt,
                        ))
                    for segment_id, result in zip(
                        attempted,
                        await asyncio.gather(*jobs, return_exceptions=True),
                        strict=True,
                    ):
                        if isinstance(result, Exception):
                            state["transient_submit_errors"].append({
                                "at": now(), "id": segment_id, "error": str(result),
                            })
                            continue
                        if result.get("queue_maxed"):
                            queue_maxed = True
                            continue
                        previous = records.get(segment_id)
                        if previous is not None:
                            result["prior_attempts"] = [
                                *list(previous.get("prior_attempts", [])),
                                {key: previous.get(key) for key in (
                                    "runninghub_task_id", "local_task_id", "status",
                                    "error", "retry_count",
                                )},
                            ]
                        records[segment_id] = result

                state["tasks"] = sorted(records.values(), key=lambda item: item["id"])
                summary = summarize(state, len(tasks))
                state.update({
                    "submitted_count": summary["submitted"],
                    "success_count": summary["success"],
                    "failed_count": summary["failed"],
                    "active_count": summary["active"],
                    "pending_count": summary["pending"],
                    "updated_at": now(),
                })
                write_state(state_path, state)
                print(json.dumps({
                    "phase": "heartbeat", **summary, "queue_maxed": queue_maxed,
                }, ensure_ascii=False), flush=True)
                exhausted = sum(
                    item.get("status") == "FAILED"
                    and int(item.get("retry_count", 0)) >= args.max_retries
                    for item in records.values()
                )
                if summary["success"] + exhausted == len(tasks):
                    break
                if args.resume_only and summary["active"] == 0:
                    break
                await asyncio.sleep(args.poll_seconds)
        finally:
            for asset_id in uploaded.values():
                try:
                    await client.delete(f"{base_url}/api/assets/{asset_id}")
                except httpx.HTTPError:
                    pass

    final_summary = summarize(state, len(tasks))
    state["completed_at"] = now()
    state["all_submitted"] = final_summary["submitted"] == len(tasks)
    state["all_success"] = final_summary["success"] == len(tasks)
    write_state(state_path, state)
    print(json.dumps({
        "phase": "complete", **final_summary, "state": str(state_path),
    }, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
