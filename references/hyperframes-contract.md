# HyperFrames composition contract (and the traps we hit)

HyperFrames renders an HTML page frame by frame: it seeks one paused GSAP timeline to each frame's time and takes a
screenshot. Anything not driven by that timeline (CSS animations, `setTimeout`, real video playback, randomness)
will not render as you expect. The official skills (`/hyperframes`, `/hyperframes-core`) are the full reference;
this page is the short contract plus lessons from shipped projects.

## Skeleton

```html
<div id="root" data-composition-id="main" data-start="0" data-duration="20" data-width="1080" data-height="1920">
  <div id="s1" class="scene clip" data-start="0" data-duration="4" data-track-index="2">…</div>
  <div id="s2" class="scene clip" data-start="3.9" data-duration="6" data-track-index="2">…</div>
  <div class="wrap"><video id="v1" class="clip" src="assets/video/a.mp4" data-start="10" data-duration="5"
       data-media-start="2.5" muted playsinline></video></div>
  <audio id="bgm" src="assets/audio/bgm.mp3" data-start="0" data-duration="20" data-volume="0.85"></audio>
</div>
<script src="assets/vendor/gsap.min.js"></script>
<script>
  const tl = gsap.timeline({ paused: true });
  tl.fromTo("#s1 h1", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.8 }, 0.3);
  tl.set({}, {}, 20);                       // pin timeline length = composition duration
  window.__timelines = window.__timelines || {};
  window.__timelines["main"] = tl;
</script>
```

- `data-start` / `data-duration` make an element timed (visible only in its window). `class="clip"` gives the
  full-frame box. `data-track-index` is only a Studio lane.
- Media: `data-media-start` (trim in-point), `data-volume`, `data-fade-in/out`, `data-has-audio="true"` (keep a
  video's sound) or `muted`.
- Overlap scenes by ~0.1 s so there is never an empty frame between them.

## Rules (each one cost us a failed render)

1. **One paused timeline** registered at `window.__timelines["main"]`; build it synchronously at load.
2. **Deterministic only.** Seeded PRNG (`mulberry32(1405)`), no `Math.random`, `Date.now`, `fetch`.
3. **Local assets only.** GSAP from `assets/vendor/gsap.min.js` (CDN fetch failed on a filtered network —
   the compiler warned "Failed to download CDN script"). Fonts from `assets/fonts/`.
4. **Every referenced media file must exist**, even inside an HTML comment — the linter reads comments
   (`audio_src_not_found`).
5. **No `<video>` inside a timed element** (`video_nested_in_timed_element`): the frame extractor and the
   visibility window disagree and the clip shows wrong frames. Put it in an untimed wrapper.
6. **`fromTo` renders its start state immediately.** A full-screen flash/overlay tween placed later in the
   timeline will cover everything before it unless you pass `immediateRender: false`.
7. **Heavy effects:** no `backdrop-filter`, avoid `filter: blur()` on large layers and huge box-shadows on many
   elements — slow capture and flicker. Pre-render blur with ffmpeg; fake glass with a solid rgba fill.
8. **Animate transforms and opacity**, not `letter-spacing`, `width` or layout properties (lint flags them, and
   they reflow text — fatal for Persian shaping).
9. **Fonts:** `@font-face` with local TTFs; check text in snapshots — a missing weight silently falls back.
10. **Headlines:** `white-space: nowrap` + a size that fits; the layout check reports overflow, but look anyway.
11. **Loops:** end on the same visual state as frame 0 (fade stars/HUD out in the last second); music fades out
    and its last bar matches the first.
12. **`<video>` load timeouts in `snapshot`** ("Navigation timeout of 10000 ms") are flaky — retry once;
    `preload="none"` on big clips helps preview. The final render extracts frames properly.
13. **Long compositions** (> ~60 s, many scenes): consider sub-compositions (`data-composition-src`) — lint
    suggests it; a single file still renders fine.

## Workflow commands

```bash
npm run check                                   # lint + runtime + layout + motion + contrast
npx hyperframes snapshot --at 2,6,10 --no-end   # PNGs in snapshots/ + contact-sheet.jpg
npx hyperframes preview --background            # Studio in the browser (stop with --stop)
bash $SKILL/scripts/render.sh . Name            # render + silent copy + QA
```

Rendering browser: HyperFrames downloads a headless Chrome. If that hangs (slow/filtered internet), install one
with `npx @puppeteer/browsers install chrome-headless-shell@stable --path ~/.cache/puppeteer`; `render.sh`
points HyperFrames at it via `HYPERFRAMES_BROWSER_PATH` / `PRODUCER_HEADLESS_SHELL_PATH`.
