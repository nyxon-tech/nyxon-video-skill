#!/usr/bin/env bash
# Is this machine ready to make NYXON videos? Read-only: it only checks and tells you what to install.
#   bash scripts/doctor.sh
skill=$(cd "$(dirname "$0")/.." && pwd)
ok=0; warn=0; bad=0
g() { printf "  \033[32m✓\033[0m %s\n" "$1"; ok=$((ok+1)); }
w() { printf "  \033[33m!\033[0m %s\n" "$1"; warn=$((warn+1)); }
b() { printf "  \033[31m✗\033[0m %s\n" "$1"; bad=$((bad+1)); }
ver() { "$@" 2>/dev/null | head -1; }
echo "NYXON video skill — doctor ($skill)"

echo "Required"
if command -v node >/dev/null; then
  nv=$(node -p 'process.versions.node'); maj=${nv%%.*}; min=$(echo "$nv" | cut -d. -f2)
  if [ "$maj" -gt 22 ] || { [ "$maj" -eq 22 ] && [ "$min" -ge 19 ]; }; then g "Node.js $nv"; else b "Node.js $nv — need 22.19+ (HyperFrames)"; fi
else b "Node.js — not found (need 22.19+)"; fi
command -v npx >/dev/null && g "npx $(npx --version 2>/dev/null)" || b "npx — comes with Node.js"
if command -v ffmpeg >/dev/null; then
  g "$(ver ffmpeg -version | cut -d' ' -f1-3)"
  ffmpeg -hide_banner -encoders 2>/dev/null | grep -q libx264 && g "ffmpeg has libx264" || b "ffmpeg without libx264 — install a full build"
  ffmpeg -hide_banner -encoders 2>/dev/null | grep -q libmp3lame && g "ffmpeg has libmp3lame" || w "ffmpeg without libmp3lame — master_audio.sh needs it"
else b "ffmpeg — not found"; fi
command -v ffprobe >/dev/null && g "ffprobe" || b "ffprobe — comes with ffmpeg"
{ python3 -c "" 2>/dev/null && g "$(ver python3 --version)"; } || { python -c "" 2>/dev/null && g "$(ver python --version) (as python)"; } || b "python3 — not found"
command -v uv >/dev/null && g "$(ver uv --version)" || b "uv — not found (runs synth_bgm.py with numpy/scipy)"
command -v git >/dev/null && g "$(ver git --version)" || b "git — not found"

echo "Rendering browser"
hs=$(ls -d "$HOME"/.cache/puppeteer/chrome-headless-shell/*/chrome-headless-shell-*/chrome-headless-shell* 2>/dev/null | sort | tail -1)
[ -n "$hs" ] && g "chrome-headless-shell: $hs" || w "no chrome-headless-shell in ~/.cache/puppeteer (HyperFrames downloads its own; install one if that hangs): npx @puppeteer/browsers install chrome-headless-shell@stable --path ~/.cache/puppeteer"
[ -d "$skill/scripts/node_modules/puppeteer-core" ] && g "puppeteer-core for screenshot/capture scripts" || w "scripts need: npm install --prefix \"$skill/scripts\""

echo "Fonts and brand"
for f in Medium Bold ExtraBold; do [ -f "$skill/assets/fonts/Vazirmatn-$f.ttf" ] && g "Vazirmatn-$f.ttf" || b "assets/fonts/Vazirmatn-$f.ttf missing"; done
for k in "$skill"/brands/*/; do [ -f "$k/theme.css" ] && [ -f "$k/logo.svg" ] && g "brand kit $(basename "$k")" || b "brand kit $k is missing theme.css or logo.svg"; done

echo "Agent and skills"
command -v claude >/dev/null && g "Claude Code $(claude --version 2>/dev/null | head -1)" || w "Claude Code CLI not found (desktop app is fine too) — https://claude.com/claude-code"
hfs=""; for d in "$HOME/.claude/skills" "$HOME/.agents/skills" "$HOME/.claude/plugins"; do ls "$d" 2>/dev/null | grep -qi hyperframes && hfs="$d"; done
[ -z "$hfs" ] && find "$HOME/.claude/plugins" -maxdepth 6 -name SKILL.md -path "*hyperframes*" 2>/dev/null | grep -q . && hfs="plugin"
[ -n "$hfs" ] && g "HyperFrames skills ($hfs)" || w "HyperFrames skills not installed: npx hyperframes skills update   (or: claude plugin marketplace add heygen-com/hyperframes && claude plugin install hyperframes@hyperframes)"
for d in "$HOME/.claude/skills/nyxon-video" "$HOME/.claude/skills/nyxon-video-skill"; do [ -e "$d" ] && { g "this skill is installed at $d"; break; }; done
command -v gh >/dev/null && g "GitHub CLI (optional)" || w "GitHub CLI not found (optional)"

echo; echo "ok $ok · warnings $warn · missing $bad"
[ $bad -eq 0 ] && echo "Ready. Next: bash $skill/scripts/new-project.sh ~/videos/my-first-video story neutral" || { echo "Install the missing items (scripts/install-*.sh does it for you)."; exit 1; }
