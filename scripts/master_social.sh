#!/usr/bin/env bash
# Deliver-ready audio for Instagram / TikTok / Shorts: hit an integrated loudness and keep the TRUE peak under a ceiling
# measured AFTER the final AAC encode (AAC adds overshoot — a click once went to +0.9 dBTP behind a limiter at -1.6 dB).
#
#   bash scripts/master_social.sh renders/raw.mp4 "renders/My Reel 1080x1920.mp4"
#   bash scripts/master_social.sh in.mp4 out.mp4 --lufs -14 --tp -1.5 --vbitrate 10M
#
# Method (what worked on every Nyxon reel): static gain to the target, then alimiter (attack 1 ms) — measured with
# ebur128=peak=true and iterated up to 6 times. Avoids loudnorm's single-pass dynamic mode, which pumps, and its
# linear mode, which silently falls back to dynamic when the target needs more gain than the peaks allow.
# Video is stream-copied unless --vbitrate is given (then libx264 at that bitrate, e.g. 10M for reels).
set -euo pipefail
PY=python3; "$PY" -c "" 2>/dev/null || PY=python   # Windows ships a python3 Store stub
in=${1:?input video}; out=${2:?output video}; shift 2
LUFS=-14; TP=-1.5; VB=""
while [ $# -gt 0 ]; do case "$1" in
  --lufs) LUFS=$2; shift 2;; --tp) TP=$2; shift 2;; --vbitrate) VB=$2; shift 2;;
  *) echo "unknown option $1"; exit 2;; esac; done

measure() {  # prints "I TP"
  ffmpeg -nostdin -hide_banner -i "$1" -map 0:a:0 -af ebur128=peak=true:framelog=quiet -f null - 2>&1 |
    awk '/Integrated loudness:/{f=1} f&&/ I:/{i=$2} /True peak:/{p=1} p&&/Peak:/{tp=$2} END{print i, tp}'
}
read -r I0 P0 < <(measure "$in")
[ -n "$I0" ] || { echo "no audio stream in $in"; exit 1; }
echo "in:  ${I0} LUFS, ${P0} dBTP"

gain=$("$PY" -c "print(round($LUFS - ($I0), 2))")
limit=$("$PY" -c "print(round(10 ** (($TP - 1.2) / 20), 3))")   # limiter ceiling ~1.2 dB under the target TP
venc=(-c:v copy); [ -n "$VB" ] && venc=(-c:v libx264 -preset slow -b:v "$VB" -maxrate "$VB" -bufsize "$VB" -pix_fmt yuv420p -movflags +faststart)
tmp="${out%.*}.tmp.$$.mp4"
for pass in 1 2 3 4 5 6; do
  ffmpeg -nostdin -hide_banner -loglevel error -y -i "$in" -map 0:v:0? -map 0:a:0 "${venc[@]}" \
    -af "volume=${gain}dB,alimiter=limit=${limit}:attack=1:release=60:level=false,aresample=48000" \
    -c:a aac -b:a 192k -ar 48000 "$tmp"
  read -r I P < <(measure "$tmp")
  echo "pass $pass: gain ${gain} dB, limit ${limit} -> ${I} LUFS, ${P} dBTP"
  ok=$("$PY" -c "print(int(abs($I - ($LUFS)) <= 0.4 and $P <= $TP))")
  [ "$ok" = 1 ] && break
  # loudness short -> more gain; peak over -> lower ceiling
  gain=$("$PY" -c "print(round($gain + 1.4 * (($LUFS) - ($I)), 2))")
  limit=$("$PY" -c "print(round($limit * (10 ** ((min(0.0, $TP - ($P)) - 0.3) / 20)) if $P > $TP else $limit, 3))")
done
mv -f "$tmp" "$out"
echo "out: $out  (${I} LUFS, ${P} dBTP, target ${LUFS} / <= ${TP})"
[ "$ok" = 1 ] || { echo "WARNING: target not met after 6 passes — check for a single loud transient (SFX click) and soften it"; exit 1; }
