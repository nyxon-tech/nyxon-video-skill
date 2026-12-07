# Revisions — turning feedback into precise changes

The user speaks loosely ("بهترش کن", "یه کم شلوغه", "این رو عوض کن"). Turn each remark into a specific change,
make only that change, re-render, and say exactly what changed.

## Loop

1. **Restate** the feedback as concrete changes (one line each). If a remark is ambiguous and a wrong guess wastes
   a render, ask one short question; otherwise pick the most likely reading and say so.
2. **Back up**: rename the current render to `v1-<Name>.mp4` (v2, v3 …) before re-rendering when the change is big.
3. **Change the source of truth**: `edit.json` for footage edits (rebuild with `build_edit.py`), `index.html` /
   the build script's data for motion graphics. Leave everything the user didn't mention untouched.
4. **Snapshot the changed moments** (`npx hyperframes snapshot --at …`) before the full render.
5. **Render + QA**, open the contact sheet, then report: what changed, new length, file paths.

## Phrase → change

| Feedback | Usually means |
|---|---|
| «شلوغه» / too busy | fewer words per scene, remove a decorative layer, longer holds, fewer cards |
| «خالیه» / flat, boring | ambient motion (particles, slow zoom), stronger hook, faster cuts, a sound hit on changes |
| «تند/کند است» / too fast / slow | per-shot durations ±20 %, `beat_every`, scene `T_*` times (regenerate music hits) |
| «متن خوانا نیست» | bigger size, heavier weight, darker caption box, longer on screen, out of the UI zones |
| «رنگش رو عوض کن» | brand kit `theme.css` (`--accent`, `--light`, `--grad`) — not hard-coded colours |
| «لوگو بزرگ‌تر» | logo width in that scene + end card |
| «موزیک عوض شه» | new `music.src` (+ `beats.py`) or `synth_bgm.py` with another `--seed`/`--bpm` |
| «صدا کمه/زیاده» | `music.volume`, `duck`, clip `volume`; keep master at −16 LUFS (`master_audio.sh`) |
| «اولش جذاب نیست» | strongest shot first, hook text in the first second, cut the intro |
| «یه نسخه برای پست/یوتیوب» | rebuild in another `format` into a new folder; re-check text positions |
| «همونی که قبلاً بود» | restore from `v1-…` / the previous `edit.json` copy in the project |

## Don'ts

- Don't "improve" parts the user liked while fixing something else.
- Don't regenerate music, reshuffle clips, or change seeds unless asked — the user will notice.
- Don't claim a fix you didn't verify in a snapshot or the contact sheet.
