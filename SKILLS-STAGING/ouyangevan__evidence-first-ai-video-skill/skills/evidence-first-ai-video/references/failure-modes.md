# Failure modes and repairs

## Contents

1. [How to use this reference](#how-to-use-this-reference)
2. [Script and audience failures](#script-and-audience-failures)
3. [Evidence and sourcing failures](#evidence-and-sourcing-failures)
4. [Aspect ratio, crop, and layout failures](#aspect-ratio-crop-and-layout-failures)
5. [Motion, labels, and transition failures](#motion-labels-and-transition-failures)
6. [Presenter failures](#presenter-failures)
7. [Audio failures](#audio-failures)
8. [QA and delivery failures](#qa-and-delivery-failures)
9. [Red flags](#red-flags)

## How to use this reference

Use each negative response as a symptom, then repair the underlying production layer. Do not merely make the complaint less visible. The tables below encode repeated real-world rework from an AI-agent explainer and similar technology videos.

## Script and audience failures

| Symptom | Root cause | Prevention | Repair |
|---|---|---|---|
| Hook sounds like a student inserted a required sentence | A hook formula replaced real curiosity | Start from recognition, useful result, or evidence | Rewrite the first 10 seconds around one viewer problem |
| Beginners leave when acronyms appear | The script tries to define everything at once | Promise one connecting idea and move quickly to examples | Remove the glossary; keep unfamiliar terms as background context |
| The middle becomes professional theory | The writer explains classification instead of usefulness | Define the audience knowledge floor in the brief | Replace theory with travel, email, shopping, creative, coding, or study examples |
| Viewers cannot tell why an example matters | The example is abstract or product-centric | Link each example to a repeated human task | Add one concrete desire, action, and visible result |
| Narration feels AI-generated | Reversal templates, formal transitions, inflated claims | Read aloud and use ordinary verbs | Remove “不是……而是……”, “not X but Y”, hype, and repeated conclusions |
| Video is fast but incomprehensible | Too many claims were compressed into a short target | Budget time by complete examples, not claim count | Delete examples or lengthen the video; never shorten every result hold |
| Brand bias distracts from the idea | One vendor is presented as the category | Use comparable examples when relevant | Say “Codex or Claude Code” rather than implying a monopoly |

## Evidence and sourcing failures

| Symptom | Root cause | Prevention | Repair |
|---|---|---|---|
| Generic Pexels robot/server/keyboard footage | Missing proof was filled automatically | Ban stock filler in the brief and tool prompt | Replace with official demo, self-recorded test, sourced graphic, or rewrite |
| Static self-built screen replaces a real product | Convenience won over authenticity | Apply real-interface priority | Record the real interface or use an official moving demo |
| One ChatGPT clip appears twice | The timeline reused an available source rather than mapping claims | Record unique source ranges in the edit map | Keep the first claim; find a new source for the second |
| ChatGPT suggests a trip, then the next line says the user must act, but the same answer stays on screen | The visual does not show the manual burden | Plan verbs, not just topics | Cut to real flights/hotels/maps/reservation actions |
| A clip is technically about AI but unrelated to the sentence | Keyword search replaced semantic review | Ask what exact noun/action the viewer should see | Reject the clip and remap the line |
| A demonstration cuts off mid-click or mid-generation | Derivative duration was forced to narration without preserving the result | Require setup → action → result → settle | Retiming, speed-ramping within reason, or use a different source range |
| An action is represented by a still | The editor captured a thumbnail instead of motion | Mark motion-dependent claims in the manifest | Restore the video or remove the claim |
| Poster line shows a slide or generic design | The source was mislabeled by broad category | Inspect the final output, not the filename | Use an official poster output or relabel the line honestly |
| Personal/private information appears | Logged-in recording was not privacy-audited | Record in a clean window and inspect every frame | Re-record; do not rely on a blur that may miss transitions |

## Aspect ratio, crop, and layout failures

| Symptom | Root cause | Prevention | Repair |
|---|---|---|---|
| Horizontal UI becomes blurry and unreadable in 9:16 | The aspect ratio was locked before asset audit | Choose orientation after inspecting core evidence | Use a horizontal master, stable split, narrow-window recapture, or result view |
| Important controls are cropped or off-center | Destructive center crop ignored the action | Record protected regions in the edit map | Reframe manually per shot or recapture |
| Product window is tiny over a decorative background | Background style was prioritized over evidence | Give real demos 82-96% of the frame | Enlarge the evidence and remove the competing background |
| Background attracts more attention than the subject | Decorative texture, movement, or contrast is too strong | Treat source footage as the background | Simplify to the presenter environment or restrained same-source context |
| Dense black screen with many lines feels awkward | Text replaced visual explanation | Limit one idea and one focal point | Use real footage, a split composition, or one authored animated page |
| “Premium” screen is only boxes and lines | Surface styling hides weak information design | Design from the concept, not a dashboard template | Build a meaningful interaction or use evidence footage |
| Math demo looks like a data dashboard | One visual system was forced onto every concept | Choose domain-specific visual language | Use a clean white teaching canvas, graph, labels, and one large control |
| Soft image is enlarged full-screen | Low-resolution source was accepted | Reject or frame soft assets during acquisition | Replace, reduce, or contain with honest scale |

## Motion, labels, and transition failures

| Symptom | Root cause | Prevention | Repair |
|---|---|---|---|
| Entire video appears to shake | Continuous transforms or subpixel animation affect source plates | Use integer/stable transforms and settle motion | Remove drift; normalize source and inspect frame-to-frame |
| Crops look crooked or “剪得很歪” | Rotation/scale was used to create energy | Keep evidence geometrically stable | Rebuild the crop without rotation and use editorial cuts for energy |
| Giant red `ERROR` badge feels cheap | Label repeats visible information and uses a heavy container | Labels interpret category and meaning | Replace with `SELF / CORRECTION` or `FAILED / THEN RETRIED` as direct type |
| Text is dense and viewers cannot find the point | Every detail became an on-screen card | One scene, one idea, one focal hierarchy | Remove most text; keep only the phrase that changes interpretation |
| Outgoing label flashes on incoming footage | Overlay and media share an inclusive end boundary | Clear overlays 0.04 seconds early | Shorten overlay and inspect boundary triplet |
| Screen flashes or turns black at cuts | Source ranges, media loading, or timeline coverage do not meet | Audit exact boundaries | Extend the correct source, remove title/loading frames, or fix coverage |
| A transition begins but is cut halfway | Transition duration exceeds the scene or next clip starts early | Plan transition purpose and available time | Shorten or remove it; prefer a clean cut over an unfinished move |
| Same visual grammar repeats mechanically | Every beat uses a card, zoom, or identical layout | Plan a composition rhythm | Alternate presenter, full evidence, split, PIP, and rare authored pages |

## Presenter failures

| Symptom | Root cause | Prevention | Repair |
|---|---|---|---|
| Presenter appears for a fraction of a second | Two B-roll clips do not meet and base video leaks through | Audit coverage and set minimum full-presenter hold | Extend evidence or make a deliberate presenter beat |
| Circular presenter “is not talking” | A still image or held frame was used as PIP | Require moving speaking footage in edit map | Replace with the matching presenter video or hide PIP |
| PIP covers labels or UI | Corner was fixed globally | Audit four anchors per source | Move at scene boundaries or remove it |
| PIP never moves for a long evidence section | Automation chose one anchor mechanically | Vary only when source safe zones change | Reassign scene-specific anchors; do not move for decoration |
| Presenter suddenly shifts after a side panel appears | Layout and presenter animations start at the same late frame | Pre-roll presenter move | Start position/scale motion before panel entry |
| Presenter returns too often | Face footage is used as filler | Reserve full presenter for human beats | Continue the evidence until the idea changes |

## Audio failures

| Symptom | Root cause | Prevention | Repair |
|---|---|---|---|
| Voice stops mid-video | Narration was assembled from clips or sliced at scene cuts | Use one continuous master | Rebuild a single track and crossfade only necessary repairs |
| Early half is out of sync but later half works | Visual timing came from draft text or old voice | Transcribe final audio first | Re-anchor every scene to final word timestamps |
| Long pause after sentences kills retention | TTS spacing was not audited | Flag internal gaps before picture edit | Shorten dead air without cutting consonants; retime visuals |
| Dialogue is too quiet | Mix was judged on desktop only | Compare on phone speakers and reference video | Raise dialogue safely, duck BGM, verify peak and perceived loudness |
| Loud blast appears late in the video | SFX/BGM clip has uncontrolled gain or wrong start | Normalize and audition each effect in context | Remove/replace it; use fades and a lower level |
| Transition sound feels harsh or “搭配很烂” | Generic whoosh was added at every cut | Use event-driven SFX only | Map click/pop/swipe/confirm to visible events; silence the rest |
| Audio click occurs at edit | Waveform is cut away from zero crossing with no fade | Keep narration uncut and fade effects | Crossfade repairs and add short effect-edge fades |
| Voice timbre changes between lines | Multiple TTS generations were joined | Generate one continuous performance | Regenerate or rebuild from one accepted voice master |

## QA and delivery failures

| Symptom | Root cause | Prevention | Repair |
|---|---|---|---|
| “Render succeeded” but video is visibly broken | Technical checks replaced viewing | Require three-pass playback | Watch the actual output and log timestamps |
| Only representative frames look good | Exact cut boundaries were never inspected | Snapshot triplets around every boundary | Fix gaps, overlay ends, and source-title frames |
| Studio preview flashes while source files seem fine | Composition timing or framework end semantics are wrong | Check preview, not only derivatives | Inspect runtime timeline and boundary inclusivity |
| Fix creates a new issue elsewhere | Local patch changed global timing | Rerun edit-map audit after timing changes | Rebuild from final audio anchors and recheck all boundaries |
| Final render was made before review | Approval gate was ignored | Put the gate in the brief | Stop at HyperFrames preview until approved |
| Cleanup removes useful sources | Unused-in-latest-cut was treated as disposable | Classify keep/regenerable/unknown | Restore from preserved originals; move uncertain files instead |

## Red flags

Stop and redesign when any of these appear:

- “We can cover the missing proof with a card.”
- “The clip is about AI, so it is close enough.”
- “The source motion is hard to fit; use a screenshot.”
- “Crop it more so it fills vertical.”
- “The presenter flash is only a few frames.”
- “A louder whoosh will make the cut exciting.”
- “The render passed, so it is done.”
- “The user can point out the remaining visual problems.”

These are signs that editorial responsibility has been pushed onto decoration, tooling, or the reviewer.
