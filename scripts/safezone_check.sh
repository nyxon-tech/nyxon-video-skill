#!/usr/bin/env bash
# Instagram Reels safe-zone check: a copy of the video with everything OUTSIDE the safe box tinted red, plus stills.
#   bash scripts/safezone_check.sh "renders/My Reel.mp4" [times=1,5,10] [outdir=renders/check]
# Safe box (1080x1920): x 60–940, y 230–1500 — the profile row and caption cover the bottom, the like/comment/share
# rail covers the right edge, the header covers the top. Titles, numbers and CTAs must sit inside it.
# Override with SAFE="x0 y0 x1 y1" for other platforms (TikTok ≈ "60 200 900 1480", Stories ≈ "60 250 1020 1500").
set -euo pipefail
PY=python3; "$PY" -c "" 2>/dev/null || PY=python   # Windows ships a python3 Store stub
v=${1:?video}; times=${2:-}; out=${3:-$(dirname "$v")/check}
read -r X0 Y0 X1 Y1 <<<"${SAFE:-60 230 940 1500}"
mkdir -p "$out"
name=$(basename "${v%.*}")
tint="drawbox=x=0:y=0:w=iw:h=$Y0:color=red@0.35:t=fill,drawbox=x=0:y=$Y1:w=iw:h=ih-$Y1:color=red@0.35:t=fill,\
drawbox=x=0:y=$Y0:w=$X0:h=$Y1-$Y0:color=red@0.35:t=fill,drawbox=x=$X1:y=$Y0:w=iw-$X1:h=$Y1-$Y0:color=red@0.35:t=fill,\
drawbox=x=$X0:y=$Y0:w=$X1-$X0:h=$Y1-$Y0:color=lime@0.9:t=3"
ffmpeg -nostdin -hide_banner -loglevel error -y -i "$v" -vf "$tint" -c:v libx264 -crf 23 -preset veryfast -c:a copy "$out/$name.safezone.mp4"
echo "$out/$name.safezone.mp4"
if [ -z "$times" ]; then
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v")
  times=$("$PY" -c "d=$dur; print(','.join(str(round(d*k/6,2)) for k in range(1,6)))")
fi
for t in ${times//,/ }; do
  ffmpeg -nostdin -hide_banner -loglevel error -y -ss "$t" -i "$v" -frames:v 1 -vf "$tint,scale=540:-2" "$out/$name.safe-${t}s.jpg"
  echo "$out/$name.safe-${t}s.jpg"
done
echo "Open the stills: nothing important may sit in the red area."
