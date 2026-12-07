// Find a Chrome binary for puppeteer-core: --browser flag, $CHROME_PATH, then the puppeteer cache.
import { existsSync, readdirSync } from "node:fs";
import { homedir, platform, arch } from "node:os";
import { join } from "node:path";

export function findBrowser(explicit) {
  if (explicit && existsSync(explicit)) return explicit;
  if (process.env.CHROME_PATH && existsSync(process.env.CHROME_PATH)) return process.env.CHROME_PATH;
  const cache = join(homedir(), ".cache", "puppeteer");
  const candidates = [];
  for (const kind of ["chrome-headless-shell", "chrome"]) {
    const dir = join(cache, kind);
    if (!existsSync(dir)) continue;
    for (const ver of readdirSync(dir).sort().reverse()) {
      const base = join(dir, ver);
      for (const sub of readdirSync(base)) {
        const p = join(base, sub);
        candidates.push(
          join(p, "chrome-headless-shell"),
          join(p, "chrome-headless-shell.exe"),
          join(p, "Google Chrome for Testing.app", "Contents", "MacOS", "Google Chrome for Testing"),
          join(p, "chrome"),
          join(p, "chrome.exe"),
        );
      }
    }
  }
  const sys = {
    darwin: ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"],
    linux: ["/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"],
    win32: ["C:/Program Files/Google/Chrome/Application/chrome.exe"],
  }[platform()] || [];
  for (const c of [...candidates, ...sys]) if (existsSync(c)) return c;
  throw new Error(
    "No Chrome found. Run: npx @puppeteer/browsers install chrome-headless-shell@stable --path ~/.cache/puppeteer  (or pass --browser /path/to/chrome)",
  );
}

// GPU flags that make WebGL (three.js globes, shaders) render in headless mode.
export function gpuArgs() {
  const a = ["--hide-scrollbars", "--ignore-gpu-blocklist", "--enable-gpu"];
  if (platform() === "darwin" && arch() === "arm64") a.push("--use-angle=metal");
  return a;
}

export function parseArgs(argv, defaults) {
  const out = { ...defaults };
  for (let i = 0; i < argv.length; i++) {
    const k = argv[i];
    if (!k.startsWith("--")) continue;
    const key = k.slice(2);
    const next = argv[i + 1];
    if (next === undefined || next.startsWith("--")) out[key] = true;
    else { out[key] = next; i++; }
  }
  return out;
}
