# Style 4 · Talking head ↔ full-screen designed scenes

Shipped: the first five «۱۰ روز ۱۰ شغل با هوش مصنوعی و اتوماسیون» episodes — طلافروشی (92 s), آرایشگاه (64.7 s),
مشاور املاک (69 s), دندانپزشکی (74 s), کتاب‌فروشی (59 s) — and the earlier "Jev" AI-news face reel.
The edit lives in **ChatCut** (so the user can open, tweak and export it); the scenes are **HyperFrames** renders.
Read [../chatcut.md](../chatcut.md) and [../hdr-iphone.md](../hdr-iphone.md) first.

## Shape

- The speaker (5 numbered iPhone clips, one per question/idea) answers 3 questions about the business.
- **Full-screen designed scenes replace the face about 65 % of the time**, face about 35 %. The user's v2 note:
  "more face time, but footage/animation must still dominate". Never split screen.
- Each scene illustrates what is said at that moment, with **real footage matching the words** (hair colouring when
  he says «رنگ مو», a smile before/after for the dentist) — Pixabay videos, Unsplash photos, Ken Burns on stills.
- Overlays on top of everything: series title, question badges (AI / CRM / اتوماسیون …), three ✓ lines, and a
  **comment CTA with the keyword he says** («طلا», «نوبت», «ملک», «لبخند», «کتاب»).
- **Cover:** the user's cover image as the top track at frame 0 for exactly **1 frame** — it becomes the Instagram
  cover without being seen. Expect this request on every episode.

## Timeline layout (30 fps)

| Track | Content |
|---|---|
| V1 | the 5 SDR clips, trimmed head/tail (pauses > 0.8 s tightened, retakes removed) |
| V2 | full-screen HyperFrames scenes (one MP4 per scene, 1080×1920), fadeIn/Out 0.1 s |
| V3+ | ChatCut Motion Graphics: series title, reusable badge MG with label/sub/icon props, checks, CTA |
| A1 / A2 | SFX: whooshes on scene entries, dings on checks — separate tracks (they overlap), never on a caption-source track |
| Cover | 1-frame cover image at frame 0 |

Voice is left exactly as recorded ([../owner-preferences.md](../owner-preferences.md)).

## Scenes (HyperFrames)

- One generator script per episode, `mk_scenes.py`, writes `compositions/sNN-<name>.html` from a shared `HEAD`
  (theme tokens, fonts, flash/sweep transitions) — re-colour the HEAD per business: gold `#f5c66b` on black (gold
  shop), rose-gold `#F4BFAE` on plum `#140A0F` (salon), navy `#0B1530` + mint `#5EE0C1` (real estate), ice-blue
  `#8FD8FF` on navy (dentist), amber `#ffc27a` on deep green `#0e271c` (bookshop).
- Content stays in **y 200–1340** so ChatCut captions (~1400–1560) never cover it; check the header area too.
- **Timing from word timestamps:** `find_transcript … includeWordTimestamps` / `inspect_asset transcriptRangesMs`
  per clip → scene in/out frames. Trimming a scene's head/tail on the timeline (`sourceStartFromInSeconds`) keeps
  sync when the user wants more face.
- Render each: `hf.sh <dir> render s05-doctor` (or `npx hyperframes render -c compositions/<file>.html`), upload,
  place on V2 at its frame range.
- Before/after reveal: the same photo with a sepia/saturate "before" filter and a `clip-path: inset()` driven by a
  proxy tween's `onUpdate` (seek-safe).

## Cutting the speech

- Head 0.10–0.20 s before the first audible onset, tail 0.15–0.25 s after the last word. **ASR word starts at a
  clip's 0 s are bogus** (the first word absorbs leading silence) → use the energy envelope
  (`scripts/reel-kit/speech_bounds.py`).
- **Retakes:** when a clip's last sentence is cut off mid-word and the next clip repeats it, cut the earlier clip
  right after its last complete word and keep the retake. Tell the user what was removed.
- If the speaker says something wrong (e.g. «روز چهارم» instead of day 5), captions follow the speech; the scenes
  avoid the wrong fact; flag it to the user.

## Captions (ChatCut)

Vazirmatn 900, dark/navy pill, accent highlight; anchor bottom-centre so 2-line cards grow upward. **No ZWNJ and
no «» in caption text** (ChatCut reorders the pieces). Every card proofread; uncertain words listed for the user.
Details and the ASR tail-drop workaround: [../chatcut.md](../chatcut.md).

## Jev face reel variant (v2)

Face full screen → full-screen HyperFrames MG → face … (hook 0–7.5 s with MG overlays, then 3 MGs of 4–6 s). The
user re-recorded the voice on a separate recorder: synced by cross-correlation (±5 ms, [../audio.md](../audio.md)),
placed on A1, the camera audio kept at −60 dB only because captions anchor to its transcript. Higher-quality
originals were swapped in later on a track above (same cut, offset +0.100 s measured).
