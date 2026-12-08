# Source this before any reel-kit script:  source "$SKILL/scripts/reel-kit/env.sh"
# Finds ffmpeg, Chrome, the HyperFrames CLI and the ChatCut upload helper on Windows (Git Bash), macOS and Linux,
# and defines the tone-map filter used for every iPhone HDR clip. Nothing here is machine-specific.

KIT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "$KIT_DIR/../.." && pwd)"
case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) IS_WIN=1 ;; *) IS_WIN=0 ;; esac

# --- ffmpeg: PATH first, then WinGet links, then the copy ChatCut caches for its own helper
if ! command -v ffmpeg >/dev/null 2>&1; then
  for d in "/c/Users/${USERNAME:-x}/AppData/Local/Microsoft/WinGet/Links" "$HOME"/.chatcut/cache/ffmpeg/*/*; do
    if [ -x "$d/ffmpeg" ] || [ -x "$d/ffmpeg.exe" ]; then export PATH="$PATH:$d"; break; fi
  done
fi
command -v ffmpeg >/dev/null 2>&1 || echo "ffmpeg missing: winget install --id Gyan.FFmpeg -e | brew install ffmpeg | apt install ffmpeg" >&2

# Node's fetch ignores HTTPS_PROXY unless told to; behind a local VPN/proxy uploads otherwise time out.
export NODE_USE_ENV_PROXY=1

# --- font for ffmpeg drawtext labels (bundled Vazirmatn; Windows paths need C\: escaping inside filters)
FF_FONT="$SKILL_DIR/assets/fonts/Vazirmatn-Bold.ttf"
if [ "$IS_WIN" = 1 ] && command -v cygpath >/dev/null 2>&1; then FF_FONT="$(cygpath -m "$FF_FONT" | sed 's/:/\\:/')"; fi
export FF_FONT

# --- plugins installed in Claude Code (latest version wins)
PLUGINS="$HOME/.claude/plugins/cache"
HF_ROOT="$(ls -d "$PLUGINS"/hyperframes/hyperframes/*/ 2>/dev/null | sort -V | tail -1)"
export HF_CLI="${HF_ROOT:+${HF_ROOT}skills/hyperframes/scripts/plugin-cli.mjs}"
CC_ROOT="$(ls -d "$PLUGINS"/chatcut-inc/chatcut/*/ 2>/dev/null | sort -V | tail -1)"
export CC_UPLOAD_ORIG="${CC_ROOT:+${CC_ROOT}skills/asset-import/scripts/upload-media.mjs}"
export CC_UPLOAD="$HOME/.cache/nyxon-video/upload-media-patched.mjs"

# HyperFrames CLI: the Claude plugin's CLI when present, else the pinned npm package.
hf() { if [ -n "$HF_CLI" ] && [ -f "$HF_CLI" ]; then node "$HF_CLI" "$@"; else npx --yes "hyperframes@${HF_VERSION:-0.8.114}" "$@"; fi; }

# --- render with the installed Chrome (the headless-shell download is slow or 403 on filtered networks)
if [ -z "${HYPERFRAMES_BROWSER_PATH:-}" ]; then
  for c in "C:/Program Files/Google/Chrome/Application/chrome.exe" "/c/Program Files/Google/Chrome/Application/chrome.exe" \
           "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "$(command -v google-chrome 2>/dev/null)" "$(command -v chromium 2>/dev/null)"; do
    if [ -n "$c" ] && [ -f "$c" ]; then export HYPERFRAMES_BROWSER_PATH="$c"; break; fi
  done
fi
export HYPERFRAMES_SKIP_SKILLS=1

# Windows: `chrome.exe --version` only answers while a Chrome instance is running, so HyperFrames render fails with
# "Chrome --version ETIMEDOUT" / "Select a working Chrome". Call this before every render.
chrome_up() {
  [ "$IS_WIN" = 1 ] || return 0
  tasklist 2>/dev/null | grep -qi '^chrome.exe' && return 0
  powershell.exe -NoProfile -Command "Start-Process chrome.exe about:blank -WindowStyle Minimized" >/dev/null 2>&1
  sleep 3
}

# Hable tone map for iPhone HLG clips. Arg 1 = npl (brightness reference: higher = darker), arg 2 = contrast.
tonemap_vf() {
  echo "zscale=t=linear:npl=${1:-260},format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=${2:-1.06}:saturation=1.06"
}
# Mobius variant (used on the first five «۱۰ روز ۱۰ شغل» episodes). npl 300 typical, 500 for most iPhone faces,
# 900 + highlight curves for burnt overhead light.
tonemap_mobius_vf() {
  echo "zscale=primariesin=bt2020:transferin=arib-std-b67:matrixin=bt2020nc:rangein=limited:transfer=linear:npl=${1:-500},format=gbrpf32le,zscale=primaries=bt709,tonemap=tonemap=mobius:param=0.3:desat=2,zscale=transfer=bt709:matrix=bt709:range=limited,format=yuv420p${2:+,$2}"
}
