# Persian (RTL) text in video

Persian errors are the most visible mistakes in a finished video. Check every frame with text in the snapshots.

## Setup

```css
@font-face { font-family: "Vazirmatn"; src: url("assets/fonts/Vazirmatn-Medium.ttf"); font-weight: 500; }
@font-face { font-family: "Vazirmatn"; src: url("assets/fonts/Vazirmatn-Bold.ttf"); font-weight: 700; }
@font-face { font-family: "Vazirmatn"; src: url("assets/fonts/Vazirmatn-ExtraBold.ttf"); font-weight: 800; }
html { direction: rtl; font-family: var(--font); }
```
Vazirmatn ([rastikerdar/vazirmatn](https://github.com/rastikerdar/vazirmatn), OFL) covers Latin too. The three
weights are bundled; add others from the release if needed.

## Rules

1. **Digits:** Persian digits (۰۱۲۳۴۵۶۷۸۹) in Persian text: «۱۰ روز»، «۲۵٪». Latin digits only inside Latin strings
   (URLs, phone numbers written for dialling may use either — be consistent). Convert in JS:
   `s.replace(/\d/g, d => "۰۱۲۳۴۵۶۷۸۹"[d])`.
2. **ی and ک:** use Persian ی (U+06CC) and ک (U+06A9), not Arabic ي/ك (common in pasted text). Fix:
   `s.replace(/ي/g,"ی").replace(/ك/g,"ک")`.
3. **ZWNJ (نیم‌فاصله, U+200C):** «می‌شود», «کتاب‌ها», «طراحی‌شده». Missing ZWNJ looks amateur.
4. **Mixed lines** (Persian + English/handle/URL): `dir="auto"` on the element, or wrap the Latin part in
   `<span dir="ltr">`. Handles like `@brand` at the end of a Persian sentence otherwise jump to the wrong side.
5. **Never letter-space or animate per-letter** Persian — letters join; splitting breaks shaping. Animate whole
   words (split on spaces) or lines.
6. **Headlines:** `white-space: nowrap` and a size that fits; break lines yourself (`<br>`) at natural phrase
   boundaries.
7. **Line-height 1.5–1.7** for Persian body; 1.15–1.3 for big headlines.
8. **Punctuation:** Persian comma «،», question mark «؟», guillemets «» for quotes; percent «٪».
9. **Direction of motion:** in RTL, "forward" is right→left — slide new items in from the left edge moving
   right-to-left reads naturally; progress bars fill from right.
10. **Captions:** `transcribe.py --lang fa`, then proofread — Whisper confuses homophones and drops ZWNJ. Group
    2–4 words; the caption box keeps contrast on any footage.

## Quick check list

- [ ] ی/ک Persian, digits Persian, ZWNJ present
- [ ] handles/URLs render LTR and in the right place
- [ ] no clipped descenders (line-height), no overflow (`npm run check` layout)
- [ ] font actually loaded (compare with a fallback — Vazirmatn's «ه» and digits are distinctive)

## Bidi gotchas met in real reels

- Two Latin words as separate RTL word spans render reversed («Limit Rate») → join them with `_` in the source and
  turn it into NBSP when splitting words (`components/word-captions.js`).
- Latin tags in an RTL element flip their parts («200 OK» → «OK 200», «✕ BLOCKED» → «BLOCKED ✕») → `direction: ltr;
  unicode-bidi: isolate` on the tag, or `<bdi>` around the Latin part.
- Keep punctuation outside isolated Latin spans: `<span>Batch</span>:` — inside, the colon jumps to the other side.
- Short Latin acronyms in Persian cards (A55, CRM, GIF) → `<bdi>`.
- A middle dot «·» next to Persian digits reads as Persian zero («روز ۱۰ · …» → «۱۰ ۰») → use «—».
- ChatCut captions: no ZWNJ and no «» in caption text (pieces get reordered) — HyperFrames text is fine with both.
- Faces/mascots and UI mocks can stay LTR; mirror only the flow of the story (right → left).
