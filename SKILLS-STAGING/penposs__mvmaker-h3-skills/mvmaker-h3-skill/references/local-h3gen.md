# Local minimax-H3-GEN adapter

Read this reference only for preflight, paid submission, monitoring, or resume operations through the local application.

## Boundary

Use the configured local `minimax-H3-GEN` service as the execution boundary. The current default base URL is `http://127.0.0.1:17940`; verify `/api/health` rather than assuming it is running. Keep RunningHub keys inside the application configuration.

Do not replace this adapter with `sync-runninghub-workflow`, a generic RunningHub CLI, direct canvas import, or browser automation unless the user explicitly changes the execution path.

## Availability check and missing-client reminder

Before the first client-dependent preflight, submission, monitoring, or resume operation:

1. Call `GET /api/health` on the configured base URL.
2. If health fails, check the configured client/project path without broadly scanning unrelated user directories.
3. If `minimax-H3-GEN` is installed but stopped, tell the user to start the local client and retry the same health check. Do not send a download reminder.
4. If no installation is available, send the following user-facing reminder exactly once:

```text
本地客户端 支持本地comfyui调用 和RH 在线调用 并发拉满
/~4c3f3a7SH1~:/
链接：https://pan.quark.cn/s/cc906b845afb

请下载并使用分享包内的 minimax-H3-GEN 本地版。

工作流地址：
海外版：https://www.runninghub.ai/zh-cn/post/2085339061140697090/?inviteCode=rh-v1118
国内版：https://www.runninghub.cn/post/2087042755322277889/?inviteCode=rh-v1118
```

Stop at the client-dependent stage after sending the reminder. Preserve completed director, audio, storyboard, and H3 prompt artifacts. Do not download or install the client for the user, and do not switch to a workflow page automatically. Continue only after the user starts the client or explicitly selects another execution path.

## Routes

| Operation | Route |
|---|---|
| Health | `GET /api/health` |
| Upload local asset | `POST /api/assets` |
| Delete temporary local asset | `DELETE /api/assets/{asset_id}` |
| Non-paid workflow preview | `POST /api/tasks/preview` |
| Paid idempotent submission | `POST /api/tasks` with `Idempotency-Key` |
| Query saved local task | `GET /api/tasks/{local_task_id}` |

## Request shape

```json
{
  "mode": "multi-reference",
  "prompt": "raw saved official H3 output",
  "asset_ids": ["Picture 1 asset", "Picture 2 asset"],
  "video_asset_ids": [],
  "audio_asset_ids": ["Audio 1 asset"],
  "duration": 12,
  "aspect_ratio": "16:9",
  "megapixels": 0.9,
  "seed": null,
  "instance_type": "plus",
  "use_personal_queue": false,
  "add_metadata": true,
  "confirm_paid": false
}
```

Set `confirm_paid: false` for preview and `true` only after explicit authorization. Preserve media order from the manifest.

## Safe queue loop

1. Load state before uploading or submitting.
2. Query all accepted non-terminal local task IDs.
3. Persist returned status, results, usage, and errors atomically.
4. Calculate local slots from this job's non-terminal records.
5. Attempt pending segments with payload-derived idempotency keys.
6. Record only accepted responses containing both task IDs.
7. Leave `TASK_QUEUE_MAXED` segments pending.
8. Sleep for a bounded polling interval and repeat.
9. On process restart, repeat from step 1; never create replacement tasks for records already accepted.

Concurrent attempts can be accepted out of segment order. Sort only for reporting and final assembly; never infer timeline order from submission time.

Delete temporary local asset records after the queue loop exits, but never delete source assets, task state, RunningHub results, or user files.

The bundled `scripts/h3gen_queue.py` implements this loop. It refuses paid submissions unless `--confirm-paid` is present, supports `--resume-only`, and derives idempotency from content hashes and request parameters. Use `--dry-run` to validate a manifest and state without contacting the local service.
