# Formats, platforms and defaults

Check the platform's current help pages before a paid campaign — limits change. These are safe working values.

| Use | Size | Length | Notes |
|---|---|---|---|
| Instagram Reel | 1080×1920 (9:16) | 15–30 s (up to 3 min) | Grid crops to 3:4 centre (1080×1440) — keep the hook there. Safe zone: avoid top 250 px, bottom 420 px, right 120 px. |
| Instagram Story | 1080×1920 | ≤ 15 s per card (longer is split) | Leave the top 250 px / bottom 300 px for UI and stickers. |
| Instagram feed video/carousel | 1080×1350 (4:5) or 1080×1080 | ≤ 60 s typical | 4:5 takes the most feed space. |
| TikTok | 1080×1920 | 15–60 s (up to 10 min) | Right-side buttons cover ~150 px; captions above the bottom 450 px. |
| YouTube Shorts | 1080×1920 | ≤ 60 s (up to 3 min) | Same safe zones as reels. |
| YouTube video | 1920×1080 (or 3840×2160 — `format: "4k"`) | 3–20 min typical | Title-safe 5 % margin; chapters every 1–3 min; thumbnail 1280×720; end screen needs the last 5–20 s free of important content. |
| Website hero / background | 1920×1080 or 2560×1080, short loop, often muted | 6–20 s | Small file (`-crf 26`), no text needed. |
| LED wall / unusual screen | anything — `"size": [W, H]` | — | Ask for the exact pixel size of the screen. |
| LinkedIn / X | 1080×1350 or 1920×1080 | 15–90 s | Captions are essential (muted autoplay). |
| Telegram / Bale channel | 1080×1920 or 1920×1080, H.264 | any | Keep under ~50 MB for smooth playback; `-crf 23` re-encode if needed. |
| Booth / exhibition monitor | 1920×1080 (check the TV: some are 3840×2160 or portrait) | 60–90 s **loop** | Seamless loop (end matches start), no speech dependence, large text (≥ 40 px), contact + QR on screen, music optional (booths are loud). |
| Presentation background | 1920×1080 | 10–30 s loop | Subtle motion, no text. |
| Logo sting / intro | 1920×1080 + 1080×1920 | 3–6 s | Export both; optional transparent version (ProRes 4444 / WebM alpha). |

## House defaults (when the user doesn't say)

- Persian, RTL, Vazirmatn; Persian digits in Persian text; Latin only for handles, URLs, product names.
- 30 fps, H.264 yuv420p, AAC 44.1/48 kHz, loudness ≈ −16 LUFS integrated, true peak ≤ −1.5 dBTP.
- Reel 15–25 s · story 15 s · booth loop 60–90 s · explainer 45–90 s.
- Always deliver a copy **without music** too (`render.sh` does it) — useful for platforms' own licensed music.
- Name files `Brand-Topic-Format.mp4` (e.g. `Cafe-Opening-Reel.mp4`); keep superseded versions as `v1-…`.

## Export recipes (ffmpeg)

```bash
# smaller file for messengers
ffmpeg -i in.mp4 -c:v libx264 -crf 23 -preset slow -c:a aac -b:a 128k -movflags +faststart out.mp4
# 4:5 feed version from a 9:16 render (centre crop)
ffmpeg -i reel.mp4 -vf "crop=1080:1350:0:285" -c:a copy feed.mp4
# GIF preview
ffmpeg -i in.mp4 -vf "fps=12,scale=540:-2:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse" preview.gif
# poster frame
ffmpeg -ss 2 -i in.mp4 -frames:v 1 -q:v 2 poster.jpg
# loop a booth video for a USB stick that has no loop setting (10 times)
ffmpeg -stream_loop 9 -i loop.mp4 -c copy loop-x10.mp4
```
