#!/usr/bin/env bash
# Wait (up to ~5 min) for a ChatCut browser export to land on disk and report its path.
#   find_export.sh "<expectedFilename without extension, or a unique part of it>" [extra dir ...]
# The Claude desktop browser panel shows a Save-As dialog: until the user clicks Save,
# only a GUID .tmp exists in Downloads. If this times out, tell the user to click Save
# (or "Download again" in the editor's export queue) — do not re-export.
PART="$1"; shift
HOMEDIR="${USERPROFILE:-$HOME}"
DIRS=("$HOMEDIR/Downloads" "$HOMEDIR/Desktop" "$HOMEDIR/Videos" "$@")
for i in $(seq 1 50); do
  f="$(find "${DIRS[@]}" -maxdepth 1 -iname "*${PART}*.mp4" 2>/dev/null | head -1)"
  if [ -n "$f" ]; then sleep 3; ls -la "$f"
    ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of compact "$f"; exit 0; fi
  sleep 6
done
echo "NOT SAVED YET. Pending downloads:"; ls -t "$HOMEDIR/Downloads" | grep -i '\.tmp$\|crdownload' | head -3
exit 1
