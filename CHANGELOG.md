# Changelog

## 1.2.0 — 2026-12-25

GPT as co-director, and ads.

- `scripts/gpt.mjs`: ask GPT for direction or a critique through the user's own Codex CLI (read-only, empty folder).
- `references/gpt-codirector.md`: who does what, two rounds with question templates, how to judge the answer,
  image-to-video prompts.
- `references/ad-video.md`: shape, craft and sizes of ad videos, with the Telegram bot story file.
- Tools catalogue: Sora removed (closed in 2026).

## 1.1.0 — 2026-12-08

The NYXON house styles: every edit model shipped on the NYXON Instagram page (~30 videos, Sep–Dec 2026) collected as
recipes, with their templates, tools and the team's feedback.

- `references/house-styles.md` + `references/styles/` — 9 recipes: tech explainer diagram, algorithm/concept loop,
  faceless voice explainer, talking head ↔ full-screen scenes, talking head + overlay cards, beat/unzoom montage,
  strobe transition post, brand promos (camera board, era evolution, wrong-vs-right), brand overlays and language
  versions.
- `references/owner-preferences.md` (feedback that became rules), `reference-remake.md` ("make one like this"),
  `chatcut.md` (import, call shapes, Persian captions, MG fonts, export), `hdr-iphone.md` (HLG/Dolby Vision → SDR),
  `instagram-delivery.md` (safe zone, frame 0, −14 LUFS/−1.5 dBTP, CTA, naming).
- Templates: `explainer-reel-9x16` (title pill, word-by-word narration, comet-packet diagram, state-table stats, save
  chip, X-assembly outro) and `talking-head-overlay` (transparent series layer); `new-project.sh` kinds `explainer`
  and `talking-head`; kits without a mark fall back to their logo.
- Components: `nyxon-x-outro.html`, `word-captions.js` (narration + karaoke).
- Scripts: `story_score.py` (story-synced original score from a JSON plan), `master_social.sh` (−14 LUFS with true
  peak measured after AAC), `safezone_check.sh`, `remix_audio.py` (re-mix a render's audio without re-rendering),
  `reel-kit/` (talking-head + ChatCut tools with a cross-platform `env.sh`: HDR tone-mapping, grade grids, speech
  bounds, audio sync, time mapping, composite QA, patched upload helper, export finder, HyperFrames wrapper).
- Examples: the load balancer and cycle detection reels; a catalogue of everything shipped.
- References extended: audio (score, social master, voice sync, keep talking-head audio), troubleshooting (lessons
  from shipped reels, Windows), Persian bidi gotchas, video types; prompts for each house style (fa + en).
- Fixes: shell scripts fall back to `python` where `python3` is the Windows Store stub.
- 2026-12-25: the repository is public, under the MIT license; parts made by others are listed in `THIRD_PARTY.md`.

## 1.0.0 — 2026-12-07

First release.

- `SKILL.md` routing for every kind of video: reels, stories, TikTok, Shorts, YouTube long-form, talking heads,
  podcasts, interviews, tutorials, ads, explainers, lyric videos, data videos, logo stings, booth loops.
- Footage pipeline: `ingest.py` (contact sheets, HEVC/4K/rotation detection), `beats.py`, `transcribe.py`
  (faster-whisper, word timestamps), `autocut.py` (removes pauses and filler words, punch-ins), `build_edit.py`
  (edit.json → HyperFrames project: reframing, grades, Ken Burns, transitions, beat snapping, ducking, captions,
  lower thirds, end card; any format or size).
- Motion graphics: brand-neutral `story-9x16` and `landscape-16x9` templates, `new-project.sh`, brand kits
  (`neutral`, `nyxon`), generated licence-free music (`synth_bgm.py`, `master_audio.sh`).
- Capture: `screenshot.mjs`, deterministic `capture_webgl.mjs`.
- Render and QA: `render.sh` (pinned HyperFrames, headless-shell fallback, no-music copy), `qa.sh`.
- Installers for macOS, Linux, Windows and a read-only `doctor.sh`.
- References: video types, footage editing, motion graphics, craft numbers, formats, Persian RTL, audio, capture,
  render/QA, revisions, brand kits, troubleshooting, tools-and-tech catalog (100+ linked tools).
- Prompt library in Persian and English; beginner guides; bilingual README with Vazirmatn art.
- Examples: NYXON expo story (15 s) and booth loop (90 s).
