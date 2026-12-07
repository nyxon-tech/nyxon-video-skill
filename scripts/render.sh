#!/usr/bin/env bash
# Check and render a HyperFrames project, then make a silent copy.
#   bash scripts/render.sh <project-dir> [Output-Name]      -> renders/Output-Name.mp4 + -no-music.mp4
# Env: FPS (30), QUALITY (delivery), SKIP_CHECK=1 to render without the full check.
set -euo pipefail
proj=${1:?project dir}; name=${2:-$(basename "$proj")}
here=$(cd "$(dirname "$0")" && pwd)
cd "$proj"
# HyperFrames normally downloads its own headless Chrome. On slow or filtered networks that can hang;
# if a puppeteer chrome-headless-shell is already installed, point HyperFrames at it.
if [ -z "${HYPERFRAMES_BROWSER_PATH:-}" ]; then
  hs=$(ls -d "$HOME"/.cache/puppeteer/chrome-headless-shell/*/chrome-headless-shell-*/chrome-headless-shell 2>/dev/null | sort | tail -1 || true)
  if [ -n "$hs" ]; then export HYPERFRAMES_BROWSER_PATH="$hs" PRODUCER_HEADLESS_SHELL_PATH="$hs"; echo "browser: $hs"; fi
fi
hf() { if [ -f package.json ] && grep -q '"render"' package.json; then npx --yes "$(node -e 'const s=require("./package.json").scripts.render;console.log(s.match(/hyperframes@[^ ]+/)?.[0]||"hyperframes")')" "$@"; else npx --yes hyperframes "$@"; fi; }
if [ "${SKIP_CHECK:-0}" != "1" ]; then
  echo "== check"; hf check || { echo "check failed: fix errors above (a flaky 'Navigation timeout' can be retried once)"; exit 1; }
fi
mkdir -p renders
echo "== render"
hf render --fps "${FPS:-30}" --quality "${QUALITY:-delivery}" -o "renders/$name.mp4"
if ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "renders/$name.mp4" | grep -q .; then
  ffmpeg -v error -y -i "renders/$name.mp4" -map 0:v -c copy "renders/$name-no-music.mp4" && echo "silent copy: renders/$name-no-music.mp4"
fi
bash "$here/qa.sh" "renders/$name.mp4"
