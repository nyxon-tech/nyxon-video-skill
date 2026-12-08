#!/usr/bin/env bash
# Preferred light fix: convert iPhone HDR (HLG / Dolby Vision) clips to SDR the way the phone itself shows them.
#   to_phone.sh <outdir> <prefix> <clip1> [clip2 ...]
# Uses libplacebo (applies the Dolby Vision metadata, bt.2390 tone map); needs ffmpeg with libplacebo + Vulkan.
# The user rejected the flatter/brighter Hable grade ("چرا نور ویدیو ها انقد زیاد کردی… به حالت عادی برگردون").
# Output is tagged bt709 in the bitstream and checked — a leftover HLG tag makes ChatCut brighten it by ~1 stop.
set -euo pipefail
source "$(dirname "$0")/env.sh"
OUT="$1"; PREFIX="$2"; shift 2; mkdir -p "$OUT"
for SRC in "$@"; do
  name="$(basename "${SRC%.*}" | tr -cd 'A-Za-z0-9_-')"; dst="$OUT/${PREFIX}${name}-dv.mp4"
  ffmpeg -nostdin -hide_banner -loglevel error -y -init_hw_device vulkan -i "$SRC" -map 0:v:0 -map 0:a:0 \
    -vf "libplacebo=tonemapping=bt.2390:colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv:format=yuv420p" \
    -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
    -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 \
    -c:a aac -b:a 192k -movflags +faststart "$dst"
  trc="$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$dst" | tr -cd 'a-z0-9-')"
  [ "$trc" = "bt709" ] && echo "$dst" || { echo "BAD TAG ($trc): $dst" >&2; exit 1; }
done
