# Editing the user's footage (reels, TikTok, Shorts, YouTube, talking heads, recaps, ads)

The ChatCut-style workflow: the user hands over clips and photos and talks; the agent keeps a written timeline
(`edit.json`), rebuilds and renders. Every revision is a small change to `edit.json`, so nothing drifts.

```
media folder ──ingest.py──▶ manifest.json + sheets/*.jpg ──(agent looks, picks)──▶ edit.json
song.mp3 ──beats.py──▶ beats.json        talk.mp4 ──transcribe.py──▶ words.json (+ .srt)
edit.json ──build_edit.py──▶ project/ (index.html, cut+reframed media, music, EDL.txt) ──render.sh──▶ MP4 + QA
```

## 1. Ingest and look

```bash
python3 -I $SKILL/scripts/ingest.py ~/Desktop/footage work/manifest.json --scenes
```
- Prints one line per file: kind, length, orientation, `PROXY` when the codec/size needs conversion (iPhone HEVC,
  ProRes, 4K, 60+ fps — `build_edit.py` converts automatically).
- **Open every `work/sheets/*.jpg`** (6 timestamped frames per clip). Note for each clip: the usable seconds,
  the best moment, where the subject is (→ `focus`), shaky/blurry/dark parts to avoid, text/logos in frame.
- `--scenes` adds `scene_cuts` (seconds) — natural places to cut inside long clips.
- Speech? `transcribe.py` (Persian: `--lang fa --model large-v3` for accuracy, `medium` for speed). Read the
  transcript; quotes are often the best hook. Fix names/brands before burning captions.
- Their own song? `beats.py song.mp3 work/beats.json --start <where the video should start in the song>`.
  No song? `"music": {"generate": true}` makes a licence-free bed that follows the cuts.

### Talking head / YouTube / podcast: let the transcript cut it

```bash
uv run --with faster-whisper python -I $SKILL/scripts/transcribe.py talk.mp4 work/talk.words.json --lang fa
python3 -I $SKILL/scripts/autocut.py work/talk.words.json talk.mp4 work/edit.json --format youtube   # or reel/tiktok/shorts
```
`autocut.py` writes the clips: every stretch of speech, pauses longer than `--gap` removed (0.3 tight TikTok ·
0.45 default · 0.7 relaxed interview), fillers (اِم، اوم، um, uh) dropped, 0.12 s padding, punch-in on every other
cut, captions wired. Remove mistakes/false starts with `--remove "12.4-15.0,61-64.2"`, take a section with
`--from 30 --to 95` (clips for Shorts). Re-running keeps your titles, lower thirds, music and end card. Then add
chapter titles and a `lower_thirds` entry, build and render as below.

## 2. Write edit.json

```json
{
  "format": "reel",
  "brand": "neutral",
  "transition": "cut",
  "grade": "punchy",
  "beats": "beats.json",
  "beat_every": 2,
  "music": { "src": "song.mp3", "start": 32.0, "volume": 0.9, "duck": 0.3 },
  "clips": [
    { "src": "footage/IMG_0412.MOV", "in": 4.2, "out": 6.4, "focus": [0.5, 0.35], "zoom": "in" },
    { "src": "footage/IMG_0415.MOV", "in": 1.0, "out": 2.6, "transition": "zoom" },
    { "src": "footage/shop.jpg", "duration": 1.4, "motion": "left", "text": "شعبهٔ جدید", "text_style": "label" },
    { "src": "footage/DJI_0031.MP4", "in": 12.0, "out": 15.0, "fit": "blur", "transition": "fade" },
    { "src": "footage/owner-talk.mp4", "in": 8.5, "out": 14.0, "audio": true }
  ],
  "titles": [ { "start": 0.1, "end": 2.4, "text": "افتتاحیهٔ شعبهٔ دوم", "style": "hook", "pos": "top" } ],
  "captions": { "words": "owner-talk.words.json", "media": "footage/owner-talk.mp4", "max_words": 3 },
  "end_card": { "duration": 2.4, "cta": "آدرس در پروفایل" }
}
```

| Key | Values | Notes |
|---|---|---|
| `format` | `reel` `story` `tiktok` `shorts` 1080×1920 · `portrait`/`feed` 1080×1350 · `square` 1080×1080 · `landscape`/`youtube` 1920×1080 · `4k` 3840×2160 · `cinema` 1920×816 · `ultrawide` 2560×1080 | One edit list can be rebuilt in several formats. |
| `size` | `[W, H]` | Any other size (overrides `format`), e.g. `[1080, 1080]`, `[3840, 1080]` for an LED wall. |
| `brand` | folder in `brands/` | Colours, font, logo, handle, site for overlays and end card. |
| `transition` | `cut` `fade` `zoom` `slide` `flash` | Default between clips; any clip can override. `fade` overlaps clips by 0.35 s. Use `cut` on beat for energy, `fade` for calm/luxury, `zoom`/`flash` sparingly on drops. |
| `grade` | `none` `punchy` `warm` `cool` `mono` | Applied to video and photos so mixed sources match. |
| `beats`, `beat_every` | beats.json, 1/2/4 | Clip ends snap to the nearest beat (never longer than the source allows). 1 = every beat (fast, 90+ bpm feels frantic), 2 = default, 4 = slow/cinematic. |
| `music` | `src`, `start`, `volume` (0–1), `duck` (0–1) | Trimmed, faded, normalised to −16 LUFS; ducked to `duck` under clips with `"audio": true`. `{"generate": true}` = house bed with risers on scene changes. |
| clip `src` | path | Video or photo (jpg/png/webp/heic/avif). Relative to edit.json. |
| `in`/`out` | seconds in the source | Video only. Pick from the sheets; 1.2–3 s per shot for reels. |
| `duration` | seconds | Photos (1.2–2.5 s typical). |
| `focus` | `[x, y]` 0–1 | Point that must stay in frame when cropping (faces ≈ `[0.5, 0.3]`). Also the zoom origin. |
| `fit` | `cover` (default) · `blur` · `contain` | Landscape footage in a vertical reel: `cover` crops to the subject, `blur` keeps the whole frame on a blurred copy (use for wide scenery, screens, text). |
| `zoom` | `in` `out` `punch` `none` | `in`/`out`: slow 8 % push. `punch`: static 12 % punch-in (hides jump cuts in talking heads). |
| `motion` | `in` `out` `left` `right` `up` `down` | Ken Burns on photos. Alternate directions. |
| `audio`, `volume` | bool, 0–3 | Keep the clip's own sound (speech, ambience). |
| `text`, `text_style`, `text_pos` | string · `hook` `title` `label` `quote` · `top` `center` `bottom` | Text over that shot for its whole length. `\n` breaks lines. |
| `titles[]` | `start`, `end`, `text`, `style`, `pos` | Overlays on the global timeline (hooks, chapter cards). |
| `lower_thirds[]` | `start`, `end`, `name`, `role` | Name + role box (interviews, YouTube hosts). |
| `beat_sync` | bool | `false` stops cuts snapping to the generated-music grid (speech edits; `autocut.py` sets it). |
| `captions` | `{words, media, max_words}` · `{sources: [{words, media}, …]}` · `[{start,end,text}]` | Word-by-word highlighted captions; groups break on pauses/sentence ends (3 words vertical, 6 landscape by default). Several speakers/files: `sources`. Manual list = lyrics, translations, any text. |
| `end_card` | `duration`, `cta`, `handle`, `site` | Brand logo + CTA; handle/site default to the brand kit. |

## 3. Build, check, render

```bash
uv run --with pillow --with pillow-heif python -I $SKILL/scripts/build_edit.py work/edit.json ~/videos/opening-reel
cat ~/videos/opening-reel/EDL.txt            # read the timeline back
cd ~/videos/opening-reel && npx hyperframes snapshot --at 0.5,3,6,9 --no-end   # look before rendering
bash $SKILL/scripts/render.sh ~/videos/opening-reel Opening-Reel
```
`build_edit.py` never edits originals: each shot is cut, reframed and graded into `assets/video/sNN.mp4` /
`assets/img/sNN.jpg`. Don't hand-edit the generated `index.html` — change `edit.json` and rebuild.

## Editing craft (what makes a reel feel professional)

- **Hook in 1 s:** the most striking shot or the result first, with a 3–6 word hook title. No logo intro.
- **Pace:** 1.2–2.5 s per shot on music; let a hero shot breathe 3–4 s once. Total 15–30 s (up to 60 s for stories with speech).
- **Variety:** alternate wide/close, still/moving, photo/video; never two near-identical shots back to back.
- **Motion continuity:** cut on action; match movement direction across a cut; alternate Ken Burns directions.
- **Faces and text:** keep faces in the upper third; never put a title over a frame that already has its own text
  (posters, slides) — move it (`pos`) or drop it.
- **Sound:** real audio (speech, a laugh, a door) lifts a reel — keep it with `audio: true` and let music duck.
- **Captions:** 2–4 words per group, on every spoken word; always on for speech (most people watch muted).
- **End:** brand + one clear action (DM, link in bio, address). 2–3 s.
- **Mixed sources:** use one `grade` for all; `fit: "blur"` for footage that must stay whole.

## Typical requests → what to change

| User says | Change in edit.json |
|---|---|
| «کوتاه‌ترش کن» / shorter | drop weakest shots, shorten `out`, or `beat_every: 2 → 1` |
| «اون کلیپ سومی رو بردار» | remove `clips[2]` |
| «آخرش رو آروم‌تر کن» | last clips: `transition: "fade"`, longer durations, `beat_every: 4` |
| «متن بزرگ‌تر / بالاتر» | `text_style: "title"` or `pos: "top"` |
| «موزیک خودم» | `music.src` + run `beats.py`; set `music.start` to the chorus/drop |
| «صدای خودش رو هم بذار» | `"audio": true` on that clip; captions from its transcript |
| «یه نسخهٔ مربعی هم بده» | rebuild with `"format": "square"` into another folder |
| «رنگاش یکدست نیست» | `grade: "punchy"` or `"warm"` |
