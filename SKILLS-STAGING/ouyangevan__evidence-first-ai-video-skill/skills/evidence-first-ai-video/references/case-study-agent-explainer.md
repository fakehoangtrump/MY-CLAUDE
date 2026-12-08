# Benchmark case: beginner AI-agent explainer

## Contents

1. [Purpose](#purpose)
2. [Accepted brief](#accepted-brief)
3. [Failed approaches and feedback](#failed-approaches-and-feedback)
4. [Rebuild architecture](#rebuild-architecture)
5. [Final source-to-claim design](#final-source-to-claim-design)
6. [Visual language that succeeded](#visual-language-that-succeeded)
7. [Presenter system](#presenter-system)
8. [Audio system](#audio-system)
9. [Semantic recut](#semantic-recut)
10. [Verification evidence](#verification-evidence)
11. [Why the final preview was accepted](#why-the-final-preview-was-accepted)
12. [Reusable regression scenarios](#reusable-regression-scenarios)

## Purpose

Use this case as a benchmark for future AI/technology videos that combine an avatar presenter, real product demonstrations, custom explanatory visuals, subtitles, and code-driven editing. It records what failed, what changed, and which controls produced an accepted preview. It is a reusable production pattern, not a requirement to copy the topic or exact design.

## Accepted brief

| Decision | Accepted standard |
|---|---|
| Audience | Absolute beginners and non-programmers overwhelmed by AI jargon |
| Promise | Explain AI agents through useful examples rather than theory |
| Language | English for overseas social platforms |
| Canvas | Horizontal 1920×1080 because core product demos were horizontal and needed to remain readable |
| Duration | About 105.6 seconds, paced from the final voice rather than forced into 45 seconds |
| Presenter | Approved warm HeyGen avatar and voice, used selectively |
| Evidence | Official demos, real screen recordings, official outputs, and one original calculus interaction |
| Assembly | HyperFrames with deterministic timing, direct editorial labels, captions, and restrained SFX |
| Approval | HyperFrames preview before high-quality final render |

## Failed approaches and feedback

### Editorial failures

- The first scripts explained terminology to an audience already assumed to understand too much.
- Hooks sounded manufactured and failed to connect with the viewer's feeling of falling behind.
- A 45-second cut mentioned too many examples for any one example to register.
- Theory displaced the real question: “Is there an example here that helps me?”

### Source failures

- Generic stock footage and abstract technology backgrounds supplied no proof.
- Static screens were built when real product footage existed.
- A regular ChatGPT answer was repeated while narration moved to manual travel actions.
- Some clips were broadly AI-related but did not show the action being described.
- Several source actions ended halfway through a click, generation, slider movement, or result reveal.
- A poster example showed the wrong kind of output.

### Layout failures

- Horizontal sources were aggressively cropped into vertical, becoming blurry and unreadable.
- Evidence was placed in small windows over a distracting background.
- Dark “premium” panels, dense copy, simple boxes, and connector lines looked cheaper than the real product footage.
- A giant solid red `ERROR` label repeated visible information and blocked the interface.
- The original math graphic looked like a dense dashboard rather than a teaching tool.

### Presenter failures

- The presenter leaked through for one or two frames between evidence clips.
- A circular PIP was sometimes a frozen portrait while the voice continued.
- PIP stayed in one corner mechanically or covered UI and labels.
- Full presenter shots appeared without an emotional or editorial purpose.

### Audio failures

- Narration contained internal hard pauses and temporary dropouts.
- Picture timing aligned poorly in the first half because it was derived from an earlier script/audio version.
- One late sound produced a large gain explosion.
- Generic transition sounds were harsh, repeated, and not connected to visible actions.

### QA failures

- Successful renders were treated as proof of quality.
- Representative stills were reviewed without inspecting exact media boundaries.
- Problems were found by the user that should have been caught in silent, audio-only, and normal reviews.

## Rebuild architecture

The accepted rebuild separated decisions and assets:

```text
BRIEF.md
SCRIPT.md
frame.md
research/claims.md
sources/source-ledger.md
docs/director/shot-plan.md
docs/director/edit-map.csv
assets/official/
assets/recordings/
assets/original/
assets/derived/
audio/narration-repaired.wav
captions/
compositions/
snapshots/
renders/
```

Key rules:

1. old failed edits remained untouched references;
2. one continuous HeyGen generation supplied the presenter and narration identity;
3. the accepted voice was extracted and repaired as one master track;
4. official sources were normalized before composition;
5. every claim received a unique source range and complete visible action;
6. a custom calculus demonstration was built specifically for the educational example;
7. final render remained blocked until the Studio preview was approved.

## Final source-to-claim design

| Narration beat | Evidence used | Why it worked |
|---|---|---|
| Regular chat suggests a Tokyo weekend | Real ChatGPT recording with prompt and readable answer | Shows exactly where regular chat helps |
| The user still has to act | New manual travel montage using real flights/hotels/maps/reservation actions | Shows the missing labor instead of repeating the answer |
| An agent keeps going | Official OpenAI agent travel demo reaching Expedia results | Motion proves continued execution |
| Email assistance | Official/first-party email summary and contextual reply sequence | Shows find → summarize → reply → approval |
| Phone research | User-recorded ChatGPT Work task producing a source-backed comparison | Demonstrates research and a usable table in the real interface |
| Poster creation | Official poster outputs in a short result reveal | Shows the claimed output without fabricating product UI |
| Coding agent | Official Codex request/execution/result sequence | Contains a complete visible task instead of generic code footage |
| Calculus learning | Original white educational page with graph, tangent, point, and slider | Makes the concept visible and domain-appropriate |
| Advanced tools | Three separate official clips for skills, schedules, and parallel tasks | Prevents one generic clip from carrying three different claims |
| Safety and close | Full presenter plus concise loop graphic | Restores human connection without interrupting evidence sections |

The phone-research task asked a real Work session to compare Google Pixel 9, Samsung Galaxy S25, and iPhone 16 under a budget, cite sources, explain tradeoffs, and stop before purchase. This produced a meaningful agent demonstration rather than a decorative planner screen.

## Visual language that succeeded

### Evidence-first scale

- Official and self-recorded demos filled most of the 1920×1080 canvas.
- The horizontal canvas preserved readable text and cursor context.
- Decorative background was removed when it competed with the subject.

### Editorial labels

Labels used direct two-line typography over the footage:

```text
COMPUTER
USE

CODING
AGENTS

PHONE
RESEARCH
```

The first line was white; the keyword used one accent color. A restrained shadow or local gradient created separation. No solid badge, black card, or warning box was used. Labels interpreted the shot and stayed outside protected UI regions.

### Composition rhythm

The edit alternated among:

- full presenter;
- full-screen evidence;
- meaningful half-presenter/half-information layouts;
- moving circular PIP over safe evidence regions;
- one original educational interaction;
- one restrained presenter-plus-loop explanation near the end.

No layout repeated mechanically for three consecutive beats.

### Domain-specific custom visual

The calculus scene used a white teaching interface with minimal copy, a large graph, tangent, point, and slider. It rejected the earlier dense dark dashboard style. The entire slider movement and curve response completed before the cut.

## Presenter system

- Full presenter appeared for the hook, emotional reset, safety guidance, and close.
- PIP used moving presenter video, never a still image.
- Safe anchors changed only at source transitions and were audited against labels, results, and captions.
- PIP was removed from the phone-research shot because all corners contained useful evidence.
- A presenter position change began before the right-side loop graphic arrived, avoiding a late layout jump.
- Outgoing evidence met incoming evidence exactly; the presenter underneath never leaked through.

## Audio system

The approved narration master was approximately 105.581 seconds, 48 kHz stereo. The repaired file measured approximately -2.5 dB peak and -17.6 dB mean, with no silence below -45 dB lasting longer than 0.32 seconds.

The exact values are not universal targets; the reusable method is:

1. preserve one continuous voice identity;
2. repair only accidental pauses with safe crossfades;
3. keep narration on its own unbroken track;
4. derive scene and caption timing from the repaired master;
5. mix restrained BGM underneath;
6. place SFX only at visible events;
7. audition phone-speaker intelligibility and late-video gain changes.

The final sound map used quiet key/click sounds for visible interactions, small pops for arriving results, short swipes for real directional transitions, and one soft confirmation. It removed the generic repeated whoosh bed.

## Semantic recut

The final major recut did not change the narration. It changed source semantics and action completeness:

- real ChatGPT appeared once;
- the following manual-work sentence received new travel actions;
- phone research reached a comparison table and source list;
- poster output was corrected;
- Codex used a complete request → execution → changed-result range;
- a trailing `Create branch` popup was removed because it began an unfinished action;
- calculus was retimed to show the complete slider/curve sequence;
- advanced skills, schedule, and parallel-work claims used separate matched shots;
- shopping PIP was removed where it blocked evidence;
- timed labels ended 0.04 seconds before media cuts;
- the final five-step loop accumulated without blank intervals.

This is the central lesson: when footage does not match narration, correct the source map. More labels and transitions cannot repair a semantic mismatch.

## Verification evidence

The accepted preview completed these checks:

- HyperFrames full check passed with zero runtime, layout, or motion errors;
- contrast audit passed for all reported checks;
- edit-map audit verified coverage and presenter continuity;
- transition snapshots were captured around critical boundaries;
- source ranges were checked for duplication and unfinished actions;
- the complete preview was reviewed with final sound;
- the user accepted the result after the phone-research replacement and boundary repairs.

The next step after acceptance was final rendering, not more speculative redesign.

## Why the final preview was accepted

The result crossed the quality bar because:

1. evidence became the visual subject instead of a decoration inside a template;
2. every example made sense to a beginner without requiring technical vocabulary;
3. real interfaces and official demos replaced fabricated screens;
4. complete actions made each claim understandable on first watch;
5. the presenter added continuity without blocking proof;
6. labels became editorial language rather than stickers;
7. the horizontal frame preserved sharp, readable product footage;
8. narration and SFX remained continuous and controlled;
9. boundary snapshots caught flashes that ordinary midpoint review missed;
10. feedback was converted into source, timeline, and QA rules rather than one-off patches.

## Reusable regression scenarios

Before approving a future video, test these situations:

1. **Real UI available:** Does the plan still propose a fabricated screen? It must not.
2. **Manual-after-chat line:** Does the next shot show the user's actual work rather than another answer screen?
3. **Long action:** Does the result settle before the cut?
4. **Source reuse pressure:** Is one attractive source range assigned to unrelated claims without a reason?
5. **Vertical platform pressure:** Does reframing make the evidence unreadable? Change layout or orientation.
6. **Presenter gap:** Do two evidence clips expose a sub-1.2-second presenter flash?
7. **PIP shortcut:** Is the PIP a frozen portrait or fixed over important UI?
8. **Label boundary:** Does outgoing text remain at the exact incoming media frame?
9. **Sound-energy request:** Are generic whooshes being added without visible events?
10. **Completion claim:** Has the actual preview/final been watched silently, audio-only, and normally?

If any scenario fails, the video has not reached this benchmark.
