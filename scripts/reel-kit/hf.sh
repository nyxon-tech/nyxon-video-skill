#!/usr/bin/env bash
# HyperFrames wrapper with the environment every machine here needed.
#   hf.sh <projectDir> check
#   hf.sh <projectDir> snapshot 1.0,4.5,9.2 [outDir=snaps]   # PNGs at those seconds (transparent for overlay projects)
#   hf.sh <projectDir> render <name>                          # -> renders/<name>.mp4
#   hf.sh <projectDir> render-alpha <name>                    # -> renders/<name>.webm (VP9 + alpha, for ChatCut overlays)
#   HF_RENDER_ARGS="--no-browser-gpu -w 4" hf.sh <dir> render <name>   # canvas-heavy compositions (5x faster)
# A 60–70 s render takes ~3–5 min (DOM) and up to 30 min (big SVG/canvas): run it in the background.
set -uo pipefail
source "$(dirname "$0")/env.sh"
DIR="$1"; CMD="$2"; shift 2
cd "$DIR"
case "$CMD" in
  check)
    hf check 2>&1 | tail -40 ;;
  snapshot)
    out="${2:-snaps}"; rm -rf "$out"
    hf snapshot --at "$1" --no-end -o "$out" 2>&1 | tail -1; ls "$out" | head -40 ;;
  render|render-alpha)
    chrome_up; mkdir -p renders
    if [ "$CMD" = render-alpha ]; then fmt=(--format webm); ext=webm; else fmt=(); ext=mp4; fi
    # shellcheck disable=SC2086
    hf render "${fmt[@]}" --fps 30 ${HF_RENDER_ARGS:-} -o "renders/$1.$ext" > renders/render-log.txt 2>&1
    tail -3 renders/render-log.txt
    ffprobe -v error -show_entries format=duration:stream=codec_name,width,height:stream_tags=alpha_mode -of compact "renders/$1.$ext" ;;
  *) echo "unknown command $CMD (check | snapshot | render | render-alpha)"; exit 2 ;;
esac
