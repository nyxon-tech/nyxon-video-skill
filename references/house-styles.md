# House styles — every edit model we shipped

These are the edit models («مدل‌های ادیت») made for the NYXON Instagram page between Sep and Dec 2026, about 30
videos. Each one has a recipe file in [styles/](styles/) with its structure, timing numbers, look, build steps and the
mistakes already paid for. When the user says «مثل قبلی‌ها», «همین سبک», «مثل ویدیو X», find the row here and
follow its recipe. Owner feedback that applies to all of them: [owner-preferences.md](owner-preferences.md).

| # | Style | Looks like | Length | Engine | Recipe |
|---|---|---|---|---|---|
| 1 | **Tech explainer diagram** | dark dot-grid stage, title pill, news-style narration word by word, animated diagram (comet packets, rings, shockwaves), live stats panel, X outro | 30–45 s | HyperFrames | [explainer-diagram.md](styles/explainer-diagram.md) |
| 2 | **Algorithm / concept loop** (reference remake) | one truthful simulation (pointers, layers, grid of tiles, two panels side by side), code card, Persian captions, short | 10–22 s | HyperFrames | [algorithm-loop.md](styles/algorithm-loop.md) |
| 3 | **Faceless voice explainer** | light paper, own mascot, concept scenes above, karaoke caption pill below, on the user's recorded voice | 45–70 s | HyperFrames + faster-whisper | [faceless-voice.md](styles/faceless-voice.md) |
| 4 | **Talking head ↔ full-screen scenes** («۱۰ روز ۱۰ شغل» days 1–5) | speaker clips cut clean, full-screen designed scenes with real stock replace the face ~65 % of the time, ChatCut captions and badges | 60–95 s | ChatCut + HyperFrames | [talking-head-scenes.md](styles/talking-head-scenes.md) |
| 5 | **Talking head + overlay cards** («۱۰ روز ۱۰ شغل» days 6–10) | speaker on screen ~90 %, glass cards above the head cued to his words, ONE full-screen demo beat | 60–70 s | ChatCut + HyperFrames alpha WebM | [talking-head-cards.md](styles/talking-head-cards.md) |
| 6 | **Beat montage / unzoom** | 13 phone shots ~0.45 s each, hard cuts on the song's cut times, in-camera zoom-outs, optional blurred intro title | 6–9 s | ChatCut | [beat-montage.md](styles/beat-montage.md) |
| 7 | **Strobe transition post** | logo builds on a monitor → black + colour flash → 0.1 s strobe of mockups alternating normal/negative → end card | 7–8 s | HyperFrames pieces + ChatCut edit | [strobe-post.md](styles/strobe-post.md) |
| 8 | **Brand promos** — camera board, era evolution, wrong-vs-right | a camera travels a board of stations; one browser re-skins 1996→2026; paired wrong/right panels | 20–51 s | HyperFrames | [brand-promos.md](styles/brand-promos.md) |
| 9 | **Brand overlay & language versions** | persistent small logo + URL on an existing video; the same teaser re-made in another language | any | ChatCut | [brand-overlays.md](styles/brand-overlays.md) |

## What every Nyxon video shares

- **Format:** 1080×1920, 30 fps (60 only when the source is 60), H.264 ~10 Mbps, AAC, **−14 LUFS / ≤ −1.5 dBTP**
  measured after the final encode ([instagram-delivery.md](instagram-delivery.md), `scripts/master_social.sh`).
- **Language:** all narrative text Persian, RTL, Vazirmatn; code, prompts, UI mocks, IPs and protocol names stay
  English/LTR (Cascadia Mono / Outfit for Latin). Persian digits in Persian sentences.
- **Safe zone:** everything that matters inside x 60–940, y 230–1500. Centre diagrams on x = 500, not 540.
- **Hook:** frame 0 is already a composed, readable frame (it is the cover and the first impression). No logo intro.
- **Brand:** dark navy/black background, periwinkle/lavender light `#a6a6ff`, the four-arm X mark. Outro: the X
  assembles from its arms (`components/nyxon-x-outro.html`), then the wordmark, one CTA line, `www.nyxon.tech`
  pill; 1.5–2 s, never a fade to black.
- **CTA lines used so far:** «کدوم الگوریتم/مفهوم رو برات بسازیم؟ کامنت کن 👇», «… رو به ما بسپار», «فالو کن 🔔»,
  a «🔖 سیوش کن» chip near the end, and in the talking-head series a comment keyword («طلا», «نوبت», «ملک»,
  «لبخند», «کتاب», «موبایل», «بوتیک», «مربی»).
- **Music:** original, synthesised per video so every story beat lands on a bar (`scripts/story_score.py`), or no
  music (talking heads, the Docker voice reel). SFX (whoosh, pop, ding, sparkle) at 0.18–0.25 volume.
- **Delivery:** the final file is named `<Topic> - nyxon.mp4` (or `<Topic> - nyxon 1080x1920.mp4`) in the project's
  `renders/`, and — when the user worked from a reference folder — **also copied into that reference folder**.

## Picking a style for a new request

| The user gives / asks | Style |
|---|---|
| a topic (network, backend, DevOps, security) and "make a reel" | 1 (or 2 if it is one algorithm/one picture) |
| a reference reel from another page + "make one like this for us" | the style it resembles, via [reference-remake.md](reference-remake.md) |
| their recorded voice (mp3/m4a) and no camera footage | 3 |
| a folder of numbered iPhone MOV clips of someone talking | 4 or 5 (5 is the current series look; ask only if the episode is unclear) |
| many short phone clips + a song / an example reel with fast cuts | 6 |
| portfolio screenshots + "transition post" | 7 |
| "show our services" / "brand video" / "before-after of the web" | 8 |
| an existing video + "put our logo/site on it" or "make it in Turkish" | 9 |
