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

## Lessons from shipped reels (HyperFrames)

| Symptom | Cause → fix |
|---|---|
| Elements visible at full opacity before their entrance | `fromTo(..., {immediateRender:false})` doesn't hide the start state before it plays → `gsap.set(els, {opacity: 0})` once for all of them. |
| Green/garbage blocks while a shadow animates | `boxShadow` tweened between values with different part counts → write all four lengths (`0 0 30px 0px rgba…`) in every state, including the CSS. |
| A glow draws a rectangle | `text-shadow` inside `overflow:hidden`, or `filter: drop-shadow` on an element with `clip-path` → put the filter on a wrapper/parent. |
| Text change misbehaves on seek | GSAP can't tween `textContent`/`className` → pre-built elements cross-faded; numbers from a proxy tween `onUpdate`. |
| Lint rejects a tween of `top`/`left` | animate `x`/`y` transforms. |
| SVG part rotates around the wrong point | GSAP `transformOrigin` on SVG `<g>` is bbox-relative → `svgOrigin: "x y"` in viewBox units. |
| Emoji renders as a coloured blob | it sits inside a `background-clip: text` gradient span → move it out. |
| `multiple_root_compositions` | a second `index*.html`/template `.html` in the project root → move backups to `_backup_v1/`, name templates `*.tpl.html.txt`. |
| `media_missing_id` | every `<video>`/`<audio>` needs an `id`. |
| Render crawls (~1 fps) on a `<canvas>` composition | GPU readback → `--no-browser-gpu -w 4` (SwiftShader, 4 workers): 46.5 s rendered in 5 min. Big SVG/screenshot-heavy pieces can still take 30 min — render in the background. |
| Windows: "Chrome --version ETIMEDOUT" / "Select a working Chrome" | `chrome.exe --version` only answers while Chrome runs → start one minimized first (`reel-kit/env.sh → chrome_up`, done by `hf.sh render`). |
| Windows: headless-shell download 403 | set `HYPERFRAMES_BROWSER_PATH` to the installed Chrome (`reel-kit/env.sh` does). |
| Windows: `python3` opens the Microsoft Store | the Store stub; scripts fall back to `python`. |
| `hyperframes init` hangs | scaffold with `scripts/new-project.sh` or copy a sibling project's files. |
| Bash refuses `rm` with globs after `cd` | copy selectively into a new folder instead of deleting. |
| Low memory (≈ 7.5 GB free) slows renders | close heavy desktop apps; fewer workers for DOM pieces. |
