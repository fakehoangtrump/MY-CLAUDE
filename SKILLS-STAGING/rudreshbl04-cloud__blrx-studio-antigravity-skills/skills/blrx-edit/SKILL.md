---
name: blrx-edit
description: 8-stage edit-existing-footage video pipeline (Stages E0-E7). Protects user originals read-only, runs ffprobe ingest, builds edit plan in scene_spec.json, enforces audio-first cleanup, anti-AI-look QA, 100-point scorecard, and local archive.
---

# BLRX Edit — Stages E0 to E7

Run after `blrx-start` confirms `EDIT` mode. User originals are read-only: **never modify, move, rename, or delete originals**.

## Stages E0 to E7
- **E0. Ingest & Protect:** Check space, copy originals read-only to `03_assets/raw/`, `ffprobe` every source file (VFR/CFR, codecs, audio channels), propose low-res proxy if 4K+, write `00_admin/` (`requirements_lock.md`, `style_profile.md`, `deviation_log.md`).
- **E1. Analyse:** Build contact sheets, silence/loudness map (`ebur128`, `silencedetect`), local transcription if `.venv-whisper` is available (else `BLOCKED`, work from user notes), output `analysis_report.md` & keep/cut list.
- **E2. Edit Plan:** Write EDL (`scene_id, source_file, in_s, out_s, purpose, cut_type, graphics, caption, sound`) -> `02_creative/scene_spec.json`. Check `G1`/`G6`.
- **E3. Rough Cut:** Assemble keepers in order, fix sync, render low-res draft first (`blrx-story-direction`).
- **E4. Audio First:** Clean voice (gentle denoise, level, normalize), duck approved music, layer SFX/ambience (`blrx-audio`), measure loudness.
- **E5. Fine Cut, Graphics, Captions:** Run `G2` 3-frame style test & `G4` text scan; add cutaways, licensed B-roll, motion graphics, word-timed captions inside safe areas (`blrx-visuals`).
- **E6. Final Render & QA:** Export preset, run full technical QA + edit checks (no mid-word jump cuts, no audio pops, volume consistency) + `G3/G5/G7/G8–G10`.
- **E7. Scorecard, Posting Package, Backup:** Min 2 review rounds in `08_qa/review-log.md`, fact-check final spoken claims & caption, complete 100-point scorecard, local archive (`blrx-posting-package`). **Never upload.**

See [edit_rules.md](./references/edit_rules.md).
