# Style 7 · Strobe transition post (portfolio flash reel)

Shipped: "Nyxon Transition Post", 7.6 s, modelled on a reference reel. The user asked for both tools: HyperFrames
makes the pieces, ChatCut holds the edit.

## Structure

| Time | Piece |
|---|---|
| 0–1.5 s | the X mark builds from its 4 arms on a 3D monitor (`compositions/intro.html`) |
| 1.5 s | hard cut to the logo on black + a colour flash — on the music hit |
| ~1.6–6 s | **strobe:** device mockups of the portfolio screenshots at ~0.1 s each (3 frames at 30 fps), alternating normal and **negative** (CSS `invert(1) grayscale(1)`), with logo-hit frames pulsing in the middle |
| last ~1.5 s | end card: white wordmark, the site tagline in the accent purple, URL |

## Build

- `mk_stills.py` → `stills.html` rendered as a **PNG sequence**: 10 mockups of the 5 screenshots, 10 negatives,
  5 logo hits. Each piece: `npx hyperframes render -c compositions/<file>.html`.
- ChatCut V1: intro → stills one by one on the 16th-note grid. Music: an instrumental (Mureka) placed from source
  106.1 s so its hit at 107.6 s lands on the 1.5 s cut; the grid is ~142 BPM, a 16th ≈ 0.105 s ≈ 3 frames.
- Brand accent `#A6A6FF` (sampled from the site headline), site background `#0A0C18`.
- X arms = quadrant crops of the mark (`clip-path: inset()` on four copies) — the same trick as the outro.
- Upload many stills: 4 files per upload session (7 sessions for 28 files).

## Rules

- Strobe is the one place where very fast cuts are wanted; elsewhere the user prefers calm motion.
- Keep the negative frames short (one step) and never two negatives in a row — it reads as a glitch, not a flash.
- Photosensitivity: keep the strobe ≤ ~4 s and avoid full-frame red flashes.
