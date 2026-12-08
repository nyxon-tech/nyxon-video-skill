# Style 3 · Faceless voice explainer (mascot + karaoke captions)

Shipped: «داکر به زبان ساده» (65.5 s) on the user's own recorded voice, modelled on a "DevOps به زبان ساده" reel
(cream paper, a robot mascot in the centre, the concept animation above, a word-synced caption pill below).
The user asked for **one standalone video — no «قسمت بعد»** — "very beautiful and detailed".

## Pipeline

1. **Script → voice.** Offer a script; the user records it themselves and ad-libs. **Keep their words** — re-time to
   the recording, never force the script.
2. **Transcribe with word times:** `uv run --with faster-whisper python -I $SKILL/scripts/transcribe.py voice.mp3
   work/asr.json --lang fa --model large-v3`. (If you write your own: feed faster-whisper a numpy array decoded by
   ffmpeg/soundfile — PyAV raises `metadata_errors` otherwise; `sys.stdout.reconfigure(encoding="utf-8")` because
   `python -I` ignores PYTHONIOENCODING.)
3. **Fix the ASR in a build step, not by hand in HTML:** `build.py` holds a replacement table (جبه→جعبه,
   عبری→ابری, داکر فایل→Dockerfile, ZWNJ merges like می ره→می‌ره) and the manual phrase-chunk starts, then injects
   `CHUNKS` into a template. Keep the template as `work/src.tpl.html.txt` — a second `.html` in the root fails lint
   (`multiple_root_compositions`).
4. **Scenes synced to word times:** 8–12 scenes; each starts on the word that names it.
5. **Captions:** `components/word-captions.js → karaoke` — a white pill per phrase, future words at 0.2 opacity, the
   spoken word flashes the accent colour, key terms (`hot`) stay coloured, Latin words in Outfit.

## Look

- Light lavender paper `#f5f3fc`, ink `#1b1640`, brand lavender + the topic's colour (Docker blue `#2496ed`).
- **Own mascot** instead of copying the reference's: a container-shaped lavender robot with a screen face;
  expression groups (neutral / happy / sad / wow / confused / question) + mouths swapped by opacity; antenna colour
  = mood.
- Outro: the dark logo variant, «زیرساختت رو به ما بسپار», URL.

## Audio

- No background music in the delivered version (the user asked to remove it). Voice + SFX only.
- Changing only audio never needs a re-render: `python -I $SKILL/scripts/remix_audio.py index.html --exclude music
  --video renders/raw.mp4 --out renders/final.mp4`, then `scripts/master_social.sh`. (The render itself took
  33 min — screenshot-heavy SVG.)
- Mastering: plain gain + `alimiter=limit=0.74:attack=1` reached −14.4 LUFS / −2.3 dBTP; loudnorm linear mode fell
  back to dynamic and overshot.

## Gotchas

- GSAP `transformOrigin` on an SVG `<g>` is bbox-relative → use `svgOrigin: "x y"` (viewBox coordinates).
- Scaling a `<g>` label inside a scaled HTML parent still misplaced it → animate its opacity only.
- An emoji inside a `background-clip: text` gradient span renders as a gradient blob — keep emoji outside.
