// Composite HyperFrames snapshots over the matching A-roll frame, so overlay placement can be
// judged against the real face before rendering. Mirrors the ChatCut V1 cut from a JSON file.
//
//   node composite_qa.mjs <snapsDir> <outDir> <cut.json>
//
// cut.json:
// { "sdrDir": "./gym/sdr", "fps": 30,
//   "items": [ { "from": 0, "to": 98, "file": "gym1-sdr.mp4", "src": 0.45 },
//              { "from": 573, "to": 1450, "file": "gym3-sdr.mp4", "src": 0.6,
//                "base": "scale=1404:2496,crop=1080:1920:175:266" } ] }
// "from"/"to" are timeline frames; "src" the source seconds at "from";
// "base" reproduces a zoom (width W at left L/top T  ->  scale=W:H,crop=1080:1920:-L:-T).
// Writes sheet-N.jpg (8 frames each) in outDir.
import { execFileSync } from "node:child_process";
import { readdirSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const [SNAP, OUT, CUT] = process.argv.slice(2);
const cut = JSON.parse(readFileSync(CUT, "utf8"));
const fps = cut.fps || 30;
mkdirSync(OUT, { recursive: true });

const at = (f) => parseFloat(f.match(/at-([0-9.]+)s/)[1]);
const shots = readdirSync(SNAP).filter((f) => /^frame-\d+-at-[0-9.]+s\.png$/.test(f)).sort((a, b) => at(a) - at(b));
for (const f of shots) {
  const fr = Math.round(at(f) * fps);
  const it = cut.items.find((i) => fr >= i.from && fr < i.to) || cut.items[cut.items.length - 1];
  const src = it.src + (fr - it.from) / fps;
  const base = it.base || "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920";
  execFileSync("ffmpeg", ["-nostdin", "-hide_banner", "-loglevel", "error", "-y",
    "-ss", src.toFixed(3), "-i", join(cut.sdrDir, it.file), "-i", join(SNAP, f),
    "-filter_complex", `[0:v]${base}[b];[1:v]scale=1080:1920[o];[b][o]overlay=0:0,scale=360:-2`,
    "-frames:v", "1", join(OUT, f.replace(".png", ".jpg"))]);
}
const jpgs = readdirSync(OUT).filter((f) => /^frame-.*\.jpg$/.test(f)).sort((a, b) => at(a) - at(b));
for (let s = 0; s < jpgs.length; s += 8) {
  const g = jpgs.slice(s, s + 8), args = ["-nostdin", "-hide_banner", "-loglevel", "error", "-y"];
  g.forEach((x) => args.push("-i", join(OUT, x)));
  const layout = g.map((_, i) => `${(i % 4) * 360}_${Math.floor(i / 4) * 640}`).join("|");
  args.push("-filter_complex", `xstack=inputs=${g.length}:layout=${layout}:fill=black`, join(OUT, `sheet-${s / 8 + 1}.jpg`));
  execFileSync("ffmpeg", args);
}
console.log(`${jpgs.length} frames -> ${OUT}/sheet-*.jpg`);
