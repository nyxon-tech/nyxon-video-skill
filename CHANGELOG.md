# Changelog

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
