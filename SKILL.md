---
name: nyxon-video
description: >
  Make and edit any video with code and AI — any format, any length, any brand, client or topic: Instagram
  reels and stories, TikTok, YouTube Shorts and long-form YouTube episodes, talking-head and podcast edits
  (auto-removes pauses and filler words), interviews, tutorials, vlogs, product launches, explainers, ads,
  event recaps, lyric/music videos, data videos, booth-monitor loops, motion graphics, title cards and logo stings. Also edits the user's own footage like ChatCut: give it a folder of
  clips and photos and it cuts a beat-synced reel with captions, music, text and an end card, then revises it
  from plain-language feedback ("shorter", "drop the third clip", "bigger title"). Persian (RTL, Vazirmatn) and
  English. Carries the NYXON house styles shipped on Instagram (tech explainer diagram reels, algorithm/concept
  loops, faceless voice explainers with a mascot, the «۱۰ روز ۱۰ شغل» talking-head series in ChatCut, beat/unzoom
  montages, strobe transition posts, brand promos, logo overlays and language versions) with recipes, templates and
  the team's feedback rules; remakes a reference reel "like this one" for a brand; fixes iPhone HDR brightness;
  masters to -14 LUFS for Instagram. Use whenever someone asks to make, edit, cut, caption, resize, re-time, add
  music to, or render a video or animation, turn photos into a reel, says «مثل قبلی‌ها» / «همین سبک» / «یکی مثل
  این بساز», or asks which video tools/AI to use.
license: MIT
metadata:
  short-description: Any video, any topic — motion graphics and footage editing for AI agents
  project: NYXON Video Skill
  repository: https://github.com/nyxon-tech/nyxon-video-skill
  engine: HyperFrames (HTML + GSAP → MP4), ffmpeg, local AI tools
---

# NYXON Video Skill

A production playbook plus working scripts for making videos with an AI agent. It is **not tied to one brand or
topic**: brand kits (`brands/`) carry colours, font, logo and handles; NYXON is just one kit. The engine is
[HyperFrames](https://github.com/heygen-com/hyperframes) (HTML/CSS/GSAP rendered frame-by-frame to MP4), with
ffmpeg for footage, local Python for music/beats/transcripts, and optional AI generators for anything that must
be filmed or voiced.

Everything here was used to ship real videos: a 15 s expo story, a 90 s looping booth video, and about 30 NYXON
Instagram reels (tech explainers, algorithm loops, a talking-head series, montages, promos) whose edit models are
kept as house styles in [references/house-styles.md](references/house-styles.md). Paths below are relative to this skill's folder; `$SKILL` means its absolute path.

## 0 · First run on a machine

```bash
bash $SKILL/scripts/doctor.sh          # read-only: what is installed, what is missing
bash $SKILL/scripts/install-macos.sh   # or install-linux.sh / install-windows.ps1 — installs the missing parts
```

Needs Node.js 22.19+, ffmpeg (libx264 + libmp3lame), Python 3, uv, git; installs puppeteer-core for the
capture scripts, a headless Chrome, and the HyperFrames agent skills. Details: [docs/getting-started.md](docs/getting-started.md).
If the user is a complete beginner, walk them through that guide (Persian: [docs/getting-started.fa.md](docs/getting-started.fa.md)).

## 1 · Decide which job this is

Every type of video — with its structure, pacing numbers and route — is in [references/video-types.md](references/video-types.md).
Nothing is limited to one format: `edit.json` takes any `format` or `"size": [W, H]`.

| The user… | Path | Read |
|---|---|---|
| wants a **NYXON video "like the previous ones"**, names one we made, or gives a topic for the NYXON page | **House style** → pick the row, follow its recipe | [references/house-styles.md](references/house-styles.md) + [owner-preferences.md](references/owner-preferences.md) |
| drops **someone else's reel** and says "make one like this" | **Reference remake** → study, adapt (RTL, brand, Persian), build in the matching house style | [references/reference-remake.md](references/reference-remake.md) |
| gives a **folder of numbered iPhone talking-head clips** (series episode) | ChatCut + HyperFrames overlay (`scripts/reel-kit/`) | [styles/talking-head-cards.md](references/styles/talking-head-cards.md) · [chatcut.md](references/chatcut.md) |
| complains footage is **too bright / washed out** (iPhone HDR) | `reel-kit/to_phone.sh` or `to_sdr.sh` before editing | [references/hdr-iphone.md](references/hdr-iphone.md) |
| gives a **topic + "explain it in a reel"** | `new-project.sh <dir> explainer <brand>` | [styles/explainer-diagram.md](references/styles/explainer-diagram.md) |
| gives **clips and/or photos** and wants a reel/story/edit | **Footage edit** → `ingest.py` → `edit.json` → `build_edit.py` | [references/footage-editing.md](references/footage-editing.md) |
| wants a **designed video from text** (promo, explainer, launch, ad, title card, loop) | **Motion graphics** → template or custom composition | [references/motion-graphics.md](references/motion-graphics.md) |
| gives a **website / product** to show | Motion graphics + `screenshot.mjs` / `capture_webgl.mjs` | [references/capture.md](references/capture.md) |
| has a **talking head, YouTube recording, podcast or interview** | `transcribe.py` → `autocut.py` (cuts pauses + fillers) → titles/lower thirds → `build_edit.py` (or HyperFrames `/embedded-captions`, `/talking-head-recut`) | [references/footage-editing.md](references/footage-editing.md) |
| wants **Shorts/TikToks from a long video** | transcript → pick moments → `autocut.py --from --to --format shorts` per clip | [references/video-types.md](references/video-types.md) |
| wants something **filmed / a person / a voice** that doesn't exist | AI generation, then edit it here | [references/tools-and-tech.md](references/tools-and-tech.md) |
| asks **"which tool should I use for X?"** | Answer from the catalog | [references/tools-and-tech.md](references/tools-and-tech.md) |
| wants to **change** a delivered video | Revision loop | [references/revisions.md](references/revisions.md) |

When the HyperFrames skills are installed, they are the authority on HyperFrames itself (`/hyperframes`,
`/hyperframes-cli`, `/media-use`, `/hyperframes-registry` for 450+ ready blocks). This skill adds the house
workflow, brand kits, Persian rules, footage pipeline, music, QA and lessons learned.

## 2 · Brief (ask little, assume well)

Get, or assume and state: **format** (reel 1080×1920 default), **length** (reel 15–30 s, story 15 s, booth loop
60–90 s), **language** (Persian unless told), **brand kit** (`neutral` unless a brand is named — create a kit if
they give colours/logo), **must-show items**, **music** (generated house bed unless they bring a track),
**captions** (yes for speech), **end card / CTA**. Ask at most one question, only if a wrong guess wastes a
render (e.g. which product to feature). Defaults and per-platform specs: [references/formats.md](references/formats.md).

## 3 · Build

**Footage edit (reels from the user's media)**
```bash
python3 -I $SKILL/scripts/ingest.py <folder-or-files…> work/manifest.json --scenes   # then LOOK at work/sheets/*.jpg
python3 -I $SKILL/scripts/autocut.py work/talk.words.json talk.mp4 work/edit.json --format youtube   # speech: cuts pauses/fillers
uv run --with librosa python -I $SKILL/scripts/beats.py song.mp3 work/beats.json        # if they gave music
uv run --with faster-whisper python -I $SKILL/scripts/transcribe.py talk.mp4 work/talk.words.json --lang fa   # if speech
# write work/edit.json (schema in references/footage-editing.md), then:
uv run --with pillow --with pillow-heif python -I $SKILL/scripts/build_edit.py work/edit.json <project-dir>
```
Pick moments by looking at the contact sheets, not by guessing: best 1.5–3 s of each clip, strongest shot
first (hook in the first second), vary scale (wide → close), end on the brand. Read `EDL.txt` back to yourself.

**Motion graphics (designed from text)**
```bash
bash $SKILL/scripts/new-project.sh <project-dir> story|landscape|explainer|talking-head <brand-kit>
```
`explainer` = the NYXON tech-reel look (title pill, word-by-word narration, diagram with comet packets, state-table
stats, save chip, X-assembly outro); `talking-head` = transparent overlay layer for ChatCut (alpha WebM).
Story-synced music: `scripts/story_score.py plan.json` ([references/audio.md](references/audio.md)).
Then edit `index.html` (✏️ blocks, scene clock `T_*`), or write a custom composition following
[references/hyperframes-contract.md](references/hyperframes-contract.md). For bigger pieces study
`examples/nyxon-booth-loop` (90 s, 8 scenes, live website capture) and `examples/nyxon-expo-story`.

## 4 · Check → render → QA (never skip)

```bash
cd <project-dir> && npm run check                     # lint + runtime + layout + contrast
npx hyperframes snapshot --at 1,4,8 --no-end          # look at key frames BEFORE the full render
bash $SKILL/scripts/render.sh <project-dir> <Name>    # check + render + silent copy + qa.sh
```
Professional defaults for easing, transitions, captions and the mix: [references/craft.md](references/craft.md).

`qa.sh` reports duration, black frames, silence, loudness (target ≈ −16 LUFS) and writes `<Name>.sheet.jpg`.
**Open the contact sheet and look at it.** Check: text inside safe zones, nothing cut off, Persian shaping and
numerals right, no empty/black frames, cuts on beat, logo and CTA readable. Fix and re-render; keep the previous
render renamed (`v1-…mp4`) when the change is big.

For Instagram also run `bash $SKILL/scripts/master_social.sh renders/raw.mp4 "renders/<Name>.mp4"` (−14 LUFS,
≤ −1.5 dBTP after AAC) and `bash $SKILL/scripts/safezone_check.sh "renders/<Name>.mp4"` (x 60–940, y 230–1500) —
checklist: [references/instagram-delivery.md](references/instagram-delivery.md). Audio-only changes never need a
re-render: `scripts/remix_audio.py`.

## 5 · Deliver

Tell the user (in their language) what was made, length/format, where the files are (with and without music),
what you assumed, and anything you could not do. Show the file, don't just name it.

## Hard rules

1. **Deterministic compositions.** No `Math.random()`, `Date.now()`, network fetches or real-time playback in
   `index.html`; use the seeded `mulberry32` PRNG. One paused GSAP timeline at `window.__timelines["main"]`.
2. **Media must be local.** GSAP is bundled in `assets/vendor/` (CDNs can be filtered). Every `<video>`/`<audio>`
   file must exist — a commented-out `<audio>` with a missing file still fails lint.
3. **A `<video>` is never inside another timed element** (`data-start` on both). Wrap in an untimed `<div>`.
4. **No `backdrop-filter`, big `blur()` or heavy filters on full-frame layers** — slow and flickery in render.
   Pre-bake blur with ffmpeg (that is what `fit: "blur"` does).
5. **Persian:** Vazirmatn, `direction: rtl`, Persian digits (۰–۹) in Persian text, `white-space: nowrap` on
   headlines, `dir="auto"` on mixed-language lines, ZWNJ (‌) in words like «می‌شود». See [references/persian-rtl.md](references/persian-rtl.md).
6. **Text in safe zones** on reels/stories (top ~250 px, bottom ~420 px, right ~120 px are covered by UI).
7. **Never touch originals.** Footage is copied/cut into the project; the user's files stay as they were.
8. **Rights:** use the user's media, generated music (`synth_bgm.py`), or properly licensed stock/AI output. No
   third-party logos or ads they didn't ask for. Don't download from sites that forbid it; don't bypass CAPTCHAs.
9. **Revisions change only what was asked.** If the user liked a part, leave it byte-identical.
10. **Report honestly:** if QA flags something you didn't fix, say so.
11. **Frame 0 is composed** (it is the hook and the cover); outros end on the brand, never a fade to black.
12. **Talking-head audio stays as recorded** unless the user asks — then A/B first ([owner-preferences.md](references/owner-preferences.md)).
13. **Calm and readable beats fast:** narration lines complete within 0.5 s and hold 4–6 s; ~1.35 s per algorithm step.
14. **Ads and designed videos get a second opinion:** ask GPT for direction before building and for a critique of the
    contact sheet before the final render ([gpt-codirector.md](references/gpt-codirector.md)); it advises, you decide.
    Ad shape and sizes: [ad-video.md](references/ad-video.md).
15. **Animations tell the truth:** simulate the real algorithm/system and animate its events; all numbers from one state table.

## Map

| Path | What |
|---|---|
| `scripts/` | `doctor.sh` · `install-*.sh/ps1` · `new-project.sh` · `ingest.py` · `beats.py` · `transcribe.py` · `autocut.py` · `build_edit.py` · `synth_bgm.py` · `story_score.py` · `master_audio.sh` · `master_social.sh` · `safezone_check.sh` · `remix_audio.py` · `screenshot.mjs` · `gpt.mjs` (ask GPT) · `capture_webgl.mjs` · `render.sh` · `qa.sh` |
| `scripts/reel-kit/` | talking-head + ChatCut tools: `env.sh` (finds ffmpeg/Chrome/plugins on any OS) · `hf.sh` · `to_phone.sh` · `to_sdr.sh` · `grade_test.sh` · `contact_sheet.sh` · `compare_frames.sh` · `speech_bounds.py` · `sync_audio.py` · `map_times.py` · `composite_qa.mjs` · `upload.sh` · `patch_upload_helper.sh` · `find_export.sh` |
| `templates/` | `story-9x16` (15 s), `landscape-16x9` (20 s, loopable), `explainer-reel-9x16` (NYXON tech reel, 20 s), `talking-head-overlay` (transparent series layer) — filled from a kit |
| `components/` | `nyxon-x-outro.html` (X-assembly outro), `word-captions.js` (narration + karaoke captions) |
| `references/styles/` | one recipe per house style (9) — index in [references/house-styles.md](references/house-styles.md) |
| `brands/` | `neutral`, `nyxon` — copy one to make a new kit ([references/brand-kits.md](references/brand-kits.md)) |
| `references/` | **video types**, footage editing, motion graphics, craft numbers, HyperFrames contract, formats, Persian, audio, capture, render/QA, revisions, brand kits, troubleshooting, **tools & tech catalog** — index in [references/README.md](references/README.md) |
| `prompts/` | ready prompts ([Persian](prompts/prompts.fa.md) + [English](prompts/prompts.en.md)) for every kind of video — give them to beginners |
| `examples/` | two real shipped projects (expo story, booth loop) with their build and music scripts |
| `assets/` | Vazirmatn fonts (OFL), bundled GSAP, README art |
