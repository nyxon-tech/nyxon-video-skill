# Style 8 · Brand promos (designed, no footage)

Three shapes shipped for the NYXON page. All 1080×1920, 30 fps, one `index.html` composition.

## 8a · Camera board — "a cursor builds a brand" (20.5 s)

A camera pans across a 2×3 board of stations: blank page → Brand Identity → Web → Creative Production → Social →
SEO & Digital Marketing; a cursor builds a **fictional sample brand** ("Luma Coffee": espresso `#3B2A20`, cream
`#F3E9DC`, terracotta `#C8643B`, Playfair Display) across the services; then the camera zooms out to the whole board,
which collapses into the logo + URL.
- No numbers or fake stats anywhere; generic search UI (no third-party branding).
- SFX only; the user added music from Instagram's library on upload.
- The user skipped sketches ("build it complete") — still write a short storyboard first.

## 8b · Fixed-anchor era evolution — "30 years of web in 30 s" (38 s)

One browser window stays pinned while it re-skins: 1996 tables/GIF → 2001 Flash → 2007 Web 2.0 → 2013 flat →
2020 glassmorphism → 2026 (a rebuild of the brand's own site: its hero line, its variable font, the 3D X built from
the site's SVG paths, real project cards).
- 4 s per era (first and last longer). In each era a cursor clicks that era's button → an RGB-split glitch (SVG
  `#rgb` filter + tear bars) and the year counter rolls to the next era.
- Outro: the eras fan out into a card deck with «سایتت هنوز توی کدوم ساله؟», then the logo +
  «سایت ۲۰۲۶ رو با ما بساز.» + URL.
- Music changes instruments per era (chiptune → trance → pop → piano → lo-fi → modern synth) with an impact at the
  outro: one `story_score.py` section per era with different moods/chords, or a hand-written score.
- Era fonts via `@font-face { src: local("Tahoma") }` etc. work only for local renders — bundle real files when
  rendering elsewhere.

## 8c · Wrong way vs right way pairs — "coding with AI" (51 s)

Black `#0A0A0B` with white elements. 5 pairs × 8.4 s: the "wrong" panel on top dims, then the "right" panel appears
below (prompt, context file, skills, tools/MCP, verify). Outro «Same AI. Better results.» → logo.
- The user asked for **calm, slow motion** so viewers can follow — this became the default.
- Generated: edit `build.py`, `style.css`, `timeline.js` and run `python build.py`; never hand-edit the generated
  `index.html`.
- Narrative text Persian (RTL, Vazirmatn); code, prompts and tool mocks English/LTR.
- Music: 114.29 BPM so one pair = 4 bars, Am–F–C–G; "right way" bars brighter with a bell hook (`"bell": true`).
  Bed at volume 0.42 under SFX.

## Shared rules

Persian narrative, English code; real brand assets only (logo files, the site's own font/SVG); fictional brands
for demos; deterministic generation scripts; the X/wordmark outro; −14 LUFS master.
