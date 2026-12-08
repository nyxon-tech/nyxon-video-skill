#!/usr/bin/env bash
# Convert source clips to edit-ready SDR H.264 (1080x1920) in <outdir>.
#   to_sdr.sh <outdir> <prefix> <clip>:<npl>:<contrast> [...]
# e.g. to_sdr.sh ./gym/sdr gym gym/1.MOV:260:1.06 gym/3.MOV:300:1.08
# HLG (arib-std-b67) clips are Hable tone-mapped; npl 240–300 (higher = darker, use for
# blown-out / bright scenes). SDR clips smaller than 1080 wide are upscaled (lanczos + unsharp)
# and flagged, because they will look soft next to the rest.
# Output name: <prefix><clipname-without-ext>-sdr.mp4 (ASCII only — ChatCut renames non-ASCII).
set -euo pipefail
source "$(dirname "$0")/env.sh"
OUT="$1"; PREFIX="$2"; shift 2
mkdir -p "$OUT"
for spec in "$@"; do
  IFS=: read -r SRC NPL CON <<<"$spec"
  base="$(basename "$SRC")"; name="${base%.*}"; name="$(echo "$name" | tr -cd 'A-Za-z0-9_-')"
  dst="$OUT/${PREFIX}${name}-sdr.mp4"
  trc="$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$SRC")"
  w="$(ffprobe -v error -select_streams v:0 -show_entries stream=width -of csv=p=0 "$SRC" | head -1 | tr -cd 0-9)"
  if [ "$trc" = "arib-std-b67" ] || [ "$trc" = "smpte2084" ]; then
    vf="$(tonemap_vf "${NPL:-260}" "${CON:-1.06}")"
  elif [ "${w:-1080}" -lt 1080 ] && [ "${w:-1080}" -lt "$(ffprobe -v error -select_streams v:0 -show_entries stream=height -of csv=p=0 "$SRC" | head -1 | tr -cd 0-9)" ]; then
    vf="scale=1080:-2:flags=lanczos,unsharp=5:5:0.6:5:5:0.0,eq=contrast=1.03:saturation=1.03"
    echo "LOW-RES SOURCE ($w px wide): $SRC — ask the user for the original file" >&2
  else
    vf="eq=contrast=${CON:-1.03}:saturation=1.03"
  fi
  ffmpeg -nostdin -hide_banner -loglevel error -y -i "$SRC" -map 0:v:0 -map 0:a:0 -vf "$vf" \
    -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
    -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 \
    -c:a aac -b:a 192k -movflags +faststart "$dst" &
done
wait
ls -la "$OUT"
