# Every kind of video — structure, numbers, route

The skill is not limited to one format. Find the type, follow its structure, use the route. Formats/sizes are in
[formats.md](formats.md); any size works with `"size": [W, H]`. Numbers marked † were adapted from the HyperFrames
skills (talking-head-recut, embedded-captions, music-to-video, faceless-explainer, product-launch-video,
changelog-video) and checked against our own renders.

**Aspect from the source footage†:** source ≥ 1.5 wide → 16:9; ≤ 0.7 → 9:16; in between → 4:5 — unless the user
names a platform.

## Short vertical (Reels · TikTok · Shorts · Stories)

| Type | Structure | Numbers | Route |
|---|---|---|---|
| Montage reel (footage/photos + music) | hook shot + hook text (≤ 1 s) → 6–14 shots → payoff → end card | 1.2–2.5 s/shot, cut every 2nd beat, 15–30 s | `ingest` → `beats` → `edit.json` → `build_edit` |
| Talking head / TikTok explainer | hook sentence (≤ 3 s) → 1 idea → proof/example → CTA | pauses > 0.3–0.45 s removed, punch-in every other cut, captions 2–4 words, 30–60 s | `transcribe` → `autocut --gap 0.35` → titles → `build_edit` |
| Clips from long video (podcast/live) | the strongest self-contained 20–60 s: setup → punchline; title card with the topic | start on a sentence, end on a full stop; 3–5 clips per hour | `transcribe` → read transcript, pick → `autocut --from --to` per clip, `format: shorts` |
| Photo reel / carousel-to-reel | best photo first, Ken Burns alternating, text per photo | 1.2–2.2 s/photo | `edit.json` with photos, `music.generate` |
| Stories → reel | remove duplicates and UI stickers, keep speech, unify grade | 20–40 s | `ingest` (+`--scenes`) → `edit.json` |
| Before/after | pairs: before (1.2 s) → wipe/flash → after (1.8 s) | 3–6 pairs | `edit.json` + `transition: "slide"`/`"flash"` |
| Lyric / music video | lines exactly on vocals; cut only where music really changes (drops, stops)† | phrases ≥ 1 bar; Ken Burns 1→1.08 on calm parts† | `beats.py` + manual captions list, or `/music-to-video` |
| Ad / offer | hook (offer) → product → price/discount → urgency → CTA | 6–15 s | motion template or `edit.json` + titles |
| Story card (event, invite) | title → date/place → details → CTA | 15 s, 4 scenes | `new-project.sh story` |

## Horizontal / long-form (YouTube · web · LinkedIn)

| Type | Structure | Numbers | Route |
|---|---|---|---|
| YouTube talking-head episode | cold open (best 10–20 s) → title sting → chapters → recap → subscribe end card | pauses > 0.45–0.7 s cut; captions ≤ 2 lines × 32–42 chars†; chapter card every 1–3 min; lower third first 3–5 s | `transcribe` → `autocut --format youtube` → add `titles` (chapters), `lower_thirds` → `build_edit` |
| Interview / podcast video | intro of guest (lower third) → Q&A blocks → best quote reprise | keep natural pauses (`--gap 0.7`); graphic card every 8–20 s for 1–10 min pieces† | as above; cards via `titles` or HyperFrames `/talking-head-recut` |
| Tutorial / screencast | outcome first → steps (one title each) → recap | zoom on the action; step titles ≥ 40 px; 3–10 min | `edit.json` with `fit: contain`, `zoom`, `titles`; cursor/zoom polish in a composition |
| Product demo / launch | hook (3–5 s) → pain → product → 3+ beats on the same UI → proof → CTA† | 30–90 s | `new-project.sh landscape` + `screenshot.mjs`/`capture_webgl.mjs`, or `/product-launch-video` |
| Faceless explainer (voiceover) | hook from a stat/question/claim (never a definition)† → 3–6 frames → takeaway | VO ≈ 2.3–2.5 words/s†; reveal each element when the VO names it†; 45–90 s | script → TTS → captions list → composition (`/faceless-explainer`) |
| Vlog / travel / event film | best moment → chronological story → ambient sound moments → outro | 2–4 s/shot, music bed ducks under speech | `edit.json` (`audio: true` where sound matters) |
| Corporate / about-us | mission line → people → work → numbers → contact | 60–120 s | footage `edit.json` + motion titles |
| Course lesson | title → objectives → content blocks with on-screen keywords → summary | 5–15 min, chapters | autocut + titles; slides as photos with `fit: contain` |
| Booth / exhibition loop | logo → offer → products → proof → contact HUD, seamless loop | 60–90 s, text ≥ 40 px, no sound dependence | `new-project.sh landscape` or `examples/nyxon-booth-loop` |
| Changelog / release video | title (≤ 2 s) → ~4 themes × 9–12 s, one hero visual each → outro (≤ 3.5 s)† | 45–60 s | composition, animated UI mocks, oversized cursor |

## Pure motion pieces (any size)

| Type | Numbers | Route |
|---|---|---|
| Logo sting / intro / outro | 3–6 s; export 16:9 + 9:16 (+ alpha if asked) | composition |
| Kinetic typography / quote | 2–3 words per beat; one accent colour | composition, registry kinetic-type blocks |
| Data / chart story | one insight per chart; count-ups 1.2–1.8 s; label values | composition, registry chart blocks |
| Countdown / launch teaser | big digits, tick on the beat | composition |
| Slide deck → video | headline 72–96 px, body ≥ 48 px at 1080p†; 4–8 s per slide | slides as images in `edit.json` (`fit: contain`) or `/slideshow` for interactive decks |
| Thumbnail (YouTube) | 1280×720, one face/object + ≤ 4 big words, high contrast | `npx hyperframes snapshot` of a designed frame, or a still composition |

## When the user's request matches nothing above

Combine routes: footage via `edit.json`, designed parts as a HyperFrames composition rendered separately, then
drop the rendered MP4 into `edit.json` as a clip (it's just footage). Any size, any length, any language.

## NYXON house styles

Nine edit models shipped for the NYXON page (tech explainer diagrams, algorithm loops, a faceless voice explainer,
two talking-head series looks, beat montage, strobe post, brand promos, brand overlays/language versions) — each with
a tested recipe: [house-styles.md](house-styles.md). "Make one like this" from a reference reel:
[reference-remake.md](reference-remake.md).
