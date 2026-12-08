#!/usr/bin/env bash
# Upload up to 4 local files into a ChatCut project with the patched helper.
#   upload.sh <token> <file1> [file2..4]
#   upload.sh <token> --asset-id <id> <file>     # resume a pending asset after a timeout
# Get the token from import_media action=create_session (30 min TTL, one batch per token).
# Prints one "filename -> assetId" line per file; full JSON goes to <file>.upload.json.
set -uo pipefail
source "$(dirname "$0")/env.sh"
{ [ -f "$CC_UPLOAD" ] && [ "$CC_UPLOAD" -nt "$CC_UPLOAD_ORIG" ]; } || bash "$(dirname "$0")/patch_upload_helper.sh" >/dev/null
TOKEN="$1"; shift
OUT="$(mktemp -d)"
node "$CC_UPLOAD" --token "$TOKEN" --endpoint "https://api.chatcut.io/api/external-mcp/media-import" "$@" \
  >"$OUT/result.json" 2>"$OUT/log.txt"
code=$?
node -e '
const j = JSON.parse(require("fs").readFileSync(process.argv[1], "utf8"));
const walk = (o) => { if (o && typeof o === "object") { if (o.assetId && o.filename) console.log(o.filename, "->", o.assetId);
  Object.values(o).forEach(walk); } };
walk(j);
if (j.ok === false) { console.log("FAILED:", j.message); if (j.retry) console.log("RESUME: fresh token, then upload.sh <token>", j.retry.args.slice(4).join(" ")); }
' "$OUT/result.json" | awk '!seen[$0]++'
echo "log: $OUT/log.txt"
exit $code
