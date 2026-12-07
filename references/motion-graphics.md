# Motion graphics — designed videos from a brief

For promos, launches, explainers, ads, event teasers, title cards, logo stings and booth loops: no footage needed
(or footage/screenshots used as elements inside a designed frame).

## Route

1. **Brief → script.** Write the video as scenes before any code: for each scene, time range, on-screen text
   (short!), visual, motion, sound cue. Read it to the user if the brief was vague.
2. **Start from a template** when it fits:
   ```bash
   bash $SKILL/scripts/new-project.sh ~/videos/launch story acme      # 15 s, 9:16, 4 scenes
   bash $SKILL/scripts/new-project.sh ~/videos/booth landscape acme   # 20 s, 16:9, loopable
   ```
   Edit the ✏️ blocks in `index.html`; scene times are the `T_*` constants (story: `T_HEAD 3.3`, `T_POINTS 8.3`,
   `T_CTA 12.3`; landscape: `T_P 3.5`, `T_F 9.9`, `T_CTA 15.4`). If you move them, regenerate the music with the
   same hits: `uv run --with numpy --with scipy python -I $SKILL/scripts/synth_bgm.py assets/audio/bgm.wav
   --duration 15 --hits 3.3,8.3,12.3` then `bash $SKILL/scripts/master_audio.sh assets/audio/bgm.wav assets/audio/bgm.mp3 15`.
3. **Or compose from scratch** following [hyperframes-contract.md](hyperframes-contract.md). With the HyperFrames
   skills installed, check `/hyperframes-registry` first — ≈450 ready blocks (kinetic type, charts, transitions,
   grain, 3D, maps) beat hand-building.
4. **Longer pieces** (60–90 s, many scenes): copy the structure of `examples/nyxon-booth-loop` — a Python
   `build_*.py` that fills a template from data, one scene object per section, a shared scene clock, music generated
   with hits on scene changes.

## Scene recipes (proven)

| Scene | How |
|---|---|
| Logo reveal | Logo scales 0.86→1 + opacity, a soft glow ring expands behind, tagline fades up 0.4 s later. 2.5–3.5 s. |
| Hook headline | 2–6 words, huge (story: 96–120 px), gradient text via `--grad`, words stagger 0.08 s. |
| Three points / features | Cards with icon + 2–4 words, stagger 0.25 s, each holds ≥ 1.2 s after landing. |
| Product / website | Screenshot in a browser frame (`screenshot.mjs`), slow scale 1→1.1 (not scroll — scrolling can run past the image edge). Live WebGL? `capture_webgl.mjs` → frame sequence → video. |
| Numbers / stats | Count-up with GSAP on an object `{v:0}` → write Persian digits each update; 1.2–1.8 s. |
| Chart | Bars/lines from data with `scaleY`/`strokeDashoffset`; label every value; or a registry chart block. |
| Map / location | Static map image or SVG + pin drop + ripple; city name in large type. |
| Countdown / date | Big date card with day/month, an "until" line, subtle tick motion. |
| CTA / end card | Logo, one action (DM / link in bio / address / site), handle; hold ≥ 2 s; QR code for booths. |
| Transition | Overlap scenes 0.1–0.4 s: outgoing scales 1→1.04 + fades, incoming from 0.96; or a brand-colour wipe. |

## Design rules

- **One idea per scene, ≤ 8 words on screen.** People read ~3 words/second on a phone.
- **Hierarchy:** one hero element per frame. Big/small contrast beats many medium things.
- **Type:** Vazirmatn ExtraBold for headlines, Medium for body; Persian line-height 1.5–1.7; never letter-space Persian.
- **Colour:** background + 1 accent + text from the brand kit; check contrast (`npm run check` flags it).
- **Motion:** ease `power3.out`/`expo.out` for entrances, `power2.in` for exits; 0.5–0.9 s per move; stagger lists;
  everything settles before the viewer must read it. Add slow ambient drift (particles, gradient, 1–2 % scale) so
  frames never freeze.
- **Rhythm:** scene changes on music hits (the generator puts risers/booms there). 3–5 s per scene in promos.
- **Loops (booths):** last second fades to the first frame's state; no "the end" — the CTA lives in a persistent HUD.
- **Brand-neutral by default:** use the client's kit; no third-party logos/ads unless asked; generated or licensed
  imagery only.

## Ideas by industry (start points; adapt)

| Industry | Story/reel idea |
|---|---|
| Café / restaurant | Dish photos Ken Burns + price tags pop + "today's special" hook + address end card. |
| Real estate | Property photos with `fit: blur`, specs as icon chips (m², rooms, floor), map pin, agent contact. |
| Clinic / beauty | Before/after split (with consent), service list cards, booking CTA. |
| Shop / e-commerce | Product cut-outs (rembg) on brand background, price drop animation, "limited" countdown. |
| SaaS / app | Website screenshot in device frame, 3 feature cards, stat count-up, "try free" CTA. |
| Education | Course title card, syllabus points, teacher photo, start date, registration CTA. |
| Event / expo | Date + venue + booth number, countdown, speakers/logos (theirs), QR. |
| Gym / sport | Fast cuts of footage, bold numbers (members, classes), schedule chips, membership offer. |
