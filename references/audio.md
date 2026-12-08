# Audio — music, voice, mix, loudness

Bad sound ruins good video faster than bad pictures. Targets: integrated −16 LUFS (−14 for YouTube is fine),
true peak ≤ −1.5 dBTP, speech always intelligible over music.

## Music sources (in order of preference)

1. **The user's own / licensed track** → `beats.py` for cut points; pick the start (`music.start`) at an intro
   or drop so the first cut lands on a strong beat.
2. **Generated bed** (`synth_bgm.py`, licence-free, deterministic):
   ```bash
   uv run --with numpy --with scipy python -I $SKILL/scripts/synth_bgm.py bgm.wav --duration 20 --bpm 90 \
       --hits 3.5,9.9,15.4 --breaks 9.5-9.9 --loop --seed 1405
   bash $SKILL/scripts/master_audio.sh bgm.wav assets/audio/bgm.mp3 20 0.1 1.6
   ```
   `--hits` = scene changes (riser before, boom on); `--breaks` = short silence before a drop; `--loop` = end
   matches the start (booths); change `--seed`/`--bpm` for a different feel (70 calm · 90 default · 110–128 energetic).
3. **AI/stock music** (Suno, Udio, Stable Audio, Pixabay, Mixkit — see tools-and-tech.md) — check licence terms.

Trending platform sounds: export the **no-music** copy and add the sound in the Instagram/TikTok app.

## Voice

- **Recorded voice / talking head:** keep it with `"audio": true`; music ducks to `duck` (0.15–0.3) under it.
  Clean noisy recordings first:
  `ffmpeg -i in.wav -af "highpass=f=80,afftdn=nf=-25,acompressor=threshold=-18dB:ratio=3:attack=5:release=120,loudnorm=I=-16:TP=-1.5" out.wav`
- **Voiceover (TTS):** ElevenLabs (best Persian), or local Piper/Kokoro/F5-TTS; HyperFrames `/media-use`. Write
  the script first (≈ 2.3 words/s Persian, 2.5 English), generate per sentence, place each line with `data-start`,
  leave 0.2–0.4 s between sentences. Get consent before cloning anyone's voice.
- **Transcript-driven cuts:** `transcribe.py` → `autocut.py` removes pauses and fillers (see footage-editing.md).

## Mix levels (starting points)

| Layer | Level |
|---|---|
| Speech / VO | peaks around −6 dBFS before mastering; the anchor of the mix |
| Music under speech | −18 to −24 dB below speech (duck 0.15–0.3) |
| Music alone | full (volume 0.85–0.95), mastered to −16 LUFS |
| SFX (whoosh, pop, click) | short, −12 to −18 dBFS, on the visual event (±1 frame) |

Fades: 0.1–0.2 s in, 1–2 s out at the end; 20–30 ms fades on every speech cut (build_edit does this).

## Checks

`qa.sh` prints mean/max volume, silences and integrated LUFS. Listen once on phone speakers and once on headphones.
Clipping (`max_volume` ≥ 0 dB) or speech buried under music = fix before delivering.

## Story-synced original score (explainer reels)

When the picture has chapters (calm → problem → fix → twist → outro), generate a score whose sections follow it:
write `plan.json` (sections with moods, hits on reveals, an optional ⏪ rewind) and run
`uv run --with numpy --with scipy python -I $SKILL/scripts/story_score.py plan.json work/score.wav`.
Pick the BPM so story beats fall on bars (120 BPM → 2 s bars; 114.29 BPM made one 8.4 s pair = 4 bars). Re-run it
whenever scene timing changes. Bed at `data-volume` 0.42–0.55 under SFX at 0.18–0.25.

## Social master (Instagram / TikTok / Shorts)

Master the **finished video**, not the bed: `bash $SKILL/scripts/master_social.sh renders/raw.mp4 "renders/<Name>.mp4"`
→ −14 LUFS integrated, true peak ≤ −1.5 dBTP **measured after the AAC encode** (static gain + `alimiter` attack 1 ms,
iterated). Loudnorm's linear mode silently falls back to dynamic when the gain needed is large, and a single click SFX
once reached +0.9 dBTP after AAC even behind a limiter — always re-measure with `ebur128=peak=true`.

## Changing only the audio of a render

`python -I $SKILL/scripts/remix_audio.py <project>/index.html --exclude music --video renders/raw.mp4 --out renders/new.mp4`
rebuilds the mix from the composition's `<audio>` tags and muxes it onto the existing render (seconds instead of a
30-minute re-render), then master it.

## Talking heads: leave the voice alone

The NYXON team reverted voice isolation, gain and fades on their talking-head audio. Default: no processing. If they
ask for cleanup, render a 10 s A/B (original vs cleaned) and let them choose before touching the whole timeline.

## Syncing a separately recorded voice to camera clips (±5 ms)

1. Decode both to mono 16 kHz float, full-file decode (not `-ss` seeking, so AAC priming is identical).
2. Band-pass 150–4000 Hz (`scipy.signal.butter` + `filtfilt`), then `signal.correlate(rec, cam, 'valid', method='fft')`;
   normalise with a cumulative-sum energy window (a long `np.convolve` kernel is too slow).
3. Confirm with 1.5 s camera chunks correlated in a ±0.4 s window: median offset, spread < ~5 ms = no drift. Peak sign
   can flip between microphones → use `abs`.
4. Quick version for "is this the same take / where does clip t=0 sit in the memo":
   `python -I $SKILL/scripts/reel-kit/sync_audio.py <memo-or-new> <clip-or-old>` (score ≈ 0.7–1.0 with a clear gap =
   trust it; ≈ 0.3–0.4 = different take, don't).
5. Place a WAV cut with margin; `sourceStart = offset + the video item's source start`; mute the camera audio; match
   loudness (~−5 dB once). Room tone may jump at a cut between recordings — fine when the cut lands in silence.
