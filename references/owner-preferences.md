# What the NYXON team asked for — feedback that became rules

Collected from the revisions on ~30 shipped videos (Sep–Dec 2026). Each line is something the user corrected or
explicitly confirmed. Apply them by default on NYXON work; for other clients treat them as good defaults.

## Communication

- Reply, report and explain in **Persian**; keep file names, commands and UI labels as they are. Step-by-step
  instructions the user must follow themselves land better in Persian with the English UI labels verbatim.
- Report in viewer terms (what is seen and heard), never item ids or internal markers.
- List every guess: interpreted ASR words, invented example numbers/names, uncertain day numbers, licences.

## Pace and length

- **Calm, readable motion** — "so viewers can follow what happens". No constant wobble, no strobing (except the
  strobe post, where it is the point).
- **Nothing passes too fast, but not boring:** ~1.35 s per algorithm step (0.95 s was too fast); narration lines
  held 4–6 s; each line's words complete within 0.5 s.
- **Short:** comparison/concept reels ≈ 10 s, reference remakes keep the reference's length, explainers 30–35 s.
  46 s was "too long" for a two-panel comparison → make both play **at the same time**.

## Writing

- Narration is a **flowing, news-style story** where each line leads into the next («اما وقتی…», «برای رفع
  مشکل…», «نتیجه؟…»), never disconnected labels.
- All narrative text Persian (RTL, Vazirmatn); code, prompts and UI mocks English.
- Captions follow what was actually **said**; when the speaker misspeaks, keep the speech, avoid the wrong fact in
  graphics and tell the user.
- One standalone video — no «قسمت بعد» unless asked.

## Picture

- Light: the phone's natural look; "too bright" is the common complaint, so darker is the safe side, never lift
  shadows ([hdr-iphone.md](hdr-iphone.md)).
- Talking-head series: graphics must dominate but the face must be seen (scenes ≈ 65 % / face ≈ 35 % in the
  scenes style; cards over the face ≈ 90 % in the cards style). Overlays must actually be there and sit on the
  speaker shots — a first pass with almost no overlays was rejected.
- Real footage/photos that match the spoken words beat generic graphics; use the user's own images first and check
  which is "before" and which "after" (they were swapped once).
- Point out private information readable in the background (a whiteboard roadmap) and offer to blur/zoom.
- Brand: the real logo files (no redrawn logo), the X mark, `www.nyxon.tech`; never show the brand failing (use a
  fictional domain for errors).

## Sound

- **Leave talking-head audio exactly as recorded.** After a "clean up the noise" request, voice isolation + gain +
  fades were applied and the user asked to put everything back and change nothing. If cleanup is asked again,
  render a short A/B first and let them choose.
- External voice recordings: sync precisely, match loudness (~−5 dB was right once), otherwise no processing.
- Music: original and story-synced; removed entirely when the user says so (voice reels).

## Process

- When the user says "build it complete" / end-to-end, don't stop at checkpoints — report at the end.
- Revisions change only what was asked; keep a backup of the previous version.
- The final file goes next to the reference/raw folder as well as in `renders/`.
- Many times the user exports from the editor themselves — leave the editor open and ready.
