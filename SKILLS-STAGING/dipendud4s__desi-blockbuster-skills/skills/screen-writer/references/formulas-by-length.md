# Formulas by Length — Beat Budgets & Pacing Curves

Choose the formula that matches the user's target runtime. Never squeeze a 60-second story into a 5-second clip, and never pad a 15-second reel with slow filler.

---

## 1. Runtime & Beat Matrix

| Target Runtime | Clips × Duration | Total Beats | Structure |
|---|---|---|---|
| **5 seconds** | `1 × 5s` | 1 beat | **Single Wow Hook**: Frame 0 tension → 1–2s build → 3.5s payoff + 1.5s held stare |
| **15–21 seconds** | `3 × 7s` | 3 beats | **Classic Mass Entry**: Void/Dread (`B01`) → Fragmented Reveal + Silence (`B02`) → Drop Payoff (`B03`) |
| **30–35 seconds (Shorts Default)** | `4–5 × 7s` | 4–5 beats | **Sawtooth 2-Peak Arc**: In-Medias-Res (`0–5s`) → Peak 1 (`5–15s`) → Valley (`15–21s`) → Peak 2 Climax + Loop/Button (`21–35s`) |
| **45–60 seconds (Shorts Default)** | `8–9 × 7s` (or `6 × 10s`) | 6–9 beats | **Sawtooth Multi-Peak Arc**: In-Medias-Res (`0–5s`) → Peak 1 (`5–15s`) → Valley 1 → Peak 2 → Valley 2 → Peak 3 Climax + Micro-Peak/Button |
| **90–150 seconds** | `12–20 × 7s` | 12–20 beats | **Short Film**: Two-act escalation ladder with 2–3 distinct locations and a mid-point reversal |

---

## 2. Multi-Peak "Sawtooth" Retention Arc (Default for 30s & 60s Shorts)

For Reels and YouTube Shorts (`30s` and `60s`), linear slow-burn setups lose viewers before second 8. Use the **Sawtooth Arc**:

```text
Energy / Dopamine
  ▲
  │       Peak 1 (5–15s)
  │         ●  Contrast / Contrarian / Shocking Moment
  │        / \            Peak 2             Peak 3
  │   0–5s●   \             ●                  ●   Micro-Spike
  │  (In-Medias\           / \                / \    ●
  │   Res)      \   ●     /   \      ●       /   \  / \
  │              Valley 1      Valley 2           Button/Loop
  └──────────────────────────────────────────────────────────▶ Time
```

### A. 60-Second Sawtooth Blueprint (`8–9 × 7s` beats or `6 × 10s` beats)
- **`0–5s` (`B01` first 5s) — In-Medias-Res Cold Open**: Drop the audience straight into a story *already happening* (mid-chase, blade mid-air, tense standoff, ticking bomb). Never open with an empty landscape or slow walk-in.
- **`5–15s` (`B01–B02`) — Peak 1 (First Dopamine Hit)**: Deliver a sharp **contrast moment**, **contrarian twist**, or **shocking visual/stat** (e.g., the outnumbered hero smiles and drops his own weapon; the golden idol cracks open to reveal modern circuitry). This is the spike that prevents the swipe.
- **`15–24s` (`B03–B04`) — Valley 1 (Re-Context & New Stakes)**: Brief tension dip—show *why* this is happening, the antagonist's counter-move, or a ticking deadline. Keep visual motion alive while lowering score intensity.
- **`24–38s` (`B05–B06`) — Peak 2 (Escalation / Reversal)**: Second major dopamine spike—an unexpected ally, power awakening, or brutal tactical reversal synced to a mid-track percussion hit.
- **`38–46s` (`B07`) — Valley 2 (The Breath Before Impact)**: Tight 0.5s–1.0s silence dip, eye-line lock, dust/rain suspended—priming the final drop.
- **`46–60s` (`B08–B09`) — Peak 3 (Mass Climax) + Micro-Peak / Loop Button**: Maximum-scale payoff on `drop_timestamp_sec`, followed by a final 2–3s micro-twist, deadpan stare, or seamless audio/visual loop back to `0s`.

### B. 30-Second Sawtooth Blueprint (`4–5 × 7s` beats)
- **`0–5s` (`B01` start) — In-Medias-Res Hook**: Mid-action crisis or confrontation already underway.
- **`5–14s` (`B01–B02`) — Peak 1 (Contrast / Shock)**: Immediate first payoff or contrarian turn before `15s`.
- **`14–21s` (`B03`) — Valley (Reversal / Silence Dip)**: Antagonist counters or stakes tighten; 0.5s silence dip.
- **`21–30s` (`B04–B05`) — Peak 2 (Climax Drop + Loop Button)**: Full-scale blockbuster payoff + crisp final shock/loop frame.

---

## 3. Classic "One New Toy" & Multi-Part Reveal Rule (For 15–21s Teasers & Long-Form)
When building a traditional 15–21s hero-entry teaser (not a 30s/60s sawtooth narrative), a signature weapon, vehicle, or power is **never shown whole before the musical drop**:
1. **Beat 1 (Parts)**: Show a macro detail (handle, wheel, glowing ember, shadow) + environmental reaction (dust vibrating, water rippling).
2. **Beat 2 (Silence & Silhouette)**: 0.3s–1.0s silence dip; show the hero's silhouette or back with the prop partially obscured by smoke/rain.
3. **Beat 3 (Full Reveal on Drop)**: Low-angle wide or half-orbit on the exact drop frame, showing hero + prop together at maximum scale.

---

## 4. Integrating User-Supplied Images by Length
- **5s–15s**: Keep cast to **1–2 characters max** and **1 location** so Seedance 2.5 locks user facial identity cleanly across every frame.
- **30s–60s**: Keep hero wardrobe constant across all beats (`CHAR_HERO_costume`); vary **lighting and framing** (wide courtyard → tight corridor → backlit doorway) rather than swapping outfits.
- **90s+**: Introduce at most **3–4 distinct faces** total; use silhouettes, over-the-shoulder shots, and prop inserts for secondary goons/crowds.
