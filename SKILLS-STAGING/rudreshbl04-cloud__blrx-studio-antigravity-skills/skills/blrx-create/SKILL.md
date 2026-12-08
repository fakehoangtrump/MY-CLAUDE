---
name: blrx-create
description: 10-stage create-from-idea video pipeline (Stages 0-9). Enforces Requirements Lock, claims_register.csv, scene_spec.json, style_profile.md, free-only assets, technical/creative QA, 100-point scorecard, and local posting prep without uploading.
---

# BLRX Create — Stages 0 to 9

Run after `blrx-start` confirms `CREATE` or `HYBRID` mode.
- **Normal mode:** stop after every stage with a Stage Gate Report (`requirements_lock.md` status, evidence paths, deviations) and wait for explicit approval.
- **AUTO MODE:** run Stages `0–9` continuously after brief confirmation while obeying every hard stop, free-only gate, QA check, and 100-point scorecard. Never upload.
- Re-read `rules/00_always_on.md`, `00_admin/requirements_lock.md`, `00_admin/style_profile.md`, and `02_creative/scene_spec.json` at the start of every stage.

## Stage Overview
0. **Initialize:** Create `<PROJECT_ROOT>/<slug>/` (`00_admin`..`08_qa`, `99_temp`), write `requirements_lock.md`, `style_profile.md`, `project_manifest.json`, `production_log.md`, `deviation_log.md`, check disk space, smoke-test needed tools.
1. **Research & Facts:** Primary/official sources first -> `01_research/claims_register.csv`. Unverified claims cannot be narrated as fact.
2. **Direction, Script, Storyboard:** Use `blrx-story-direction` (story skeleton, 6+ honest hooks, one-shot-one-action formula). Build `02_creative/scene_spec.json` and pass storyboard variety Gate `G1` & headline check `G6` before Stage 5.
3. **Assets & Licences:** Local/official/screen-recordings/free stock/original graphics first; record every asset + licence proof in `03_assets/asset_manifest.csv` & `03_assets/licences/`. Verify via `ffprobe` and viewed frames.
4. **Voice, Music, SFX:** Follow `blrx-audio`; measure real narration duration via `ffprobe`, reconcile `scene_spec.json` to audio, generate timestamps, mix with ducking (`-14 LUFS` target).
5. **Graphics & Animation:** Run Gate `G2` (3-frame style test) and Gate `G4` (`>= 40 px` text, `>= 56 px` captions); build one scene at a time (draft first) inside safe area; use FFmpeg fallback if Remotion is unavailable.
6. **Edit & Assemble:** Assemble from `scene_spec.json`, run draft QA + Gates `G3` (1 fps contact sheet), `G5` (`<= 3 s` hold), `G7` (ambience/SFX).
7. **Final Render & Technical QA:** Render platform preset (`1080x1920 @ 30 fps H.264 yuv420p AAC`), run full `blrx-qa-scorecard` technical checks.
8. **Creative Review, Repair, Scorecard:** Minimum 2 review rounds logged in `08_qa/review-log.md`, phone-size `~180 px` sheet (`G8`), template tells (`G9`), recall test (`G10`), builder versus fresh reviewer critique, **adjust values before redesigning** fixes, and evidence-backed 100-point scorecard.
9. **Posting Package & Backup:** Follow `blrx-posting-package` (`posting_package.md`, SHA256, `09_archive/`). **Never upload.**

Detailed checklists: [stage_playbooks.md](./references/stage_playbooks.md).
