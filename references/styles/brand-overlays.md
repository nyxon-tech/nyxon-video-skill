# Style 9 · Brand overlays and language versions of an existing video

## 9a · Persistent logo + URL on a finished motion video ("we do" white, 1080×1350, 25 fps)

- V1: the video. V2: the transparent logo PNG small at the bottom (200×45 at left 440, top 1235) for the whole
  length, **no fade** so the loop stays seamless — "relatively small but not tiny".
- V3: a URL Motion Graphic under the video's own end logo (Poppins 400, 36 px, tracking 0.12em, black), rising in
  4 frames after the logo hard-cut and fading out with the video's logo fade; ~73 % of the logo's width
  ("in the right proportion").
- Transparent logo from a JPG (no vector existed): crop the wordmark, build alpha from luminance —
  `ffmpeg -i logo.jpg -vf "crop=W:H:X:Y,format=gray,lut=c0='clip((235-val)*255/210,0,255)'" alpha.png`, then
  `alphamerge` the alpha onto a solid black colour source → a clean black logo on transparency (invert for white).
- Text font in the brand's videos is **Poppins** (Regular body, Bold navy `#182D50` for "we do"); the wordmark is a
  logo image, not a font.

## 9b · Language versions of a teaser ("coming soon", 1080×1920 @ 60 fps)

The English intro words were baked into the source video, so another language means **re-creating the intro**:
1. Duplicate the ChatCut project; delete the V1 intro video item (its detached music on A1 survives untouched).
2. Rebuild the intro as Motion Graphics on the original frame schedule (e.g. @60 fps: ARE 35, YOU 94, READY? 144,
   FOR+SOMETHING 196 with a font-glitch to 246, BIG 246, cut to black 402, logo drop 455).
3. Glitch fonts: declare **each family as a `font`-type MG property** (a family used only as a string in the JSX
   falls back to serif). A grunge texture works as an image property used as CSS `mask-image` (alpha mode).
4. Outro text under the logo in the target language (Turkish: SEN / HAZIR / MISIN? · ÇOK YAKINDA · TAKİPTE KAL —
   informal "sen" register).
5. The website screenshot in the outro is per language: ask for that language's site screenshot; crop the site's
   own nav + logo off the top, centre on the content, Lanczos-scale to exactly 1080×1920.
Keep the variants as separate projects (EN, TR, "EN text + TR site").
