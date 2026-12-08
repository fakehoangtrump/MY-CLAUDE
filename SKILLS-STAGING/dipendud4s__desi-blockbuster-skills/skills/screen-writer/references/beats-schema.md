# Beats Schema, Genre Formulas & Writer Critic Rules

This reference defines the `beats.json` contract produced by `screen-writer` and consumed by `production-designer`, `director`, and `editor`.

---

## 1. JSON Schema (`beats.json`)

```json
{
  "project_title": "String",
  "genre": "String — Primary / optional hybrid (e.g. 'Mythological Epic / Mass Action')",
  "aspect_ratio": "2.39:1 | 16:9 | 9:16",
  "tone_palette": "String — e.g. 'Monsoon Slate & Temple Gold'",
  "music_plan": {
    "mode": "external_track_in_edit | sfx_only_in_seedance",
    "drop_beat_id": "B02",
    "drop_beat_local_sec": 4.5,
    "drop_global_sec": 11.5,
    "notes": "0.5s silence dip before B02_S3 full-face hero reveal"
  },
  "cast_manifest": [
    {
      "id": "CHAR_HERO",
      "name": "Vikram",
      "source": "user_image | generate_sheet",
      "user_image_ref": "Optional path/filename if supplied by user",
      "build_lock": "Broad-shouldered athletic build, late 30s, 6ft",
      "wardrobe_anchor": "Charred black linen kurta, heavy brass kada, mud-stained dhoti",
      "distinguishing_features": "Diagonal scar across left brow, thick beard, intense eyes"
    }
  ],
  "location_manifest": [
    {
      "id": "LOC_COURTYARD",
      "name": "Rain-lashed Ancient Temple Courtyard",
      "source": "user_image | generate_plate",
      "user_image_ref": "Optional path/filename if supplied by user",
      "time_of_day": "Pre-dawn storm",
      "lighting_anchor": "Cold cyan moonlight + warm flickering oil torches (diyas)",
      "geography": "Left: carved stone colonnade; Center: wet basalt steps; Right: giant bronze bell"
    }
  ],
  "beats": [
    {
      "beat_id": "B01",
      "title": "The Calm Before the Storm",
      "duration_sec": 7,
      "dramatic_function": "Setup | Escalation | Elevation | Payoff | Transition",
      "retention_role": "Optional (required for 30s/60s Shorts): in_medias_res_hook | peak_1 | valley_1 | peak_2 | valley_2 | peak_3 | loop_button",
      "location_id": "LOC_COURTYARD",
      "character_ids": ["CHAR_HERO"],
      "audio_cue": {
        "type": "silence_tension | percussion_build | bass_drop_impact | chorus_swell",
        "drop_timestamp_sec": 4.5,
        "sfx_notes": "Pounding rain, thunder rumble, heavy wet footsteps, single dhol strike at 4.5s"
      },
      "micro_shots": [
        {
          "shot_id": "B01_S1",
          "start_sec": 0.0,
          "end_sec": 2.0,
          "framing": "Low-Angle Medium Wide",
          "events": 1,
          "action": "Rain lashes empty basalt steps; flickering torchlight reflects in rising puddles.",
          "camera_intent": "Slow creeping dolly-in toward center steps"
        },
        {
          "shot_id": "B01_S2",
          "start_sec": 2.0,
          "end_sec": 4.5,
          "framing": "Low-Angle Medium",
          "events": 2,
          "action": "Bare feet splash into a puddle; camera tilts up past mud-stained dhoti to a clenched fist wearing a brass kada.",
          "camera_intent": "Continuous upward tilt"
        },
        {
          "shot_id": "B01_S3",
          "start_sec": 4.5,
          "end_sec": 7.0,
          "framing": "Tight Close-Up (85mm)",
          "events": 1,
          "action": "Lightning flashes across the hero's scarred brow as he snaps his gaze upward toward the temple bell. Hold.",
          "camera_intent": "Locked push-in synced to 4.5s dhol strike"
        }
      ]
    }
  ]
}
```

---

## 2. Seedance 2.5 Beat Duration & Event Rules

| Beat Duration | Micro-Shots | Max Events / Shot | Max Events / Beat | Best For |
|---|---|---|---|---|
| **5 seconds** | 1–2 shots | 1 event | 2 events | Single wow reveal, impact insert, teaser hook |
| **7 seconds** | 2–3 shots | ≤ 2 events | 4 events | **Default workhorse**: Setup → Escalation → Payoff |
| **10 seconds** | 3–4 shots | ≤ 2 events | 5 events | Grand establishing sweep, slow-mo interval-block climax |

---

## 3. Indian Blockbuster Pacing Formulas

1. **Multi-Peak "Sawtooth" Arc (Default for 30s & 60s Shorts/Reels)**
   - **`0–5s` (`in_medias_res_hook`)**: Drop the viewer straight into a story *already happening* (mid-action, mid-confrontation, zero slow setup).
   - **`5–15s` (`peak_1`)**: First dopamine peak—a stark contrast moment, contrarian turn, or shocking visual before the swipe window closes.
   - **`valley_1` → `peak_2` → `valley_2` → `peak_3`**: Alternate brief tension dips (re-context/new stakes/silence dip) with escalating spikes, culminating in a full-scale climax drop + optional `loop_button`.
2. **The Mass Hero Entry (3 Beats / ~21s)**
   - **B01 (7s — Dread & Void)**: Crowd/antagonist arrogance + environmental omen (dust/rain/sparks). Hero unseen.
   - **B02 (7s — Fragmented Elevation)**: Feet/weapon/silhouette + 0.5s silence dip before the drop.
   - **B03 (7s — Full Reveal on Drop)**: Low-angle slow-mo push-in, cloth/cape/dust billowing in backlight, deadpan stare.
3. **The Interval Action Set-Piece (4–5 Beats / ~28–35s)**
   - **B01**: Face-off in a high-contrast arena (lit circle, rain courtyard, burning market).
   - **B02**: Antagonist strikes first → hero absorbs or sidesteps (start mid-action).
   - **B03**: Reversal ECU (weapon/fist ignition or counter-grip) → speed-ramped impact.
   - **B04**: Aftermath wide (dust cloud, shockwave, hero standing unmoved).

---

## 4. Writer Critic Checklist (Must Pass Before Handoff)
- [ ] **For 30s/60s Shorts**: `0–5s` drops into a story already in motion (`in_medias_res_hook`), `5–15s` lands **Peak 1** (contrast/contrarian/shock), and the rest of the runtime follows a **valley → peak** sawtooth curve.
- [ ] Every beat is **5s, 7s, or 10s** with **≤ 2 events per micro-shot**.
- [ ] Every character/location in `beats` exists in `cast_manifest` / `location_manifest`.
- [ ] Any user-supplied image is explicitly tagged (`source: "user_image"`) so `production-designer` preserves it instead of overwriting it.
- [ ] No impossible physics (e.g., running 10 steps + leaping + landing + punching in 2.5s).
- [ ] Zero copyrighted character/brand names.
