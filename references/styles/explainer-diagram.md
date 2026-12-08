# Style 1 · Tech explainer diagram reel

Shipped: Load balancer + DDoS/Cloudflare (40 s), CDN (40 s → v2 31 s), DNS (35.5 s), Rate limit (31 s),
HTTP status codes (44 s), Database at 1 billion rows (46.5 s). All 1080×1920, Persian, Nyxon outro.
Starter: `bash $SKILL/scripts/new-project.sh <dir> explainer nyxon` (template `explainer-reel-9x16`).

## Structure (40 s example, 120 BPM → 2 s bars, every beat on a bar)

| Time | Beat | On screen |
|---|---|---|
| 0–4 s | the normal state | one server answers everyone; frame 0 already composed |
| 4–8 s | the problem | overload: packets pile up, latency counts up, red wash, 503 tags, shake |
| 8–12 s | the fix arrives | new element LANDS (shockwave, ring, camera push-in) |
| 12–20 s | the fix working | round robin / cache HIT / tokens; stats turn green |
| ~16–24 s | twist | a server dies → traffic reroutes; or an attack starts (title swaps) |
| 24–32 s | second fix | Cloudflare wall / per-IP bucket / edge cache, with a big visible effect |
| 32 s | result line | «نتیجه؟…» + «🔖 سیوش کن» chip |
| last 1.5–2 s | outro | X assembles, CTA, URL |

**v2 rules (from the user's own Instagram stats, CDN v2 spec — apply to every new one):**
- 30–35 s, hook first: frame 0 = the composed slow/broken state; at ~1.2 s the fix pops, ~1.7 s it goes fast,
  ~3.0 s a ⏪ rewind with the music cut, then the story from the start.
- Safe zone x 60–940, y 230–1500. Layout that worked: title y 236 (≥ 64 px, weight 700–800, pill ≤ 880 px wide),
  narration y 352–488 (46 px, ≤ 2 lines), diagram y 510–1180 centred on x = 500, stats y 1222–1398 (numbers 74 px,
  labels 30 px), save chip ~y 1424.
- Narration words complete within 0.5 s of the line start.
- **One STATE table** drives every number: the average shown must equal the mean of the cities shown; counts take
  0.6 s; ms colours > 150 red, 50–150 amber, < 50 green. Never let two panels disagree.
- Outro 1.5–2 s, no fade to black. Deliver H.264 ~10 Mbps, −14 LUFS, ≤ −1.5 dBTP, plus a safe-zone check video
  and stills (`scripts/safezone_check.sh`).

## Narration — tone matters most

The user rejected "labels" («سرور», «ترافیک زیاد»). Narration is a **flowing news-style story**, each line leading
into the next: «یک سرور همه‌ی درخواست‌ها رو جواب می‌ده» → «اما وقتی کاربرها زیاد بشن…» → «برای رفع مشکل…» →
«نتیجه؟…». Words blur in one by one (`components/word-captions.js → narration`), `text-wrap: balance`, ≤ 2 lines.

## Motion kit (what "better animation" meant)

- **Comet packets** rotated along their path, generated in JS: `send(t, src, route, server)`; routes as named
  point lists. Bad traffic = red packets.
- **Ripple ring** when a packet reaches a station; **shockwave** when a new element lands; **camera push-in** and
  small shakes for pressure; **red wash** + 503 tags during overload.
- **Destruction must be visible** (LB v3): each blocked bot hits its own seeded-random x on the wall
  (`explode()`), with a core flash, a shockwave and 6–14 debris shards; the first 3 arrive slowly under a 1.12×
  zoom, flash the wall white, jolt it, with bass + glitch SFX; «✕ BLOCKED» tags go *below* the wall (above it they
  collided with the client icons); a counter «ربات‌های مسدود» counts them.
- **Whole-frame recolour** (HTTP codes): tween CSS vars `--c`/`--cg` on `#root` with `rgb()` strings; they drive the
  digits, aurora, glows, progress bar, chips. Palette: 1xx sky `#62c6ff`, 2xx green `#33e39b`, 3xx amber
  `#ffc642`, 4xx red `#ff5470`, 5xx magenta `#e05cff`.
- **Odometer digits:** columns of 0–9 repeated ×10, rolled forward with `y` (never backwards).
- **Truthful animation** (rate limit): a build-time simulation (`sim()` steps a token bucket every 20 ms, drop or
  queue mode) produces the events; the animation only plays them. Same idea for cache hit ratios, round robin.
- **Canvas grids** (database 1B rows): a 50×40 `<canvas>` repainted by a master-clock `render(t)` from a proxy
  tween's `onUpdate` — seek-safe. Render with `--no-browser-gpu -w 4` (5 min instead of ~1 fps).
- Line charts revealed by an SVG `clipPath` rect; dashed line for the "bad" series.
- A fictional domain for failures (`my-shop.tech` → NXDOMAIN) so the brand is never shown failing.

## Music

Per-video score whose sections follow the story (calm → pressure → drop → build → groove → break → outro) with hits
on reveals: write a `plan.json` for `scripts/story_score.py`. HTTP codes changed mood per class (bright for 2xx,
swung for 3xx, dark minor for 4xx/5xx, glitch for 500, broken half-time drone for 503) — use `"chords"` and the
`dark`/`glitch` moods per section. Bed `data-volume` ≈ 0.42–0.55 under SFX.

## Gotchas hit in this style

- Tweening `boxShadow` between shadows with a different number of parts rendered green garbage blocks — write the
  spread (`0px`) in every shadow you tween, in both states, including the static CSS.
- GSAP cannot tween `className` or `textContent`: make separate pre-built elements (MISS / HIT tags) and cross-fade.
  Numbers: write `textContent` from a proxy tween's `onUpdate` (seek-safe).
- A text-shadow glow on digits inside an `overflow:hidden` column shows a rectangle: glow the parent with
  `filter: drop-shadow()`.
- Latin tags in an RTL page («200 OK», «✕ BLOCKED») flip order unless the element is LTR-isolated (`.ltr`).
- An AAC-encoded click SFX overshot to +0.9 dBTP behind a limiter — soften clicks, measure after the final encode.
- Never leave a second `index*.html` in the project root (`multiple_root_compositions`); back up to `_backup_v1/`.
