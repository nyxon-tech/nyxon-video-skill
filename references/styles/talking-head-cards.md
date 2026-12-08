# Style 5 · Talking head + word-synced overlay cards (current «۱۰ روز ۱۰ شغل» look)

Shipped: days 6–10 — Car, Mobile, Bootik, Gym, لوازم یدکی (63–70 s each). Raw iPhone clips → editable ChatCut
timeline (cuts, light, audio) + ONE transparent HyperFrames overlay layer (alpha WebM) → MP4 from ChatCut.
Scaffold: `bash $SKILL/scripts/new-project.sh <dir> talking-head nyxon`. Tools: `scripts/reel-kit/`.
ChatCut call shapes and failures: [../chatcut.md](../chatcut.md).

## Who does what

| Job | Tool |
|---|---|
| HDR→SDR, frame/sheet extraction, speech envelopes, audio sync | local ffmpeg + `reel-kit` scripts |
| project, import, transcription, word times | ChatCut (`create_project`, upload helper, `inspect_asset`, `read_script`) |
| order, trims, pause compression, zoom, external voice, crossfades | ChatCut (`edit_item`, `apply_script`, `split_item`, `smooth_audio`) — never flatten the A-roll locally |
| cards, chat bubbles, counters, the full-screen beat, intro/CTA | HyperFrames → transparent WebM (`hf.sh <dir> render-alpha <name>`) |
| placing/splitting the overlay, composite check, export | ChatCut (V2, `preview_timeline` viewer, `submit_export`) |

## Workflow (each step ends with a check you actually look at)

1. **Inputs:** `ffprobe` every clip (duration, codec, `color_transfer`, width); order = the user's numbering or the
   scenario text matched to each transcript. `reel-kit/contact_sheet.sh out.jpg 1 <clips…>` → read it.
2. **Light:** `reel-kit/to_phone.sh <dir>/dv <prefix> <clips…>` (libplacebo, Dolby-Vision-aware — the phone's own
   look; the user wants it "normal", not lifted) or `to_sdr.sh` with npl per clip from `grade_test.sh`.
   Check `color_transfer = bt709` on every output (a leftover HLG tag makes ChatCut brighten it ~1 stop).
3. **Project + upload:** `create_project` 1080×1920 30 fps `Nyxon – <Topic>`; `import_media create_session` →
   `reel-kit/upload.sh <token> <≤4 files>` per batch. Wait for transcription `complete`.
4. **Read the speech:** clips on V1 in order; `read_script showSilence:true`; word times per clip; real bounds with
   `speech_bounds.py` (`--thr -34` in loud rooms).
5. **Cut:** compress marked pauses with `apply_script`, split+trim unmarked gaps, set every head/tail in one
   `edit_item ripple:true` batch (head −0.10…0.20 s, tail +0.15…0.25 s). Drop false starts, «استاد…/دوباره/برو»,
   laughter tails; keep the later complete take of a repeated sentence. Wide clip → zoom 1.25–1.9× with
   `left/top/width` so the face sits where it sits in the others. `smooth_audio` last (4-frame crossfades).
   Write the cut into `cut.json`; `map_times.py cut.json --table`.
   ★ New episode: tell the user the order, length and every removal before overlays (unless they asked end-to-end).
6. **Plan overlays:** one beat per idea he says, cued to its words (`map_times.py cut.json <file> <src times…>`);
   measure the head line per clip (`contact_sheet.sh --grid`); pick the single full-screen demo; gather real
   images (user's first, then Wikimedia Commons with licences).
7. **Build the layer** from the template; `hf.sh <dir> check` → 0 errors; snapshot ~25 times →
   `node reel-kit/composite_qa.mjs <dir>/snaps <qa> cut.json` → read every `sheet-N.jpg` (no card over a face).
8. **Render, place, split:** alpha WebM → upload → V2 at frame 0, full length, `left 0, top 0, width 1080,
   decibelAdjustment −60` → `split_item` at every scene start. Verify in `preview_timeline` (≤ 4 frames per call).
9. **Export only when asked:** `submit_export` h264 1080p `Nyxon – <Topic> final`; `reel-kit/find_export.sh`.

## Style spec

- **~90 % face with cards over it**; exactly ONE full-screen beat of 4–6 s for the core "AI does it" demo (price
  scan, try-on, programme picker…); hide the series badge during it.
- Cards appear on their noun/verb, sub-rows on their own words, leave 0.15–0.2 s before the next beat.
- Cards above the head: card bottom ≥ 60 px above the head line. Free band ≈ y 110–700 (mid shots), 110–470
  (close-ups). Bottom band y 1225–1460 only for the comment box / follow button, over the torso.
- Content follows what is **said**, not the scenario text. Real things he names use real photos. Invented example
  numbers/names are fine but listed for the user.
- Dialogue → chat bubbles: student right/orange, other left/cyan, one bubble per spoken line.
- Type: Vazirmatn 400/700/900; card titles 40–46 px, rows 36–40, hero 60–90, badge 30; Latin in `<bdi>`.
- Surface: glass `rgba(8,12,27,0.86)` (ChatCut composites a little lighter — keep alpha ≥ 0.86), 2 px cyan
  border, 34 px radius. Accents: cyan `#3df5ff`, orange `#ff8a1f` (topic word, badge), green `#7cffb2`, red
  `#ff4d5e`, amber `#ffd166`, purple `#c9a7ff`; text `#f2f7ff`; white notification cards for phone/bot messages.
- No burned-in subtitles in this series (cards carry the key words) unless asked.
- Motion: entrances 0.3–0.5 s (`pop` back.out, `rise` power3.out, `drop`), exits 0.15–0.3 s; accents `stamp`,
  `pulse`, `shake`, counters, SVG line draws; full-screen = circle clip-path reveal 0.45 s. Calm — no strobing.
- Hard cuts between clips (no visual transitions); every audio seam gets the 4-frame `smooth_audio` crossfade.

## Episode skeleton

1. Intro (~2.5–3.3 s): «۱۰ روز» + «۱۰ شغل» pills on their words → day card «روز N · <شغل>» with 10 dots, Nth pulsing.
2. Series badge «روز N از ۱۰ — <شغل>» to the end (use «—», a middle dot reads as Persian zero next to digits).
3. Problem beats → solution beats, the full-screen demo in the middle.
4. CTA «تو کار خودتو بکن، / بقیه‌ش با سیستم» → comment box typing his keyword → «داکیومنت کامل» card →
   «شغل فردا چیه؟ / روز N+1 ؟» → follow button clicking to «دنبال شد ✓». The last day teases the next series.

## Reporting (Persian, viewer terms)

Order, length, light fix, removed speech and why, what each beat shows, the full-screen moment. Then "please check":
guessed titles/day numbers, invented data, interpreted garbled lines, image licences, private info visible in frame
(offer blur/zoom), quality caveats (low-res sources: ask for the original). Invite them to press Play in the editor.

## Revisions

Cut changes: retrim V1/A1 with ripple and shift V2 pieces by the same delta (`fromDeltaFrames`) in the same batch;
re-render only scenes whose content/timing changed and swap that V2 piece. Replacement source files: prove same take
with `sync_audio.py old new` + `compare_frames.sh` and add the offset to `sourceStart`; a different take → ask.
