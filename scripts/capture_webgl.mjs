#!/usr/bin/env node
// Record a live web page (three.js globe, canvas, CSS/JS animation) frame by frame with fake time,
// so the result is smooth and can be sped up — real screen recording drops frames.
//
//   node scripts/capture_webgl.mjs --url https://nxpingdns.nyxon.tech/ --out ./frames \
//        --width 1290 --height 798 --seconds 11.5 --speed 3 --wait 7 --hide ".nx-chat"
//   ffmpeg -framerate 30 -i ./frames/f%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p globe.mp4
//
// --speed 3 plays the page 3x faster (useful when a globe turns 1.6°/s and looks frozen in 10 s).
// --hide takes CSS selectors (comma separated); --hide-point x,y hides the fixed element under that point
// (chat widgets, cookie bars). Both run after --wait seconds.
import { mkdirSync } from "node:fs";
import { findBrowser, gpuArgs, parseArgs } from "./lib/browser.mjs";

const a = parseArgs(process.argv.slice(2), {
  width: 1920, height: 1080, fps: 30, seconds: 10, speed: 1, wait: 5, out: "./frames", scale: 1,
});
if (!a.url) { console.error("usage: --url <page> [--out dir] [--width] [--height] [--seconds] [--speed] [--wait] [--hide sel] [--hide-point x,y]"); process.exit(2); }

const { default: puppeteer } = await import("puppeteer-core");
const browser = await puppeteer.launch({ executablePath: findBrowser(a.browser), headless: true, args: gpuArgs() });
const page = await browser.newPage();
await page.setViewport({ width: +a.width, height: +a.height, deviceScaleFactor: +a.scale });

// Take over requestAnimationFrame + performance.now so we decide when time moves.
await page.evaluateOnNewDocument(() => {
  const realRaf = window.requestAnimationFrame.bind(window);
  const realNow = performance.now.bind(performance);
  let frozen = false, fake = 0, q = [];
  window.requestAnimationFrame = (cb) => (frozen ? (q.push(cb), q.length) : realRaf(cb));
  performance.now = () => (frozen ? fake : realNow());
  window.__freeze = () => { fake = realNow(); frozen = true; };
  window.__step = (ms) => { fake += ms; const cbs = q; q = []; cbs.forEach((cb) => cb(fake)); };
});

await page.goto(a.url, { waitUntil: "networkidle2", timeout: 90000 });
await new Promise((r) => setTimeout(r, +a.wait * 1000));

await page.evaluate((hide, point) => {
  if (hide) for (const sel of String(hide).split(",")) document.querySelectorAll(sel.trim()).forEach((el) => (el.style.display = "none"));
  if (point) {
    const [x, y] = String(point).split(",").map(Number);
    let el = document.elementFromPoint(x, y);
    while (el && el !== document.body && getComputedStyle(el).position !== "fixed") el = el.parentElement;
    if (el && el !== document.body) el.style.display = "none";
  }
  window.__freeze();
}, a.hide || "", a["hide-point"] || "");

// Many libraries clamp a single frame's delta (three.js clock ~0.05 s), so speed-ups are done
// as several normal-size substeps per captured frame instead of one big jump.
const frameMs = 1000 / +a.fps;
const sub = Math.max(1, Math.round(+a.speed));
const stepMs = (frameMs * +a.speed) / sub;
for (let i = 0; i < 5; i++) { await page.evaluate((ms) => window.__step(ms), frameMs); await new Promise((r) => setTimeout(r, 30)); }

mkdirSync(a.out, { recursive: true });
const total = Math.round(+a.seconds * +a.fps);
for (let f = 0; f < total; f++) {
  await page.evaluate((n, ms) => { for (let k = 0; k < n; k++) window.__step(ms); }, sub, stepMs);
  await new Promise((r) => setTimeout(r, 15));
  await page.screenshot({ path: `${a.out}/f${String(f).padStart(4, "0")}.png` });
  if (f % 30 === 0) process.stdout.write(`\rframe ${f}/${total}`);
}
await browser.close();
console.log(`\ndone: ${total} frames in ${a.out}\nencode: ffmpeg -framerate ${a.fps} -i ${a.out}/f%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p out.mp4`);
