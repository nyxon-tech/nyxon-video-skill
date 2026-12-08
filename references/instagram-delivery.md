# Instagram delivery checklist (Reels)

These rules came from the user's own Instagram stats (the CDN v2 spec) and every reel since followed them.

## Picture

- [ ] 1080×1920, 30 fps, H.264 High, yuv420p, **~10 Mbps** (7–11 Mbps fine), `+faststart`.
- [ ] **Safe zone x 60–940, y 230–1500** for anything that must be read: titles, numbers, CTA, URL. Right edge
      (> 940) is under the like/comment/share rail; bottom (> 1500) under the caption and profile row; top
      (< 230) under the header. Diagrams centred on x = 500.
      Check: `bash $SKILL/scripts/safezone_check.sh "renders/<Name>.mp4"` → look at the stills.
- [ ] **Frame 0 is a composed, readable frame** — it is the first impression and the default cover. No fade-in from
      black, no empty first frame, no logo intro.
- [ ] Hook in the first 1–3 s (the result, the broken state, a question). Optional ⏪ rewind at ~3 s, then the story.
- [ ] Text readable: titles ≥ 64 px, narration ≥ 44 px, ≤ 2 lines, each line complete within 0.5 s.
- [ ] Numbers consistent everywhere (one state table).
- [ ] Custom cover: the user's cover image as a single frame at frame 0 (or upload it separately in the app).

## Sound

- [ ] **−14 LUFS integrated, true peak ≤ −1.5 dBTP measured after the final AAC encode**:
      `bash $SKILL/scripts/master_social.sh renders/raw.mp4 "renders/<Name>.mp4"` (iterates until both are met).
- [ ] Clicks/pops softened — a single click can push AAC true peak over 0 dBTP.
- [ ] Talking-head voice untouched unless the user asked (no isolation, gain, fades) — see owner-preferences.md.
- [ ] Trending-sound version: also export a copy without music so the user can add a platform sound.

## Ending and CTA

- [ ] Outro 1.5–2 s: brand mark/wordmark + one CTA line + URL pill; **no fade to black** (reels loop).
- [ ] One clear action: comment a keyword («کامنت کن: طلا»), save («🔖 سیوش کن» chip a few seconds before the
      end), follow («فالو کن 🔔»), or "which topic next? comment".

## Files

- [ ] `renders/<Topic> - nyxon 1080x1920.mp4` (final), `renders/raw.mp4` (pre-master), `renders/check/`
      (safe-zone video + stills the user asked for).
- [ ] When the user worked from a reference folder, **copy the final file into that folder** too
      (`<reference folder>/<Topic> - nyxon.mp4`).
- [ ] Big revision: keep the previous version (`_backup_v1/` for the project, `v1-…mp4` for the render).
- [ ] Report: length, size, LUFS/TP, where the files are, what was assumed (invented example data, guessed words).
