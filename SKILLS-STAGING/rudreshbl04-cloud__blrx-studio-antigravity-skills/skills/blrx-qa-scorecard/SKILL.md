---
name: blrx-qa-scorecard
description: Technical QA protocol (ffprobe, blackdetect, freezedetect, ebur128, astats, decode, sync checks), anti-AI-look gates (G1-G10, M1-M10), multi-round creative review, and 100-point evidence-based scorecard with hard-fail caps.
---

# BLRX QA & 100-Point Scorecard

An exit code `0` is never proof. Every video passes both automated FFmpeg diagnostics and human-eye / fresh-reviewer inspection before final approval.

## Technical QA Protocol (Stages 6, 7, E6)
- `ffprobe`: exact container, resolution, fps, `yuv420p`, `aac 48 kHz`, duration within `±0.5 s` of plan.
- `blackdetect` (`d=0.1:pix_th=0.10`): `0` unplanned black frames.
- `freezedetect` (`n=-60dB:d=1.0`): `0` unplanned frozen holds.
- `ebur128=peak=true` & `astats`: target `-14 LUFS` (acceptable `-16` to `-12`), true peak `<= -1 dBTP`, zero clipping.
- Decode integrity: `ffmpeg -v error -i final.mp4 -f null NUL` with zero errors.
- Visual & sync inspection: `1 fps` contact sheet, start/middle/end frames per scene viewed, and `>= 3` word-timestamp sync spot checks (`<= 150–200 ms`).

## Anti-AI-Look Gates (`G1–G10`) & Stage 8 Multi-Round Review
- **G1–G7:** Storyboard variety table (`>= 5` shot/layout types per `40 s`, `>= 2` real-world scenes or logged exception), 3-frame style test (`G2`), draft 1 fps contact sheet (`G3`), text size scan `>= 40 px` (`G4`), longest hold `<= 3 s` (`G5`), varied headlines (`G6`), layered audio (`G7`).
- **Stage 8 Review Discipline:** Minimum **2 review rounds** logged in `08_qa/review-log.md`; `~180 px` 1 fps phone contact sheet (`G8`); template tell scan (`G9`); recall test (`G10`); builder versus fresh reviewer critique returning the top 3 issues with timestamps; growing ban list; **adjust values before redesigning** fixes; 5 human-eye questions; and `>= 3` things a viewer might dislike.

## 100-Point Scorecard (`100` Only With Full Evidence)
- **Technical (30)** · **Accuracy & Honesty (20)** · **Creative (30)** · **Brand (10)** · **Compliance & Delivery (10)**.
- **Hard-Fail Cap (`<= 59`):** Missing/unverified licence, fabricated demo, unsourced factual claim, uninspected/corrupted final file, missed MUST requirement, or crossed permission boundary.

See [qa_commands_and_rubric.md](./references/qa_commands_and_rubric.md) and [anti_ai_look_gates.md](./references/anti_ai_look_gates.md).
