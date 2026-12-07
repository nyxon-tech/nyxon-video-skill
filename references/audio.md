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
