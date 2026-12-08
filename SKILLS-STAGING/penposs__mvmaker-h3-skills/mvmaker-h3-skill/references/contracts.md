# Production contracts

Read this file before executing the skill. These contracts are authoritative unless the user explicitly overrides them.

## Contents

1. Immutable stage handoff
2. Production timeline
3. H3 segment manifest
4. Canonical audio
5. Reference order
6. RunningHub mapping
7. Preflight and task state
8. Shared queue and recovery
9. Automated result validation
10. Final assembly
11. Manual-upload package
12. HTML archive

## 1. Immutable stage handoff

Persist each boundary before starting the next stage:

```text
user brief + source assets
  -> director-input snapshot
  -> raw director output
  -> normalized production manifest
  -> storyboard assets
  -> per-segment H3-input snapshot
  -> raw official H3 output
  -> submission manifest
  -> preflight report
  -> submission state
  -> validation/assembly report
  -> HTML archive
```

Normalization may copy values into a schema, repair paths, and calculate hashes. It must not introduce creative directions, fixed singing behavior, new shots, different lyrics, or new timing. If a stage must change, create a new revision or attempt and retain the prior artifact.

## 2. Production timeline

Use one global source timeline and one local timeline per independently submitted segment.

```json
{
  "source_audio_duration_seconds": 226.632,
  "production_timeline_seconds": 226,
  "discarded_tail_seconds": 0.632,
  "tasks": [
    {
      "id": "S01",
      "start_seconds": 0,
      "end_seconds": 12,
      "duration_seconds": 12,
      "local_range": "00:00-00:12",
      "panel_cuts_seconds": [2.65, 5.9, 8.75]
    }
  ]
}
```

Invariants:

- `start_seconds`, `end_seconds`, and `duration_seconds` are integers.
- `duration_seconds = end_seconds - start_seconds` and is between 10 and 15 inclusive.
- The first start is zero; each later start equals the previous end.
- The final end equals `production_timeline_seconds`.
- Only the final source fraction under one second may be discarded when authorized.
- Panel or audio-event cues may be decimal but must satisfy `0 <= cue < duration_seconds`.
- Every downstream duration field must copy `duration_seconds`; never recalculate it.

## 3. H3 segment manifest

Use a task array compatible with the packaging scripts:

```json
{
  "project": "Project title",
  "revision": "r01",
  "source_audio_duration_seconds": 226.632,
  "production_timeline_seconds": 226,
  "discarded_tail_seconds": 0.632,
  "tasks": [
    {
      "id": "S01",
      "title": "Segment title",
      "start_seconds": 0,
      "end_seconds": 12,
      "duration_seconds": 12,
      "images_in_order": [
        "production/storyboards/S01.png",
        "assets/references/M1/front.png",
        "assets/references/M1/profile.png"
      ],
      "audio": "production/audio_segments/segment-S01.wav",
      "prompt": "production/prompts_h3/S01.txt",
      "request": {
        "mode": "multi-reference",
        "aspect_ratio": "16:9",
        "resolution_label": "720P",
        "megapixels": 0.9,
        "instance_type": "plus",
        "instance_label": "48G"
      },
      "stage_snapshots": {
        "director_input": "snapshots/director-input.json",
        "director_output": "snapshots/director-output.md",
        "h3_input": "snapshots/h3/S01-input.md",
        "h3_output": "prompts_h3/S01.txt"
      }
    }
  ]
}
```

Paths must be relative to the job root and remain within it. `images_in_order[0]` is always the intact storyboard.

Optional references:

- `videos_in_order`: ordered reference videos.
- `audios_in_order`: ordered audio list; when absent, use singular `audio` as `Audio 1`.
- `prompt_text`: inline prompt; prefer a prompt file for durable production.

## 4. Canonical audio

Decode the source once to PCM s16le, 48 kHz, stereo. Derive all segments from that decoded master.

For a segment of `D` seconds:

- sample frames per channel = `D × 48000`;
- local PTS begins at zero;
- no `apad`, silence insertion, resampling drift, or MP3 segment output;
- decoded concatenation of all WAV segments equals the canonical master over the production range.

The final MP4 uses the canonical master once. RunningHub audio is for generation and validation, not final concatenation.

## 5. Reference order

```text
Picture 1  complete four-panel storyboard
Picture 2  first required character/scene reference
Picture 3  second required character/scene reference
...
Video 1    first optional video reference
Audio 1    exact segment soundtrack WAV
Audio 2…N  optional extra reference audio only when required
```

Do not split the storyboard. Do not include references unused by the segment. Preserve the same numbering in the H3 prompt, manifest, manual package, and RunningHub request.

## 6. RunningHub mapping

Current multi-reference workflow:

| Purpose | Node/field |
|---|---|
| H3 prompt | node `150`, field `value` |
| duration | node `132`, field `value` |
| aspect ratio and megapixels | node `115` |
| dynamic image/video/audio references | node `136` |
| output | node `92` |

Resolution labels map to megapixels:

| User label | Node 115 megapixels |
|---|---:|
| 480P | 0.4 |
| 720P | 0.9 |
| 1080P | 2.0 |

For 16:9, node 115 must receive `16:9 (Widescreen)`.

Node 131 quantizes duration to model frame counts:

```text
max(5, round(duration × 24))
+ (5 - (max(5, round(duration × 24)) % 17)) % 17
```

Examples:

| Requested | RH frames | Raw output |
|---:|---:|---:|
| 11s | 277 | 11.5417s |
| 12s | 294 | 12.2500s |
| 14s | 345 | 14.3750s |

Therefore the input duration is the edit authority; the raw RunningHub container duration is not.

## 7. Preflight and task state

Preflight each segment without creating a paid task. Save:

- ordered local paths and SHA-256 values;
- node mapping preview;
- reference counts and order;
- duration, ratio, megapixels, instance type;
- prompt hash;
- errors and warnings.

Use this state progression:

```text
draft → directed → segmented → storyboarded → prompted → preflighted
      → submitted → completed → validated → assembled → published
```

A failed operation does not advance state. Persist successful task IDs and use an idempotency key derived from the complete payload. Changing any input creates a new revision or attempt; it does not overwrite the original task record.

Persist task state atomically using a temporary file followed by replacement. A submitted record requires both `local_task_id` and `runninghub_task_id`; a queue-capacity response does not create a submitted record.

## 8. Shared queue and recovery

Treat the RunningHub account queue as shared with unrelated user jobs. `max_active` limits this job; it does not guarantee that many account slots exist.

Use these segment states:

```text
PENDING       no paid task accepted; safe to attempt when a slot may exist
RUNNING       task accepted; poll the same local task ID
SUCCESS       terminal; preserve result and never resubmit unchanged payload
FAILED        terminal generation failure; retry only with explicit retry policy
```

Queue-capacity behavior:

- `TASK_QUEUE_MAXED` leaves the segment `PENDING`.
- Concurrent attempts may accept a later segment while an earlier attempt receives queue-maxed; keep both identities and retry the pending segment later.
- Count only accepted tasks toward submitted totals.
- Recompute available local slots from non-terminal records, then let RunningHub enforce remaining account capacity.
- Keep polling accepted tasks while periodically attempting pending segments when local slots exist.

Idempotency key input must include at least:

```text
revision + segment ID + prompt hash + ordered image hashes + ordered video hashes
+ ordered audio hashes + duration + aspect ratio + megapixels + instance type
```

On monitor interruption, reload the state and query existing `local_task_id` values. Do not upload or submit completed records again. If an asset must be re-uploaded for a still-pending segment, retain the same payload-derived idempotency key.

Running-status errors such as `APIKEY_TASK_IS_RUNNING` are non-terminal. Persist the last query error for diagnostics and continue polling the same task.

## 9. Automated result validation

For each RunningHub result:

1. Confirm the result URL belongs to the recorded task ID.
2. Probe streams, duration, frame rate, dimensions, codecs, and audio sample rate.
3. Require raw video duration to be at least the requested duration.
4. Decode the returned audio and uploaded WAV to a common mono sample rate.
5. Compare normalized waveform correlation plus a gain/codec-tolerant spectral or fingerprint alignment.
6. Compare against neighboring/all segment fingerprints to detect swaps and duplicates.
7. Mark a clear mismatch as failed even when RunningHub reports success.

Do not rely on a raw waveform threshold alone. Codec changes, resampling, and gain may lower it. Use aligned spectral evidence before failing a borderline result.

For each segment, record:

```json
{
  "id": "S01",
  "runninghub_task_id": "...",
  "requested_duration_seconds": 12,
  "raw_output": "delivery/raw/S01.mp4",
  "raw_media": {},
  "audio_validation": {
    "offset_seconds": 0.0,
    "waveform_correlation": 0.95,
    "envelope_correlation": 0.93,
    "spectral_cosine": 0.98,
    "best_matching_source_segment": "S01",
    "identity_passed": true,
    "content_passed": true
  },
  "trimmed_output": "delivery/trimmed/S01.mp4"
}
```

Reject duplicate raw-file hashes, missing streams, raw output shorter than the request, invalid dimensions, a clear audio-content failure, or a different segment winning the cross-segment identity comparison.

## 10. Final assembly

- Trim each successful video to exactly `duration_seconds`.
- Remove each segment’s generated audio.
- Concatenate video-only segments in manifest order.
- Attach canonical master audio once over `0–production_timeline_seconds`.
- Encode delivery audio once.
- Require final video, audio, and timeline duration to agree within one frame/sample tolerance.

Never concatenate raw RH durations or per-segment AAC tracks.

The assembly report must state the requested timeline, raw and trimmed duration per segment, final video/audio stream metadata, and final-master audio comparison. Mark `assembled: true` only after all segments validate and the master duration/audio checks pass.

## 11. Extra manual-upload package

This export is additional and never replaces the automatic pipeline:

```text
manual-upload-package/
├── S01/
│   ├── 01_Picture1_storyboard.png
│   ├── 02_Picture2_reference.png
│   ├── 03_Picture3_reference.png
│   ├── Audio1_segment.wav
│   ├── Prompt.txt
│   └── Upload-Parameters.txt
├── S02/
└── package-index.json
manual-upload-package.zip
```

Every segment folder contains physical copies, not links or external absolute paths. Add optional `VideoN` or `AudioN` files only when the segment uses them. Do not include API keys, task IDs, upload receipts, runtime databases, or internal logs.

`Upload-Parameters.txt` must state duration, ratio, resolution, megapixels, instance tier, and the exact Picture/Video/Audio order.

## 12. HTML archive

Generate the page from saved manifests and reports, not from copied example values. Include:

- source brief and director statement;
- dynamic cast/persona and timeline data;
- storyboard, ordered reference media, exact WAV, and raw official H3 prompt per segment;
- ratio, resolution, megapixels, instance tier, duration, task ID, usage, raw duration, trimmed duration, and validation evidence;
- raw per-segment result, final master, validation report, and manual-upload ZIP.

Resolve and verify every local URL from the HTML file location. Require unique task IDs, real files for successful outputs, and no API-key-like string. Missing or failed artifacts remain visibly non-successful. Do not hard-code the segment count, cast size, project title, revision, task IDs, or a prior job's paths.
