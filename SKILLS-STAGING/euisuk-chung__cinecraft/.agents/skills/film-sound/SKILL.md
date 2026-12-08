---
name: film-sound
description: Plans sound effects and background music (native-audio sources, Suno music prompts, sound placement principles) from the edit plan using the wiki method, saving to projects/project-name/sound-plan.md. Use when the user wants sound design, SFX, or background music for the film.
allowed-tools: Read Write Edit Glob Grep Bash
---

# film-sound — Sound / Background Music

Builds a sound-effects and background-music plan from the edit design and the scenario's emotional curve, and saves it to `projects/<title>/sound-plan.md`.

**Argument**: title (if omitted, identify the active project).

## Read the methodology
- `wiki/sources/3-3-sound-and-music.md`
- `wiki/concepts/sound-layering.md` (diegetic/non-diegetic, the 5 placement principles, silence)
- Tools: `wiki/entities/kling.md` and `wiki/entities/veo.md` (sound effects = native audio), `wiki/entities/suno.md` (background music). Note: Sora is deprecated.

## Inputs
- `projects/<title>/edit-plan.md` (scene and cut structure) plus `scenario.md` (emotional curve and the auditory strategy from the director's notes).

## Workflow
1. **Sound effects (diegetic)** — decide the sound effects each scene needs, and split them into what you can capture via the **native audio of Kling/Veo used for video generation** and what you supplement from a sound-effects library (note copyright clearance).
2. **Background music (non-diegetic)** — write a **Suno prompt** matched to each scene's emotion (specify instrumental; genre, mood, tempo, instrumentation). For Suno's Custom mode, separate the style tags from the description.
3. **Apply the placement principles** — follow the placement principles in [[sound-layering]] (sound-effects priority, music level under dialogue, music lead-in/lead-out, one-scene-one-track, frequency separation); use the exact levels/counts from that page. Also mark where to use **silence**.

## Output
`projects/<title>/sound-plan.md` — per scene: sound-effects list and sources, Suno background-music prompt, volume/placement notes, silence points.

## Next step
`/film-subtitle <title>` (subtitles) — the finishing step.

## Principles
- `reference/` and `wiki/` are read-only. Outputs go only to `projects/`. Commit only when asked.
