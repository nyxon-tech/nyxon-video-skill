#!/usr/bin/env node
// Ask GPT for a second opinion through the user's own signed-in Codex CLI: art direction, a storyboard,
// a critique of a contact sheet, video prompts. Text comes back; nothing on this machine is changed.
//
//   node scripts/gpt.mjs ask question.md --image sheet.jpg --image frame.png --out answer.md [--timeout 6]
//
// Codex runs read-only, in a new empty folder, and sees only the question and the images you name.
// Never send private data, credentials or a real person's photo. The answer is advice to judge, not an order.
import { spawn, spawnSync } from "node:child_process";
import { copyFileSync, existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { homedir, tmpdir } from "node:os";
import path from "node:path";

const apps = ["/Applications", path.join(homedir(), "Applications")].flatMap((dir) => [
  path.join(dir, "ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex"),
  path.join(dir, "Codex.app/Contents/Resources/codex"),
]);
const codex = process.env.CODEX_BIN
  ?? [...(process.env.PATH ?? "").split(path.delimiter).map((dir) => path.join(dir, "codex")), "/opt/homebrew/bin/codex", ...apps].find((file) => existsSync(file));

const [command, question, ...rest] = process.argv.slice(2);
const option = (name) => rest.flatMap((value, i) => (rest[i - 1] === name ? [value] : []));
const images = option("--image");
const [out] = option("--out");
const minutes = Number(option("--timeout")[0] ?? 6);
if (command !== "ask" || !question || !existsSync(question) || images.some((file) => !existsSync(file))) {
  console.error("usage: gpt.mjs ask <question.md> [--image <file>]... [--out <answer.md>] [--timeout <minutes>]   (all files must exist)");
  process.exit(64);
}
if (!codex) { console.error("No Codex CLI. Install the ChatGPT/Codex desktop app or `npm i -g @openai/codex`, then sign in with `codex login`."); process.exit(3); }
if (spawnSync(codex, ["login", "status"]).status !== 0) { console.error(`Codex is signed out. The user runs: "${codex}" login`); process.exit(3); }

const work = mkdtempSync(path.join(tmpdir(), "gpt-ask-"));
const copies = images.map((file, i) => { const copy = path.join(work, `${i + 1}-${path.basename(file)}`); copyFileSync(file, copy); return copy; });
const answer = path.join(work, "answer.md");
const child = spawn(codex, ["exec", "--sandbox", "read-only", "--skip-git-repo-check", "--ephemeral", "--color", "never", "-C", work, "-o", answer, ...copies.flatMap((file) => ["-i", file]), "-"], { stdio: ["pipe", "ignore", "pipe"] });
let errors = "";
child.stderr.on("data", (chunk) => { errors = (errors + chunk).slice(-3000); });
child.stdin.end(`${readFileSync(question, "utf8")}\n\nAnswer from this text and the attached images only. Do not run commands.${copies.length ? ` Images in order: ${copies.map((file) => path.basename(file)).join(", ")}.` : ""}`);
const timer = setTimeout(() => child.kill(), minutes * 60_000);
child.on("close", (code) => {
  clearTimeout(timer);
  const text = existsSync(answer) ? readFileSync(answer, "utf8").trim() : "";
  rmSync(work, { recursive: true, force: true });
  if (!text) { console.error(`No answer (exit ${code}).\n${errors}`); process.exit(1); }
  if (out) { writeFileSync(out, `${text}\n`); console.log(out); } else console.log(text);
});
