# Director playbook

## Contents

1. [Definition of done](#definition-of-done)
2. [Decision layers](#decision-layers)
3. [Phase 0: isolate old work](#phase-0-isolate-old-work)
4. [Phase 1: audience, promise, and script](#phase-1-audience-promise-and-script)
5. [Phase 2: continuous voice master](#phase-2-continuous-voice-master)
6. [Phase 3: source-to-claim planning](#phase-3-source-to-claim-planning)
7. [Phase 4: acquire and prepare evidence](#phase-4-acquire-and-prepare-evidence)
8. [Phase 5: build the visual system](#phase-5-build-the-visual-system)
9. [Phase 6: assemble in the authoring surface](#phase-6-assemble-in-the-authoring-surface)
10. [Phase 7: sound and captions](#phase-7-sound-and-captions)
11. [Phase 8: preview and QA](#phase-8-preview-and-qa)
12. [Phase 9: render, delivery, and cleanup](#phase-9-render-delivery-and-cleanup)
13. [Feedback-led rework loop](#feedback-led-rework-loop)

## Definition of done

A finished video satisfies all of these:

- a first-time viewer understands the point without pausing;
- every factual line has a source and every shot matches its line;
- every visible action completes before the cut;
- the real interface or real result is shown whenever it exists;
- presenter, PIP, captions, labels, and evidence never fight for the same region;
- narration is one continuous, audible track;
- SFX support visible events without interrupting speech;
- every source boundary has been inspected before, at, and after the cut;
- the user has approved the preview when a preview gate was requested;
- the actual final file has passed silent, audio-only, and normal playback reviews.

Technical success is necessary but insufficient. A composition can lint, render, and still fail editorially.

## Decision layers

Create and keep these layers separate:

| Layer | Question it answers | Typical file |
|---|---|---|
| Brief | Who is this for and why should they watch? | `BRIEF.md` |
| Script | What exactly is spoken? | `SCRIPT.md` |
| Visual language | What must the video feel like, and what is forbidden? | `frame.md` or design note |
| Claim ledger | Which facts are verified? | `research/claims.md` |
| Source ledger | Where did each asset originate? | `sources/source-ledger.md` |
| Shot plan | What should happen at each meaning change? | `docs/director/shot-plan.md` |
| Edit map | What source range, action, PIP, overlay, and SFX occupy each time range? | `docs/director/edit-map.csv` |
| QC evidence | What was checked and what remains? | `qc/` |

Do not let an old composition override a new brief. Do not let a convenient asset rewrite the narration.

## Phase 0: isolate old work

When rebuilding a failed video:

1. preserve the last render and sources;
2. mark the old composition as a failed reference;
3. extract only verified assets, proven code, and useful timing data;
4. create a new project or clearly separated revision path;
5. document what must not be inherited: wrong aspect, mismatched clips, bad audio joins, fake UI, or obsolete text.

Do not repeatedly patch a timeline whose basic script, aspect ratio, or evidence logic is wrong. Rebuild the decision layers first.

## Phase 1: audience, promise, and script

### Audience floor

Write down the minimum assumed knowledge. For absolute beginners:

- avoid definitions before examples;
- do not explain a pile of acronyms in one sentence;
- use everyday needs—travel, email, shopping, study, creative work—before advanced architecture;
- tell the viewer what they can picture or try, not what category to memorize.

### Hook test

The opening should provide one of:

- recognition: “I keep seeing these terms and feel behind”;
- a visible result the viewer wants;
- a concrete mismatch between expectation and reality;
- a credible number or result with immediate evidence.

Reject an opening that sounds inserted to satisfy a hook formula.

### Script-to-proof loop

For each sentence:

1. identify its visible noun, action, or result;
2. find the evidence before final wording;
3. simplify the line until the evidence can prove it;
4. add a limitation or permission point when needed;
5. remove lines that require generic filler.

Read [script-edit.md](script-edit.md) before approval.

## Phase 2: continuous voice master

1. Generate or record the approved script once as a continuous performance.
2. Preserve the original voice file.
3. Extract a 48 kHz WAV working master when the source is video.
4. Measure duration, peak, mean loudness, and internal silence.
5. Repair dead air or one local pronunciation only with crossfaded edits; do not rebuild the whole voice from sentence fragments.
6. Transcribe the final repaired master with word timestamps.
7. Time captions and shots from this file only.

Flag unexplained internal gaps above roughly 420 ms for a fast social video. A deliberate rhetorical pause may remain; an accidental TTS gap may not.

Never stretch narration to fit an old timeline. Rebuild the timeline from the accepted voice.

## Phase 3: source-to-claim planning

Copy the manifest and edit-map templates. For each scene record:

- narration start/end and exact claim;
- source owner, URL, rights, local master, source in/out;
- what appears during the first second;
- complete action path and result hold;
- protected UI/faces/text;
- aspect-ratio treatment;
- full presenter, split, PIP, or hidden;
- PIP anchor and whether the presenter footage is moving;
- editorial label and overlay end;
- transition reason and event-driven SFX;
- explicit reason for any reused source range.

Run `audit_edit_map.py` before building. Fix the map rather than hoping the composition will hide gaps.

## Phase 4: acquire and prepare evidence

### Acquire in priority order

1. official/first-party video;
2. self-recorded real interface;
3. reproducible public demo;
4. original demonstration;
5. sourced explanatory graphic.

Do not substitute generic stock or fabricated product screens.

### Audit every master

Check provenance, rights status, privacy, resolution, frame rate, duration, source title/loading frames, readability, cursor path, and whether the desired action actually finishes.

### Build claim-specific derivatives

Create a separate derived file for each use. Preserve the original. Normalize to:

- constant frame rate matching the project;
- square pixels;
- stable H.264/yuv420p or another approved delivery-friendly format;
- target canvas without destructive crop;
- complete action and a short result hold;
- no accidental source-title, loading, popup, or privacy frame.

Do not reuse one long source range across several claims simply because it is available.

## Phase 5: build the visual system

### Composition modes

Use a controlled mix:

- full presenter for recognition, judgment, reset, and close;
- full-screen evidence for demonstrations;
- presenter/evidence split when both are meaningful;
- moving circular PIP only when a corner is safe;
- one or two authored explanatory pages when no real footage can show a relationship.

Avoid repeating the same layout three times in a row.

### Evidence scale

Real UI and demos normally occupy 82-96% of a horizontal frame. Do not shrink the proof over a decorative background. If the chosen orientation makes the evidence unreadable, change the layout, recapture, or use a horizontal master.

### Editorial label system

Use direct two-line typography:

- first line: white category;
- second line: one colored keyword;
- restrained shadow or local gradient;
- no solid badge or black card;
- placed away from the focal UI;
- timed to the narration emphasis;
- removed before the next source boundary.

### Original demonstrations

When building a custom visual, design it for the concept. A math example may use a clean white teaching canvas with one graph and one large slider. Do not force every idea into the same dark dashboard or card grid.

## Phase 6: assemble in the authoring surface

1. Select an available code-driven renderer, NLE, timeline editor, or documented manual handoff. If HyperFrames is installed and appropriate, read its current Skill and project instructions.
2. Build static, readable end states before motion.
3. Place primary video as real media, not screenshots.
4. Derive all data timing from the voice master and edit map.
5. Keep transforms deterministic and settled during reading.
6. Start presenter position changes before adjacent panels arrive.
7. End outgoing labels at least 0.04 seconds before media boundaries.
8. Make adjacent evidence meet exactly; do not expose the presenter underneath.
9. Run the authoring surface's full lint, dependency, runtime, layout, and motion checks after every structural timing change. If no authoring surface is available, stop at a dry-run package.

## Phase 7: sound and captions

### Narration

Keep one uninterrupted master on its own track. Never punch holes in narration for a transition or SFX.

### BGM

Choose music after narration timing is locked. Keep it restrained, consistent, and below speech. Use section changes sparingly.

### SFX

Map sound to visible events:

| Event | Suitable sound |
|---|---|
| Prompt submitted or button clicked | quiet key/click |
| Result/table/label appears | small soft pop |
| Real directional movement | short air swipe |
| Approval or completion | soft confirmation chime |
| No visible event | usually no SFX |

Use short fades on both edges. Do not put a loud whoosh at every cut, stack several impacts, or let an effect mask speech.

### Captions

Create exact captions from the final voice transcript. Keep them in one safe lower band, away from UI and PIP. Captions do not replace editorial labels or source attribution.

## Phase 8: preview and QA

1. Run the available authoring surface's check, lint, runtime, layout, motion, and contrast checks.
2. Validate the asset manifest and audit the edit map.
3. Capture each scene start, midpoint, result, and `t-0.08/t/t+0.08` boundary triplet.
4. Build a chronological contact sheet.
5. Inspect source-to-claim alignment and source reuse.
6. Watch silent, audio-only, and normally.
7. Use video understanding as a second reviewer, not a replacement for manual viewing.
8. Open the complete preview in the available authoring surface.
9. When requested, stop for user approval before final render.

Read [qc.md](qc.md) for blocking gates.

## Phase 9: render, delivery, and cleanup

After approval:

1. render the high-quality final;
2. verify duration, dimensions, frame rate, pixel aspect, video codec, audio stream, and loudness;
3. repeat the three viewing passes on the final MP4;
4. keep the project, source ledger, manifest, final audio, captions, and originals;
5. delete only confirmed regenerable files within the project root.

## Feedback-led rework loop

Convert feedback into a system rule:

1. locate the exact timestamp and layer: script, source, derivative, layout, presenter, sound, or renderer;
2. describe the visible/audible symptom without defending the implementation;
3. identify whether the root cause is local or structural;
4. add or update a deterministic check when possible;
5. repair the source layer, not just the surface symptom;
6. rerun the boundary and three-pass reviews;
7. preserve the accepted fix as a reusable template or reference.

Examples:

- “Presenter flashes for one frame” → timeline coverage and boundary rule, not a fade patch.
- “This demo makes no sense” → replace the source-to-claim mapping, not add more text.
- “Audio cuts out” → rebuild a continuous narration master, not hide the gap under music.
- “The vertical crop is blurry” → change canvas/layout or recapture, not sharpen the destroyed crop.
