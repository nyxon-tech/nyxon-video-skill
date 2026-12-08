#!/usr/bin/env bash
# Start a new video project from a house template, for any brand and any topic.
#   bash scripts/new-project.sh <dir> [story|landscape] [brand]
#   bash scripts/new-project.sh ~/videos/cafe-menu story              # neutral brand kit
#   bash scripts/new-project.sh ~/videos/booth-loop landscape nyxon   # NYXON brand kit
# A brand kit is a folder in brands/: theme.css (colours, font), logo.svg, brand.json (name, handle, site, tagline).
# Make a new one by copying brands/neutral (see references/brand-kits.md).
# Env: HF_VERSION (default: the HyperFrames version this skill was tested with).
set -euo pipefail
PY=python3; "$PY" -c "" 2>/dev/null || PY=python   # Windows ships a python3 Store stub
dest=${1:?usage: new-project.sh <dir> [story|landscape] [brand]}; kind=${2:-story}; brand=${3:-neutral}
skill=$(cd "$(dirname "$0")/.." && pwd)
HF_VERSION=${HF_VERSION:-0.8.114}
case "$kind" in
  story|vertical|reel) tpl=story-9x16; dur=15; hits=3.3,8.3,12.3; loop="";;
  landscape|wide|booth|youtube) tpl=landscape-16x9; dur=20; hits=3.5,9.9,15.4; loop="";;
  explainer|diagram) tpl=explainer-reel-9x16; dur=20; hits=8.3,12.0,17.7; loop="";;
  talking-head|overlay) tpl=talking-head-overlay; dur=0; hits=""; loop="";;   # transparent overlay, no music
  *) echo "kind: story | landscape | explainer | talking-head"; exit 2;;
esac
[ "$tpl" = landscape-16x9 ] && loop="--loop"
kit="$skill/brands/$brand"
[ -f "$kit/theme.css" ] || { echo "no brand kit '$brand' (have: $(ls "$skill/brands" | tr '\n' ' '))"; exit 2; }
[ -e "$dest/index.html" ] && { echo "$dest/index.html exists — refusing to overwrite"; exit 1; }

mkdir -p "$dest"/assets/{fonts,brand,img,audio,video,vendor} "$dest"/renders
cp "$skill/templates/$tpl/index.html" "$dest/index.html"
[ -d "$skill/templates/$tpl/assets" ] && cp -R "$skill/templates/$tpl/assets/." "$dest/assets/"
cp "$skill"/assets/fonts/*.ttf "$skill"/assets/fonts/*.woff2 "$skill"/assets/fonts/OFL.txt "$dest/assets/fonts/"
cp "$skill"/assets/vendor/gsap.min.js "$dest/assets/vendor/"
cp "$kit"/theme.css "$kit"/logo.svg "$dest/assets/brand/"
# the outro assembles the brand MARK from four quadrants; a kit without one falls back to its logo
if [ -f "$kit/mark.svg" ]; then cp "$kit/mark.svg" "$dest/assets/brand/"; else cp "$kit/logo.svg" "$dest/assets/brand/mark.svg"; fi

# fill {{NAME}} {{CITY}} {{HANDLE}} {{SITE}} {{TAGLINE}} from brand.json
"$PY" -I - "$kit/brand.json" "$dest/index.html" <<'PY'
import json, sys
b = json.load(open(sys.argv[1], encoding="utf-8")); p = sys.argv[2]
s = open(p, encoding="utf-8").read()
for k, v in b.items(): s = s.replace("{{%s}}" % k, v)
open(p, "w", encoding="utf-8").write(s)
PY

name=$(basename "$dest")
cat > "$dest/package.json" <<EOF
{
  "name": "$name",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "npx --yes hyperframes@$HF_VERSION preview",
    "check": "npx --yes hyperframes@$HF_VERSION check",
    "render": "npx --yes hyperframes@$HF_VERSION render",
    "snapshot": "npx --yes hyperframes@$HF_VERSION snapshot"
  }
}
EOF
cat > "$dest/hyperframes.json" <<'EOF'
{
  "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
  "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
  "paths": { "blocks": "compositions", "components": "compositions/components", "assets": "assets" },
  "media": { "autoProxy": true }
}
EOF
printf '{ "id": "%s", "name": "%s" }\n' "$name" "$name" > "$dest/meta.json"
printf 'renders/\nsnapshots/\nnode_modules/\n*.wav\n' > "$dest/.gitignore"
cat > "$dest/CLAUDE.md" <<EOF
# $name

Made with the NYXON video skill ($skill) — read its SKILL.md before editing.
- One composition: index.html, one paused GSAP timeline at window.__timelines["main"].
- Brand: assets/brand/theme.css + logo.svg (kit: $brand). Fonts: assets/fonts (Vazirmatn).
- Check: npm run check · Render + QA: bash $skill/scripts/render.sh . $name
- Music: $skill/references/audio.md (regenerate when scene timing changes).
EOF

# starter music bed that follows the template's scene clock (regenerate when you change timing)
if [ "$dur" = 0 ]; then
  echo "created $dest  (template $tpl · brand $brand · transparent overlay — render with: bash $skill/scripts/reel-kit/hf.sh $dest render-alpha <name>)"
  echo "next: read $skill/references/styles/talking-head-cards.md, then cd \"$dest\" && npm run check"
  exit 0
fi
tmpwav="$(mktemp -t nyxbgm.XXXXXX).wav"
if command -v uv >/dev/null && uv run --quiet --with numpy --with scipy python -I "$skill/scripts/synth_bgm.py" "$tmpwav" --duration "$dur" --hits "$hits" $loop >/dev/null \
   && bash "$skill/scripts/master_audio.sh" "$tmpwav" "$dest/assets/audio/bgm.mp3" "$dur" >/dev/null; then
  echo "music: assets/audio/bgm.mp3 (${dur}s, generated)"
else
  echo "WARNING: could not generate music (needs uv + ffmpeg). Add assets/audio/bgm.mp3 yourself or delete the <audio> tag."
fi
rm -f "$tmpwav"
echo "created $dest  (template $tpl · brand $brand · hyperframes@$HF_VERSION)"
echo "next:  cd \"$dest\" && npm run check"
