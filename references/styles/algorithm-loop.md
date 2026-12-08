# Style 2 · Algorithm / concept loop (short reference remake)

Shipped: Batch vs Stream (v1 46 s → **v2 10 s**), 15 networking concepts (10 s grid), OSI model (21.5 s),
Cycle detection (13 s → **v2 16.5 s**). Each was "make one like this" from a reel by another page (algomaster,
StackFrame) — see [../reference-remake.md](../reference-remake.md).

## The lessons that define the style

1. **Short.** The user cut Batch vs Stream from 46 s to 10 s: "too long". Default to the reference's length
   (10–22 s). Prefer **simultaneous comparison** (both panels running at once, two fixed headline lines
   `Batch: …` / `Stream: …`) over a sequential explanation with spotlights.
2. **Readable, not rushed.** "Nothing passes too fast" — but "not so slow it gets boring". For step-by-step
   algorithms **≈ 1.35 s per step** is the comfortable pace (0.95 s was too fast). Hops inside a step 0.55–0.7 s.
3. **Truthful.** Run the real algorithm and animate its trace: Floyd's slow visits 1..8 while fast visits
   1,3,5,7,9,4,6,8 and they meet at node 8. A seeded event schedule (mulberry32) feeds both panels of a comparison;
   all numbers derive from one master proxy tween.
4. **Mirrored for RTL.** Data flows right → left; the head of a list is on the right; the "sender" column is on
   the right and the receiver on the left (OSI); grids start at the top-right (tile 1).
5. **Code stays code.** Pointer names in the animation match the code card (`slow`/`fast` in mono), captions are
   Persian sentences that reuse those names.

## Layout recipes

- **Linked list + loop:** nodes 1–3 in a row at y 640 right → left, the rest on a circle (cx 330, R 190) counter-
  clockwise; glowing trail on every hop; code card `has_cycle.py` below (y 1036–1408) with a highlight bar moved
  by `y` transforms (lint rejects tweening `top`). After the meet: both reset to head, the O(1) chip pulses.
- **Layer stack (OSI):** rows at y 440 + i·130, colours violet → red (7 → 1); a capsule «سلام» gains header chips
  HTTP/TLS/SESS/TCP/IP/ETH/BITS appended to the right going down, crosses the wire, unwraps going up; it turns
  green at the end; peer lines then the message «هر لایه فقط چیزی رو باز می‌کنه که لایه‌ی همتاش بسته‌بندی کرده».
- **Grid of concepts (15 tiles):** 3×5 tiles 284×222 in x 60–940, y 320–1470; gold Persian titles with Persian
  digits; each tile is an IIFE built from helpers `E / pill / setPill / fly / cycles(period, fn)`; loops are
  unrolled into explicit tweens starting at 0.1 s so frame 0 is the CSS-composed state; the DNS tile resolves the
  brand's domain. Outro: the tiles fly into the centre, then the X assembles.
- **Two panels (batch vs stream):** data flows right → left, chips glow when named; the X mark replaces "VS" and
  "breathes" with a 180° turn at chapter changes; outro collapses panels into the badge line, the four arms (blue
  top / green bottom glow) assemble.

## Outro and CTA

X assembles in the scene's own colours (pointer colours, layer colours) → wordmark → CTA
«کدوم الگوریتم/مفهوم رو برات بسازیم؟ کامنت کن 👇» or «… رو ۴۰ ثانیه‌ای یاد بگیر؛ فالو کن 🔔» → URL.

## Gotchas

- `drop-shadow` filter on an element that also has `clip-path` glows as a box → put the filter on a wrapper div.
- An SVG "wires" layer placed before the panels is hidden by the panel background → give each panel its own SVG
  after its `.panel`.
- Keep a colon outside an isolated Latin span: `<span>Batch</span>:`; inside, it renders on the wrong side.
- Two Latin words as separate RTL word spans render reversed («Limit Rate») → join with `_`, convert to NBSP.
- When `hyperframes init` hangs, scaffold by copying a sibling project (selectively; never `rm` globs).
- Final file is also copied next to the reference: `<reference folder>/<Topic> - nyxon.mp4`.
