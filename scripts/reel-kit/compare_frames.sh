#!/usr/bin/env bash
# Side-by-side frames from two files (tone-mapped when HLG) — the visual half of a take check.
#   compare_frames.sh <out.jpg> <fileA> <tA1,tA2,...> <fileB> <tB1,tB2,...>
# Row 1 = file A at its times, row 2 = file B at its times (give both the same number of times). Same take => same poses,
# same background people at matching times (after applying the offset from sync_audio.py).
set -euo pipefail
source "$(dirname "$0")/env.sh"
OUT="$1"; A="$2"; TA="$3"; B="$4"; TB="$5"; TMP="$(mktemp -d)"
vf_for() { local trc; trc="$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$1")";
  if [ "$trc" = "arib-std-b67" ]; then echo "$(tonemap_vf 260 1.06),"; fi; }
row() { local f="$1" ts="$2" tag="$3" i=0 ins=()
  for t in ${ts//,/ }; do
    ffmpeg -nostdin -loglevel error -y -ss "$t" -i "$f" -frames:v 1 \
      -vf "$(vf_for "$f")scale=200:356:force_original_aspect_ratio=increase,crop=200:356,drawtext=text='$tag $t':fontcolor=yellow:fontsize=16:x=4:y=4:fontfile='$FF_FONT'" "$TMP/$tag$i.jpg"
    ins+=(-i "$TMP/$tag$i.jpg"); i=$((i+1)); done
  if [ $i -gt 1 ]; then ffmpeg -nostdin -loglevel error -y "${ins[@]}" -filter_complex "hstack=$i" "$TMP/row$tag.jpg"; else cp "$TMP/${tag}0.jpg" "$TMP/row$tag.jpg"; fi; }
row "$A" "$TA" A; row "$B" "$TB" B
ffmpeg -nostdin -loglevel error -y -i "$TMP/rowA.jpg" -i "$TMP/rowB.jpg" -filter_complex vstack "$OUT"
echo "$OUT"
