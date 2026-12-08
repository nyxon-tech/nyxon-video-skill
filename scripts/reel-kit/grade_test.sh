#!/usr/bin/env bash
# Build a comparison grid of tone-map variants so you can pick npl/contrast per clip.
#   grade_test.sh <out.jpg> <time_s> <clip1> [clip2 ...]
# Each row = one clip, columns = npl 203 / 260 / 320 (contrast 1.0 / 1.06 / 1.08).
# Read the jpg and pick the column where skin looks natural and nothing is blown out.
set -euo pipefail
source "$(dirname "$0")/env.sh"
OUT="$1"; T="$2"; shift 2
TMP="$(mktemp -d)"; rows=()
for c in "$@"; do
  n="$(basename "${c%.*}")"; cols=()
  for v in "203 1.0" "260 1.06" "320 1.08"; do
    set -- $v
    f="$TMP/${n}_$1.jpg"
    ffmpeg -nostdin -hide_banner -loglevel error -y -ss "$T" -i "$c" -frames:v 1 \
      -vf "$(tonemap_vf $1 $2),scale=300:-2,drawtext=text='$n npl$1 c$2':fontcolor=yellow:fontsize=18:x=6:y=6:fontfile='$FF_FONT'" "$f"
    cols+=(-i "$f")
  done
  ffmpeg -nostdin -loglevel error -y "${cols[@]}" -filter_complex hstack=3 "$TMP/row_$n.jpg"; rows+=(-i "$TMP/row_$n.jpg")
done
if [ "${#rows[@]}" -gt 2 ]; then ffmpeg -nostdin -loglevel error -y "${rows[@]}" -filter_complex "vstack=$(( ${#rows[@]} / 2 ))" "$OUT"; else cp "$TMP"/row_*.jpg "$OUT"; fi
echo "$OUT"
