# Capturing websites, apps and live WebGL

Install once: `npm install --prefix $SKILL/scripts` (installers do it) and a headless Chrome
(`npx @puppeteer/browsers install chrome-headless-shell@stable --path ~/.cache/puppeteer`). Both scripts find
Chrome via `--browser`, `$CHROME_PATH`, `~/.cache/puppeteer`, or the system Chrome.

## Still screenshots

```bash
node $SKILL/scripts/screenshot.mjs --url https://example.com --out assets/img/shot.jpg            # 1440×900 @2x
node $SKILL/scripts/screenshot.mjs --url https://example.com --out assets/img/full.png --full     # whole page
node $SKILL/scripts/screenshot.mjs --url https://example.com --out m.png --width 390 --height 844 --scale 3   # phone
node $SKILL/scripts/screenshot.mjs --url … --out … --wait 5 --hide ".cookie-banner,#chat-widget"
```
- Use the user's own site or one they have rights to show. Hide cookie banners/chat widgets with `--hide`.
- In the composition: put the image in a browser/phone frame and move it with `scale`/`x`/`y` tweens. A tall
  full-page shot can be panned with `y`, but clamp the travel so the bottom edge never enters the frame.

## Live / animated pages (WebGL globes, canvases, CSS animation)

```bash
node $SKILL/scripts/capture_webgl.mjs --url https://example.com --out work/frames \
     --width 1280 --height 800 --fps 30 --seconds 12 --speed 1 --wait 4 \
     --hide ".navbar" --hide-point 640,60 --scale 1
ffmpeg -framerate 30 -i work/frames/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 assets/video/site.mp4
```
- Deterministic: overrides `requestAnimationFrame`/`performance.now` and steps time exactly 1/fps per frame, so
  the capture is smooth even if the machine is slow. `--speed 2` = time-lapse (2 sub-steps per frame).
- `--hide-point x,y` hides the fixed element under that point (sticky headers that have no stable selector).
- On Apple Silicon the script enables Metal ANGLE for WebGL; on Linux servers WebGL may fall back to SwiftShader
  (slow but works).
- Use the resulting video inside a HyperFrames composition (untimed wrapper!) or as a clip in `edit.json`.

## Screen recordings of apps

- Desktop: [OBS Studio](https://github.com/obsproject/obs-studio) or macOS ⌘⇧5; iPhone: Control Center screen
  recording (the file is HEVC — `ingest.py` marks it PROXY and `build_edit.py` converts it).
- Record at the final aspect (phone = 9:16) to avoid crops; move slowly; avoid notifications (Do Not Disturb).
- Trim with `in`/`out` in `edit.json`; add `fit: "contain"` to keep the whole UI visible, or place the recording
  inside a device frame in a motion-graphics composition.
