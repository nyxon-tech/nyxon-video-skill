#!/usr/bin/env bash
# Master a music bed for social / booth playback: a little air, clean lows, fades, -16 LUFS.
#   bash scripts/master_audio.sh in.wav assets/audio/bgm.mp3 90 [fade_in] [fade_out]
# For a seamless booth loop use a short fade in (0.3) and a ~2.8 s fade out.
set -euo pipefail
PY=python3; "$PY" -c "" 2>/dev/null || PY=python   # Windows ships a python3 Store stub
in=${1:?input wav}; out=${2:?output mp3}; dur=${3:?duration seconds}
fi=${4:-0.4}; fo=${5:-2.8}
st=$("$PY" -c "print(max(0.0, $dur - $fo))")
mkdir -p "$(dirname "$out")"
ffmpeg -v error -y -i "$in" -af "aecho=0.8:0.6:60|120:0.18|0.10,highpass=f=35,lowpass=f=15000,atrim=0:$dur,afade=t=in:st=0:d=$fi,afade=t=out:st=$st:d=$fo,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 44100 -ac 2 -c:a libmp3lame -b:a 256k "$out"
echo "mastered $out ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")s)"
