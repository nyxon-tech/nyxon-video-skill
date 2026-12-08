#!/usr/bin/env bash
# Frame overview of clips (tone-mapped if HLG) — use to read content, framing and head position.
#   contact_sheet.sh <out.jpg> <fps> <clip1> [clip2 ...]       one tiled sheet per clip -> <out>_N.jpg
#   contact_sheet.sh --grid <out.jpg> <time_s> <clip1> [...]   one frame per clip with a 10x10 red grid
#     (grid cells = 108x192 px of the 1080x1920 frame; use it to measure where the head sits)
set -euo pipefail
source "$(dirname "$0")/env.sh"
vf_for() { local trc; trc="$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$1")";
  if [ "$trc" = "arib-std-b67" ]; then tonemap_vf 260 1.06; else echo "null"; fi; }
if [ "$1" = "--grid" ]; then
  OUT="$2"; T="$3"; shift 3; TMP="$(mktemp -d)"; ins=(); i=0
  for c in "$@"; do
    ffmpeg -nostdin -loglevel error -y -ss "$T" -i "$c" -frames:v 1 \
      -vf "$(vf_for "$c"),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,drawgrid=w=108:h=192:t=2:c=red@0.6,scale=360:-2" "$TMP/$i.jpg"
    ins+=(-i "$TMP/$i.jpg"); i=$((i+1))
  done
  [ $i -gt 1 ] && ffmpeg -nostdin -loglevel error -y "${ins[@]}" -filter_complex "hstack=$i" "$OUT" || cp "$TMP/0.jpg" "$OUT"
  echo "$OUT"; exit 0
fi
OUT="$1"; FPS="$2"; shift 2; i=1
for c in "$@"; do
  ffmpeg -nostdin -loglevel error -y -i "$c" -vf "$(vf_for "$c"),fps=$FPS,scale=150:-2,tile=10x4" -frames:v 1 "${OUT%.jpg}_$i.jpg"
  echo "${OUT%.jpg}_$i.jpg  <- $c"; i=$((i+1))
done
