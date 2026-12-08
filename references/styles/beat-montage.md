# Style 6 · Beat montage («unzoom» reel)

Shipped twice in ChatCut: the NYXON office "unzoom" reel (13 shots, 9 s with intro) and a gym reel built the same
way without the intro (13 of 21 clips, 6 s). Modelled on an example reel whose song and cut times we copied.

## Recipe

1. **Study the example:** list its cut frames (scene detection + looking), note where the song section starts, and
   which part to copy (we skipped its behind-the-scenes opening and copied only the "result" part).
2. **Pick clips:** keep file order; drop duplicates/near-identical takes, clips that start already wide (no
   close-up → no unzoom), and weak ones. ~13 shots.
3. **Trim each clip to start just as its in-camera zoom-out speeds up**; every clip plays at 1×.
4. **Cut on the example's exact cut times** (~0.45 s per shot). Cuts sat on the song's off-beat and the zoom-out
   peaks on the beats — so punchy transitions placed on the cuts feel early; keep them very short.
5. **Music:** the song section (e.g. 5.05–10.95 s of the track) aligned so the montage starts on the drop.
6. **Transitions (v2, when the user wants "more"):** Rack Focus 4 frames on montage cuts, Flash 6 frames into the
   final shot (the sign/logo), Anticipation Zoom 12 frames from the intro into the montage.
7. **Intro (optional, 3 s):** a clip with Gaussian Blur (radius 150) + slow push to 1.15, a Motion Graphic title
   on top (e.g. «نیکسون» / «از نزدیک» in Reem Kufi, chosen from Google Fonts specimens) with a dark vignette; shift
   the song so the montage still starts on the drop.

## Media notes

- iPhone HDR clips → SDR copies before upload ([../hdr-iphone.md](../hdr-iphone.md)); upload without audio (`-an`)
  when the song is the only sound.
- Keep a backup timeline of v1 («نسخه ۱ - فقط مونتاژ (بکاپ)») before restructuring.
- The user exports from the editor themselves.

## Without ChatCut

The same edit works in `edit.json`: clips with `in`/`out` at the zoom-out start, `beats` from the song with
`beat_every: 1`, `transition: "cut"`, `zoom: "none"` (the camera already moves), music `start` at the drop.
