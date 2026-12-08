# Presenter and evidence editing

## Core rule

The presenter is a storytelling layer, not gap filler. Deliberately choose full presenter, full-screen evidence, split screen, or moving presenter PIP for each beat. Never let the base presenter flash for a few frames because adjacent evidence clips fail to meet.

## Full presenter beats

- Hold a full presenter shot for at least 1.2 seconds unless a motivated montage is documented.
- Use full presenter for the hook, emotional reset, personal judgment, safety note, or conclusion.
- Do not insert the presenter between two parts of one demonstration unless the narration changes idea.
- At a media boundary, let outgoing evidence meet incoming evidence. Do not rely on the presenter underneath to hide a gap.
- When a side panel appears beside the presenter, begin the presenter's position/scale move before the panel arrives so the composition never feels late.

## Circular PIP

- Use moving speaking footage. A frozen portrait or held frame is not a presenter and must not sit on screen while narration continues.
- Derive a high-resolution face-and-shoulders proxy; do not destructively crop the final render.
- Recommended horizontal diameter: 160-220 px at 1920×1080. Recommended vertical diameter: 150-210 px at 1080×1920.
- Use a restrained rim and soft shadow; avoid sticker borders, colored badges, and heavy glow.
- Audit top-left, top-right, bottom-left, and bottom-right for every source scene.
- Protect the evidence subject, labels, source line, UI controls, subtitles, and faces. Hide PIP when no honest corner exists.
- Move to a new anchor only at a source or composition change. Use a short retreat/re-entry rather than teleporting mid-shot.
- Alternate anchors only when evidence permits. Movement is not a substitute for composition.
- Keep lower anchors above captions and platform UI safety zones.

## Editorial labels

- Explain the category or meaning of the footage; do not repeat a visible error, button, or heading.
- Prefer two lines: white category plus one colored keyword.
- Place typography directly over footage with a local gradient, light stroke, or shadow. Avoid solid warning blocks and generic black cards.
- Keep the label away from the evidence subject and source line.
- End a time-bound label at least 0.04 seconds before the media cut. This prevents an outgoing label from appearing on the incoming source when the renderer treats end times inclusively.

## Preventing flashes and boundary bugs

For every media cut, inspect `t-0.08`, `t`, and `t+0.08` seconds. Reject:

- presenter flashes or frozen presenter frames;
- blank, black, source-title, or loading frames;
- outgoing labels over the next source;
- abrupt crop/scale jumps;
- PIP colliding with a newly arriving label or result;
- stale or disappearing captions;
- an action cut before the result settles;
- audio cuts between consonants or hard digital clicks.

Record scene bounds, source range, action completion, presenter mode, PIP anchor/motion, protected regions, overlay exit, and transition purpose in the edit map. Run `scripts/audit_edit_map.py` after every timing change.
