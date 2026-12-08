/* Word-level caption helpers used across the Nyxon reels. Paste the functions you need into the composition's
 * <script> (HyperFrames wants one self-contained index.html) and call them while building the paused timeline `tl`.
 * Deterministic: everything is a tween on `tl`; no timers, no Math.random.
 *
 * 1) narration(tl, el, tIn, tOut)       — news-style narration line: words blur in one by one (load balancer, CDN, DNS,
 *                                           rate limit). Markers: "!word" hot colour, "^word" accent, "+word" success.
 *                                           "Rate_Limit" → keeps two Latin words together (an NBSP), otherwise RTL
 *                                           reverses them («Limit Rate»).
 * 2) karaoke(tl, box, CHUNKS, opts)       — talking/voice captions from word timestamps (Docker reel): a pill per phrase,
 *                                           future words at 0.2 opacity, the spoken word flashes the accent colour.
 *    CHUNKS = [[["سلام", 0.00, 0.42, 0], ["دنیا", 0.42, 0.90, 1]], …]   // [text, start, end, hot]
 *    Build CHUNKS from transcribe.py output (scripts/transcribe.py → words.json): break on pauses ≥ 0.35 s,
 *    sentence ends, or 3–6 words. Fix ASR words by hand before building (names, English terms, ZWNJ).
 *
 * Rules learned the hard way:
 *  - Words of one sentence must COMPLETE within 0.5 s of the line's start (the stagger is capped for that).
 *  - Never animate per-letter Persian (breaks shaping); animate whole words.
 *  - Keep a colon/comma OUTSIDE an isolated Latin span: <span>Batch</span>: — inside it renders on the wrong side.
 *  - A text-shadow glow inside an overflow:hidden box draws a rectangle; glow the parent with filter: drop-shadow.
 */

function narration(tl, el, tIn, tOut, opts) {
  const o = Object.assign({ hot: "hot", acc: "acc", ok: "ok", dur: 0.24, maxSpread: 0.24 }, opts || {});
  const MARK = { "!": o.hot, "^": o.acc, "+": o.ok };
  const raw = el.textContent.trim();
  el.textContent = "";
  raw.split(/\s+/).forEach((w) => {
    const s = document.createElement("span");
    s.className = "w";
    if (MARK[w[0]]) { s.className += " " + MARK[w[0]]; w = w.slice(1); }
    s.textContent = w.replace(/_/g, " ");
    s.style.display = "inline-block";
    el.appendChild(s);
    el.appendChild(document.createTextNode(" "));
  });
  const words = el.querySelectorAll(".w");
  if (tIn <= 0) gsap.set(words, { opacity: 1 });       // frame 0 must already be composed
  else {
    const st = Math.min(0.035, o.maxSpread / Math.max(1, words.length - 1));
    tl.fromTo(words, { opacity: 0, y: 12, filter: "blur(6px)" },
      { opacity: 1, y: 0, filter: "blur(0px)", duration: o.dur, ease: "power3.out", stagger: st, immediateRender: false }, tIn);
  }
  if (tOut != null) tl.to(words, { opacity: 0, duration: 0.18, ease: "power2.in" }, tOut - 0.2);
  return words;
}

function karaoke(tl, box, CHUNKS, opts) {
  const o = Object.assign({ ink: "#1b1640", flash: "#6e64f0", end: null, latinClass: "lat" }, opts || {});
  CHUNKS.forEach((ch, ci) => {
    const c = document.createElement("div"); c.className = "cap"; box.appendChild(c);
    const pill = document.createElement("div"); pill.className = "pill"; c.appendChild(pill);
    const ws = ch.map(([txt, s, e, hot]) => {
      const sp = document.createElement("span");
      sp.className = "cw" + (hot ? " hot" : "") + (/^[A-Za-z]/.test(txt) ? " " + o.latinClass : "");
      sp.textContent = txt;
      pill.appendChild(sp); pill.appendChild(document.createTextNode(" "));
      return [sp, s, e, hot];
    });
    const t0 = Math.max(0, ch[0][1] - 0.08);
    const t1 = ci < CHUNKS.length - 1 ? CHUNKS[ci + 1][0][1] - 0.06 : (o.end != null ? o.end : ch[ch.length - 1][2] + 0.6);
    if (ci === 0 && t0 <= 0.001) gsap.set(c, { opacity: 1 });
    else tl.fromTo(c, { opacity: 0, y: 14, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.18, ease: "power3.out", immediateRender: false }, t0);
    tl.to(c, { opacity: 0, duration: 0.08 }, t1 - 0.08);
    ws.forEach(([sp, s, e, hot]) => {
      const ts = Math.max(0, s - 0.04);
      if (ts <= 0.001) gsap.set(sp, { opacity: 1 });
      else tl.fromTo(sp, { opacity: 0.2, y: 6 }, { opacity: 1, y: 0, duration: 0.14, ease: "power2.out", immediateRender: false }, ts);
      if (!hot) { tl.set(sp, { color: o.flash }, Math.max(0.001, s)); tl.set(sp, { color: o.ink }, Math.max(e, s + 0.12)); }
    });
  });
}

/* CSS that goes with karaoke() (light paper look of the Docker reel; adapt colours):
#caps { position: absolute; left: 0; top: 1362px; width: 1080px; height: 200px; }
.cap  { position: absolute; left: 110px; width: 860px; top: 0; display: flex; justify-content: center; opacity: 0; }
.cap .pill { max-width: 860px; padding: 14px 34px 18px; border-radius: 30px; background: #fff; direction: rtl;
  font-family: "Vazirmatn"; font-weight: 900; font-size: 50px; line-height: 1.45; color: #1b1640; text-align: center;
  box-shadow: 0 14px 34px rgba(27,22,64,.13); }
.cw { display: inline-block; opacity: 0.2; }  .cw.hot { color: #2496ed; }  .cw.lat { font-family: "Outfit", sans-serif; }
*/
