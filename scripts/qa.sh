#!/usr/bin/env bash
# Quality gate for a finished render: format, duration, black frames, silence, loudness, contact sheet.
#   bash scripts/qa.sh renders/My-Video.mp4 [expected_seconds]
# Writes <video>.sheet.jpg (12 frames) — open it and LOOK before you deliver.
set -uo pipefail
PY=python3; "$PY" -c "" 2>/dev/null || PY=python   # Windows ships a python3 Store stub
v=${1:?video}; want=${2:-}
[ -f "$v" ] || { echo "missing $v"; exit 1; }
echo "== $v"
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt -of default=nw=1 "$v" | tr '\n' ' '; echo
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v"); size=$(du -h "$v" | cut -f1)
echo "duration ${dur}s  size $size"
fail=0
if [ -n "$want" ]; then "$PY" -c "import sys; sys.exit(0 if abs($dur-$want)<0.2 else 1)" || { echo "FAIL duration: expected ${want}s"; fail=1; }; fi
log=$(ffmpeg -v info -i "$v" -vf "blackdetect=d=0.3:pix_th=0.05" -af "volumedetect,silencedetect=n=-50dB:d=2" -f null - 2>&1)
blacks=$(grep -c black_start <<<"$log" || true)
echo "black segments (>0.3s): $blacks"; [ "$blacks" -gt 0 ] && { grep -o "black_start:[^ ]* black_end:[^ ]*" <<<"$log"; fail=1; }
if grep -q max_volume <<<"$log"; then
  grep -o "mean_volume: [^ ]* dB\|max_volume: [^ ]* dB" <<<"$log" | tr '\n' ' '; echo
  sil=$(grep -o "silence_start: [0-9.]*" <<<"$log" | head -3 | tr '\n' ' '); [ -n "$sil" ] && echo "silences >2s at: $sil"
  lufs=$(ffmpeg -v info -i "$v" -af ebur128=framelog=quiet -f null - 2>&1 | grep -A1 "Integrated loudness" | grep -o "I: *[-0-9.]* LUFS" | tail -1)
  echo "loudness: ${lufs:-n/a} (target about -16 LUFS for social, -14..-18 fine)"
else echo "no audio stream"; fi
# contact sheet: 12 evenly spaced frames
sheet="${v%.*}.sheet.jpg"
n=12; args=(); filt=""
for i in $(seq 0 $((n-1))); do t=$("$PY" -c "print(round($dur*($i+0.5)/$n,2))"); args+=(-ss "$t" -i "$v"); filt+="[$i:v]scale=480:-2,drawtext=text='${t}s':x=10:y=10:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6[f$i];"; done
cols=4; rows=$((n/cols)); stack=""; for i in $(seq 0 $((n-1))); do stack+="[f$i]"; done
if ffmpeg -v error -y "${args[@]}" -filter_complex "${filt}${stack}xstack=inputs=$n:grid=${cols}x${rows}" -frames:v 1 "$sheet" 2>/dev/null; then echo "contact sheet: $sheet"
else ffmpeg -v error -y -i "$v" -vf "fps=$n/$dur,scale=480:-2,tile=${cols}x${rows}" -frames:v 1 "$sheet" && echo "contact sheet: $sheet"; fi
[ $fail -eq 0 ] && echo "QA: PASS" || { echo "QA: CHECK THE ISSUES ABOVE"; exit 1; }
