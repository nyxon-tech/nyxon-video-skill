# Render and QA

```bash
bash $SKILL/scripts/render.sh <project> <Name>          # check → render → no-music copy → qa.sh
FPS=60 QUALITY=high bash $SKILL/scripts/render.sh …    # smoother motion for screen recordings / sport
SKIP_CHECK=1 bash $SKILL/scripts/render.sh …           # only when you just ran check and changed nothing
bash $SKILL/scripts/qa.sh renders/Name.mp4 20           # QA an existing file (expected 20 s)
```

`render.sh` uses the HyperFrames version pinned in the project's `package.json`, finds a local headless Chrome if
HyperFrames can't download one, and writes:

- `renders/<Name>.mp4` — the delivery (H.264, yuv420p, AAC)
- `renders/<Name>-no-music.mp4` — same picture, no audio (for platform music)
- `renders/<Name>.sheet.jpg` — 12 frames in a 4×3 contact sheet

## What qa.sh checks

| Check | Pass |
|---|---|
| codec / size / fps | h264, the project's W×H, 30 (or FPS) |
| duration | within 0.15 s of expected (when given) |
| black segments > 0.3 s | none (except intended fades) |
| silences | none unexpected in music videos |
| loudness | about −16 LUFS (−14…−18 OK) |

## Your own visual check (required)

Open the contact sheet **and** step through the snapshots of key moments:

- [ ] first frame is strong (it is the thumbnail on many platforms)
- [ ] every text readable, inside safe zones, nothing clipped, Persian shaped correctly
- [ ] no flash of unstyled/empty frames at scene boundaries
- [ ] faces not cut by the crop; subject in frame after reframing
- [ ] captions match the speech and never cover faces
- [ ] logo/CTA on screen ≥ 2 s
- [ ] loop videos: last frame flows into the first (`ffmpeg -stream_loop 2 -i x.mp4 -c copy loop3.mp4` and watch)

## Speed

- Render time ≈ 1–2× video length on Apple Silicon for 1080p; 4K about 4×.
- Long talking-head edits with many clips: fine; for > 20 min, render chapters as separate projects and join with
  `ffmpeg -f concat -safe 0 -i list.txt -c copy full.mp4` (same size/fps/codec).
- `npx hyperframes snapshot` first: catching a mistake in a snapshot costs seconds; in a render, minutes.
