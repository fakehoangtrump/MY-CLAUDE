# Capability-based tool routing

## Purpose

Select tools by capability rather than brand. Inventory what is actually available before promising research, acquisition, authoring, narration, transcription, or media QA.

## Routing table

| Need | Use when available | Honest fallback |
|---|---|---|
| Current factual research | Web browsing, deep research, official documentation, papers, repositories | **No web research capability:** use only user-supplied sources, label time-sensitive claims `needs-research`, and do not present them as current facts. |
| Media acquisition | Browser capture, screen recorder, permitted downloader, media library | **No media acquisition capability:** create a source ledger and shot-specific acquisition plan; do not claim local assets exist. |
| Video authoring | Code-driven renderer, NLE, timeline editor, or user-approved manual tool | **No video authoring capability:** deliver a dry-run package containing the brief, script, claim ledger, manifest, edit map, and exact handoff steps. |
| Voice and transcription | Human recording, approved TTS, speech-to-text, word timestamps | No audio capability: deliver approved narration text and untimed caption copy; do not claim a narration master or synchronized captions. |
| Existing-video review | Video understanding model plus manual playback | **No video understanding capability:** complete the manual silent, audio-only, and normal passes; mark automated semantic review unavailable. |
| Paid voice or avatar | An approved provider with known quota, price, and output limits | Do not spend credits, clone a voice, train an avatar, or enable auto-recharge without explicit approval. |

Named tools such as HyperFrames, `deep-research`, `media-use`, `qwen-video-understanding`, Visualize, FFmpeg, HeyGen, or a desktop editor are optional implementations of these capabilities. Do not treat their absence as permission to fabricate results.

## Delivery status

Report the route before production and the result at handoff:

```text
Capability Route:
- research: available | supplied-sources-only | unavailable
- media_acquisition: available | planned-only | unavailable
- authoring: available | manual-handoff | unavailable
- narration: available | script-only | unavailable
- video_review: automated+manual | manual-only | unavailable

Delivery Status:
- evidence_gate: PASS | FAIL | NEEDS_RESEARCH
- asset_gate: PASS | FAIL | PLANNED_ONLY
- authoring_gate: PASS | FAIL | DRY_RUN_ONLY
- qc_gate: PASS | FAIL | QC_UNVERIFIED
- allowed_output: deliverable | dry-run package | blocked report
```

Never claim that media was downloaded, generated, rendered, previewed, watched, or verified unless the corresponding action occurred and its output was inspected.

## When to block

Return a blocked report when a requested claim lacks evidence, rights remain unresolved, required media cannot be obtained, a paid action lacks approval, or the final media cannot be inspected. A blocked report should name the missing capability, affected deliverable, evidence already available, and smallest next action that would unblock the work.
