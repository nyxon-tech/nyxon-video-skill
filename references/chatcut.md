# ChatCut route — when the edit must stay editable

Use ChatCut (the `chatcut` plugin / MCP server) when the user wants to **open, tweak and export the edit
themselves**, or works with talking-head footage, captions and an editor timeline. Use this skill's own
`edit.json → build_edit.py` route when a rendered file is enough. HyperFrames makes designed pieces for both.
In Claude Code, load `chatcut:chatcut-plugin-basics-claude` before the first ChatCut tool call.

## Getting media in (Windows notes apply everywhere the browser blocks loopback)

- `import_media action=from_editor` (loopback) fails when the in-app browser blocks `127.0.0.1` fetches
  (ERR_BLOCKED_BY_CLIENT). Go straight to `import_media action=create_session` + the upload helper:
  `bash $SKILL/scripts/reel-kit/upload.sh <token> <≤4 files>` (patched helper, prints `file -> assetId`).
  Sessions last 30 min, ≤ 4 files each; `mediaPoolVisibility: "hidden"` for reference-only assets.
- The helper's waveform step builds `ametadata=print:file=C:\…` — the drive colon breaks the filter. Fix: the
  patched copy (`reel-kit/patch_upload_helper.sh`) or run it from a scratch dir with `--work-dir .`.
- Node fetch ignores `HTTPS_PROXY` (local VPN/proxy) → `NODE_USE_ENV_PROXY=1` (set by `reel-kit/env.sh`).
- Timeout mid-upload: fresh `create_session`, then `upload.sh <token> --asset-id <pending id> <same file>`. If
  resume 500s on finalize, do a fresh import and ignore the stuck placeholder.
- No ffmpeg on PATH: ChatCut caches one under `~/.chatcut/cache/ffmpeg/<ver>/<platform>/` (`env.sh` finds it).
- `.m4a` arrives as `.ogg` — expected. Music-only edits: `--no-transcribe`.
- Speech recorded at ~−30 LUFS transcribes badly: `manage_transcript retry_transcription` with `audioBase64` of a
  cleaned, loudnormed 12 kbps Opus ogg (~9 KB per 5 s).
- **iPhone HDR clips must be converted first** ([hdr-iphone.md](hdr-iphone.md)) — the importer tone-maps HLG ~1 stop
  too bright, and a converted file that still carries an HLG tag gets brightened again.

## Call cookbook (shapes that worked)

```
create_project { name: "Nyxon – Gym", compositionWidth: 1080, compositionHeight: 1920, fps: 30 } → projectId, timelineId, browserHandoff.url
read_script { projectId, timelineId, showSilence: true }
inspect_asset { assetId, projectId, transcriptRangesMs: [{startMs: 0, endMs: 41000}] }          # word times, ≤120 s per call
find_transcript { projectId, asset: "<id>", query: "<exact ASR text>", includeWordTimestamps: true }
edit_item { projectId, timelineId, adds: [
  { type: "video", assetId, trackId: "V1", fromFrame: 0, durationInFrames: 98, sourceStartFromInSeconds: 0.45 },
  { type: "video", assetId, trackId: "V1", fromFrame: 98, durationInFrames: 391, sourceStartFromInSeconds: 4.38, decibelAdjustment: -60 },
  { type: "audio", assetId: <voice>, trackId: "A1", fromFrame: 98, durationInFrames: 391, sourceStartFromInSeconds: 107.30 },
  { type: "video", assetId, trackId: "V1", fromFrame: 489, durationInFrames: 877, sourceStartFromInSeconds: 0.6, left: -175, top: -266, width: 1404 } ] }
edit_item { ripple: true, updates: [{ id, sourceStartFromInSeconds, durationInFrames }] }   # ripple is per track
apply_script { timelineMd }       # "[silence=0.78s→0.35s]" compress, "~~[silence=…]~~" remove — only ASR-marked pauses
split_item { splits: [{ id, atFrames: [ … ] }] }   # unmarked gap: split, then trim both sides
smooth_audio { }                  # 4-frame crossfades; re-run after every structural change (deleting items deletes transitions)
preview_timeline { views: ["viewer"], viewerFrames: [f1, f2, f3, f4] }   # ≤4 frames per call or it times out
submit_export { format: "video", codec: "h264", resolution: "1080p", name: "<Topic> final" }; track_export once
```
Pass full `projectId`/`timelineId` UUIDs to browser-executed tools. Browser-executed calls are serial — never two at
once. Keep one editor tab (two tabs show stale captions; a closed/unfocused tab = "No browser executor").

## Timeline rules

- Overlay layer = alpha WebM on V2 above V1, `left 0, top 0, width 1080, decibelAdjustment -60`, split per scene.
- Zoom a clip with `left/top/width` (aspect-locked) or `fit: "cover"`. Manual `crop*` rendered masked, not zoomed.
- A clip whose audio is replaced by an external recording: mute it (−60 dB) but **keep it on V1** when captions
  anchor to its transcript.
- SFX never on a caption-source track (captions read every audible track) — give them A2/A3.
- A 1-frame cover image on the top track at frame 0 becomes the Instagram cover.

## Captions (Persian)

- **No ZWNJ (U+200C) and no «» in caption text** — ChatCut splits tokens at ZWNJ and reorders the pieces in its LTR
  presentation («علاقه‌ها و» → «علاقه هو»). Write میده، میکنه، علاقه ها.
- A Latin word (CRM) inside a Persian card always renders at the visual left (read last).
- `set_card_text` per card keeps timing and survives `refresh`; `set_card_layout {width: 1020}` keeps a 25–27
  character card on one line.
- `refresh` can re-time custom cards ~14 frames early. Fix: merge the cards into one raw-text card → `split_card`
  with `beforeWordKeys` on token boundaries → `set_card_text` per piece (never edit text before splitting).
- **ASR tail drop** (a clip's last sentence missing, `[6.75 seconds silent]` while he talks): extract that span
  with ffmpeg, upload it as a hidden asset, place it on a spare audio track at −60 dB as a second caption source,
  `layout_policy single-lane`; or read its transcript and add the offset back.
- Short noisy clips detected as English: denoise (`highpass,lowpass,afftdn`) and re-upload hidden; else infer from
  context and **flag the guess**. Never put garbled ASR text on screen.
- After reloading the editor, the first viewer frames show empty caption pills (fonts loading) — request again.

## Motion Graphics (ChatCut MG)

- A font used only as a string in the JSX is not loaded (falls back to serif) — declare each family as a
  `font`-type property and read it from `item.props`.
- An `image`-type property works as a CSS `mask-image: url(...)` alpha mask (maskSize 100% 100%, maskMode alpha).
- Reusable MGs with props (badge with label/sub/icon) beat one MG per instance.

## Stock and generation

- `submit_image` (AI images) needs ChatCut Pro. Pexels in `search_stock_media` often 429s → `platforms: pixabay`
  or `unsplash`. Pixabay *image* `/get/` URLs return an error stub; Pixabay videos and
  `images.unsplash.com/photo-<id>?w=1600` download fine.

## Export

`submit_export` renders in the browser; the desktop app's browser pane then shows a Save-As dialog — until the user
clicks Save only a GUID `.tmp` exists in Downloads. `reel-kit/find_export.sh "<name>"` waits for the file; if it times
out, ask the user to click Save ("Download again" in the export queue). Don't re-export blindly. Name exports
`<Topic> final` and tell the user which older files to delete. Many users export from the editor themselves.
