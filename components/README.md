# Components — pieces reused across the house styles

HyperFrames wants one self-contained `index.html`, so these are **snippets to paste**, not imports.

| File | What | Used in |
|---|---|---|
| [nyxon-x-outro.html](nyxon-x-outro.html) | the X mark assembles from four arms → wordmark → CTA → URL pill; `xOutro(tl, O)` | every explainer / loop reel, `templates/explainer-reel-9x16` |
| [word-captions.js](word-captions.js) | `narration()` word-by-word blur-in lines with colour markers; `karaoke()` word-timed caption pills | explainer narration, faceless voice reel |

Small patterns worth copying from the templates instead:
- **comet packet + ring** (`send()` / `ring()` in `templates/explainer-reel-9x16`)
- **state table → counters** (proxy tween + `onUpdate` writing `textContent`, colour by threshold)
- **mulberry32** seeded random (every template)
- **glass card, stamp, notification card, chat bubbles** (`templates/talking-head-overlay`)
