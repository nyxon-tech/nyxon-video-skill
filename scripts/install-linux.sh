#!/usr/bin/env bash
# One-shot setup on Ubuntu / Debian (also WSL2 on Windows). Uses sudo for apt. Safe to run again.
#   bash scripts/install-linux.sh
set -euo pipefail
skill=$(cd "$(dirname "$0")/.." && pwd)
echo "== apt packages"
sudo apt-get update
sudo apt-get install -y curl git ffmpeg python3 ca-certificates fontconfig \
  libnss3 libatk-bridge2.0-0 libgbm1 libxkbcommon0 libxcomposite1 libxdamage1 libxrandr2 \
  libpango-1.0-0 libcairo2 libcups2 libdrm2 libxfixes3
sudo apt-get install -y libasound2t64 2>/dev/null || sudo apt-get install -y libasound2

if ! node -e 'const [a,b]=process.versions.node.split(".").map(Number); process.exit(a>22||(a===22&&b>=19)?0:1)' 2>/dev/null; then
  echo "== Node.js 22 (NodeSource)"
  echo "This runs NodeSource's official setup script: https://github.com/nodesource/distributions"
  curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
  sudo apt-get install -y nodejs
fi
if ! command -v uv >/dev/null; then
  echo "== uv (Astral's official installer: https://docs.astral.sh/uv/getting-started/installation/)"
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
fi

echo "== helper scripts, headless Chrome, HyperFrames skills"
npm install --prefix "$skill/scripts" --no-fund --no-audit
npx --yes @puppeteer/browsers install chrome-headless-shell@stable --path "$HOME/.cache/puppeteer"
npx --yes hyperframes skills update || echo "(skills update failed — try later: npx hyperframes skills update)"

mkdir -p "$HOME/.claude/skills" "$HOME/.local/share/fonts"
[ -e "$HOME/.claude/skills/nyxon-video" ] || ln -s "$skill" "$HOME/.claude/skills/nyxon-video"
cp -n "$skill"/assets/fonts/*.ttf "$HOME/.local/share/fonts/" && fc-cache -f >/dev/null || true

bash "$skill/scripts/doctor.sh"
