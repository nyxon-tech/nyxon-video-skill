# Troubleshooting

| Symptom | Cause → fix |
|---|---|
| `npx hyperframes` hangs downloading Chrome | Slow/filtered network. `npx @puppeteer/browsers install chrome-headless-shell@stable --path ~/.cache/puppeteer`; `render.sh` uses it automatically. Set a proxy for npm if needed (`npm config set proxy …`). |
| "Failed to download CDN script" warning | A composition loads GSAP/fonts from a CDN. Use `assets/vendor/gsap.min.js` and local fonts. |
| `audio_src_not_found` | A referenced media file is missing — also in HTML comments. Create the file or delete the tag. |
| `video_nested_in_timed_element` | `<video data-start>` inside a `<div data-start>`. Make the wrapper untimed. |
| First seconds washed out / white | A `fromTo` overlay rendered its start state at t=0 → add `immediateRender: false`. |
| Video frames wrong/frozen in render | Source is HEVC/ProRes/VFR/huge. Run it through `build_edit.py` (or `ffmpeg -c:v libx264 -r 30 -pix_fmt yuv420p`). |
| "Navigation timeout" in snapshot | Big videos still loading; retry, or snapshot fewer times. Render is unaffected. |
| Persian letters disconnected | letter-spacing, per-letter animation, or a font without Persian glyphs. See persian-rtl.md. |
| English caption words in reversed order | Missing `dir="auto"` on the caption/overlay element. |
| Contrast check fails | Text colour too close to the background — darker box behind text, or brighter text. |
| Layout overflow warning | Headline too long for the frame: smaller size, `<br>`, or shorter copy. |
| Render is slow / flickers | `backdrop-filter`, big `blur()`, many large shadows → remove or pre-bake with ffmpeg. |
| No sound in render | `<audio>` missing `data-start/data-duration`, or the video clip is `muted` without `data-has-audio`. |
| Music too loud over speech | Lower `music.duck` (0.15) and `music.volume`; check `qa.sh` LUFS. |
| `faster-whisper` TypeError about `metadata_errors` | PyAV version clash — `transcribe.py` already avoids it by decoding with ffmpeg; use that script. |
| HEIC photos fail | Run with `--with pillow-heif` (the documented `uv run` line includes it). |
| `doctor.sh` says Node too old | HyperFrames needs Node 22.19+: `brew upgrade node` / NodeSource 22 / `winget upgrade OpenJS.NodeJS.LTS`. |
| Windows: `bash` not found | Run the scripts from Git Bash or WSL; the PowerShell installer installs Git (with Git Bash). |
| Skill not triggering in Claude Code | Check `~/.claude/skills/nyxon-video/SKILL.md` exists (symlink), restart the session, or say "use the nyxon-video skill". |
