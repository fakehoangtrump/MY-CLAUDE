# Create Mode Stage Playbooks (Stages 0–9)

## Stage Gate Report Format (Normal Mode)
```text
STAGE <n> REPORT — <name>
Status: READY FOR APPROVAL | BLOCKED
Outputs (paths): ...
Requirements status: R1 MET (evidence) | R2 PARTIAL (why) | ...
Key decisions and why: ...
Evidence: (ffprobe snippets, frame paths, source URLs, measurements)
Deviations this stage: ...
Unresolved issues / risks: ...
Permissions needed (if any): ...
Next stage if approved: ...
Do you approve Stage <n>? (approve / revise <what> / stop)
```

## Critical Exit Checks Per Stage
- **Stage 0:** Project folders exist, no existing project overwritten, free space logged, needed tools tested with honest statuses.
- **Stage 1:** Every planned factual claim mapped in `01_research/claims_register.csv` (`Officially confirmed`, `Demonstrated`, `Third-party observation`, `Unverified`); zero `Unverified` claims slated as narration facts.
- **Stage 2:** `02_creative/scene_spec.json` complete for every scene (`id, start_s, end_s, purpose, narration, claims, visual, motion, on_screen_text, source_label, transition_out, sound, requirements_covered, status`); Gate `G1` & `G6` pass.
- **Stage 3:** Every asset has a saved licence proof in `03_assets/licences/` (no NC/ND, no watermarks) + `ffprobe` + viewed frame check.
- **Stage 4:** Real narration decodes cleanly, `scene_spec.json` reconciled to actual audio duration, loudness & peaks measured, music/SFX licences saved.
- **Stage 5:** 3-frame `G2` style test inspected before full scene build; `G4` text scan passes (`>= 40 px` floor, `>= 56 px` body captions); start/mid/end frames viewed per scene.
- **Stage 6:** Scene-to-timeline checklist complete; draft renders without decode errors; `G3`, `G5`, `G7` pass.
- **Stage 7:** Full technical QA passes (`0` decode errors, `0` unplanned black/freeze hits, loudness in range, contact sheet & per-scene frames viewed, `>= 3` sync spot checks).
- **Stage 8:** Min 2 review rounds in `08_qa/review-log.md`; 5 human-eye questions answered + `>= 3` potential viewer dislikes listed; 100-point scorecard filled with evidence (`0` hard-fail triggers).
- **Stage 9:** Platform specs & AI-disclosure rules re-verified on official help pages with URL + date; `posting_package.md` + SHA256 + local archive complete; zero upload performed.
