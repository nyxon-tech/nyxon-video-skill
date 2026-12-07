#!/usr/bin/env bash
# One-shot setup on macOS (Apple Silicon or Intel). Safe to run again.
#   bash scripts/install-macos.sh
set -euo pipefail
skill=$(cd "$(dirname "$0")/.." && pwd)
if ! command -v brew >/dev/null; then
  echo "Homebrew is required: https://brew.sh  (run the install line from that page, then run this script again)"; exit 1
fi
echo "== system tools (Homebrew)"
brew install node ffmpeg uv git gh || true
node -e 'const [a,b]=process.versions.node.split(".").map(Number); if(a<22||(a===22&&b<19)){console.log("Node "+process.versions.node+" is too old; run: brew upgrade node");process.exit(1)}'

echo "== helper scripts (puppeteer-core)"
npm install --prefix "$skill/scripts" --no-fund --no-audit

echo "== headless Chrome for rendering and capture"
npx --yes @puppeteer/browsers install chrome-headless-shell@stable --path "$HOME/.cache/puppeteer"

echo "== HyperFrames skills for your agent"
npx --yes hyperframes skills update || echo "(skills update failed — try later: npx hyperframes skills update)"

echo "== this skill for Claude Code"
mkdir -p "$HOME/.claude/skills"
if [ ! -e "$HOME/.claude/skills/nyxon-video" ]; then ln -s "$skill" "$HOME/.claude/skills/nyxon-video" && echo "linked ~/.claude/skills/nyxon-video -> $skill"; fi

echo "== optional: Vazirmatn as a system font (for design apps)"
cp -n "$skill"/assets/fonts/*.ttf "$HOME/Library/Fonts/" 2>/dev/null || true

bash "$skill/scripts/doctor.sh"
