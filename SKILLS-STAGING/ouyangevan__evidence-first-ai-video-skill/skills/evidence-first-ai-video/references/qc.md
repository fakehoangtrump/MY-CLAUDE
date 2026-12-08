# Final quality gates

## Blocking editorial gates

- Every factual statement has a traceable source.
- Every scene directly supports its current narration.
- No source range silently illustrates two unrelated claims.
- No unrelated stock footage, fake product UI, or generic dashboard fills an evidence gap.
- Titles, labels, and narration avoid unsupported hype, jargon dumps, and repeated generated-sounding patterns.
- Beginner-facing videos prioritize recognizable examples over professional theory.
- Limitations, rollout status, prices, permissions, and uncertain claims are qualified.

## Blocking evidence and visual gates

- Output uses the chosen aspect ratio and resolution because it preserves evidence, not because a platform default was followed blindly.
- Screens, controls, charts, faces, and logos remain legible at normal playback size.
- The focal subject stays in the safe frame. Captions, labels, PIP, and platform UI do not cover it.
- Every demonstration contains a complete setup → action → result → settle sequence.
- Motion evidence is shown as video. Still photos do not replace a real demonstration.
- No repeated filler, accidental freeze, incomplete action, misleading crop, or mismatched B-roll remains.
- No shake, subpixel drift, unintended rotation, crooked capture, random zoom, or continuous source motion.
- Soft images are replaced, reduced, or framed instead of enlarged full-screen.
- Real demos occupy enough of the canvas to be understood; a decorative background never competes with tiny evidence.
- No dense card walls, fake-premium black screens, generic box-and-line layouts, giant badges, or labels that repeat visible UI.
- Two-line editorial labels integrate into footage and clear at least 0.04 seconds before the next media boundary.

## Blocking presenter gates

- No accidental full-presenter re-entry is shorter than 1.2 seconds.
- Adjacent evidence scenes meet without exposing the base presenter, a blank frame, or an unintended title frame.
- PIP contains moving speaking footage, not a frozen portrait.
- PIP uses a scene-specific safe anchor and is hidden when no corner is safe.
- PIP moves only at motivated boundaries and does not remain mechanically fixed for the entire sequence.
- Presenter motion begins before adjacent panels arrive; the layout never catches up after the fact.

## Blocking timing and audio gates

- The final edit uses one continuous narration master.
- Narration and evidence agree in the first half, middle, and ending.
- Captions were timed from the final audio and match spoken words.
- No unintended pause feels like the video stopped; inspect internal gaps above roughly 420 ms for fast social pacing.
- Dialogue is audible, consistent, unclipped, and free of hard cuts, gain explosions, or sudden timbre changes.
- BGM remains below speech and does not pump.
- SFX are event-driven, low-level, short-faded, and matched to visible clicks, state changes, directional motion, or approval.
- Generic whooshes are not placed at every cut. SFX never mask a consonant or create a false action.
- The first three seconds give a concrete reason to continue watching.

## Source-to-claim pass

Read the narration one line at a time while watching only the matching shot:

1. identify the noun or action the line promises;
2. point to the exact evidence on screen;
3. confirm it becomes readable before the line ends;
4. confirm the action finishes;
5. confirm the next cut starts a new idea.

If any line cannot pass, replace the source, rebuild the derivative, or rewrite the line. Do not cover the mismatch with extra text.

## Boundary pass

For every media or layout boundary, capture `t-0.08`, `t`, and `t+0.08`. Check:

- outgoing source has ended cleanly;
- outgoing overlay is already gone;
- incoming source has no loading/title/black frame;
- presenter and PIP do not flash;
- captions remain continuous;
- no duplicated frame, crop jump, or unfinished cursor motion appears.

## Three-pass viewing

1. **Silent picture pass:** judge meaning, focal point, crop, repetition, action completion, motion, labels, and transitions.
2. **Audio-only pass:** judge narration continuity, pacing, pronunciation, loudness, BGM, SFX, clicks, and hard silences.
3. **Normal pass:** judge semantic sync, attention flow, comprehension, and whether the video feels authored rather than assembled.

Do all three on the actual preview or final MP4, not only on source clips.

## Inspection sequence

1. Run composition lint/check and confirm every media dependency resolves.
2. Run `scripts/validate_manifest.py` and `scripts/audit_edit_map.py`.
3. Snapshot scene starts, middles, result holds, and every boundary triplet.
4. Inspect a contact sheet for repeated sources, low-change holds, card-wall patterns, and accidental aspect changes.
5. Render or open a complete preview with the final audio mix. If authoring capability is unavailable, stop with `DRY_RUN_ONLY` and do not claim these media checks passed.
6. Perform source-to-claim, silent, audio-only, and normal passes.
7. If the user requested a preview gate, obtain preview approval before high-quality render.
8. Inspect metadata: duration, dimensions, frame rate, pixel aspect, codecs, audio stream, peak level, and file size.
9. Record timestamped concerns. Do not call a problem fixed until the revised file is watched.

## Safe cleanup

- Keep final exports, active composition, source ledger, manifest, approved narration, captions, licenses, permissions, and irreplaceable originals.
- Treat proxies, caches, waveform data, temporary crops, and failed previews as regenerable only after they are proven unused.
- Preserve unknown files or move them into a dated `_review-before-delete` folder.
- Delete recursively only inside the verified project root.
