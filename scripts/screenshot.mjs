#!/usr/bin/env node
// Sharp screenshots of a website for use inside a video (browser frames, scrolling pages, product shots).
//
//   node scripts/screenshot.mjs --url https://nyxon.tech --out assets/img/shot-home.jpg
//   node scripts/screenshot.mjs --url https://nyxon.tech --out assets/img/home-full.jpg --full
//   node scripts/screenshot.mjs --url https://nyxon.tech --out shot.jpg --width 1440 --height 900 --scale 2 --wait 4 --hide ".cookie,.chat"
//
// Defaults: 1440x900 viewport at 2x (retina) so text stays crisp after zooming in the video.
import { mkdirSync } from "node:fs";
import { dirname } from "node:path";
import { findBrowser, gpuArgs, parseArgs } from "./lib/browser.mjs";

const a = parseArgs(process.argv.slice(2), { width: 1440, height: 900, scale: 2, wait: 3, out: "shot.jpg" });
if (!a.url) { console.error("usage: --url <page> --out file.jpg [--full] [--width] [--height] [--scale] [--wait] [--hide sel]"); process.exit(2); }

const { default: puppeteer } = await import("puppeteer-core");
const browser = await puppeteer.launch({ executablePath: findBrowser(a.browser), headless: true, args: gpuArgs() });
const page = await browser.newPage();
await page.setViewport({ width: +a.width, height: +a.height, deviceScaleFactor: +a.scale });
await page.goto(a.url, { waitUntil: "networkidle2", timeout: 90000 });
await new Promise((r) => setTimeout(r, +a.wait * 1000));
if (a.hide) await page.evaluate((h) => h.split(",").forEach((s) => document.querySelectorAll(s.trim()).forEach((e) => (e.style.display = "none"))), String(a.hide));
if (a.full) {
  // scroll once so lazy images load
  await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 120)); } window.scrollTo(0, 0); });
  await new Promise((r) => setTimeout(r, 800));
}
mkdirSync(dirname(a.out), { recursive: true });
const type = a.out.endsWith(".png") ? "png" : "jpeg";
await page.screenshot({ path: a.out, fullPage: !!a.full, type, ...(type === "jpeg" ? { quality: 92 } : {}) });
await browser.close();
console.log("saved", a.out);
