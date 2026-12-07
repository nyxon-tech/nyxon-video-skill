# Craft numbers — motion, seams, captions, mix

Concrete defaults so results look professional without guessing. Adapted from the HyperFrames skills
(motion-doctrine, cut-the-curve, seam-craft, embedded-captions, hyperframes-audio) and our own shipped videos.

## Motion

- Ease: `power3.out` with a long settle for entrances; exits ≈ 75 % of the entrance time, `power2.in`/`power3.in`.
  Overshoot (`back.out(1.4–1.7)`) only for playful pieces; no bounce/elastic in serious work.
- Durations: fast 0.15–0.3 s · medium 0.3–0.5 s · slow 0.5–0.8 s · cinematic 0.8–2 s. One entrance ≤ 0.8 s.
  Total stagger of a group ≤ 0.5 s. First move starts 0.1–0.3 s into a scene, not at 0.
- Pause 0.3–0.75 s between an action and its result (number lands → label appears).
- Hold every text long enough to read: ~0.3 s per word + 0.5 s.
- Ambient motion: one subtle layer at most (slow drift, 1–2 % scale). A still, well-composed frame beats busy motion.
- Deterministic only: `fromTo`, no CSS animations, no infinite repeats, seeded randomness.

## Seams (transitions)

- Pick one dominant direction for the whole film and 2–3 transition types; repeat them.
- Cut mid-motion, same axis and direction on both sides, mirrored eases.
- Push/slide: travel ≈ 12 % of the frame (not fully off-screen); exit `power4.in` 0.2–0.4 s, entry `power4.out`
  at least as long; the exiting layer is gone by ~30 % of the travel.
- Zoom-through: out scale 1→1.2 + opacity→0.15 in 0.2 s; in scale 0.75→1 `expo.out` 0.5 s.
- Shader/fancy transitions: 0.3–1 s, max 1–2 per reel.
- Keep the root background opaque — any crossfade dip otherwise flashes white/black.
- QA: snapshot each cut at −0.1 s and +0.2 s to catch pops.

## Captions

- Group breaks: pause ≥ 0.5 s, sentence end, comma + ≥ 0.25 s pause, or max words (vertical 3, landscape 6) /
  2.5 s. ≥ 2 words and ≥ 0.5 s per group. In = first word − 0.08 s; out = min(next − 0.05, last word + 0.6 s).
  (`build_edit.py` does all of this.)
- Size: vertical 65–95 px, landscape 40–55 px body; ≤ 2 lines × 32–42 characters.
- One font, ≤ 2 weights, one accent colour for the active word; no italics; never animate letter-spacing.
- Readability: dark rounded box (rgba 0,0,0,.6) on busy footage; keep away from faces and platform UI.
- Leave pauses ≥ 1.5 s uncaptioned; proofread names/brands; sync within ~80 ms.

## Audio mix

- Masters: social −14…−16 LUFS, podcast/YouTube talk −16 LUFS; true peak −1.5 dBTP, LRA ≈ 11.
- Music under voice ≈ 15–20 dB below the voice (duck 0.15–0.25); attack 0.15 s, release 0.4 s; gaps in speech
  < 0.6 s count as speech (don't pump the music up between words).
- Clean voice in this order: high-pass 80 Hz → de-noise → cut mud ~250 Hz → presence ~3 kHz → compress → limit.
- 20–30 ms fades at every speech splice (no clicks).
- SFX on the exact frame of the visual event; whooshes start ~0.1 s before the cut.

## Pacing

| Piece | Shot / scene length |
|---|---|
| Energetic reel | 0.8–1.5 s |
| Standard reel | 1.2–2.5 s |
| Calm / luxury | 2.5–4 s with fades |
| Motion-graphics promo | 3–5 s per scene |
| Talking-head graphic cards† | < 60 s: every 6–8 s · 1–3 min: 8–12 s · 3–10 min: 12–20 s · longer: 20–35 s |
